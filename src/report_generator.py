
from pathlib import Path
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

ROOT = Path(__file__).resolve().parents[1]

def generate_pdf_report(filename, kpi_data, insights):
    path = ROOT / "outputs" / "reports" / filename
    path.parent.mkdir(parents=True, exist_ok=True)

    c = canvas.Canvas(str(path), pagesize=A4)
    width, height = A4
    y = height - 60

    c.setFont("Helvetica-Bold", 16)
    c.drawString(50, y, "Customer Intelligence and Analytics Report")
    y -= 40

    c.setFont("Helvetica-Bold", 12)
    c.drawString(50, y, "Key Performance Indicators")
    y -= 25

    c.setFont("Helvetica", 11)
    for key, value in kpi_data.items():
        c.drawString(50, y, f"{key.replace('_', ' ').title()}: {value}")
        y -= 22

    y -= 15
    c.setFont("Helvetica-Bold", 12)
    c.drawString(50, y, "Business Insights")
    y -= 25

    c.setFont("Helvetica", 11)
    for insight in insights:
        c.drawString(50, y, f"- {insight}")
        y -= 22

    c.save()
    return path
