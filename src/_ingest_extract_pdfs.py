"""One-off PDF text extraction for wiki ingest. Run: .venv/bin/python src/_ingest_extract_pdfs.py"""
from pathlib import Path

from pypdf import PdfReader

RAW = Path(__file__).resolve().parent.parent / "raw"
OUT = Path(__file__).resolve().parent.parent / "ingest-tmp"


def extract_range(pdf: Path, start: int, end: int) -> str:
    r = PdfReader(str(pdf))
    end = min(end, len(r.pages))
    parts = []
    for i in range(start, end):
        t = r.pages[i].extract_text() or ""
        parts.append(f"\n--- page {i + 1} ---\n{t}")
    return "\n".join(parts)


def main() -> None:
    OUT.mkdir(exist_ok=True)
    by_key = {
        "growing": next(RAW.glob("*Growing Music*.pdf"), None),
        "kaplan": next(RAW.glob("*Kaplan*Morphology*.pdf"), None),
        "abop": next(RAW.glob("*Algorithmic Beauty*.pdf"), None),
        "bell": next(RAW.glob("*pdfcoffee*bell*.pdf"), None),
    }
    specs = [
        ("growing-music.txt", "growing", 0, 999),
        ("kaplan.txt", "kaplan", 0, 55),
        ("abop.txt", "abop", 0, 50),
        ("bell-plant-form.txt", "bell", 0, 45),
    ]
    for out_name, key, a, b in specs:
        pdf = by_key.get(key)
        if pdf is None or not pdf.exists():
            print("missing", key)
            continue
        text = extract_range(pdf, a, b)
        (OUT / out_name).write_text(text, encoding="utf-8", errors="replace")
        print(out_name, pdf.name, "chars", len(text))


if __name__ == "__main__":
    main()
