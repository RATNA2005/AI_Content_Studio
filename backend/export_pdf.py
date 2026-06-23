from io import BytesIO
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet


def create_pdf(content):

    buffer = BytesIO()

    doc = SimpleDocTemplate(buffer)

    styles = getSampleStyleSheet()

    story = []

    # Title
    story.append(
        Paragraph("AI Content Studio Output", styles["Title"])
    )

    story.append(Spacer(1, 20))

    # Main content
    story.append(
        Paragraph(content, styles["BodyText"])
    )

    doc.build(story)

    buffer.seek(0)

    return buffer