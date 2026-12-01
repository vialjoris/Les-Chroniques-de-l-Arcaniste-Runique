"""Versions finales 14–16 : bornes sémantiques et preuves indépendantes du manuscrit."""

import re
from pathlib import Path

from lecture_support import Document, compact, digest


BEFORE_FIN_SHA256 = "b66b35fc04b08be15305a8fe5705c5fce3c1a91010b0e08ea16411215c70647c"
TITLES = {
    14: "Le prix de la liberté",
    15: "Le prix d'une promesse",
    16: "Les douze vies oubliées",
}
SECTIONS = {14: 12, 15: 21, 16: 18}
# Blocs reçus avant import, lignes 7585–8441, 17975–19553 et 24561–26217.
# Les espaces terminaux seuls sont exclus ; aucun hash de l'archive entière.
BLOCK_SHA256 = {
    14: "48fdd77a5bbe9e09818e7ae21d939bb6ae74039d42472b8cbe34b88fd1cc31f1",
    15: "700ef6ef714b25d5dc7163d7d38339cdedc28a006fd13880ea2c8460fc9495c9",
    16: "331e83d6399f8ec32f0a2fe89eff51a6b888ee6ab0c63e2abf1e26da0fd7ee22",
}

EDITS = {
    15: (
        ("Malgré les progrès accomplis durant les mois suivants, Zio ne parvint jamais à retrouver ses anciennes capacités physiques.",
         "Malgré les progrès accomplis durant les mois suivants, Zio n'avait pas encore retrouvé ses anciennes capacités physiques."),
        ("— Non. J'ai finalement accepté l'idée que je ne pourrai plus combattre.",
         "— Non. J'ai finalement accepté l'idée que je ne peux pas encore combattre."),
    ),
    16: (("La tempête de sable.", "Le séisme des monts de Valdren."),
         ("Son bras perdu.", "Sa jambe perdue.")),
}
NOTIFICATIONS = (
    "SYSTÈME — TRANSFORMATION\n\n# **Rune de Vision**\n\nNouvelle compétence passive\n\n# **Mémoire parfaite**\n\nRestauration intégrale des souvenirs.",
    "SYSTÈME — RUNE TEMPORELLE\n\nInstabilité émotionnelle détectée\n\n# **Activation**",
    "SYSTÈME — NOTIFICATION\n\n# **Rune temporelle**\n\nDestruction de la rune",
    "SYSTÈME\n\nCompétence passive\n\n# **Mémoire parfaite**",
)
ARCHIVE = Path(__file__).resolve().parents[1] / "docs/conversation/30_11_2026_2.txt"


def archive_excerpt(archive, first, last, expected_hash):
    candidates = []
    for match in re.finditer(rf"(?m)^{re.escape(first)}$", archive):
        end = archive.find(last, match.start())
        if end >= 0:
            block = archive[match.start():end + len(last)]
            if digest(block) == expected_hash:
                candidates.append(block)
    if len(candidates) != 1:
        raise ValueError("Extrait de correction du 13 absent, altéré ou dupliqué")
    return candidates[0]


def chapter13_edits(archive):
    first = archive_excerpt(archive,
        "— Dis, grande sœur… Est-ce que tu as déjà été amoureuse ?",
        "— Et c'est déjà très bien, grande sœur.",
        "77d2ee495f12f67ca10e8b14b50427ec5d3a53979813c414119ab3699a6fc003")
    second = archive_excerpt(archive,
        "Hasol acquiesça avant de prendre un air faussement sérieux.",
        "Pour le moment, elle n'en demandait pas davantage.",
        "f5168b1fdc6958559b06cdc6b72df1ce97aa1846fd073b56dd828aef7dc73f97")
    third = archive_excerpt(archive, "Ténébria reprit la parole.",
        "— Mais cette fois, j'ai réussi à empêcher ce que j'avais vu.",
        "a8dd141ae5f9aac8881201a19d66f0adb8acfba598975a403447c261892b595b")
    old_first = ("— Je n'ai encore rien dit !\n\n— Mais je vois parfaitement où tu veux en venir.\n\n"
        "Ténébria secoua doucement la tête avant de reprendre sa lecture.\n\nHasol s'installa auprès d'elle.\n\n"
        "— Tu sais, je suis vraiment heureuse que tu aies rencontré quelqu'un avec qui tu peux partager ta passion pour les livres.\n\n"
        "Ténébria releva de nouveau les yeux.\n\n— Merci, petite sœur.")
    old_third = ("Ténébria reprit la parole.\n\n— Il m'arrive également de faire des cauchemars similaires.\n\n"
        "Yoon écarquilla les yeux.\n\n— Toutes les deux ?!\n\n— Effectivement.\n\n— C'est lié à vos classes ?\n\n"
        "— Nous l'ignorons, répondit Ténébria.\n\nHasol contempla ses mains.\n\n"
        "— Le problème, c'est que nos cauchemars ne sont pas toujours suffisamment précis. Il nous est parfois difficile de comprendre ce que nous avons vu ou de déterminer quand cela pourrait se produire.\n\n"
        "— C'est terrifiant… murmura Yoon.\n\n— Oui, reconnut Hasol.\n\nElle releva les yeux vers son amie.\n\n"
        "— Mais cette fois, j'ai réussi à empêcher ce que j'avais vu.")
    return (
        ("### XII. Combattre par choix\n", old_first, first + "\n\n" + second),
        ("### XIV. Pas cette fois\n",
         "— Nous avons déjà vu certaines de nos visions se réaliser. Rien ne nous oblige à rester spectatrices.",
         "— Si tu connais la date, on peut au moins essayer d'empêcher ce que tu as vu. Il faut prévenir Yoon."),
        ("### XVII. De mystérieux cauchemars\n", old_third, third),
    )


def chapter_body(source, number):
    marker = f"## Chapitre {number} — "
    starts = list(re.finditer(rf"(?m)^{re.escape(marker)}", source))
    if len(starts) != 1:
        raise ValueError("Chapitre absent ou dupliqué")
    start = starts[0].start()
    boundary = re.search(r'\n---\n\n<span id="chapitre-\d+"></span>\n\n', source[start:])
    end = start + boundary.start() if boundary else len(source)
    return source[start:end].rstrip()


def validate_final_chapters(source, archive):
    # Fidélité historique : l'inverse fermé prouve d'abord tout le texte courant.
    from revision_livre_ii_support import before_revision
    source = before_revision(source)
    if re.findall(r"^## Chapitre (\d+) — ", source, re.M) != list(map(str, range(1, 17))):
        raise ValueError("Le livre doit contenir exactement seize chapitres ordonnés")
    for number in TITLES:
        expected = archived_final(archive, number)
        expected = expected.replace(f"# **Chapitre {number} — {TITLES[number]}**", f"## Chapitre {number} — {TITLES[number]}", 1)
        expected = re.sub(r"^## \*\*([IVX]+\.[^\n]+)\*\*$", r"### \1", expected, flags=re.M)
        for before, after in EDITS.get(number, ()):
            if expected.count(before) != 1:
                raise ValueError("Raccord source absent ou dupliqué")
            expected = expected.replace(before, after, 1)
        if number == 16:
            for label in ("**Hasol**", "**Ténébria**", "**FIN DU LIVRE II**",
                          "**Les Chroniques de l'Arcaniste Runique**", "***Le Vertige des vies oubliées***"):
                expected = re.sub(rf"(?m)^#{{1,2}} {re.escape(label)}$", label, expected)
        actual = chapter_body(source, number)
        windows = Document(actual).windows
        if len(windows) != (4 if number == 16 else 0):
            raise ValueError("Nombre de notifications différent de la transmission")
        for index, window in reversed(list(enumerate(windows))):
            if window.attrs.get("data-window-id") != f"L2-C16-F0{index + 1}":
                raise ValueError("Identifiant de notification absent, déplacé ou dupliqué")
            for node in (window, *window.descendants()):
                if "hidden" in node.attrs or "style" in node.attrs or any(key.startswith("on") for key in node.attrs):
                    raise ValueError("Contenu masqué ou actif dans une notification")
            if compact(window.text()) != compact(re.sub(r"[*#]", "", NOTIFICATIONS[index])):
                raise ValueError("Texte de notification différent de la transmission")
            actual = actual[:window.start] + NOTIFICATIONS[index] + actual[window.end:]
        if actual != expected:
            raise ValueError(f"Prose du chapitre {number} distincte de la finale autorisée")


def before_fin_import(source):
    """Inverser uniquement le lot fermé 13–16, puis retrouver chaque octet préimport."""
    if not re.search(r"(?m)^## Chapitre 14 — ", source):
        return source
    from revision_livre_ii_support import before_revision
    source = before_revision(source)
    archive = ARCHIVE.read_text(encoding="utf-8")
    validate_final_chapters(source, archive)
    boundary = '\n---\n\n<span id="chapitre-14"></span>\n\n'
    if source.count(boundary) != 1:
        raise ValueError("Borne d'import 14 altérée")
    prefix = source.split(boundary)[0]
    for number, title in TITLES.items():
        contents = f"{number}. [Chapitre {number} — {title}](#chapitre-{number})\n"
        if prefix.count(contents) != 1:
            raise ValueError("Sommaire du nouveau lot absent ou dupliqué")
        prefix = prefix.replace(contents, "", 1)
    for heading, before, after in chapter13_edits(archive):
        if prefix.count(after) != 1:
            raise ValueError("Correction du 13 absente ou dupliquée")
        start = prefix.index(heading)
        stop = re.search(r"(?m)^### ", prefix[start + len(heading):])
        end = start + len(heading) + stop.start() if stop else len(prefix)
        section = prefix[start:end]
        if section.count(after) != 1:
            raise ValueError("Correction du 13 déplacée")
        prefix = prefix[:start] + section.replace(after, before, 1) + prefix[end:]
    restored = prefix
    if digest(restored) != BEFORE_FIN_SHA256:
        raise ValueError("Modification hors des raccords bornés du lot final")
    return restored


def archived_final(archive, number):
    """Retrouver une seule finale même si la conversation est préfixée ou étendue."""
    title = f"# **Chapitre {number} — {TITLES[number]}**"
    selected = []
    for match in re.finditer(rf"(?m)^{re.escape(title)}$", archive):
        candidate = archive[match.start():]
        next_heading = re.search(r"(?m)^# \*\*Chapitre \d+ — ", candidate[len(title):])
        if next_heading:
            candidate = candidate[:len(title) + next_heading.start()]
        if number == 16:
            ending = "*À suivre dans le Livre III.*"
            end = candidate.find(ending)
            block = candidate[:end + len(ending)] if end >= 0 else ""
        else:
            end = candidate.find(f"\n*Fin du chapitre {number} — ")
            block = candidate[:end].rstrip() if end >= 0 else ""
        if digest(block) == BLOCK_SHA256[number]:
            selected.append(block)
    if len(selected) != 1:
        raise ValueError(f"Finale {number} absente, altérée ou dupliquée")
    return selected[0]
