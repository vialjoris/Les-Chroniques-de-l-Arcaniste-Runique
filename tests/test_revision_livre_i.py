"""Preuves du journal fermé, indépendantes des archives temporaires et du rendu."""

from copy import deepcopy
from pathlib import Path
import re
import unittest
from unittest.mock import patch

from lecture_support import Document
from revision_livre_i_support import (
    BEFORE_SHA256, E07_COMPLEMENT, JOURNAL, apply_revision, before_e07_complement,
    before_revision, checksum, load_revision,
)


ROOT = Path(__file__).resolve().parents[1]
AFTER_SHA256 = "63266c370bc5b2ed16cf566510661aa232a02065fff8b4a02cffa513be76679d"
FIXTURE_SHA256 = "f215faa09d4966755a793a19487f4c0728c948652947803ee2ca5a5c46cb1d73"


def preserved_parts(source):
    document = Document(source)
    epilogue = re.search(r"^# Épilogue[^\n]*", source, re.M)
    if epilogue is None:
        raise ValueError("Épilogue absent")
    return {
        "windows": [source[w.start:w.end].encode("utf-8") for w in document.windows],
        "headings": re.findall(r"^#{1,6} .*\n", source, re.M),
        "anchors": re.findall(r'<span id="[^"]+"></span>', source),
        "links": re.findall(r"^.*\]\(#[^\n]*\n", source, re.M),
        "comments": re.findall(r"<!--.*?-->", source, re.S),
        "prefix": source[:source.index("# Chapitre 1 — ")].encode("utf-8"),
        "epilogue": source[epilogue.start():].encode("utf-8"),
    }


def example():
    before = "Préface 🌙\nAncien récit.\nInterlude.\nFin ancienne.\n"
    after = "Préface 🌙\nNouveau récit étoffé.\nInterlude.\nFin nouvelle.\n"
    return before, after, {
        "before_sha256": checksum(before), "after_sha256": checksum(after),
        "edits": [
            {"before_start": before.index(old), "after_start": after.index(new),
             "before": old, "after": new}
            for old, new in (("Ancien récit.", "Nouveau récit étoffé."),
                             ("Fin ancienne.", "Fin nouvelle."))
        ],
    }


class JournalRevisionTests(unittest.TestCase):
    def test_aller_retour_exact_en_positions_unicode_sans_muter_le_journal(self):
        before, after, stage = example()
        saved = deepcopy(stage)
        self.assertEqual(apply_revision(before, stage), after)
        self.assertEqual(apply_revision(after, stage, reverse=True), before)
        self.assertEqual(stage, saved)

    def test_refuse_mutations_hors_journal_prefixe_suffixe_et_fins_de_ligne(self):
        before, after, stage = example()
        for source, reverse in ((before, False), (after, True)):
            for mutation in ("x" + source, source + "x", source[:-1],
                             source.replace("Interlude", "InterludX"),
                             source.replace("\n", "\r\n")):
                with self.subTest(reverse=reverse, mutation=mutation), self.assertRaises(ValueError):
                    apply_revision(mutation, stage, reverse=reverse)

    def test_refuse_suppression_duplication_deplacement_des_passages(self):
        before, after, stage = example()
        for source, side, reverse in ((before, "before", False), (after, "after", True)):
            text = stage["edits"][0][side]
            for mutation in (source.replace(text, ""), source.replace(text, text * 2),
                             source.replace(text, "") + text):
                with self.subTest(side=side, mutation=mutation), self.assertRaises(ValueError):
                    apply_revision(mutation, stage, reverse=reverse)

    def test_refuse_journal_corrompu_tronque_desordonne_chevauchant_hors_limite(self):
        before, after, stage = example()
        mutations = []
        for key in ("before_sha256", "after_sha256", "edits"):
            corrupted = deepcopy(stage)
            del corrupted[key]
            mutations.append(corrupted)
        for edits in ([], stage["edits"][:1], list(reversed(stage["edits"])),
                      stage["edits"] * 2):
            mutations.append(dict(stage, edits=edits))
        for key, value in (("before_start", -1), ("before_start", True),
                           ("before_start", 9999), ("after_start", 0),
                           ("before", "corruption"), ("after", "corruption")):
            corrupted = deepcopy(stage)
            corrupted["edits"][0][key] = value
            mutations.append(corrupted)
        corrupted = deepcopy(stage)
        corrupted["edits"][1]["before_start"] = stage["edits"][0]["before_start"] + 1
        corrupted["edits"][1]["after_start"] = stage["edits"][0]["after_start"] + 1
        mutations.append(corrupted)
        mutations.extend((dict(stage, before_sha256="0" * 64),
                          dict(stage, after_sha256="0" * 64), dict(stage, extra=True)))
        for index, corrupted in enumerate(mutations):
            for source, reverse in ((before, False), (after, True)):
                with self.subTest(corruption=index, reverse=reverse), self.assertRaises(ValueError):
                    apply_revision(source, corrupted, reverse=reverse)

    def test_insertions_et_suppressions_sont_inversibles(self):
        for before, after in (("é\nfin\n", "é\najout\nfin\n"),
                              ("é\najout\nfin\n", "é\nfin\n")):
            stage = {"before_sha256": checksum(before), "after_sha256": checksum(after),
                     "edits": [{"before_start": 2, "after_start": 2,
                                "before": "ajout\n" if len(before) > len(after) else "",
                                "after": "ajout\n" if len(after) > len(before) else ""}]}
            self.assertEqual(apply_revision(before, stage), after)
            self.assertEqual(apply_revision(after, stage, reverse=True), before)

    def test_document_et_extraits_metier_ne_sont_jamais_projetes(self):
        source = '<div class="system-window"><p>Donnée actuelle.</p></div>'
        with patch("revision_livre_i_support.load_revision", side_effect=AssertionError("Projection indue")):
            self.assertEqual(Document(source).source, source)
            self.assertEqual(before_revision(source), source)

    def test_entree_dec246_projette_la_revision_avant_ses_retouches(self):
        from donjons_academiques_support import before_dec246
        source = "# Chapitre 1 — Synthétique\n" + (
            "Condition de nombre de membres pour les expéditions de l’Académie remplie.")
        with patch("revision_livre_i_support.before_revision", return_value="Sans retouche") as projection:
            with self.assertRaisesRegex(ValueError, "Chapitre DEC-246"):
                before_dec246(source, 1)
            projection.assert_called_once_with(source)

    def test_fixture_absente_ou_tronquee_est_refusee_sans_repli_sur_archive(self):
        for error in (FileNotFoundError(), UnicodeDecodeError("utf-8", b"\xff", 0, 1, "invalide")):
            with patch.object(Path, "read_bytes", side_effect=error), self.assertRaises(ValueError):
                load_revision()
        for contents in (b'{"before_sha256":', b'{}', b'null'):
            with patch.object(Path, "read_bytes", return_value=contents), self.assertRaises(ValueError):
                load_revision()


class RevisionLivreIIntegrationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.stage = load_revision()
        cls.current = (ROOT / "livre_1_l_ascension_d_une_legende_oubliee.md").read_bytes().decode("utf-8")
        cls.revised = before_e07_complement(cls.current)
        cls.before = apply_revision(cls.revised, cls.stage, reverse=True)

    def test_fixture_finale_et_restitution_octet_pour_octet(self):
        self.assertEqual(checksum(JOURNAL.read_bytes().decode("utf-8")), FIXTURE_SHA256)
        self.assertEqual(checksum(self.revised), AFTER_SHA256)
        self.assertEqual(checksum(self.before), BEFORE_SHA256)
        self.assertEqual(apply_revision(self.before, self.stage).encode("utf-8"), self.revised.encode("utf-8"))
        self.assertEqual(before_revision(self.before), self.before)
        self.assertEqual(before_revision(self.current), self.before)

    def test_complement_e07_unique_au_chapitre_1_xii_et_aller_retour_sha_complets(self):
        self.assertEqual(len(E07_COMPLEMENT["edits"]), 1)
        edit = E07_COMPLEMENT["edits"][0]
        chapter = self.current.split("# Chapitre 1 — ", 1)[1].split("# Chapitre 2 — ", 1)[0]
        section = chapter.split("## XII. ", 1)[1].split("## XIII. ", 1)[0]
        self.assertIn("Points de vie, Mana, Puissance arcanique, Résistance et Précision :", edit["after"])
        self.assertEqual(section.count(edit["after"]), 1)
        self.assertEqual(self.current.count(edit["after"]), 1)
        self.assertNotIn(edit["before"], self.current)
        self.assertEqual(checksum(self.current), E07_COMPLEMENT["after_sha256"])
        self.assertEqual(checksum(self.revised), E07_COMPLEMENT["before_sha256"])
        self.assertEqual(apply_revision(self.revised, E07_COMPLEMENT).encode("utf-8"),
                         self.current.encode("utf-8"))
        self.assertEqual(preserved_parts(self.current), preserved_parts(self.revised))

    def test_complement_e07_refuse_alteration_suppression_duplication_deplacement_et_ajout(self):
        for source, side, reverse in ((self.current, "after", True),
                                      (self.revised, "before", False)):
            text = E07_COMPLEMENT["edits"][0][side]
            mutations = {
                "altération": source.replace(text, text.replace("Attaque", "Force"), 1),
                "suppression": source.replace(text, "", 1),
                "duplication": source.replace(text, text * 2, 1),
                "déplacement": source.replace(text, "", 1) + text,
                "ajout hors périmètre": source + "Autre phrase.\n",
            }
            for name, mutated in mutations.items():
                with self.subTest(side=side, mutation=name):
                    with self.assertRaises(ValueError):
                        apply_revision(mutated, E07_COMPLEMENT, reverse=reverse)
                    with self.assertRaises(ValueError):
                        before_revision(mutated)
        for characteristic in ("Mana", "Puissance arcanique", "Résistance", "Précision"):
            text = E07_COMPLEMENT["edits"][0]["after"]
            mutated = self.current.replace(text, text.replace(characteristic, "", 1), 1)
            with self.subTest(omission=characteristic):
                with self.assertRaises(ValueError):
                    before_e07_complement(mutated)
                with self.assertRaises(ValueError):
                    before_revision(mutated)
        mutated = self.current.replace("Résistance et Précision :", "Précision et Résistance :", 1)
        with self.subTest(mutation="ordre Résistance/Précision"):
            with self.assertRaises(ValueError):
                before_e07_complement(mutated)
            with self.assertRaises(ValueError):
                before_revision(mutated)

    def test_fenetres_titres_sections_ancres_sommaire_commentaires_et_epilogue_intacts(self):
        parts = preserved_parts(self.current)
        self.assertEqual(parts, preserved_parts(self.before))
        self.assertEqual(len(parts["windows"]), 153)
        self.assertEqual(len(parts["headings"]), 195)
        self.assertEqual(len(parts["comments"]), 5)
        for tag in ("picture", "details"):
            self.assertEqual(len(list(Document(self.current).root.descendants(tag))), 153)

    def test_mutations_reelles_refusees_par_projection_et_invariants_independants(self):
        parts = preserved_parts(self.current)
        window = Document(self.current).windows[0]
        anchor = parts["anchors"][0]
        heading = parts["headings"][1]
        comment = parts["comments"][0]
        mutations = {
            "fenêtre": self.current[:window.end - 6] + "Altération" + self.current[window.end - 6:],
            "ancre": self.current.replace(anchor, anchor.replace('id="', 'id="autre-'), 1),
            "titre": self.current.replace(heading, heading.rstrip("\n") + " Autre\n", 1),
            "commentaire": self.current.replace(comment, "<!-- Autre -->", 1),
            "épilogue LF": self.current[:-1],
        }
        for name, mutated in mutations.items():
            with self.subTest(mutation=name):
                with self.assertRaises(ValueError):
                    before_revision(mutated)
                self.assertNotEqual(preserved_parts(mutated), parts)

    def test_chaque_entree_reelle_est_fermee_et_le_journal_ne_tolere_aucun_ajout(self):
        for index, edit in enumerate(self.stage["edits"]):
            start = edit["after_start"]
            mutated = self.revised[:start] + "Altération" + self.revised[start:]
            with self.subTest(entree=index), self.assertRaises(ValueError):
                apply_revision(mutated, self.stage, reverse=True)
        corrupted = deepcopy(self.stage)
        corrupted["edits"].pop()
        with self.assertRaises(ValueError):
            apply_revision(self.revised, corrupted, reverse=True)


if __name__ == "__main__":
    unittest.main()
