import os
import pdfplumber
from docx import Document

# DOC support
try:
    import textract
except ImportError:
    textract = None


def parse_resume(path):
    """
    Parse resume from PDF, DOCX, DOC and TXT files.
    """

    extension = os.path.splitext(path)[1].lower()

    text = ""

    # =========================
    # PDF
    # =========================
    if extension == ".pdf":

        with pdfplumber.open(path) as pdf:

            for page in pdf.pages:

                page_text = page.extract_text()

                if page_text:
                    text += page_text + "\n"

    # =========================
    # DOCX
    # =========================
    elif extension == ".docx":

        document = Document(path)

        for paragraph in document.paragraphs:
            text += paragraph.text + "\n"

    # =========================
    # DOC
    # =========================
    elif extension == ".doc":

        if textract is None:
            raise Exception(
                "DOC support requires textract.\nRun: pip install textract"
            )

        text = textract.process(path).decode("utf-8")

    # =========================
    # TXT
    # =========================
    elif extension == ".txt":

        with open(path, "r", encoding="utf-8", errors="ignore") as file:
            text = file.read()

    else:

        raise Exception(
            f"Unsupported file format: {extension}"
        )

    return text.strip()