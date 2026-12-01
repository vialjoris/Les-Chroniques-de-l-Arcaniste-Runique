"""Journal fermé de révision : positions en caractères Unicode, empreintes UTF-8."""

from hashlib import sha256
import json
from pathlib import Path
import re


BEFORE_SHA256 = "17ad1c8042a744ca4d5221ea05d09ccd9cdd0332477fe2057e0c551e953abc3e"
JOURNAL = Path(__file__).parent / "fixtures" / "revision_livre1_20261201.json"

E07_COMPLEMENT = {
    "before_sha256": "63266c370bc5b2ed16cf566510661aa232a02065fff8b4a02cffa513be76679d",
    "after_sha256": "14cc1840dbaac2910617237510e2add2d7439ddbb7911a5c70d3e63b8f5f2ea8",
    "edits": [{
        "before_start": 92020,
        "after_start": 92020,
        "before": "Attaque, Défense, Vitesse, Points de vie : les runes pouvaient lui apporter ce qui lui manquait, avec des bonus supplémentaires si elle réunissait les ensembles nécessaires.",
        "after": "Attaque, Défense, Vitesse, Points de vie, Mana, Puissance arcanique, Résistance et Précision : les runes pouvaient lui apporter ce qui lui manquait, avec des bonus supplémentaires si elle réunissait les ensembles nécessaires.",
    }],
}


def checksum(source):
    return sha256(source.encode("utf-8")).hexdigest()


def validate_journal(stage):
    if not isinstance(stage, dict) or set(stage) != {"before_sha256", "after_sha256", "edits"}:
        raise ValueError("Schéma du journal de révision invalide")
    for key in ("before_sha256", "after_sha256"):
        if not isinstance(stage[key], str) or not re.fullmatch(r"[0-9a-f]{64}", stage[key]):
            raise ValueError("Empreinte du journal invalide")
    if not isinstance(stage["edits"], list) or not stage["edits"]:
        raise ValueError("Journal de révision vide ou tronqué")
    previous_before = previous_after = -1
    delta = 0
    for edit in stage["edits"]:
        if not isinstance(edit, dict) or set(edit) != {
                "before_start", "after_start", "before", "after"}:
            raise ValueError("Entrée du journal invalide")
        if any(type(edit[key]) is not int for key in ("before_start", "after_start")):
            raise ValueError("Position Unicode invalide")
        if any(not isinstance(edit[key], str) for key in ("before", "after")):
            raise ValueError("Texte du journal invalide")
        start, target = edit["before_start"], edit["after_start"]
        if (start < 0 or target < 0 or start <= previous_before or target <= previous_after
                or target != start + delta or edit["before"] == edit["after"]):
            raise ValueError("Journal désordonné, chevauchant ou incohérent")
        previous_before = start + max(1, len(edit["before"])) - 1
        previous_after = target + max(1, len(edit["after"])) - 1
        delta += len(edit["after"]) - len(edit["before"])


def apply_revision(source, stage, *, reverse=False):
    validate_journal(stage)
    origin, destination = ("after", "before") if reverse else ("before", "after")
    if checksum(source) != stage[f"{origin}_sha256"]:
        raise ValueError("Source de révision altérée ou hors journal")
    result = source
    for edit in reversed(stage["edits"]):
        start = edit[f"{origin}_start"]
        end = start + len(edit[origin])
        if not 0 <= start <= end <= len(source) or source[start:end] != edit[origin]:
            raise ValueError("Passage de révision absent, déplacé ou hors limite")
        result = result[:start] + edit[destination] + result[end:]
    if checksum(result) != stage[f"{destination}_sha256"]:
        raise ValueError("Journal incomplet ou résultat de révision altéré")
    return result


def load_revision():
    try:
        stage = json.loads(JOURNAL.read_bytes().decode("utf-8"))
    except (OSError, UnicodeError, ValueError) as error:
        raise ValueError("Fixture de révision absente ou illisible ; stabilisation requise") from error
    validate_journal(stage)
    if stage["before_sha256"] != BEFORE_SHA256:
        raise ValueError("Baseline de révision non autorisée")
    return stage


def before_e07_complement(source):
    """Inverse la seule phrase autorisée, avec empreintes des fichiers complets."""
    return apply_revision(source, E07_COMPLEMENT, reverse=True)


def before_revision(source):
    """Projection historique seulement ; les extraits ne sont jamais normalisés."""
    if not re.search(r"^# Chapitre 1 — ", source, re.M):
        return source
    if checksum(source) == BEFORE_SHA256:
        return source
    if checksum(source) == E07_COMPLEMENT["after_sha256"]:
        source = before_e07_complement(source)
    return apply_revision(source, load_revision(), reverse=True)
