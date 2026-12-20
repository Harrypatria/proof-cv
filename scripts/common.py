from pathlib import Path
import re
import json

def read_text(path):
    p = Path(path)
    suffix = p.suffix.lower()
    if suffix == ".docx":
        try:
            from docx import Document
        except ImportError as exc:
            raise SystemExit("Install optional document dependencies: pip install -e '.[docs]'") from exc
        doc = Document(str(p))
        chunks = [para.text for para in doc.paragraphs]
        for table in doc.tables:
            for row in table.rows:
                chunks.append(" | ".join(cell.text for cell in row.cells))
        return "\n".join(chunks)
    if suffix == ".pdf":
        try:
            from pypdf import PdfReader
        except ImportError as exc:
            raise SystemExit("Install optional document dependencies: pip install -e '.[docs]'") from exc
        reader = PdfReader(str(p))
        return "\n".join(page.extract_text() or "" for page in reader.pages)
    return p.read_text(encoding="utf-8", errors="replace")

def extract_profile_facts(path):
    text = read_text(path)
    facts = []
    for line in text.splitlines():
        line = line.strip()
        if not line or line.startswith("#") or line.startswith(">"):
            continue
        if re.match(r"[-*]\s+", line):
            value = re.sub(r"^[-*]\s+", "", line)
            if value and not value.endswith(":") and not value.startswith("[ ]"):
                facts.append(value)
    return facts

def json_report(data, output=None):
    rendered = json.dumps(data, indent=2, ensure_ascii=False)
    if output:
        Path(output).write_text(rendered + "\n", encoding="utf-8")
    print(rendered)
