"""Réception 8–12 : preuves préimport et contrats issus de la transmission validée."""

import json
from pathlib import Path
import re
import unittest
from collections import Counter

from lecture_support import (Document, compact, digest, historical_book_ii,
                             before_rempart_explanation, before_bubble_presentation)
from test_import_livre_ii import chapters
from test_bulles_fenetres import rune_row_record
from test_import_livre_ii import rune_record
from import_chapitre13_support import before_chapter13_import


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "livre_2_le_vertige_des_vies_oubliees.md"
ARCHIVE = ROOT / "docs/conversation/30_11_2026.txt"
RANGES = {8: (2967, 4629), 9: (11424, 13272), 10: (27211, 30661),
          11: (36978, 39918), 12: (41151, 42655)}
TAX = ("— Je ne peux pas me le permettre pour le moment. L'impôt de l'atelier doit être réglé "
       "avant la fin du mois. J'ai encore plusieurs commandes à honorer.\n\n"
       "— Vous travaillez beaucoup trop, maître !\n\n")

# Preuve indépendante : manuscrit avant DEC-239, membre du tar avant toute correction.
GRIFFON_BEFORE_SHA256 = "45fc25242a3af49b848e77940e25b2f9b983d5cccf92adc2cecb6e2b46d6d5f3"
GRIFFON_ORIGINALS = (
    "Plusieurs individus se tenaient à proximité. Durant une brève accalmie, Hasol parvint "
    "à reconnaître l'emblème du Griffon ardent sur leurs tenues.",
    "Elle inscrivit notamment le nom du Griffon ardent.",
    "— Papa, est-ce que tu détestes toujours autant le Griffon ardent ?",
)
GRIFFON_EDITS = tuple((old, old.replace("Griffon ardent", "Griffon d'Argent"))
                     for old in GRIFFON_ORIGINALS)


def before_griffon_harmonization(source):
    """Inverser seulement trois paragraphes uniques du 12, puis vérifier tous les octets."""
    source = before_chapter13_import(source)
    body = chapters(source)[12]
    for before, after in GRIFFON_EDITS:
        if body.count(after) != 1 or source.count(after) != 1:
            raise ValueError("Mention Griffon d'Argent absente, altérée, dupliquée ou hors du 12")
        body = body.replace(after, before, 1)
    restored = source[:source.index(chapters(source)[12])] + body
    if digest(restored) != GRIFFON_BEFORE_SHA256:
        raise ValueError("Modification hors des trois substitutions autorisées par DEC-239")
    return restored


def body_through_end(body):
    heading = re.match(r"## Chapitre (\d+) — ", body)
    if heading is None:
        raise ValueError("Titre du chapitre absent")
    following = int(heading[1]) + 1
    suffix = rf'\s*---\s*<span id="chapitre-{following}"></span>\s*'
    ending = re.search(r"^\*Fin du chapitre [^\n]+\*$", body, re.M)
    if ending is None:
        boundary = re.search(rf'\n---\n\n<span id="chapitre-{following}"></span>\n\n\Z', body)
        if boundary is None:
            raise ValueError("Fin explicite ou séparateur du chapitre absent")
        return body[:boundary.start()]
    if re.fullmatch(suffix, body[ending.end():]) is None:
        raise ValueError("Suffixe après la fin du chapitre non autorisé")
    return body[:ending.end()]


def reverse_tax(body):
    """Une insertion exacte, à son unique point de raccord, jamais toute la section XIII."""
    start = body.index("### XIII. Encore des choses à apprendre")
    end = body.index("### XIV.", start)
    section = body[start:end]
    anchor = "— Et te laisser seule dans mon atelier ? Certainement pas !"
    if section.count(TAX + anchor) != 1 or body.count(TAX) != 1:
        raise ValueError("Raccord impôt exact absent, altéré ou déplacé au chapitre 7 XIII")
    return body[:start] + section.replace(TAX + anchor, anchor, 1) + body[end:]


def normalized(text):
    return compact(re.sub(r"[*#]", "", Document(text).root.text())).replace("’", "'")


def ordered_anchors(case, expected, actual):
    cursor = 0
    for anchor in expected:
        position = actual.find(anchor, cursor)
        case.assertGreaterEqual(position, cursor, f"Passage absent ou déplacé : {anchor[:180]}")
        cursor = position + len(anchor)


def inventory_records(sources):
    """Une seule occurrence par pièce dans les inventaires 10–11, pas dans tout le roman."""
    records = {}
    for source in sources:
        for window in Document(source).windows:
            for row in window.descendants("tr"):
                identifier = row.attrs.get("data-rune-id")
                if identifier is None:
                    continue
                if identifier in records:
                    raise ValueError(f"Fiche d'inventaire dupliquée : {identifier}")
                identity, level, main, subs = rune_row_record(row)
                records[identifier] = rune_record(f"{identity}, +{level}", main, subs)
    return records


class Import30NovembreTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.source = SOURCE.read_bytes().decode("utf-8")
        cls.parts = chapters(cls.source)
        cls.archive = ARCHIVE.read_bytes().decode("utf-8")
        cls.lines = cls.archive.splitlines(keepends=True)

    def selected(self, number):
        start, stop = RANGES[number]
        block = "".join(self.lines[start - 1:stop])
        if number == 12:
            old = "".join(self.lines[42208:42298])
            self.assertEqual(block.count(old), 1)
            block = block.replace(old, "".join(self.lines[42701:42750]), 1)
            self.assertEqual(block.count("Griffon ardent"), 3)
            for before, after in GRIFFON_EDITS:
                self.assertEqual(block.count(before), 1)
                block = block.replace(before, after, 1)
        if number == 9:
            old = "".join(self.lines[12369:12378])
            self.assertEqual(block.count(old), 1)
            # Arbitrage local : le rang commun est maintenu ; seule cette annonce est remplacée.
            block = block.replace(old, "", 1)
        return block

    def test_archive_recue_intacte(self):
        self.assertEqual(digest(self.archive),
                         "4539c4aeaa586d6298aab1ad966c3a32a6f097e983104fc218c280fca41d826a")

    def test_griffon_argent_canonique_dans_les_deux_livres(self):
        for path in (ROOT / "livre_1_l_ascension_d_une_legende_oubliee.md", SOURCE):
            with self.subTest(livre=path.name):
                text = path.read_bytes().decode("utf-8")
                self.assertRegex(text, r"Griffon d['’]Argent")
                self.assertNotRegex(text, r"(?i)Griffon ardent")

    def test_dec239_exactement_trois_substitutions_sans_autre_changement(self):
        restored = before_griffon_harmonization(self.source)
        self.assertEqual(restored.count("Griffon ardent"), 3)
        self.assertEqual(chapters(restored)[12].count("Griffon ardent"), 3)
        for before, after in GRIFFON_EDITS:
            self.assertEqual(restored.count(before), 1)
            restored = restored.replace(before, after, 1)
        self.assertEqual(restored, before_chapter13_import(self.source))

    def test_dec239_refuse_retour_ancien_nom_deplacement_doublon_et_autre_prose(self):
        before, after = GRIFFON_EDITS[0]
        mutations = (
            self.source.replace(after, before, 1),
            self.source.replace(after, "", 1).replace("## Chapitre 1 —", after + "\n\n## Chapitre 1 —", 1),
            self.source.replace(after, after + "\n\n" + after, 1),
            self.source.replace(after, after.replace("brève accalmie", "longue accalmie"), 1),
            self.source.replace('\n---\n\n<span id="chapitre-13"></span>',
                                '\nAjout non autorisé.\n\n---\n\n<span id="chapitre-13"></span>', 1),
        )
        for index, mutation in enumerate(mutations):
            with self.subTest(mutation=index), self.assertRaises(ValueError):
                before_griffon_harmonization(mutation)

    def test_dec239_provenance_locale_et_priorite_sur_les_reserves_historiques(self):
        decisions = (ROOT / "lore/decisions.md").read_text(encoding="utf-8")
        match = re.search(r"^## DEC-239 —[^\n]*\n(.*?)(?=^## |\Z)", decisions, re.M | re.S)
        self.assertIsNotNone(match, "Décision DEC-239 absente du registre")
        section = match[1]
        for phrase in ("CANON", "Griffon d'Argent , fait l'harmonisation", "échange local",
                       "pas une seconde", "trois substitutions", "chapitre 12", "archives de conversation"):
            self.assertIn(phrase, section)
        guide = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
        priority = re.search(r"^\*\*Nom de guilde[^\n]*DEC-239[^\n]*$", guide, re.M)
        self.assertIsNotNone(priority, "Arbitrage prioritaire DEC-239 absent du guide")
        self.assertIn("Griffon d'Argent", priority[0])
        self.assertIn("sources historiques restent intactes", priority[0])
        self.assertIn("une seule guilde", priority[0])

    def test_corps_1_a_7_octet_identiques_sauf_insertion_impot_exacte(self):
        baseline = json.loads((ROOT / "tests/fixtures/import_20261130_preimport.json").read_text())
        historical = chapters(before_chapter13_import(self.source))
        for number, checksum in baseline["chapters"].items():
            with self.subTest(chapitre=number):
                body = body_through_end(historical[int(number)])
                if number == "7":
                    body = reverse_tax(body)
                self.assertEqual(digest(body), checksum)

    def test_inversion_impot_refuse_altération_deplacement_et_doublon(self):
        original = ("### XIII. Encore des choses à apprendre\n\n" + TAX +
                    "— Et te laisser seule dans mon atelier ? Certainement pas !\n\n### XIV. Suite")
        self.assertNotIn(TAX, reverse_tax(original))
        for changed in (original.replace("fin du mois", "fin de l'année"),
                        original.replace(TAX, "") + TAX,
                        original.replace(TAX, TAX * 2)):
            with self.subTest(mutation=changed), self.assertRaises(ValueError):
                reverse_tax(changed)

    def test_phrase_apres_fin_du_7_et_mauvaise_ancre_suivante_sont_refusees(self):
        body = self.parts[7]
        self.assertTrue(body_through_end(body).endswith("*Fin du chapitre 7 — Le poids du sang.*"))
        changed = body.replace("*Fin du chapitre 7 — Le poids du sang.*",
                               "*Fin du chapitre 7 — Le poids du sang.*\n\nAjout non autorisé.", 1)
        for mutation in (changed, body.replace('id="chapitre-8"', 'id="chapitre-9"', 1)):
            with self.subTest(mutation=mutation[-180:]), self.assertRaises(ValueError):
                body_through_end(mutation)

    def test_narration_des_versions_retenues_conservee_dans_son_ordre(self):
        historical = chapters(before_chapter13_import(self.source))
        for number in RANGES:
            with self.subTest(chapitre=number):
                anchors = []
                for paragraph in re.split(r"\n\s*\n", self.selected(number)):
                    text = normalized(paragraph)
                    if len(text) >= 100 and not re.search(r"[\d|]", paragraph):
                        anchors.append(text)
                self.assertGreaterEqual(len(anchors), 10)
                ordered_anchors(self, anchors, normalized(historical[number]))

    def test_section_xi_du_12_est_la_correction_complete_et_non_la_variante(self):
        section = re.search(r"^### XI\.[^\n]*\n(.*?)^### XII\.", self.parts[12], re.M | re.S)
        self.assertIsNotNone(section)
        corrected = "".join(self.lines[42703:42750])
        self.assertEqual(normalized(section[1]), normalized(corrected))
        self.assertTrue(self.parts[12].split('\n---\n\n<span id="chapitre-13">', 1)[0].rstrip().endswith("— Bonne nuit, petite sœur…"))

    def test_retours_6_a_9_puis_dixieme_vie_sans_retour(self):
        for number, dings in ((8, 6), (9, 7), (10, 8), (11, 9), (12, 0)):
            with self.subTest(chapitre=number):
                sounds = re.findall(r"\b(?:DONG|DING)\b", self.parts[number])
                self.assertEqual(sounds, ["DONG"] * (12 if dings else 0) + ["DING"] * dings)

    def test_aucun_commentaire_illustration_ou_chapitre_futur_importe(self):
        for number in RANGES:
            with self.subTest(chapitre=number):
                self.assertNotRegex(self.parts[number],
                                    r"(?im)^\s*(?:#+\s*)?(?:\*\*)?(?:Notes avant validation|Illustration|Afficher|Passage corrigé)\b")
        from import_fin_livre_ii_support import before_fin_import
        self.assertNotRegex(before_fin_import(self.source), r"(?im)^#+\s*(?:\*\*)?Chapitre\s+14\b")
        for phrase in ("Zio avait été torturé", "Zio a été torturé"):
            self.assertNotIn(phrase, self.parts[12])

    def test_grossesse_yoon_et_fraternite_ne_sont_pas_revelees_trop_tot(self):
        self.assertNotRegex(normalized(self.parts[10]), r"(?i)enceinte|grossesse|marraine|Steve Ardi")
        self.assertRegex(normalized(self.parts[11]), r"(?i)enceinte|grossesse")
        self.assertNotIn("petite sœur", normalized(self.parts[11]))
        for phrase in ("Trente-huit", "Croissance Astrea", "sœur"):
            self.assertIn(phrase, normalized(self.parts[12]))

    def test_samia_reste_commune_et_la_phrase_astrale_du_9_est_corrigee(self):
        for number in (9, 10):
            text = normalized(self.parts[number])
            self.assertNotIn("Son amie était devenue une Astrale.", text)
            self.assertNotIn("Ses compétences avaient évolué, tout comme sa classe.", text)
        badges = [node for node in Document(self.parts[10]).root.descendants()
                  if "Marcheuse du voile" in node.text() and node.attrs.get("data-rarity")]
        self.assertTrue(badges, "Fiche de classe de Samia absente au 10")
        self.assertTrue(all(node.attrs["data-rarity"] == "common" for node in badges))

    def test_dechirure_dix_pour_cent_par_activation_pas_vingt(self):
        for number in (9, 10, 11):
            windows = [window for window in Document(self.parts[number]).windows
                       if "Déchirure" in window.text() and "10 %" in compact(window.text())]
            self.assertTrue(windows, f"Déchirure à 10 % absente des fenêtres du chapitre {number}")
        self.assertNotRegex(normalized(self.parts[9]), r"Déchirure.{0,120}20 %[^.]{0,40}par ensemble")

    def test_dernier_rempart_trois_conserves_echec_mana_sans_sacrifice(self):
        text = normalized(self.parts[10])
        start = text.index("PV conservés")
        attempt = text[start:]
        ordered_anchors(self, ["PV conservés", "3 %", "PV sacrifiés", "97 %",
                               "Mana insuffisant"], attempt)
        self.assertNotIn("Sacrifice fatal", attempt)
        self.assertNotRegex(attempt, r"PV conservés\s+0 %|PV sacrifiés\s+100 %")
        self.assertRegex(attempt, r"(?i)(?:aucun|pas de|sans)[^.]{0,80}sacrifi|sacrifi[^.]{0,80}(?:pas|aucun)")

    def test_baseline_historique_refuse_chapitre_duplique_14_et_lien_altere(self):
        for number in (8, 12):
            changed = self.source.replace(f"](#chapitre-{number})", "](#chapitre-99)", 1)
            with self.subTest(chapitre=number), self.assertRaises(ValueError):
                historical_book_ii(changed)
        for number in (13, 14):
            with self.subTest(chapitre=number), self.assertRaises(ValueError):
                historical_book_ii(self.source + f"\n## Chapitre {number} — Non autorisé\n")

    def test_fiches_10_11_completes_concordent_avec_le_ledger(self):
        lore = (ROOT / "lore/runes.md").read_text(encoding="utf-8")
        expected = {}
        owners = {}
        heading = ""
        for line in lore.splitlines():
            if line.startswith("#"):
                heading = line
            cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
            if (len(cells) == 8 and re.fullmatch(r"`[^`]+`", cells[0])
                    and re.fullmatch(r"[1-6]★", cells[3])):
                identifier, ensemble, grade, stars, upgrade, main, subs, _ = cells
                expected[identifier.strip("`")] = rune_record(
                    f"{ensemble} {grade}, {stars}, {upgrade}", main, subs)
                owners[identifier.strip("`")] = heading
        # 72 pièces avant optimisation, 28 nouvelles pièces et 22 pièces de Ténébria.
        self.assertEqual(len(expected), 122)
        actual = inventory_records([self.parts[10], self.parts[11]])
        for identifier, record in actual.items():
            self.assertIn(identifier, expected)
            self.assertEqual(record, expected[identifier], identifier)
        self.assertEqual(set(actual), set(expected), "Fiches absentes ou sans identité machine")
        hasol = [record for identifier, record in actual.items() if "Hasol" in owners[identifier]]
        tenebria = [record for identifier, record in actual.items() if "Ténébria" in owners[identifier]]
        self.assertEqual(len(hasol), 44)
        self.assertEqual(len(tenebria), 22)
        self.assertEqual(Counter(record["ensemble"] for record in hasol),
                         {"Vol de vie": 8, "Arcanique": 8, "Vitesse": 8, "Fatal": 8,
                          "Déchirure": 4, "Énergie": 4, "Gardien": 4})
        self.assertEqual(Counter(record["étoiles"] for record in hasol), {"6": 40, "5": 4})
        self.assertTrue(all(record["amélioration"] == "+15" for record in hasol))
        self.assertEqual(Counter(record["ensemble"] for record in tenebria),
                         {"Vitesse": 8, "Arcanique": 8, "Déchirure": 4, "Énergie": 2})
        self.assertTrue(all((record["rareté"], record["étoiles"], record["amélioration"])
                            == ("légendaire", "6", "+15") for record in tenebria))

    def test_duplication_identique_de_fiche_est_refusee_meme_entre_deux_inventaires(self):
        row = ('<tr data-rune-id="PIERRE-EXEMPLE"><td>'
               '<span data-rarity="rare">Fatal</span>, 6★, +15</td>'
               '<td>Attaque +160</td><td>Vitesse +8 ; PV +25</td></tr>')
        window = lambda rows: '<div class="rune-window"><table>' + rows + '</table></div>'
        self.assertEqual(len(inventory_records([window(row)])), 1)
        for sources in ([window(row * 2)], [window(row), window(row)]):
            with self.subTest(sources=sources), self.assertRaisesRegex(ValueError, "dupliquée"):
                inventory_records(sources)

    def test_anciennes_runes_samia_cinq_epiques_et_trois_exceptions_legendaires(self):
        self.assertIn("Samia possède des rune 6 étoiles violette", self.lines[9024])
        lore = (ROOT / "lore/runes.md").read_text(encoding="utf-8")
        actual = inventory_records([self.parts[10], self.parts[11]])
        for number in range(1, 9):
            identifier = f"L2-V8-SAM-R{number:03d}"
            rarity, color = (("légendaire", "orange") if number in (3, 6, 8)
                             else ("épique", "violette"))
            with self.subTest(rune=identifier):
                line = next(line for line in lore.splitlines() if line.startswith(f"| `{identifier}` |"))
                cells = [cell.strip() for cell in line.strip("|").split("|")]
                self.assertEqual(cells[2], f"{rarity} ({color})")
                self.assertEqual((actual[identifier]["rareté"], actual[identifier]["couleur"]),
                                 (rarity, color))

    def test_comparaison_ordonnée_refuse_perte_et_permutation_de_prose(self):
        anchors = ["Premier avertissement.", "Deuxième avertissement."]
        ordered_anchors(self, anchors, " ".join(anchors))
        for text in (anchors[0], " ".join(reversed(anchors))):
            with self.subTest(mutation=text), self.assertRaises(AssertionError):
                ordered_anchors(self, anchors, text)

    def test_lot_rempart_du_I_exactement_trois_lignes_sans_modifier_le_reste(self):
        source = (ROOT / "livre_1_l_ascension_d_une_legende_oubliee.md").read_bytes().decode("utf-8")
        window = next(window for window in Document(source).windows
                      if window.attrs.get("data-window-id") == "C16-F04")
        text = compact(window.text())
        for phrase in ("PV conservés 0 %", "Taux de sacrifice 100 %",
                       "L'utilisation de cette compétence entraînera la mort du lanceur."):
            self.assertIn(phrase, text)
        self.assertEqual(digest(before_rempart_explanation(source)),
                         "a8b862d03e4d67530aaf24f61d34a8ecb7e2d13b43a730d2f1672bfb0e9957ac")
        for before, after in (("<h3>100&nbsp;%</h3>", "<h3>99&nbsp;%</h3>"),
                              ("entraînera la mort du lanceur", "garantit la victoire")):
            self.assertIn(before, source)
            with self.subTest(mutation=after), self.assertRaises(ValueError):
                before_bubble_presentation(source.replace(before, after, 1))


if __name__ == "__main__":
    unittest.main()
