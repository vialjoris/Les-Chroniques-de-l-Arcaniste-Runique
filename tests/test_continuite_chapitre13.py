"""Contrats documentaires du 13, indépendants de la fidélité du manuscrit."""

from pathlib import Path
import re
import unittest

from lecture_support import compact


ROOT = Path(__file__).resolve().parents[1]


def active_section(text):
    match = re.search(r"^## [^\n]*chapitre 13[^\n]*\n(.*?)(?=^## |\Z)",
                      text, re.M | re.S | re.I)
    if match is None:
        raise ValueError("Section active du chapitre 13 absente")
    return match[1].replace("’", "'").replace("**", "").replace("`", "")


def row(text, label):
    match = re.search(rf"^\| {re.escape(label)} \| ([^\n]+)$", text, re.M)
    if match is None:
        raise ValueError(f"Ligne active absente : {label}")
    return compact(match[1])


def assert_documentary_contract(case, documents):
    people, runes, timeline, system = (active_section(documents[name]) for name in
                                       ("personnages", "runes", "chronologie", "systeme"))
    timeline, system = compact(timeline), compact(system)
    hasol = row(people, "Hasol")
    old = row(runes, "L2-V10-ACC001")
    new = row(runes, "L2-V10-ACC002")
    case.assertRegex(hasol, r"(?i)retire mais conserve.{0,45}Ray L2-V10-ACC001")
    case.assertRegex(hasol, r"(?i)porte.{0,30}Orven L2-V10-ACC002")
    case.assertRegex(old, r"Ray.*Retiré mais conservé en possession d'Hasol")
    case.assertRegex(new, r"Orven.*Porté en remplacement de L2-V10-ACC001")
    case.assertIn("pas une rune", new)
    case.assertRegex(runes, r"n'occupent pas des emplacements runiques")
    case.assertRegex(compact(runes), r"Aucun affixe, rareté, étoile, amélioration, recalcul de statistiques")
    yoon = row(people, "Yoon")
    case.assertRegex(yoon, r"Apprend les cauchemars prémonitoires d'Hasol seule")
    case.assertRegex(yoon, r"pas le nom/mécanisme de Vision")
    case.assertRegex(system, r"Yoon apprend les cauchemars d'Hasol seule, pas le nom/mécanisme de Vision")
    case.assertIn("Ténébria n'a pas Vision", system)
    case.assertRegex(system, r"aucun transfert de ce savoir à Steve, Ray ou Zio déduit")
    zio = row(people, "Zio")
    case.assertIn("procès en attente", zio)
    case.assertIn("pas rétabli ni condamné au 13", zio)
    present, future = timeline.split("Préparation historique du 14", 1)
    case.assertIn("procès en attente", present)
    case.assertRegex(future, r"jugement coupable.*perpétuité")
    case.assertIn("dernière version complète désormais reçue et import autorisé", future)
    case.assertIn("préparatifs de raids", row(people, "Ray"))
    case.assertIn("sans gains chiffrés", people)
    case.assertIn("Aucun raid nouveau raconté ni groupe permanent créé", present)
    case.assertIn("aucun gain ni entrée en donjon", system)
    case.assertRegex(system, r"Croissance Astrea exige le même groupe, pas seulement le même raid")
    case.assertRegex(system, r"Deux Astrales = 50 points/2 membres ; ajouter Ray dépasse 50")
    case.assertIn("aucun groupe permanent déduit", system)


class ContinuiteDocumentaireChapitre13Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.documents = {name: (ROOT / "lore" / f"{name}.md").read_text(encoding="utf-8")
                         for name in ("personnages", "runes", "chronologie", "systeme")}

    def test_accessoires_savoirs_proces_et_preparatifs_synchronises(self):
        assert_documentary_contract(self, self.documents)

    def test_mutations_documentaires_detectees_sans_modifier_le_recit(self):
        mutations = (
            ("personnages", "Retire mais conserve", "Retire et détruit"),
            ("personnages", "porte l’anneau d’Orven `L2-V10-ACC002`", "stocke l’anneau d’Orven `L2-V10-ACC002`"),
            ("runes", "**Porté en remplacement**", "**Stocké en remplacement**"),
            ("runes", "n’occupent pas des emplacements runiques", "occupent des emplacements runiques"),
            ("personnages", "cauchemars prémonitoires **d’Hasol seule**", "cauchemars prémonitoires des deux sœurs"),
            ("systeme", "pas le nom/mécanisme de Vision", "et le nom/mécanisme de Vision"),
            ("systeme", "aucun transfert de ce savoir à Steve, Ray ou Zio", "un transfert de ce savoir à Steve, Ray ou Zio"),
            ("personnages", "procès en attente pendant les mois du 13", "procès terminé pendant les mois du 13"),
            ("chronologie", "**Préparation historique du 14", "**Présent 13"),
            ("personnages", "sans gains chiffrés", "avec gains chiffrés"),
            ("systeme", "aucun\ngain ni entrée en donjon", "gain et entrée en donjon"),
            ("systeme", "ajouter Ray dépasse 50", "ajouter Ray reste admissible à 50"),
        )
        for name, before, after in mutations:
            with self.subTest(fichier=name, mutation=before):
                self.assertIn(before, self.documents[name])
                documents = dict(self.documents)
                documents[name] = documents[name].replace(before, after, 1)
                with self.assertRaises((AssertionError, ValueError)):
                    assert_documentary_contract(self, documents)


if __name__ == "__main__":
    unittest.main()
