"""Fidélité des quatre retouches DEC-246 et fermeture de la projection inverse."""

from pathlib import Path
from import_fin_livre_ii_support import before_fin_import
import unittest

from donjons_academiques_support import BASELINES, EDITS, before_dec246
from lecture_support import Document, digest
from revision_livre_i_support import before_revision


ROOT = Path(__file__).resolve().parents[1]
SOURCES = {
    1: ROOT / "livre_1_l_ascension_d_une_legende_oubliee.md",
    2: ROOT / "livre_2_le_vertige_des_vies_oubliees.md",
}


class DonjonsAcademiquesTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.sources = {book: path.read_text(encoding="utf-8") for book, path in SOURCES.items()}

    def test_quatre_retouches_exactes_et_restitution_integrale_des_baselines(self):
        for book, source in self.sources.items():
            with self.subTest(livre=book):
                for _, _, before, after in EDITS[book]:
                    self.assertEqual(source.count(after), 1)
                    self.assertNotIn(before, source)
                restored = before_dec246(source, book)
                self.assertEqual(digest(restored), BASELINES[book])
                self.assertEqual(before_dec246(restored, book), restored)
                for _, _, before, after in EDITS[book]:
                    self.assertEqual(restored.count(before), 1)
                    restored = restored.replace(before, after, 1)
                self.assertEqual(restored, before_revision(source) if book == 1 else before_fin_import(source))

    def test_fenetre_100_ne_change_que_le_libelle_academique(self):
        source = self.sources[1]
        window = next(w for w in Document(source).windows if w.attrs["data-window-id"] == "100")
        body = source[window.start:window.end]
        self.assertIn('>3 / 5</span>', body)
        self.assertIn('>35 / 50</span>', body)
        baseline = before_dec246(source, 1)
        old = next(w for w in Document(baseline).windows if w.attrs["data-window-id"] == "100")
        _, _, before, after = EDITS[1][0]
        self.assertEqual(body.replace(after, before, 1), baseline[old.start:old.end])

    def test_projection_refuse_chaque_retouche_absente_alteree_dupliquee_ou_deplacee(self):
        for book, source in self.sources.items():
            for heading, _, before, after in EDITS[book]:
                mutations = {
                    "absente": source.replace(after, before, 1),
                    "altérée": source.replace(after, after + " Altération.", 1),
                    "dupliquée": source.replace(after, after + "\n" + after, 1),
                    "déplacée": source.replace(after, "", 1) + "\n" + after,
                    "section renommée": source.replace(heading, heading.replace(". ", ". Autre "), 1),
                }
                for name, mutated in mutations.items():
                    with self.subTest(livre=book, retouche=heading, mutation=name), self.assertRaises(ValueError):
                        before_dec246(mutated, book)

    def test_projection_ne_masque_aucune_autre_modification(self):
        for book, source in self.sources.items():
            for mutated in (source + "\nNote non autorisée.\n",
                            source.replace("Hasol", "Autre", 1)):
                with self.subTest(livre=book), self.assertRaises(ValueError):
                    before_dec246(mutated, book)


if __name__ == "__main__":
    unittest.main()
