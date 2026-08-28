from pathlib import Path

from docx import Document
from pypdf import PdfReader


SUPPORTED_EXTENSIONS = {".pdf", ".docx"}


class ResumeParserError(Exception):
    """Raised when a resume cannot be parsed."""


def extract_text(file_path: str) -> str:
    """
    Extract text from a PDF or DOCX resume.
    """

    path = Path(file_path)

    if not path.exists():
        raise ResumeParserError("Resume file does not exist.")

    extension = path.suffix.lower()

    if extension not in SUPPORTED_EXTENSIONS:
        raise ResumeParserError(
            f"Unsupported file type: {extension}"
        )

    if extension == ".pdf":
        return _extract_pdf_text(path)

    if extension == ".docx":
        return _extract_docx_text(path)

    raise ResumeParserError("Unsupported resume format.")


def _extract_pdf_text(path: Path) -> str:
    try:
        reader = PdfReader(str(path))

        pages = []

        for page in reader.pages:
            text = page.extract_text()

            if text:
                pages.append(text)

        return "\n".join(pages).strip()

    except Exception as exc:
        raise ResumeParserError(
            f"Failed to parse PDF: {exc}"
        ) from exc


def _extract_docx_text(path: Path) -> str:
    try:
        document = Document(str(path))

        paragraphs = [
            paragraph.text.strip()
            for paragraph in document.paragraphs
            if paragraph.text.strip()
        ]

        return "\n".join(paragraphs).strip()

    except Exception as exc:
        raise ResumeParserError(
            f"Failed to parse DOCX: {exc}"
        ) from exc