
import fitz
from docx import Document


def extract_pdf_text(file_path):
    """Extract text from PDF resume."""

    text = ""

    with fitz.open(file_path) as pdf:
        for page in pdf:
            text += page.get_text()

    return text.strip()


def extract_docx_text(file_path):
    """Extract text from DOCX resume."""

    document = Document(file_path)

    paragraphs = [
        paragraph.text
        for paragraph in document.paragraphs
        if paragraph.text.strip()
    ]

    return "\n".join(paragraphs)


def extract_resume_text(file_path):
    """Identify file type and extract resume text."""

    extension = file_path.rsplit(".", 1)[-1].lower()

    if extension == "pdf":
        return extract_pdf_text(file_path)

    elif extension == "docx":
        return extract_docx_text(file_path)

    else:
        raise ValueError("Unsupported resume format")
