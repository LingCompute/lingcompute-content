"""Render the series' LaTeX equation cards using Matplotlib mathtext (3.10).

The Markdown img title is the editable LaTeX source. Run this script after
changing it. The shared article build uses the resulting local, editable SVG.
"""
from html.parser import HTMLParser
from io import BytesIO
from pathlib import Path
from xml.etree import ElementTree as ET

import matplotlib as mpl
from matplotlib.font_manager import FontProperties
from matplotlib.mathtext import math_to_image


SERIES = Path(__file__).resolve().parents[3] / "content/photon/03-waveguide-routing"
NS = "http://www.w3.org/2000/svg"


def render(tex, alt, target):
    buffer = BytesIO()
    with mpl.rc_context({"svg.fonttype": "none", "mathtext.fontset": "stix"}):
        math_to_image(f"${tex}$", buffer, prop=FontProperties(size=21), format="svg")
    original = ET.fromstring(buffer.getvalue())
    _, _, width, height = map(float, original.get("viewBox").split())
    # Fixed design width keeps short equations at the same type size as long ones.
    card_width = max(312, width + 8)
    card_height = height + 8
    root = ET.Element("svg", {"xmlns": NS, "width": f"{card_width:g}", "height": f"{card_height:g}",
                              "viewBox": f"0 0 {card_width:g} {card_height:g}"})
    ET.SubElement(root, "title").text = alt
    ET.SubElement(root, "desc").text = tex
    content = ET.SubElement(root, "g", {"transform": f"translate({(card_width-width)/2:g} 4)", "fill": "#12263A"})
    # Mathtext's equation group contains positioned, editable glyphs and fraction rules.
    group = original.find(f".//{{{NS}}}g[@id='text_1']")
    if group is None:
        raise ValueError(f"Missing typeset equation for {target.name}")
    for element in group.iter():
        element.tag = element.tag.removeprefix(f"{{{NS}}}")
        if "style" in element.attrib:
            element.set("style", element.get("style").replace("'STIXGeneral'", "'STIXGeneral', 'Times New Roman', serif"))
    content.extend(group)
    ET.indent(root)
    target.write_text(ET.tostring(root, encoding="unicode") + "\n")


class EquationCards(HTMLParser):
    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "img" and attrs.get("src", "").startswith("figures/eq-"):
            render(attrs["title"], attrs["alt"], SERIES / attrs["src"])


if __name__ == "__main__":
    for manuscript in sorted(SERIES.glob("[0-9]*.md")):
        EquationCards().feed(manuscript.read_text())
