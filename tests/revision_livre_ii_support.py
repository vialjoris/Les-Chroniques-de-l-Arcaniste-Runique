"""Preuve fermée des 37 propositions du II ; jamais un filtre de rendu."""

import json
from pathlib import Path
import re

from revision_livre_i_support import apply_revision, checksum, validate_journal


BEFORE_SHA256 = "b2bd15581116d37ae12d0d658f5422d7a17e8e0ca639c8d1e363953d3e10e01d"
AFTER_SHA256 = "565db7341027917b28012c1cccd25576042b5fcfc91339a9efe0ce5a01f39d7e"
APPROVED_DOCUMENT_SHA256 = "83362c6f4697ad26d9af2bee1181b12a95a740f0300a2fffc2cdeae5418f6191"
JOURNAL = Path(__file__).parent / "fixtures/revision_livre2_20261201.json"
FIXTURE_SHA256 = "1c39eb1995e8568f5703156f57e8cc1b69a2d9f8c430b84b6a57004e920b7207"
PROVENANCE = {
    "snapshot": "/tmp/opencode/application-propositions-livre2-2026-12-01/avant.tar",
    "source_member": "livre_2_le_vertige_des_vies_oubliees.md",
    "document_member": "docs/revision_editoriale_livre_2_2026_12_01.md",
    "approved_document_sha256": APPROVED_DOCUMENT_SHA256,
    "positions": "caractères Unicode, origine zéro ; empreintes des octets UTF-8",
}
EXPECTED_IDS = ("A01 A02 A03 A04 A05 A06 A07 A08 A09 A10 A11 B02 B01 B03 B04 B05 "
                "B06 B06 B07 C01 C02 C03 C09 C04 C05 C06 C07 C08 D02 D03 D01 D05 "
                "D04 D06 D07 D08 D09 D10").split()


def validate_revision(journal):
    if not isinstance(journal, dict) or set(journal) != {"provenance", "proposal_ids", "stage"}:
        raise ValueError("Schéma du journal II invalide")
    if (journal["provenance"] != PROVENANCE
            or not isinstance(journal["proposal_ids"], list)
            or any(not isinstance(item, str) for item in journal["proposal_ids"])
            or journal["proposal_ids"] != EXPECTED_IDS):
        raise ValueError("Provenance ou périmètre des propositions II altéré")
    stage = journal["stage"]
    validate_journal(stage)
    if (stage["before_sha256"] != BEFORE_SHA256 or stage["after_sha256"] != AFTER_SHA256
            or len(stage["edits"]) != 38):
        raise ValueError("Empreintes indépendantes ou 38 substitutions II non respectées")
    return stage


def load_revision():
    try:
        raw = JOURNAL.read_bytes().decode("utf-8")
        if checksum(raw) != FIXTURE_SHA256:
            raise ValueError("Empreinte de fixture II altérée")
        journal = json.loads(raw)
    except (OSError, UnicodeError, ValueError) as error:
        raise ValueError("Fixture II absente ou altérée ; aucun repli sur une archive") from error
    validate_revision(journal)
    return journal


def apply_book_ii_revision(source, journal, *, reverse=False):
    return apply_revision(source, validate_revision(journal), reverse=reverse)


def before_revision(source):
    """Projection historique explicite, idempotente sur la seule baseline approuvée."""
    if not re.search(r"^## Chapitre 16 — ", source, re.M):
        return source
    if checksum(source) == BEFORE_SHA256:
        return source
    return apply_book_ii_revision(source, load_revision(), reverse=True)
