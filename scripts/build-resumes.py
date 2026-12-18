"""Generate the country-specific PDF and Word résumés published by the portfolio."""

import json
from pathlib import Path
from xml.sax.saxutils import escape

from docx import Document
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.opc.constants import RELATIONSHIP_TYPE
from docx.shared import Inches, Pt, RGBColor
import reportlab
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4, letter
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Paragraph, SimpleDocTemplate

ROOT = Path(__file__).resolve().parents[1]
MARKETS_FILE = ROOT / "src/data/resume-markets.json"
NAME = "MORIE Josue Hemerick"
EMAIL = "josuehemerick.morie@viacesi.fr"
PORTFOLIO = "https://hemerickmorie.com/"
GITHUB = "https://github.com/mojorick"
LOCATION = "Nantes, France"
PHONE = "+33 6 21 64 93 10"

SKILLS = {
    "data": "Data analysis: Python, SQL, PostgreSQL, MySQL, Power BI, Excel/VBA.",
    "math": "Operations research: constrained optimization, resource allocation, shortest paths.",
    "software": "Software development: Git, TypeScript, React, PHP, Symfony.",
}
PROJECTS = {
    "planning": "Automated data transfers from Hastus and OSCAR to Power BI and helped model railway scheduling data for planning reports.",
    "quotas": "Helped design an Excel/VBA algorithm to allocate seats for group bookings under fare rules, changing availability and adjacent seating requirements.",
    "disruptions": "Redesigned the architecture and rebuilt much of a Python and React/TypeScript tool for adjusting train schedules in real time during disruptions.",
}

INK = "#162335"
MUTED = "#414a56"
FONT_DIR = Path(reportlab.__file__).parent / "fonts"
pdfmetrics.registerFont(TTFont("Vera", str(FONT_DIR / "Vera.ttf")))
pdfmetrics.registerFont(TTFont("Vera-Bold", str(FONT_DIR / "VeraBd.ttf")))

PDF_STYLES = {
    "name": ParagraphStyle("Name", fontName="Vera-Bold", fontSize=23, leading=27, textColor=colors.HexColor(INK)),
    "title": ParagraphStyle("Title", fontName="Vera-Bold", fontSize=12, leading=15, spaceAfter=5, textColor=colors.HexColor(INK)),
    "contact": ParagraphStyle("Contact", fontName="Vera", fontSize=9.6, leading=13, textColor=colors.HexColor(MUTED)),
    "heading": ParagraphStyle("Heading", fontName="Vera-Bold", fontSize=11.4, leading=14, spaceBefore=12, spaceAfter=3, textColor=colors.HexColor(INK), keepWithNext=True),
    "role": ParagraphStyle("Role", fontName="Vera-Bold", fontSize=10.4, leading=13, spaceBefore=4, keepWithNext=True),
    "meta": ParagraphStyle("Meta", fontName="Vera", fontSize=9.6, leading=12.5, spaceAfter=2, textColor=colors.HexColor(MUTED), keepWithNext=True),
    "body": ParagraphStyle("Body", fontName="Vera", fontSize=10.4, leading=14, spaceAfter=4),
    "bullet": ParagraphStyle("Bullet", fontName="Vera", fontSize=10.4, leading=14, spaceAfter=3, leftIndent=12, bulletIndent=2),
}


def resume_content(market):
    """Return sections in the same reading order for both file formats."""
    return [
        ("heading", "Summary"),
        ("body", market["summary"]),
        ("heading", "Technical Skills"),
        *[("body", SKILLS[skill]) for skill in market["skillOrder"]],
        ("heading", "Experience"),
        ("role", "Data Engineering Apprentice | SNCF Voyageurs"),
        ("meta", "Nantes, France | October 2025 – Present"),
        *[("bullet", PROJECTS[project]) for project in market["projectOrder"]],
        ("role", "Web Development Intern | Jolipixel"),
        ("meta", "Saint-Nazaire, France | April – August 2025"),
        ("bullet", "Customized WordPress sites and developed web applications with PHP and Symfony."),
        ("heading", "Education"),
        ("role", "Engineering Degree in Computer Science (in progress) | CESI La Rochelle"),
        ("meta", "October 2024 – expected September 2028"),
        ("body", "Planned final-year specialization in Artificial Intelligence (AI)."),
        ("role", "Mathematics and Physics Preparatory Program (MPSI / MP*) | INP-HB"),
        ("meta", "Yamoussoukro, Côte d’Ivoire | September 2022 – April 2024"),
        ("body", "Two years of intensive study in linear algebra, mathematical analysis and probability."),
        ("heading", "Personal Projects"),
        ("bullet", "Simulated rail disruptions and used Dijkstra’s algorithm to find the fastest available route."),
        ("bullet", "Built an interactive 2D matrix demo to visualize eigenvectors, a key concept in principal component analysis (PCA)."),
        ("heading", "Languages"),
        ("body", "French: Native | English: CEFR B1 (TOEIC 615)"),
    ]


def write_pdf(path, market, content, page_size, portfolio_url):
    pdf = SimpleDocTemplate(
        str(path), pagesize=page_size, leftMargin=46, rightMargin=46,
        topMargin=36, bottomMargin=34, title=f"{NAME} | {market['title']}", author=NAME,
        invariant=True,
    )
    story = [
        Paragraph(escape(NAME), PDF_STYLES["name"]),
        Paragraph(escape(market["title"]), PDF_STYLES["title"]),
        Paragraph(
            f'{LOCATION} | {PHONE} | <link href="mailto:{EMAIL}">{EMAIL}</link>',
            PDF_STYLES["contact"],
        ),
        Paragraph(
            f'<link href="{escape(portfolio_url)}">hemerickmorie.com</link> | '
            f'<link href="{GITHUB}">github.com/mojorick</link>',
            PDF_STYLES["contact"],
        ),
        Paragraph(escape(market["availability"]), PDF_STYLES["contact"]),
    ]
    for kind, text in content:
        story.append(Paragraph(escape(text), PDF_STYLES[kind], bulletText="•" if kind == "bullet" else None))
    pdf.build(story)
    if pdf.page != 1:
        raise ValueError(f"{path.name} spans {pdf.page} pages")


def add_link(paragraph, text, url):
    link = OxmlElement("w:hyperlink")
    link.set(qn("r:id"), paragraph.part.relate_to(url, RELATIONSHIP_TYPE.HYPERLINK, is_external=True))
    run = OxmlElement("w:r")
    label = OxmlElement("w:t")
    label.text = text
    run.append(label)
    link.append(run)
    paragraph._p.append(link)


def write_docx(path, market, content, page_size, portfolio_url):
    doc = Document()
    doc.core_properties.author = NAME
    doc.core_properties.title = f"{NAME} | {market['title']}"
    page = doc.sections[0]
    page.page_width, page.page_height = (Pt(dimension) for dimension in page_size)
    page.top_margin = Inches(.55)
    page.bottom_margin = Inches(.5)
    page.left_margin = page.right_margin = Inches(.69)
    for name in ("Normal", "Title", "Subtitle", "Heading 1", "List Bullet"):
        doc.styles[name].font.name = "Arial"
    normal = doc.styles["Normal"]
    normal.font.size = Pt(10.5)
    normal.paragraph_format.line_spacing = 1.1
    normal.paragraph_format.space_after = Pt(3)
    title = doc.styles["Title"]
    title.font.size = Pt(23)
    title.font.bold = True
    title.font.color.rgb = RGBColor.from_string("162335")
    title.paragraph_format.space_after = Pt(2)
    subtitle = doc.styles["Subtitle"]
    subtitle.font.size = Pt(12)
    subtitle.font.bold = True
    subtitle.font.italic = False
    subtitle.font.color.rgb = RGBColor.from_string("162335")
    subtitle.paragraph_format.space_after = Pt(4)
    heading = doc.styles["Heading 1"]
    heading.font.size = Pt(11)
    heading.font.bold = True
    heading.font.color.rgb = RGBColor.from_string("162335")
    heading.paragraph_format.space_before = Pt(11)
    heading.paragraph_format.space_after = Pt(2)
    bullets = doc.styles["List Bullet"]
    bullets.font.size = Pt(10.5)
    bullets.paragraph_format.space_after = Pt(2)

    doc.add_paragraph(NAME, "Title")
    doc.add_paragraph(market["title"], "Subtitle")
    contact = doc.add_paragraph(f"{LOCATION} | {PHONE} | ")
    add_link(contact, EMAIL, f"mailto:{EMAIL}")
    links = doc.add_paragraph()
    add_link(links, "hemerickmorie.com", portfolio_url)
    links.add_run(" | ")
    add_link(links, "github.com/mojorick", GITHUB)
    doc.add_paragraph(market["availability"])

    for kind, text in content:
        style = {"heading": "Heading 1", "bullet": "List Bullet"}.get(kind, "Normal")
        paragraph = doc.add_paragraph(text, style)
        if kind in {"role", "meta"}:
            paragraph.paragraph_format.keep_with_next = True
        if kind == "role":
            paragraph.paragraph_format.space_before = Pt(4)
            paragraph.runs[0].bold = True
        if kind == "meta":
            paragraph.runs[0].font.size = Pt(10)
            paragraph.runs[0].font.color.rgb = RGBColor.from_string("414A56")
    doc.save(path)


def main():
    markets = json.loads(MARKETS_FILE.read_text(encoding="utf-8"))
    output = ROOT / "public/cv"
    for code, market in markets.items():
        page_size = letter if code == "us" else A4
        content = resume_content(market)
        filename = f"hemerick-morie-{code}"
        portfolio_url = f"{PORTFOLIO}?lang=en&cv={code}#cv"
        write_pdf(output / f"{filename}.pdf", market, content, page_size, portfolio_url)
        write_docx(output / f"{filename}.docx", market, content, page_size, portfolio_url)


if __name__ == "__main__":
    main()
