# tools.py
from docx import Document
from io import BytesIO

def create_docx(document_text, company_name, address):
    doc = Document()

    doc.add_heading(company_name, level=1)
    doc.add_paragraph(address)
    doc.add_paragraph("\n")

    for line in document_text.split("\n"):
        doc.add_paragraph(line)

    buffer = BytesIO()
    doc.save(buffer)
    buffer.seek(0)
    return buffer
