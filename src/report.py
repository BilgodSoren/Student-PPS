from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet

def generate_report(prediction, filename="report.pdf"):

    doc = SimpleDocTemplate(filename)
    styles = getSampleStyleSheet()

    content = []

    content.append(Paragraph(f"Predicted Math Score: {prediction}", styles["Title"]))
    content.append(Paragraph("AI Insight: Improve reading & writing skills.", styles["Normal"]))

    doc.build(content)

    return filename