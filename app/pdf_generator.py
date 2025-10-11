from fpdf import FPDF
import os
import tempfile

def generate_pdf(summary, key_points, qa):
    """Creates a PDF report from summary, key points, and Q&A."""
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", "B", 16)
    pdf.cell(0, 10, "YouTube Video Summary", ln=True, align="C")
    pdf.ln(10)

    pdf.set_font("Arial", "B", 14)
    pdf.cell(0, 10, "Summary:", ln=True)
    pdf.set_font("Arial", size=12)
    pdf.multi_cell(0, 10, summary)
    pdf.ln(5)

    pdf.set_font("Arial", "B", 14)
    pdf.cell(0, 10, "Key Points:", ln=True)
    pdf.set_font("Arial", size=12)
    pdf.multi_cell(0, 10, key_points)
    pdf.ln(5)

    pdf.set_font("Arial", "B", 14)
    pdf.cell(0, 10, "Q&A:", ln=True)
    pdf.set_font("Arial", size=12)
    pdf.multi_cell(0, 10, qa)

    pdf_path = os.path.join(tempfile.gettempdir(), "video_summary.pdf")
    pdf.output(pdf_path)
    return pdf_path
