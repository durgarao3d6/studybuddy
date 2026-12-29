"""Small, trusted study materials only. Empty or scanned pages require OCR first."""
from pathlib import Path
from urllib.request import urlopen

from bs4 import BeautifulSoup
from langchain_core.documents import Document
from pypdf import PdfReader


def load_all(folder):
    folder = Path(folder)
    if not folder.is_dir():
        raise FileNotFoundError(folder)
    docs = []
    for path in sorted(folder.rglob("*")):
        if not path.is_file() or path.is_symlink():
            continue
        source = path.relative_to(folder).as_posix()
        if path.suffix.lower() == ".pdf":
            for number, page in enumerate(PdfReader(path).pages, 1):
                docs.append(Document(page_content=page.extract_text() or "",
                                     metadata={"source": source, "page": number}))
        elif path.suffix.lower() == ".txt":
            docs.append(Document(page_content=path.read_text(encoding="utf-8"),
                                 metadata={"source": source}))
    return docs


def load_web(source):
    if str(source).startswith("https://"):
        with urlopen(source, timeout=12) as response:
            html = response.read(2_000_000)
    else:
        html = Path(source).read_bytes()
    soup = BeautifulSoup(html, "html.parser")
    for element in soup.select("nav, script, style, footer"):
        element.decompose()
    text = (soup.find("main") or soup).get_text(" ", strip=True)
    return [Document(page_content=text, metadata={"source": str(source)})]
