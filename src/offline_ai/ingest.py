import hashlib
import re
from pathlib import Path

from pypdf import PdfReader

ROOT = Path(__file__).resolve().parents[2]
PDF = ROOT / "data/documents/gr24.pdf"
INDEX = ROOT / "data/indexes/gr24.sqlite"
SOURCE_HASH = "dccb3bc39305473e53eb20d594e8ba6f034c73295c51f02a9f7983c60b9fc871"


def verify_source(path=PDF):
    if hashlib.sha256(path.read_bytes()).hexdigest() != SOURCE_HASH:
        raise ValueError("Source PDF does not match the qualified GRIET edition.")


def passages(path=PDF):
    verify_source(path)
    with path.open("rb") as source:
        document = PdfReader(source)
        if len(document.pages) < 40:
            raise ValueError("Expected at least 40 PDF pages.")
        for page_number, page in enumerate(document.pages, 1):
            raw = page.extract_text(extraction_mode="layout")
            words = re.sub(r"\s+", " ", raw).split()
            for start in range(0, len(words), 140):
                yield page_number, " ".join(words[start:start + 180])
