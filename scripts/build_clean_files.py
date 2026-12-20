#!/usr/bin/env python3
"""Build a basic DOCX and selectable-text PDF from approved Markdown-like text."""
import argparse,re
from pathlib import Path

def parse_blocks(text):
    blocks=[]
    for line in text.splitlines():
        s=line.strip()
        if not s: blocks.append(("blank","")); continue
        if s.startswith("# "): blocks.append(("h1",s[2:]))
        elif s.startswith("## "): blocks.append(("h2",s[3:]))
        elif s.startswith("### "): blocks.append(("h3",s[4:]))
        elif re.match(r"^[-*]\s+",s): blocks.append(("bullet",re.sub(r"^[-*]\s+","",s)))
        elif re.match(r"^\d+[.)]\s+",s): blocks.append(("number",re.sub(r"^\d+[.)]\s+","",s)))
        else: blocks.append(("p",s))
    return blocks

def main():
    ap=argparse.ArgumentParser(description=__doc__); ap.add_argument("--input",required=True); ap.add_argument("--out-dir",default="build"); ap.add_argument("--basename",default="application"); a=ap.parse_args()
    src=Path(a.input).read_text(encoding="utf-8"); out=Path(a.out_dir); out.mkdir(parents=True,exist_ok=True); blocks=parse_blocks(src)
    try:
        from docx import Document
        from docx.shared import Inches,Pt
        doc=Document(); sec=doc.sections[0]; sec.top_margin=Inches(.65); sec.bottom_margin=Inches(.65); sec.left_margin=Inches(.75); sec.right_margin=Inches(.75)
        styles=doc.styles
        styles["Normal"].font.name="Aptos"; styles["Normal"].font.size=Pt(10.5)
        for kind,txt in blocks:
            if kind=="blank": continue
            if kind=="h1": doc.add_heading(txt,level=1)
            elif kind=="h2": doc.add_heading(txt,level=2)
            elif kind=="h3": doc.add_heading(txt,level=3)
            elif kind=="bullet": doc.add_paragraph(txt,style="List Bullet")
            elif kind=="number": doc.add_paragraph(txt,style="List Number")
            else: doc.add_paragraph(txt)
        docx_path=out/f"{a.basename}.docx"; doc.save(docx_path)
    except ImportError:
        docx_path=None
    try:
        from reportlab.lib.pagesizes import A4
        from reportlab.lib.styles import getSampleStyleSheet,ParagraphStyle
        from reportlab.lib.units import mm
        from reportlab.platypus import SimpleDocTemplate,Paragraph,Spacer,ListFlowable,ListItem
        from xml.sax.saxutils import escape
        pdf_path=out/f"{a.basename}.pdf"; styles=getSampleStyleSheet()
        styles.add(ParagraphStyle(name="BodyCustom",parent=styles["BodyText"],fontName="Helvetica",fontSize=9.5,leading=13,spaceAfter=5))
        story=[]
        for kind,txt in blocks:
            if kind=="blank": story.append(Spacer(1,3)); continue
            safe=escape(txt).replace("&lt;","&amp;lt;")
            if kind=="h1": story.append(Paragraph(safe,styles["Title"]))
            elif kind=="h2": story.append(Paragraph(safe,styles["Heading2"]))
            elif kind=="h3": story.append(Paragraph(safe,styles["Heading3"]))
            elif kind in ("bullet","number"): story.append(Paragraph(("• " if kind=="bullet" else "- ")+safe,styles["BodyCustom"]))
            else: story.append(Paragraph(safe,styles["BodyCustom"]))
        SimpleDocTemplate(str(pdf_path),pagesize=A4,rightMargin=18*mm,leftMargin=18*mm,topMargin=16*mm,bottomMargin=16*mm).build(story)
    except ImportError:
        pdf_path=None
    print("Created:")
    if docx_path: print(docx_path)
    else: print("DOCX skipped (install python-docx).")
    if pdf_path: print(pdf_path)
    else: print("PDF skipped (install reportlab).")
if __name__=="__main__": main()
