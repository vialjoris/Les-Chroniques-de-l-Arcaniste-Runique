"""Projection fermée du lot 13 vers l'instantané préimport du 30 novembre."""

import re

from lecture_support import digest
from donjons_academiques_support import before_dec246


# Empreinte du membre ./livre_2_le_vertige_des_vies_oubliees.md de
# /tmp/opencode/import-suite-30-11/avant.tar, relevée avant toute écriture.
BEFORE_IMPORT_SHA256 = "ed58cc39e7e9d8f9a181f5c71c035b1fc2b8f042e4992b25f667ce143cd41a74"
TITLE = "Chapitre 13 — La liberté retrouvée"
CONTENTS = f"13. [{TITLE}](#chapitre-13)\n"
BOUNDARY = '\n---\n\n<span id="chapitre-13"></span>\n\n'
LAUGHTER_EDITS = (
    ("Ténébria contempla le berceau avant de laisser échapper un rire.",
     "Ténébria contempla le berceau avant d'esquisser un sourire amusé."),
    ("Leurs rires emplissaient une pièce dans laquelle, depuis de nombreuses années, il n'y avait plus eu de voix d'enfant.",
     "Le rire d'Hasol emplissait une pièce dans laquelle, depuis de nombreuses années, il n'y avait plus eu de voix d'enfant."),
    ("Ténébria éclata de rire.", "Ténébria lui adressa un large sourire."),
)


def before_chapter13_import(source):
    """Ne retirer que le sommaire/chapitre 13 et inverser trois phrases du 12.

    Le hash antérieur contrôle chaque autre octet ; le corps du 13 est contrôlé
    séparément contre la transmission, jamais utilisé comme nouvelle baseline.
    """
    source = before_dec246(source, 2)
    if digest(source) == BEFORE_IMPORT_SHA256:
        return source
    numbers = re.findall(r"^## Chapitre (\d+) — ", source, re.M)
    if numbers != list(map(str, range(1, 14))):
        raise ValueError("Lot 13 incomplet, dupliqué ou chapitre supplémentaire")
    if source.count(CONTENTS) != 1 or source.count(BOUNDARY) != 1:
        raise ValueError("Sommaire ou borne du chapitre 13 altérés")
    prefix, body = source.split(BOUNDARY)
    if not body.startswith(f"## {TITLE}\n"):
        raise ValueError("Titre du chapitre 13 altéré")
    prefix = prefix.replace(CONTENTS, "", 1)
    start = prefix.index("## Chapitre 12 — ")
    chapter = prefix[start:]
    for before, after in LAUGHTER_EDITS:
        if chapter.count(after) != 1:
            raise ValueError("Correction de rire du 12 absente, déplacée ou dupliquée")
        chapter = chapter.replace(after, before, 1)
    restored = prefix[:start] + chapter
    if digest(restored) != BEFORE_IMPORT_SHA256:
        raise ValueError("Modification hors des trois phrases autorisées du 12")
    return restored
