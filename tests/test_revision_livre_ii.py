"""37 accords, 38 substitutions : preuve exacte et mutations sur le vrai livre II."""

from collections import Counter
from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path
import re
import unittest
from unittest.mock import patch

from lecture_support import Document
from revision_livre_ii_support import (
    AFTER_SHA256, BEFORE_SHA256, EXPECTED_IDS, FIXTURE_SHA256, JOURNAL, PROVENANCE,
    apply_book_ii_revision, before_revision, checksum, load_revision, validate_revision,
)


ROOT = Path(__file__).resolve().parents[1]


def preserved_parts(source):
    document = Document(source)
    return {
        "windows": [source[w.start:w.end] for w in document.windows],
        "pictures": [source[w.start:w.end] for w in document.root.descendants("picture")],
        "details": [source[w.start:w.end] for w in document.root.descendants("details")],
        "headings": re.findall(r"^#{1,6} .*\n", source, re.M),
        "anchors": re.findall(r'<span id="[^"]+"></span>', source),
        "contents": source[:source.index("## Chapitre 1 — ")],
        "sounds": re.findall(r"^\*\*(?:DONG|DING)\.\*\*$", source, re.M),
        "ending": source[source.index("*Un battement de cœur se fit entendre.*"):],
    }


class RevisionLivreIITests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.journal = load_revision()
        cls.current = (ROOT / PROVENANCE["source_member"]).read_bytes().decode("utf-8")
        cls.before = apply_book_ii_revision(cls.current, cls.journal, reverse=True)

    def assert_rejected_source(self, mutated):
        self.assertNotEqual(mutated, self.current, "La mutation doit réellement changer la source")
        with self.assertRaises(ValueError):
            apply_book_ii_revision(mutated, self.journal, reverse=True)
        with self.assertRaises(ValueError):
            before_revision(mutated)

    def test_aller_retour_38_substitutions_sha_complets_positions_unicode(self):
        self.assertEqual(checksum(JOURNAL.read_bytes().decode("utf-8")), FIXTURE_SHA256)
        self.assertEqual(checksum(self.current), AFTER_SHA256)
        self.assertEqual(checksum(self.before), BEFORE_SHA256)
        saved = deepcopy(self.journal)
        self.assertEqual(apply_book_ii_revision(self.before, self.journal).encode("utf-8"),
                         self.current.encode("utf-8"))
        self.assertEqual(before_revision(self.current), self.before)
        self.assertEqual(before_revision(self.before), self.before)
        self.assertEqual(self.journal, saved)
        for edit in self.journal["stage"]["edits"]:
            for source, side in ((self.before, "before"), (self.current, "after")):
                position, text = edit[f"{side}_start"], edit[side]
                self.assertEqual(source[position:position + len(text)], text)
        self.assertNotEqual(len(self.before), len(self.before.encode("utf-8")))

    def test_37_identifiants_38_extraits_et_paires_du_dossier_valide_conservees(self):
        counts = Counter(self.journal["proposal_ids"])
        self.assertEqual(len(counts), 37)
        self.assertEqual(sum(counts.values()), 38)
        self.assertEqual(counts["B05"], 1)
        self.assertEqual(counts["B06"], 2)
        self.assertEqual(self.journal["proposal_ids"], EXPECTED_IDS)
        doc = (ROOT / PROVENANCE["document_member"]).read_bytes().decode("utf-8")
        pairs = []
        for match in re.finditer(r"^### ([ABCD]\d{2}) — [^\n]+\n(.*?)(?=^### |^## |\Z)", doc, re.M | re.S):
            identifier, body = match.groups()
            blocks = re.findall(r"\*\*(AVANT[^\n]*|APRÈS PROPOSÉ[^\n]*)\*\*\n\n```text\n(.*?)\n```", body, re.S)
            self.assertEqual(len(blocks), 4 if identifier == "B06" else 2)
            for index in range(0, len(blocks), 2):
                self.assertTrue(blocks[index][0].startswith("AVANT"))
                self.assertTrue(blocks[index + 1][0].startswith("APRÈS PROPOSÉ"))
                pairs.append((identifier, blocks[index][1], blocks[index + 1][1]))
        self.assertCountEqual(pairs, [(identifier, edit["before"], edit["after"])
                                    for identifier, edit in zip(self.journal["proposal_ids"], self.journal["stage"]["edits"])])

    def test_b05_uniquement_7_xvi_reprise_8_i_intacte_et_b06_deux_sections(self):
        for identifier, chapter, heading in (("B05", 7, "XVI"), ("B06", 8, "VII"), ("B06", 8, "VIII")):
            body = self.current.split(f"## Chapitre {chapter} — ", 1)[1].split(f"## Chapitre {chapter + 1} — ", 1)[0]
            section = body.split(f"### {heading}. ", 1)[1].split("\n### ", 1)[0]
            self.assertTrue(any(edit["after"] in section for name, edit in
                                zip(self.journal["proposal_ids"], self.journal["stage"]["edits"]) if name == identifier))
        edit = self.journal["stage"]["edits"][self.journal["proposal_ids"].index("B05")]
        self.assertEqual(self.before.count(edit["before"]), 2)
        self.assertEqual(self.current.count(edit["before"]), 1)
        chapter8 = self.current.split("## Chapitre 8 — ", 1)[1].split("### II.", 1)[0]
        self.assertEqual(chapter8.count(edit["before"]), 1)
        restored7 = self.current.replace(edit["after"], edit["before"], 1)
        start8 = restored7.index("## Chapitre 8 — ")
        self.assert_rejected_source(restored7[:start8] + restored7[start8:].replace(edit["before"], edit["after"], 1))
        self.assert_rejected_source(self.current.replace(edit["before"], edit["after"], 1))

    def test_chaque_extrait_refuse_suppression_duplication_alteration_et_deplacement(self):
        for index, edit in enumerate(self.journal["stage"]["edits"]):
            start, text = edit["after_start"], edit["after"]
            prefix, suffix = self.current[:start], self.current[start + len(text):]
            for name, mutated in {
                "suppression": prefix + suffix,
                "duplication": prefix + text + text + suffix,
                "altération": prefix + "X" + text[1:] + suffix,
                "déplacement": prefix + suffix + text,
            }.items():
                with self.subTest(index=index, mutation=name):
                    self.assert_rejected_source(mutated)

    def test_refus_hors_journal_prefixe_suffixe_et_lf(self):
        for mutated in ("X" + self.current, self.current + "X", self.current[:-1],
                        self.current.replace("\n", "\r\n"),
                        self.current.replace("## Chapitre 1 —", "## Chapitre 1 — Autre", 1)):
            with self.subTest(sha=checksum(mutated)):
                self.assert_rejected_source(mutated)

    def test_schema_strict_ordre_positions_chevauchement_bornes_et_perimetre(self):
        mutations = []
        for key in self.journal:
            mutated = deepcopy(self.journal)
            del mutated[key]
            mutations.append(mutated)
        mutations.append(dict(self.journal, extra=True))
        for key, value in (("proposal_ids", EXPECTED_IDS[:-1]), ("proposal_ids", list(reversed(EXPECTED_IDS))),
                           ("provenance", dict(PROVENANCE, extra=True))):
            mutations.append(dict(self.journal, **{key: value}))
        for key, value in (("before_start", -1), ("before_start", True), ("before_start", len(self.before) + 1),
                           ("after_start", 0), ("before", "altéré"), ("after", None), ("extra", True)):
            mutated = deepcopy(self.journal)
            mutated["stage"]["edits"][0][key] = value
            mutations.append(mutated)
        for edits in ([], self.journal["stage"]["edits"][:-1],
                      list(reversed(self.journal["stage"]["edits"])), self.journal["stage"]["edits"] * 2):
            mutated = deepcopy(self.journal)
            mutated["stage"]["edits"] = edits
            mutations.append(mutated)
        mutated = deepcopy(self.journal)
        for side in ("before", "after"):
            mutated["stage"]["edits"][1][f"{side}_start"] = mutated["stage"]["edits"][0][f"{side}_start"] + 1
        mutations.append(mutated)
        mutated = deepcopy(self.journal)
        mutated["stage"]["extra"] = True
        mutations.append(mutated)
        for index, mutated in enumerate(mutations):
            self.assertNotEqual(mutated, self.journal)
            for source, reverse in ((self.current, True), (self.before, False)):
                with self.subTest(mutation=index, reverse=reverse), self.assertRaises(ValueError):
                    apply_book_ii_revision(source, mutated, reverse=reverse)

    def test_alteration_coordonnee_journal_source_refusee_par_sha_independants(self):
        mutated = deepcopy(self.journal)
        edit = mutated["stage"]["edits"][0]
        edit["after"] = "X" + edit["after"][1:]
        start = edit["after_start"]
        source = self.current[:start] + edit["after"] + self.current[start + len(edit["after"]):]
        self.assertNotEqual(source, self.current)
        mutated["stage"]["after_sha256"] = checksum(source)
        with self.assertRaisesRegex(ValueError, "Empreintes indépendantes"):
            apply_book_ii_revision(source, mutated, reverse=True)
        raw = json.dumps(mutated, ensure_ascii=False).encode("utf-8")
        with patch.object(Path, "read_bytes", return_value=raw), self.assertRaises(ValueError):
            load_revision()

    def test_fixture_absente_tronquee_ou_modifiee_refusee_sans_repli(self):
        for raw in (b"{}", b"null", b'{"stage":', JOURNAL.read_bytes() + b"\n"):
            with self.subTest(raw=raw[:30]), patch.object(Path, "read_bytes", return_value=raw), self.assertRaises(ValueError):
                load_revision()
        with patch.object(Path, "read_bytes", side_effect=FileNotFoundError()), self.assertRaises(ValueError):
            load_revision()

    def test_203_fenetres_pictures_details_16_chapitres_258_sections_ancres_et_fin_intacts(self):
        parts = preserved_parts(self.current)
        self.assertEqual(parts, preserved_parts(self.before))
        for key in ("windows", "pictures", "details"):
            self.assertEqual(len(parts[key]), 203)
        self.assertEqual(len(re.findall(r"^## Chapitre \d+ — ", self.current, re.M)), 16)
        self.assertEqual(len(re.findall(r"^### [IVX]+\. ", self.current, re.M)), 258)
        self.assertEqual(len(parts["anchors"]), 16)
        self.assertEqual(len(parts["sounds"]), 209)
        for phrase in ("*« Cette fois, tout ira bien. »*", "*« Cette fois-ci, je serai heureuse. »*"):
            self.assertEqual(parts["ending"].count(phrase), 1)

    def test_projection_historique_chainage_et_metier_non_projete(self):
        from import_fin_livre_ii_support import before_fin_import, validate_final_chapters
        from donjons_academiques_support import BASELINES, before_dec246
        from lecture_support import historical_book_ii
        archive = (ROOT / "docs/conversation/30_11_2026_2.txt").read_text(encoding="utf-8")
        validate_final_chapters(self.current, archive)
        self.assertEqual(before_fin_import(self.current), before_fin_import(self.before))
        self.assertEqual(checksum(before_dec246(self.current, 2)), BASELINES[2])
        self.assertEqual(historical_book_ii(self.current), historical_book_ii(self.before))
        with patch("revision_livre_ii_support.load_revision", side_effect=AssertionError("Projection métier indue")):
            self.assertEqual(Document(self.current).source, self.current)
            self.assertEqual(checksum(self.current), AFTER_SHA256)
            self.assertEqual(before_revision("<p>Document synthétique.</p>"), "<p>Document synthétique.</p>")

    def test_livre_i_e07_et_neuf_fixtures_anterieures_intouchables(self):
        self.assertEqual(sha256((ROOT / "livre_1_l_ascension_d_une_legende_oubliee.md").read_bytes()).hexdigest(),
                         "14cc1840dbaac2910617237510e2add2d7439ddbb7911a5c70d3e63b8f5f2ea8")
        expected = {
            "bulles_20261127_inverse.json": "bd8a330bfc1fcf5c4a21d26c839fbf3d4c4474aa06327859eb8e52d264736651",
            "corrections_runes_livre1_dec179_complements.json": "cbcc5eb418d3fd65af4d59624d653394d03149cff14018226baa34e5a024cb51",
            "corrections_runes_livre1_dec179.json": "1e20c5b5454385ad414d40297b1b2a60b4db68e78dc4291299d24f1c81ad8796",
            "corrections_runes_livre2_dec179.json": "003bae252e4572d3e3fa076f081dc3eaf5bfd1995910fa1d646738b9913335a1",
            "fenetres_avant_bulles_20261127.json": "5489d91aa5927488d2cb66f3f510445ac8499a223e8ddac7f5a3b9c966746d1f",
            "import_20261130_preimport.json": "a2ae654ca77642a45e9bda7f86b55187ee3f7cd2198e37c85f7ac9a8cde2fb11",
            "revision_livre1_20261201.json": "f215faa09d4966755a793a19487f4c0728c948652947803ee2ca5a5c46cb1d73",
            "roman_avant.json": "9da0f68504eea71b413cb6deb915bea49c48df62ff50e378795cc9b7e1cada72",
            "roman_avant_passe1.json": "7e4c7f7babae69e5e7472e01ad49c364770350edaf0e46787e3a01aa731a3565",
        }
        for name, checksum_ in expected.items():
            with self.subTest(fixture=name):
                self.assertEqual(sha256((JOURNAL.parent / name).read_bytes()).hexdigest(), checksum_)


if __name__ == "__main__":
    unittest.main()
