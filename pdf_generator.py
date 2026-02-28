from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, ListFlowable, ListItem, HRFlowable
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib import colors
from reportlab.lib.units import inch


def generate_pdf_resume(data, template=1):

    doc = SimpleDocTemplate(f"output/{data['name']}_Resume.pdf")
    elements = []
    styles = getSampleStyleSheet()

    header_style = styles["Heading1"]
    normal_style = styles["Normal"]

    section_color = colors.darkblue if template == 1 else colors.darkgreen

    section_style = ParagraphStyle(
        name='SectionStyle',
        parent=styles['Heading2'],
        textColor=section_color
    )

    # Header
    elements.append(Paragraph(data['name'], header_style))
    elements.append(Spacer(1, 0.2 * inch))
    elements.append(Paragraph(f"Email: {data['email']}", normal_style))
    elements.append(Paragraph(f"Phone: {data['phone']}", normal_style))
    elements.append(Spacer(1, 0.3 * inch))
    elements.append(HRFlowable(width="100%", thickness=1))
    elements.append(Spacer(1, 0.3 * inch))

    # Summary
    elements.append(Paragraph("Professional Summary", section_style))
    elements.append(Paragraph(data['summary'], normal_style))
    elements.append(Spacer(1, 0.3 * inch))

    # Education
    elements.append(Paragraph("Education", section_style))
    elements.append(Paragraph(data['education'], normal_style))
    elements.append(Spacer(1, 0.3 * inch))

    # Skills
    elements.append(Paragraph("Skills", section_style))
    skill_list = [ListItem(Paragraph(skill, normal_style)) for skill in data['skills']]
    elements.append(ListFlowable(skill_list, bulletType='bullet'))
    elements.append(Spacer(1, 0.3 * inch))

    # Projects
    elements.append(Paragraph("Projects", section_style))
    elements.append(Paragraph(data['projects'], normal_style))

    doc.build(elements)