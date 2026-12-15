"""Generate editable equation SVGs from article Markdown with Mathtext."""
import argparse
import re
from html.parser import HTMLParser
from io import BytesIO
from pathlib import Path
from xml.etree import ElementTree as ET

import matplotlib as mpl
from matplotlib.font_manager import FontProperties
from matplotlib.mathtext import math_to_image


NS = "http://www.w3.org/2000/svg"


def render(tex, alt):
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
        raise ValueError(f"Missing typeset equation for {tex!r}")
    for element in group.iter():
        element.tag = element.tag.removeprefix(f"{{{NS}}}")
        if "style" in element.attrib:
            element.set("style", element.get("style").replace("'STIXGeneral'", "'STIXGeneral', 'Times New Roman', serif"))
    content.extend(group)
    ET.indent(root)
    return ET.tostring(root, encoding="unicode") + "\n"


class EquationCards(HTMLParser):
    def __init__(self):
        super().__init__()
        self.cards = {}

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        src = attrs.get("src") or ""
        if tag != "img" or not src.startswith("figures/eq-"):
            return
        if not re.fullmatch(r"figures/eq-[\w.-]+\.svg", src):
            raise ValueError(f"Invalid equation path: {src}")
        pair = (attrs.get("title"), attrs.get("alt"))
        if not all(value and value.strip() for value in pair):
            raise ValueError(f"Missing LaTeX title or alt: {src}")
        if self.cards.setdefault(src, pair) != pair:
            raise ValueError(f"Different equations share {src}")


def generate(source, check=False):
    """Render one manuscript or a series. Check mode never modifies the series."""
    parser = EquationCards()
    manuscripts = sorted(source.glob("[0-9]*.md")) if source.is_dir() else [source]
    for path in manuscripts:
        parser.feed(path.read_text(encoding="utf-8"))
        parser.close()
        parser.reset()
    if not parser.cards:
        raise ValueError(f"No equation cards in {source}")
    directory = source if source.is_dir() else source.parent
    figures = directory / "figures"
    if figures.is_symlink():
        raise ValueError(f"Expected a local figures directory: {figures}")
    changes = {}
    for src, pair in parser.cards.items():
        target = directory / src
        if target.is_symlink():
            raise ValueError(f"Unexpected symlink: {target}")
        data = render(*pair).encode("utf-8")
        if not target.exists() or target.read_bytes() != data:
            changes[target] = data
    if check and changes:
        raise ValueError("Missing or outdated equations: " + ", ".join(map(str, changes)))
    if changes:
        figures.mkdir(exist_ok=True)
        for target, data in changes.items():
            target.write_bytes(data)
    print(f"{len(parser.cards)} equations, {len(changes)} updated")


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("source", type=Path, help="Article Markdown or series directory")
    cli.add_argument("--check", action="store_true")
    args = cli.parse_args()
    generate(args.source, args.check)
