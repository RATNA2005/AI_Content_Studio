from docx import Document


def create_docx(content):

    document = Document()

    document.add_heading("AI Content Studio Output", level=1)

    document.add_paragraph(content)

    file_path = "outputs/generated_content.docx"

    document.save(file_path)

    return file_path