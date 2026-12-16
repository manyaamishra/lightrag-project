from pathlib import Path

def extract_text(path: str | Path) -> str:
    path = Path(path)
    suffix = path.suffix.lower()

    if suffix == ".pdf":
        from pypdf import PdfReader
        reader = PdfReader(str(path))
        return "\n\n".join(page.extract_text() or "" for page in reader.pages)

    if suffix == ".docx":
        from docx import Document
        doc = Document(str(path))
        return "\n".join(p.text for p in doc.paragraphs)

    if suffix in {".txt", ".md"}:
        return path.read_text(encoding="utf-8", errors="ignore")

    raise ValueError(f"Unsupported file type: {suffix}")

def extract_folder(folder: str | Path) -> list[tuple[Path, str]]:
    folder = Path(folder)
    supported = {".pdf", ".docx", ".txt", ".md"}
    results = []
    for path in sorted(folder.rglob("*")):
        if path.is_file() and path.suffix.lower() in supported:
            text = extract_text(path).strip()
            if text:
                results.append((path, text))
    return results
