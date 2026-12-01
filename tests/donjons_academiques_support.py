"""Inversion fermée des quatre retouches autorisées par DEC-246."""

from hashlib import sha256
import re


# Sources intégrales avant DEC-246 (HEAD), pas de nouvelles empreintes de fixtures.
BASELINES = {
    1: "2d9455773d55e85b51eb1952111baa7b4de8a002eb810ef429cf1d02cfa127c6",
    2: "2d2827140da0b745f76a5c18036cba33ba66d21faea932f958cca0c385a28722",
}
EDITS = {
    1: (
        ("## VII. Trois noms sur un registre\n", 'data-window-id="100"',
         "Condition de nombre de membres pour accéder aux donjons remplie.",
         "Condition de nombre de membres pour les expéditions de l’Académie remplie."),
        ("## VIII. La promesse tenue\n", None,
         "— Et maintenant que nous sommes trois, nous pouvons enfin entrer dans les donjons.",
         "— Et maintenant que nous sommes trois, nous pouvons enfin participer aux expéditions en donjon de l’Académie."),
    ),
    2: (
        ("### X. Trois chasseurs, cinquante points\n", None,
         "Le minimum requis pour entrer dans un donjon.",
         "Le minimum requis dans le cadre des expéditions de l’Académie."),
        ("### XII. Le dernier entraînement\n", None,
         "Trois membres.\n\nLe minimum requis pour un groupe de donjon.\n\nHasol contempla le document.",
         "Trois membres.\n\nHasol contempla le document."),
    ),
}


def before_dec246(source, book):
    """Restaurer chaque octet antérieur, sans normaliser les passages voisins."""
    if book == 2:
        from import_fin_livre_ii_support import before_fin_import
        source = before_fin_import(source)
    edits = EDITS[book]
    if not any(after in source for _, _, _, after in edits):
        return source
    if book == 1:
        from revision_livre_i_support import before_revision
        source = before_revision(source)
    chapter = 10 if book == 1 else 2
    marker = f'{"#" if book == 1 else "##"} Chapitre {chapter} — '
    starts = list(re.finditer(rf"(?m)^{re.escape(marker)}", source))
    if len(starts) != 1:
        raise ValueError("Chapitre DEC-246 absent ou dupliqué")
    start = starts[0].start()
    end = re.search(rf'(?m)^{"#" if book == 1 else "##"} Chapitre \d+ — ', source[starts[0].end():])
    stop = starts[0].end() + end.start() if end else len(source)
    body = source[start:stop]
    for heading, window, before, after in edits:
        if body.count(heading) != 1 or source.count(after) != 1:
            raise ValueError("Retouche DEC-246 absente, déplacée ou dupliquée")
        section_start = body.index(heading) + len(heading)
        boundary = re.search(r"(?m)^#{1,3} ", body[section_start:])
        section_end = section_start + boundary.start() if boundary else len(body)
        section = body[section_start:section_end]
        if window:
            from lecture_support import Document
            windows = [w for w in Document(section).windows if w.attrs.get("data-window-id") == "100"]
            if len(windows) != 1 or after not in section[windows[0].start:windows[0].end]:
                raise ValueError("Libellé DEC-246 hors de la fenêtre 100")
        if section.count(after) != 1:
            raise ValueError("Retouche DEC-246 hors de sa section")
        body = body[:section_start] + section.replace(after, before, 1) + body[section_end:]
    restored = source[:start] + body + source[stop:]
    if sha256(restored.encode("utf-8")).hexdigest() != BASELINES[book]:
        raise ValueError("Modification hors des quatre retouches DEC-246")
    return restored
