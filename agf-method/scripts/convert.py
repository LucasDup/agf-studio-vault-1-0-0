#!/usr/bin/env python3
# /// script
# requires-python = ">=3.11"
# dependencies = ["python-docx==1.2.0", "python-pptx==1.0.2", "openpyxl==3.1.5", "pypdf==6.21.2"]
# ///
"""Convertit un document binaire de l'inbox en texte Markdown (knowledge/scripts.md, new 13).

  convert.py <fichier>    .docx, .pptx, .xlsx ou .pdf vers agf-method/cache/inbox/<sha256>.md

Le texte porte un en-tête (fichier source, taille, date de conversion) ; <sha256> est celui du binaire, donc un fichier déjà converti ne l'est pas deux fois.
Ce script est le seul qui ait des dépendances : `uv run` les résout dans son cache par utilisateur (une récupération au premier appel, 0,1 s ensuite) ;
il est à part d'inbox.py pour que `inbox.py list` reste sans dépendance. Hors ligne, un cache vide fait échouer `uv run` avant ce script.
Le dossier agf-method/cache/ est ignoré par git ; le vault est le plus proche dossier, depuis le dossier courant, qui contient agf-method/ (option --vault).
Chaque appel imprime un objet JSON ; code de sortie 0, 1 (vault, fichier ou conversion en erreur) ou 2 (usage, format non pris en charge).
"""

from __future__ import annotations

import argparse
import json
import sys
from datetime import UTC, datetime
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))

import inbox
import vault as vl

SUFFIXES = (".docx", ".pptx", ".xlsx", ".pdf")
CACHE_FOLDER = "agf-method/cache/inbox"


SHEET_ROWS = 500


def _cell(value: object) -> str:
    return ("" if value is None else str(value)).replace("|", "\\|").replace("\n", " ")


def _table(rows: list[list[str]]) -> list[str]:
    width = max(len(row) for row in rows)
    rows = [row + [""] * (width - len(row)) for row in rows]
    lines = ["| " + " | ".join(rows[0]) + " |", "|" + " --- |" * width]
    return lines + ["| " + " | ".join(row) + " |" for row in rows[1:]]


def docx_text(path: Path) -> str:
    import docx  # imported here: the module loads without the dependencies
    from docx.table import Table
    from docx.text.paragraph import Paragraph

    document = docx.Document(str(path))
    blocks: list[str] = []
    for child in document.element.body.iterchildren():
        if child.tag.endswith("}p"):
            paragraph = Paragraph(child, document)
            text = paragraph.text.strip()
            style = paragraph.style.name if paragraph.style is not None else ""
            if text and style == "Title":
                blocks.append(f"# {text}")
            elif text and style.startswith("Heading ") and style[8:].isdigit():
                blocks.append(f"{'#' * min(int(style[8:]), 6)} {text}")
            elif text:
                blocks.append(text)
        elif child.tag.endswith("}tbl"):
            rows = [[_cell(cell.text.strip()) for cell in row.cells] for row in Table(child, document).rows]
            if rows:
                blocks.append("\n".join(_table(rows)))
    return "\n\n".join(blocks)


def pptx_text(path: Path) -> str:
    from pptx import Presentation

    blocks = []
    for number, slide in enumerate(Presentation(str(path)).slides, 1):
        lines = [f"## Slide {number}"]
        for shape in slide.shapes:
            if shape.has_text_frame:
                lines += [p.text.strip() for p in shape.text_frame.paragraphs if p.text.strip()]
        blocks.append("\n\n".join(lines))
    return "\n\n".join(blocks)


def xlsx_text(path: Path) -> str:
    import openpyxl

    book = openpyxl.load_workbook(str(path), read_only=True, data_only=True)
    blocks = []
    for sheet in book.worksheets:
        rows = []
        for row in sheet.iter_rows(max_row=SHEET_ROWS + 1, values_only=True):
            rows.append([_cell(value) for value in row])
        capped = len(rows) > SHEET_ROWS
        rows = [row for row in rows[:SHEET_ROWS] if any(row)]
        lines = [f"## {sheet.title}"]
        if rows:
            lines += ["", *_table(rows)]
        if capped:
            lines += ["", f"(only the first {SHEET_ROWS} rows are kept)"]
        blocks.append("\n".join(lines))
    book.close()
    return "\n\n".join(blocks)


def pdf_text(path: Path) -> str:
    import pypdf

    pages = pypdf.PdfReader(str(path)).pages
    return "\n\n".join(
        f"## Page {number}\n\n{(page.extract_text() or '').strip()}" for number, page in enumerate(pages, 1)
    )


READERS = {".docx": docx_text, ".pptx": pptx_text, ".xlsx": xlsx_text, ".pdf": pdf_text}


def convert_text(path: Path) -> str:
    return READERS[path.suffix.lower()](path)


def convert(vault: Path, source: Path) -> dict[str, object]:
    if source.suffix.lower() not in SUFFIXES:
        raise ValueError(f"unsupported format {source.suffix or source.name!r}: expected one of {', '.join(SUFFIXES)}")
    if not source.is_file():
        raise vl.VaultError(f"not a file: {source}")
    sha = inbox.sha256_of(source)
    target = vault / CACHE_FOLDER / f"{sha}.md"
    result: dict[str, object] = {
        "source": source.relative_to(vault).as_posix() if source.is_relative_to(vault) else str(source),
        "sha256": sha,
        "text": target.relative_to(vault).as_posix(),
        "converted": False,
    }
    if target.is_file():
        return result
    try:
        body = convert_text(source)
    except Exception as error:  # the library's errors are many; one message, exit 1
        raise vl.VaultError(f"conversion failed: {type(error).__name__}: {error}") from error
    header = (
        f"---\nconverted_from: {result['source']}\nsource_sha256: {sha}\n"
        f"source_size: {source.stat().st_size}\nconverted: {datetime.now(UTC).date().isoformat()}\n---\n"
    )
    target.parent.mkdir(parents=True, exist_ok=True)
    vl.write_text(target, header + body.strip() + "\n")
    result["converted"] = True
    return result


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--vault", help="racine du vault (par défaut : le dossier courant et ses parents)")
    parser.add_argument("file", help="le document à convertir")
    return parser


def main(argv: list[str] | None = None) -> int:
    vl.configure_stdout()
    args = build_parser().parse_args(argv)
    try:
        vault = Path(args.vault).resolve() if args.vault else vl.find_vault(Path.cwd())
        if vault is None:
            raise vl.VaultError("no agf-method/ folder found")
        result, code = convert(vault, Path(args.file).resolve()), 0
    except ValueError as error:
        result, code = {"error": str(error)}, 2
    except vl.VaultError as error:
        result, code = {"error": str(error)}, 1
    print(json.dumps(result, ensure_ascii=False))
    return code


if __name__ == "__main__":
    sys.exit(main())
