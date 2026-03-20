import argparse
import json
import os

from docx.shared import Cm, Mm
from docxtpl import DocxTemplate, InlineImage, RichText
from lxml import etree

W_NS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
WP_NS = "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing"


def _postprocess(doc):
    """Fix rendering for both Word and LibreOffice."""
    body = doc.element.body

    # 1. Strip ghost empty runs
    for run in list(body.iter(f"{{{W_NS}}}r")):
        t_els = run.findall(f"{{{W_NS}}}t")
        if run.findall(f".//{{{W_NS}}}drawing"):
            continue
        if t_els and all((t.text is None or t.text == "") for t in t_els):
            run.getparent().remove(run)

    # 2. Zero dist on inline images
    for inline in body.iter(f"{{{WP_NS}}}inline"):
        inline.set("distT", "0")
        inline.set("distB", "0")
        inline.set("distL", "0")
        inline.set("distR", "0")

    # 3. Negative character spacing on icon runs to close the
    #    gap that LibreOffice adds after inline images.
    #    -20 twips pulls the following text ~0.35mm closer.
    #    This is invisible in Word (which doesn't add the gap)
    #    but fixes LibreOffice rendering.
    for run in body.iter(f"{{{W_NS}}}r"):
        if run.findall(f".//{{{W_NS}}}drawing"):
            rPr = run.find(f"{{{W_NS}}}rPr")
            if rPr is None:
                rPr = etree.SubElement(run, f"{{{W_NS}}}rPr")
                run.insert(0, rPr)
            for old in rPr.findall(f"{{{W_NS}}}spacing"):
                rPr.remove(old)
            sp = etree.SubElement(rPr, f"{{{W_NS}}}spacing")
            sp.set(f"{{{W_NS}}}val", "-20")


def render_cv(template_path, data_path, output_path):
    tpl = DocxTemplate(template_path)
    ctx = json.load(open(data_path, encoding="utf-8"))

    # --- Profile image ---
    img_path = ctx.get("profileImage", "")
    if img_path and os.path.isfile(img_path):
        ctx["profileImage"] = InlineImage(tpl, img_path, width=Cm(2.8))
    else:
        ctx["profileImage"] = ""

    # --- Contacts ---
    sep = RichText()
    sep.add("          ", size=18, font="Calibri", color="#FFFFFF")

    contacts_out = []
    for c in ctx.get("contacts", []):
        icon_path = c.get("icon", "")
        if icon_path and os.path.isfile(icon_path):
            icon_h = Mm(c.get("iconHeight", 3))
            icon = InlineImage(tpl, icon_path, height=icon_h)
        else:
            icon = ""

        rt = RichText()
        url = c.get("url", "")
        text = "\u2009" + c["text"]
        if url:
            url_id = tpl.build_url_id(url)
            rt.add(
                text,
                url_id=url_id,
                color="#FFFFFF",
                underline=False,
                size=18,
                font="Calibri",
            )
        else:
            rt.add(text, color="#FFFFFF", size=18, font="Calibri")

        contacts_out.append({"icon": icon, "rt": rt, "sep": sep})

    ctx["contacts"] = contacts_out

    # --- Render + post-process ---
    tpl.render(ctx)
    _postprocess(tpl.docx)
    tpl.save(output_path)
    print(f"Rendered: {output_path}")


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--input", required=True, help="Path to JSON data file")
    p.add_argument("--template", required=True, help="Path to DOCX template")
    p.add_argument("--output", required=True, help="Output DOCX path")
    args = p.parse_args()
    render_cv(args.template, args.input, args.output)
