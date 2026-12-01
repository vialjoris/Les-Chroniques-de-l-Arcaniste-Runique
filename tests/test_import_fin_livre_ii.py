"""Preuves de sélection des versions retenues, indépendantes de l'import en cours."""

from pathlib import Path
import re
import unittest

from import_fin_livre_ii_support import (
    BEFORE_FIN_SHA256, BLOCK_SHA256, SECTIONS, TITLES, archived_final,
    before_fin_import, chapter13_edits, validate_final_chapters,
)
from lecture_support import Document, digest


ROOT = Path(__file__).resolve().parents[1]
ARCHIVE = ROOT / "docs/conversation/30_11_2026_2.txt"


class SelectionFinLivreIITests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.archive = ARCHIVE.read_text(encoding="utf-8")

    def test_trois_finales_uniques_et_sections_attendues_sans_notes(self):
        for number, count in SECTIONS.items():
            with self.subTest(chapitre=number):
                block = archived_final(self.archive, number)
                self.assertEqual(digest(block), BLOCK_SHA256[number])
                self.assertEqual(len(re.findall(r"^## \*\*[IVX]+\. ", block, re.M)), count)
                self.assertNotRegex(block, r"(?im)^#+ .*?(?:Bilan du chapitre|Notes hors manuscrit)")
                self.assertNotIn("Note de raccord hors manuscrit", block)

    def test_selection_tolere_ajouts_hors_blocs_sans_dependre_des_numeros_de_ligne(self):
        extended = "Préambule utilisateur ajouté\n" + self.archive + "\nNouvelle conversation\n"
        for number in TITLES:
            with self.subTest(chapitre=number):
                self.assertEqual(archived_final(extended, number), archived_final(self.archive, number))

    def test_selection_refuse_finale_alteree_tronquee_ou_dupliquee(self):
        for number in TITLES:
            block = archived_final(self.archive, number)
            trailer = (f"\n*Fin du chapitre {number} — {TITLES[number]}.*\n" if number != 16 else "\n")
            mutations = {
                "prose altérée": self.archive.replace(block, block.replace("Hasol", "Autre", 1), 1),
                "fin tronquée": self.archive.replace(block, block[:-30], 1),
                "finale dupliquée": self.archive + "\n" + block + trailer,
                "titre déplacé": self.archive.replace(block, block.replace("# **Chapitre", "## **Chapitre", 1), 1),
            }
            for name, archive in mutations.items():
                with self.subTest(chapitre=number, mutation=name), self.assertRaises(ValueError):
                    archived_final(archive, number)

    def test_carillons_et_cloture_appartiennent_aux_versions_retenues(self):
        for number, dings in ((14, 10), (15, 11), (16, 12)):
            with self.subTest(chapitre=number):
                block = archived_final(self.archive, number)
                self.assertEqual(len(re.findall(r"^\*\*DONG\.\*\*$", block, re.M)), 12)
                self.assertEqual(len(re.findall(r"^\*\*DING\.\*\*$", block, re.M)), dings)
        final = archived_final(self.archive, 16)
        markers = ("*Un battement de cœur se fit entendre.*", "*« Cette fois, tout ira bien. »*",
                   "*« Cette fois-ci, je serai heureuse. »*", "# **FIN DU LIVRE II**")
        positions = [final.index(marker) for marker in markers]
        self.assertEqual(positions, sorted(positions))
        self.assertTrue(final.endswith("*À suivre dans le Livre III.*"))


class ImportFinLivreIITests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.source = (ROOT / "livre_2_le_vertige_des_vies_oubliees.md").read_text(encoding="utf-8")
        cls.archive = ARCHIVE.read_text(encoding="utf-8")

    def test_fidelite_brute_hors_titres_notifications_et_quatre_raccords_explicites(self):
        validate_final_chapters(self.source, self.archive)
        self.assertEqual(len(re.findall(r"^### [IVX]+\. ", self.source, re.M)), 258)

    def test_restitution_integrale_du_preimport_sans_remplacer_anciennes_empreintes(self):
        restored = before_fin_import(self.source)
        self.assertEqual(digest(restored), BEFORE_FIN_SHA256)
        self.assertEqual(before_fin_import(restored), restored)

    def test_203_fenetres_dont_quatre_nouvelles_et_199_anciennes_octet_pour_octet(self):
        restored = before_fin_import(self.source)
        old, current = Document(restored), Document(self.source)
        self.assertEqual(len(current.windows), 203)
        self.assertEqual([self.source[w.start:w.end] for w in current.windows[:199]],
                         [restored[w.start:w.end] for w in old.windows])
        self.assertEqual([w.attrs["data-window-id"] for w in current.windows[199:]],
                         [f"L2-C16-F0{n}" for n in range(1, 5)])
        self.assertEqual(len(list((ROOT / "assets/fenetres-livre-2").glob("*.svg"))), 406)

    def test_projection_refuse_mutations_prose_classes_runes_cauchemars_et_html_masque(self):
        mutations = {
            "chapitre ancien": self.source.replace("## Chapitre 1 —", "## Chapitre 1 — Altéré", 1),
            "Mage de feu": self.source.replace("Le Mage releva les yeux.", "Le Stratège runique releva les yeux.", 1),
            "rune ancienne": self.source.replace('data-rune-id="', 'data-rune-id="FAUX-', 1),
            "cauchemar des deux sœurs": self.source.replace("— Je l'ignore.\n\nHasol contempla ses mains.", "— Nous l'ignorons.\n\nHasol contempla ses mains.", 1),
            "autre phrase masquée": self.source.replace("Elle avait sauvé sa filleule.", "<span hidden>Elle avait sauvé sa filleule.</span>", 1),
            "incapacité définitive": self.source.replace("Zio n'avait pas encore retrouvé", "Zio ne retrouverait jamais", 1),
            "mauvais souvenir Elric": self.source.replace("Sa jambe perdue.", "Son bras perdu.", 1),
            "mauvais souvenir Armin": self.source.replace("Le séisme des monts de Valdren.", "La tempête de sable.", 1),
            "notification altérée": self.source.replace("Restauration intégrale des souvenirs.</p>", "Restauration partielle des souvenirs.</p>", 1),
            "notification cachée": self.source.replace('<p>Restauration intégrale', '<p hidden>Restauration intégrale', 1),
            "notification déplacée": self.source.replace('data-window-id="L2-C16-F01"', 'data-window-id="L2-C16-F02"', 1),
            "note en fin": self.source + "\nNote hors manuscrit — pour Codex\n",
            "chapitre 17": self.source + "\n## Chapitre 17 — Non autorisé\n",
        }
        for heading, before, after in chapter13_edits(self.archive):
            mutations[f"13 retouche manquante {heading}"] = self.source.replace(after, before, 1)
            mutations[f"13 retouche dupliquée {heading}"] = self.source.replace(after, after + "\n\n" + after, 1)
        for name, mutated in mutations.items():
            with self.subTest(mutation=name):
                self.assertNotEqual(mutated, self.source)
                with self.assertRaises(ValueError):
                    before_fin_import(mutated)


if __name__ == "__main__":
    unittest.main()
