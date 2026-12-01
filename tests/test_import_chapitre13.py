"""Chapitre 13 : fidélité à la finale validée, raccord minimal et refus des débordements."""

from pathlib import Path
from import_fin_livre_ii_support import before_fin_import
import re
import unittest

from import_chapitre13_support import (
    BEFORE_IMPORT_SHA256, BOUNDARY, CONTENTS, LAUGHTER_EDITS, TITLE,
    before_chapter13_import,
)
from lecture_support import Document, digest
from test_import_20261130 import normalized
from test_import_livre_ii import chapters


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "livre_2_le_vertige_des_vies_oubliees.md"
ARCHIVE = ROOT / "docs/conversation/30_11_2026_2.txt"
MAGE_EDITS = (
    ("Le Stratège runique releva les yeux.", "Le Mage releva les yeux."),
    ("De son côté, la Mage astrale appréciait la manière dont le Stratège runique analysait les différentes informations dont ils disposaient.",
     "De son côté, la Mage astrale appréciait la manière dont le mage analysait les différentes informations dont ils disposaient."),
    ("Le Stratège runique semblait particulièrement intéressé par les nouvelles possibilités offertes par leur coopération.",
     "Le Mage semblait particulièrement intéressé par les nouvelles possibilités offertes par leur coopération."),
)
# Ancienne archive suivie, lignes 5656–7010 : chaque octet du bloc reste contrôlé.
FINAL_BLOCK_SHA256 = "8a3d479f351d17fe5831c75dd1292dc4cc50a9553ce016763401d96d04967dd8"


def archived_final_chapter13(archive):
    title = f"# **{TITLE}**\n"
    starts = [match.start() for match in re.finditer(rf"(?m)^{re.escape(title)}", archive)]
    selected = []
    for start, stop in zip(starts, starts[1:] + [len(archive)]):
        candidate = archive[start:stop]
        end = candidate.find("\n*Fin du chapitre 13.*\n")
        if end < 0:
            continue
        block = candidate[:end]
        if digest(block) == FINAL_BLOCK_SHA256:
            validation = candidate[end:end + 1800]
            if not all(marker in validation for marker in (
                    "**18 sections**", "\nje valide\n",
                    f"**{TITLE} : validé.**")):
                raise ValueError("Validation de la finale absente ou déplacée")
            selected.append(block)
    if len(selected) != 1:
        raise ValueError("Finale historique absente, altérée ou dupliquée")
    return selected[0]


def selected_chapter13(archive):
    block = archived_final_chapter13(archive)
    if not block.startswith(f"# **{TITLE}**\n") or block.count("Stratège runique") != 3:
        raise ValueError("Finale de transmission déplacée ou altérée")
    for before, after in MAGE_EDITS:
        if block.count(before) != 1:
            raise ValueError("Appellation source de Ray absente ou dupliquée")
        block = block.replace(before, after, 1)
    return block


def assert_chapter13(case, source, expected):
    parts = chapters(source)
    case.assertEqual(list(parts), list(range(1, 14)))
    body = parts[13]
    raw_expected = expected.replace(f"# **{TITLE}**\n", f"## {TITLE}\n", 1)
    raw_expected, count = re.subn(r"^## \*\*([IVX]+\.[^\n]+)\*\*$",
                                  r"### \1", raw_expected, flags=re.M)
    case.assertEqual(count, 18, "Seuls les dix-neuf titres changent de présentation")
    case.assertEqual(body, raw_expected, "Corps brut distinct de la finale validée")
    case.assertEqual(normalized(body), normalized(expected))
    case.assertEqual(re.findall(r"^### ([IVX]+)\.", body, re.M),
                     "I II III IV V VI VII VIII IX X XI XII XIII XIV XV XVI XVII XVIII".split())
    case.assertTrue(body.rstrip().endswith("— Je l'espère, Hasol… Je l'espère vraiment."))
    case.assertNotRegex(source, r"(?im)^#+\s*(?:\*\*)?Chapitre\s+(?:1[4-9]|[2-9]\d)\b")
    case.assertNotRegex(body, r"(?i)Stratège runique|\b(?:DONG|DING)\b|rune\s+(?:de\s+)?vision|proph[eè]t(?:e|esse)")
    case.assertNotRegex(body, r"(?im)^\s*(?:#+\s*)?(?:\*\*)?(?:État du chapitre|Illustration|Notes avant validation|Afficher)\b|<!--")
    case.assertEqual(Document(body).windows, [])


class ImportChapitre13Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.current = SOURCE.read_text(encoding="utf-8")
        cls.source = before_fin_import(SOURCE.read_text(encoding="utf-8"))
        cls.archive = ARCHIVE.read_text(encoding="utf-8")
        cls.expected = selected_chapter13(cls.archive)

    def test_bloc_historique_intact_et_validation_de_la_finale_en_dix_huit_sections(self):
        self.assertEqual(digest(archived_final_chapter13(self.archive)), FINAL_BLOCK_SHA256)

    def test_selection_archive_tolere_insertions_mais_refuse_finale_alteree_ou_dupliquee(self):
        block = archived_final_chapter13(self.archive)
        self.assertEqual(archived_final_chapter13("Préambule utilisateur\n" + self.archive), block)
        mutations = (
            self.archive.replace(block, block.replace("Elle avait sauvé sa filleule.", "Elle avait perdu sa filleule.", 1), 1),
            self.archive + "\n" + block + "\n*Fin du chapitre 13.*\n**18 sections**\nje valide\n" + f"**{TITLE} : validé.**\n",
            self.archive.replace("\nje valide\n", "\nà relire\n"),
        )
        for mutated in mutations:
            with self.subTest(), self.assertRaises(ValueError):
                archived_final_chapter13(mutated)

    def test_finale_fidele_sauf_les_trois_appellations_mage(self):
        assert_chapter13(self, self.source, self.expected)

    def test_inversion_du_lot_retrouve_chaque_octet_de_l_instantane_avant(self):
        restored = before_chapter13_import(self.source)
        self.assertEqual(digest(restored), BEFORE_IMPORT_SHA256)
        self.assertNotIn(CONTENTS, restored)
        self.assertNotIn(BOUNDARY, restored)
        chapter12 = chapters(restored)[12]
        for before, after in LAUGHTER_EDITS:
            self.assertEqual(chapter12.count(before), 1)
            self.assertNotIn(after, chapter12)

    def test_projection_refuse_retouche_hors_perimetre_deplacement_et_doublon(self):
        before, after = LAUGHTER_EDITS[0]
        chapter12_start = self.source.index("## Chapitre 12 — ")
        mutations = {
            "autre chapitre": self.source.replace("## Chapitre 1 —", "## Chapitre 1 — Altéré", 1),
            "autre prose du 12": self.source.replace("— Bonne nuit, petite sœur…", "— Bonne soirée, petite sœur…", 1),
            "rire non corrigé": self.source.replace(after, before, 1),
            "correction déplacée": (self.source[:chapter12_start] + after + "\n" +
                                    self.source[chapter12_start:].replace(after, "", 1)),
            "correction dupliquée": self.source.replace(after, after * 2, 1),
            "lien incorrect": self.source.replace(CONTENTS, CONTENTS.replace("#chapitre-13", "#chapitre-14"), 1),
            "chapitre 14": self.source + "\n## Chapitre 14 — Non autorisé\n",
        }
        for name, source in mutations.items():
            with self.subTest(mutation=name), self.assertRaises(ValueError):
                before_chapter13_import(source)

    def test_fidelite_refuse_mauvais_mage_rire_absent_annexe_et_commentaires(self):
        prefix, chapter = self.source.split(BOUNDARY)
        mutations = {
            "ancien Stratège": chapter.replace("Le Mage releva les yeux.", "Le Stratège runique releva les yeux.", 1),
            "autre classe": chapter.replace("Le Mage releva les yeux.", "Le guerrier releva les yeux.", 1),
            "premier rire supprimé": chapter.replace("Ténébria éclata de rire.", "Ténébria sourit.", 1),
            "fin tronquée": chapter[:chapter.rfind("— Je l'espère, Hasol… Je l'espère vraiment.")],
            "chapitre dupliqué": chapter + "\n" + chapter,
            "annexe 14": chapter + "\n## Chapitre 14 — Non autorisé\n",
            "commentaire": chapter + "\n<!-- note de conversation -->\n",
            "phrase masquée": chapter.replace("Elle avait sauvé sa filleule.",
                                              "<span hidden>Elle avait sauvé sa filleule.</span>", 1),
            "Vision révélée": chapter.replace("De mystérieux cauchemars", "La Rune de Vision", 1),
            "classe Iseria": chapter + "\nIseria est Prophète.\n",
        }
        for name, mutated in mutations.items():
            self.assertNotEqual(mutated, chapter, name)
            with self.subTest(mutation=name), self.assertRaises((AssertionError, ValueError)):
                assert_chapter13(self, prefix + BOUNDARY + mutated, self.expected)

    def test_anneaux_distincts_ancien_conserve_sans_statistiques_inventees(self):
        body = chapters(self.current)[13]
        section = body.split("### XII. Combattre par choix", 1)[1].split("### XIII.", 1)[0]
        paragraph = next(p for p in section.split("\n\n") if "retirer l'anneau" in p)
        self.assertEqual(paragraph, next(p for p in self.expected.split("\n\n") if "retirer l'anneau" in p))
        self.assertIn("maître Orven", paragraph)
        self.assertIn("Elle conserva néanmoins précieusement son ancien anneau.", paragraph)
        self.assertNotRegex(paragraph, r"\d|★|(?i:emplacement|Mana|Puissance arcanique)")

    def test_aucune_fenetre_ni_svg_ajoutes_aux_199_fenetres_preexistantes(self):
        baseline = before_chapter13_import(self.source)
        old = Document(baseline)
        current = Document(self.source)
        self.assertEqual(len(current.windows), 199)
        self.assertEqual([self.source[w.start:w.end] for w in current.windows],
                         [baseline[w.start:w.end] for w in old.windows])
        self.assertEqual(len(list((ROOT / "assets/fenetres-livre-2").glob("*.svg"))), 406)


if __name__ == "__main__":
    unittest.main()
