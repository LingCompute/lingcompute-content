"""Optional authoring helpers. Article builds consume only the resulting SVG/PNG."""
from io import BytesIO
from pathlib import Path
from tempfile import TemporaryDirectory
from xml.etree import ElementTree as ET

import matplotlib as mpl
from matplotlib.figure import Figure
from matplotlib.patches import Rectangle
from matplotlib.text import Text
import numpy as np

from . import svg
from .banner import ttf

INK = "#12263A"
BLUE = "#0B4C9C"
ORANGE = "#AD4C0B"


def index_color(index, low, high):
    """Map one real refractive index onto a shared light-to-dark blue scale."""
    if not np.isfinite([low, index, high]).all() or not low <= index <= high or low >= high:
        raise ValueError("Expected a finite index inside a nonempty range")
    return mpl.colors.to_hex(mpl.colormaps["Blues"](0.12 + 0.78 * (index - low) / (high - low)))


def panels(count=1, *, columns=1, height=2.7, sharex=False, sharey=False):
    """Return a mobile-width figure and a flat array of axes, ordered by row."""
    if count < 1 or columns < 1 or count % columns:
        raise ValueError("Provide a whole number of equal-length rows")
    rows = count // columns
    fig = Figure(figsize=(6.4, rows * height), layout="constrained", facecolor="white")
    axes = fig.subplots(rows, columns, squeeze=False, sharex=sharex, sharey=sharey).flat
    return fig, list(axes)


def dimension(ax, start, end, label, *, offset=0, pad=6, horizontal=False):
    """Dimension in data coordinates. Offset is along the left normal, pad in points."""
    a, b = np.asarray(start, float), np.asarray(end, float)
    dx, dy = b - a
    length = np.hypot(dx, dy)
    if not np.isfinite([*a, *b, offset]).all() or not length:
        raise ValueError("Dimension needs two distinct finite points")
    normal = np.array([-dy, dx]) / length
    shift = normal * offset
    if offset:
        for point in (a, b):
            ax.plot(*np.stack([point, point + shift]).T, color="#60788E", lw=0.9)
    ax.annotate("", xy=b + shift, xytext=a + shift,
                arrowprops=dict(arrowstyle="<->", shrinkA=0, shrinkB=0, color=INK, lw=1.4))
    return ax.annotate(label, (a + b) / 2 + shift, xytext=normal * pad,
                       textcoords="offset points", rotation=0 if horizontal else np.degrees(np.arctan2(dy, dx)),
                       ha="center", va="center" if horizontal else ("bottom" if pad >= 0 else "top"),
                       rotation_mode="anchor",
                       fontsize=15, color=INK)


def zoom(ax, bounds, *, overview=None):
    """Crop a detail panel and optionally mark the identical region on an overview."""
    left, right, bottom, top = bounds
    if not np.isfinite(bounds).all() or not (left < right and bottom < top):
        raise ValueError("Expected xmin < xmax and ymin < ymax")
    if overview is not None:
        overview.add_patch(Rectangle((left, bottom), right-left, top-bottom, fill=False,
                                     edgecolor=ORANGE, lw=1.8, linestyle="--", zorder=6))
    ax.set(xlim=(left, right), ylim=(bottom, top))
    ax.set_aspect("equal")


def field_panel(ax, x, y, values, *, norm, outlines=(), bounds=None, cmap="jet"):
    """Plot real values[x, y] at monitor coordinates. Pass outlines from this slice."""
    x, y, values = map(np.asarray, (x, y, values))
    for coords in (x, y):
        if (coords.ndim != 1 or coords.size < 2 or not np.isfinite(coords).all()
                or not np.all(coords[1:] > coords[:-1])):
            raise ValueError("Expected strictly increasing physical coordinates")
    if values.shape != (x.size, y.size) or np.iscomplexobj(values) or not np.isfinite(values).all():
        raise ValueError("Expected finite real field values indexed by (x, y)")
    if not norm.scaled() or not np.isfinite([norm.vmin, norm.vmax]).all() or norm.vmin >= norm.vmax:
        raise ValueError("Set the common normalization limits explicitly")
    mesh = ax.pcolormesh(x, y, values.T, shading="nearest", norm=norm, cmap=cmap, rasterized=True)
    for outline in outlines:
        points = np.asarray(outline)
        if points.ndim != 2 or points.shape[1] != 2 or not np.isfinite(points).all():
            raise ValueError("Each outline must contain finite (x, y) pairs")
        ax.plot(*points.T, color="white", lw=1, zorder=3)
    zoom(ax, bounds if bounds is not None else (x[0], x[-1], y[0], y[-1]))
    return mesh


def curves(ax, x, series, *, xlabel, ylabel):
    """Draw named spectra on a common axis, preserving sample order."""
    colors = [BLUE, ORANGE, "#007568", "#704899"]
    styles = ["-", "--", "-.", ":"]
    if not 1 <= len(series) <= len(styles):
        raise ValueError("Use one to four curves per panel")
    for (name, values), color, style in zip(series.items(), colors, styles):
        ax.plot(x, values, color=color, ls=style, lw=2.6, label=name)
    ax.spines[["right", "top"]].set_visible(False)
    ax.tick_params(labelsize=14, colors=INK)
    ax.set_xlabel(xlabel, fontsize=15, color=INK)
    ax.set_ylabel(ylabel, fontsize=15, color=INK)
    ax.grid(axis="y", color="#D8E3EE")
    ax.legend(loc="lower left", bbox_to_anchor=(0, 1), borderaxespad=0,
              ncols=min(len(series), 2), frameon=False, fontsize=14)


def _editable_svg(buffer):
    """Convert only our Matplotlib output, retaining text, paths and local references."""
    root = ET.fromstring(buffer.getvalue())
    ns = {"s": svg.NAMESPACE}
    root.attrib.pop("version", None)
    for parent in root.iter():
        for child in list(parent):
            if child.tag == f"{{{svg.NAMESPACE}}}metadata":
                parent.remove(child)
            elif child.tag == f"{{{svg.NAMESPACE}}}style":
                if "".join(child.itertext()).replace(" ", "") != "*{stroke-linejoin:round;stroke-linecap:butt}":
                    raise ValueError("Unexpected Matplotlib stylesheet")
                root.attrib.update({"stroke-linejoin": "round", "stroke-linecap": "butt"})
                parent.remove(child)
    for text in root.findall(".//s:text", ns):
        text.set("font-family", "MiSans, sans-serif")
        text.set("font-weight", "400")
        style = text.attrib.pop("style", "")
        for rule in style.split(";"):
            prop, _, value = rule.partition(":")
            if prop.strip() and prop.strip() != "font-family":
                text.set(prop.strip(), value.strip())
    for element in root.iter():
        element.tag = element.tag.removeprefix("{" + svg.NAMESPACE + "}")
        href = element.attrib.pop("{http://www.w3.org/1999/xlink}href", None)
        if href is not None:
            element.set("href", href)
    root.set("xmlns", svg.NAMESPACE)
    return ET.tostring(root, encoding="utf-8")


def save(fig, path):
    """Use verified local MiSans faces. Reject raster payloads in editable SVGs."""
    path = Path(path)
    if path.suffix not in {".png", ".svg"}:
        raise ValueError("Choose .svg for diagrams/curves or .png for field maps")
    for text in fig.findobj(Text):
        weight = text.get_fontweight()
        face = ("Semibold" if weight in ("semibold", "bold", 600, 700) else
                "Medium" if weight in ("medium", 500) else "Regular")
        props = text.get_fontproperties().copy()
        props.set_file(str(ttf(face)))
        props.set_weight({"Semibold": "semibold", "Medium": "medium", "Regular": "normal"}[face])
        text.set_fontproperties(props)
        text.set_parse_math(False)
    buffer = BytesIO()
    with mpl.rc_context({"svg.fonttype": "none", "svg.hashsalt": "lingcompute"}):
        fig.savefig(buffer, format=path.suffix[1:], bbox_inches="tight", dpi=210)
    data = buffer.getvalue()
    if path.suffix == ".svg":
        data = _editable_svg(buffer)
        with TemporaryDirectory() as tmp:
            candidate = Path(tmp) / path.name
            candidate.write_bytes(data)
            svg.image(candidate, path.stem, 0)
    path.write_bytes(data)
