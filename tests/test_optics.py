import importlib.util
from pathlib import Path
import tempfile
import unittest
from xml.etree import ElementTree as ET

from tools import svg
from tools.fonts import CACHE, WEIGHTS

HAS_PLOTTING = importlib.util.find_spec("matplotlib") is not None
HAS_FONTS = all((CACHE / f"MiSans-{name}.woff2").is_file() for name in WEIGHTS)
if HAS_PLOTTING:
    import numpy as np
    from matplotlib.colors import Normalize, to_rgb
    from tools import figure_style as draw
    from tools.render_equations import generate


@unittest.skipUnless(HAS_PLOTTING, "Install requirements-optics.txt for authoring tests")
class EquationTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.series = Path(tmp.name)
        self.article = self.series / "01-example.md"
        self.source = r'<p class="eq"><img src="figures/eq-loss.svg" alt="功率比" title="\frac{P_1}{P_0}"></p>'
        self.article.write_text(self.source)

    def test_round_trip_and_stale_card(self):
        target = self.series / "figures/eq-loss.svg"
        with self.assertRaises(ValueError):
            generate(self.article, check=True)
        self.assertFalse(target.exists())
        generate(self.series)
        generate(self.article, check=True)
        original = target.read_bytes()
        rendered = ET.fromstring(svg.image(target, "功率比", 1))
        self.assertEqual(rendered.find("{*}desc").text, r"\frac{P_1}{P_0}")
        self.assertIsNotNone(rendered.find(".//{*}tspan"))
        self.article.write_text(self.source.replace("P_1", "P_2"))
        with self.assertRaises(ValueError):
            generate(self.series, check=True)
        self.assertEqual(target.read_bytes(), original)

    def test_reject_conflicting_cards_and_paths_before_writing(self):
        second = self.series / "02-example.md"
        for bad in (self.source.replace("P_1", "P_2"), self.source.replace("eq-loss", "eq-x/../../outside"),
                    self.source.replace('alt="功率比"', 'alt=""')):
            second.write_text(bad)
            with self.assertRaises(ValueError):
                generate(self.series)
            self.assertFalse((self.series / "figures").exists())


@unittest.skipUnless(HAS_PLOTTING, "Install requirements-optics.txt for authoring tests")
class OpticsFigureTests(unittest.TestCase):
    def test_index_lightness(self):
        colors = [to_rgb(draw.index_color(n, 1, 3.45)) for n in (1, 2.567, 3.018, 3.131, 3.45)]
        self.assertTrue(np.all(np.diff(np.mean(colors, axis=1)) < 0))
        with self.assertRaises(ValueError):
            draw.index_color(4, 1, 3.45)

    def test_nonuniform_field_and_overlay(self):
        _, (a, b) = draw.panels(2)
        norm = Normalize(0, 8)
        x, y = [0, 1, 4], [2, 5]
        values = np.arange(6).reshape(3, 2)
        for ax in (a, b):
            mesh = draw.field_panel(ax, x, y, values, norm=norm, bounds=(0, 3, 2, 4),
                                    outlines=[[(1, 2), (1, 4)]])
            self.assertIs(mesh.norm, norm)
            self.assertEqual(mesh.cmap.name, "jet")
            np.testing.assert_array_equal(mesh.get_array(), values.T)
            np.testing.assert_allclose(mesh.get_coordinates()[0, :, 0], [-.5, .5, 2.5, 5.5])
            np.testing.assert_array_equal(ax.lines[0].get_xdata(), [1, 1])
            self.assertEqual(ax.get_xlim(), (0, 3))
            self.assertEqual(ax.get_aspect(), 1)

    def test_ambiguous_field_data_fails(self):
        _, (ax,) = draw.panels()
        for x, field in (([0, 1], np.ones((3, 2))), ([1, 1], np.ones((2, 3))),
                         ([0, 1], np.ones((2, 3), complex)), ([0, 1], np.full((2, 3), np.nan))):
            with self.assertRaises(ValueError):
                draw.field_panel(ax, x, [0, 1, 2], field, norm=Normalize(0, 1))

    def test_overview_and_inset(self):
        _, (overview, detail) = draw.panels(2, columns=2)
        draw.zoom(detail, (2, 5, -1, 1), overview=overview)
        self.assertEqual(overview.patches[0].get_bbox().bounds, (2, -1, 3, 2))
        self.assertEqual(detail.get_xlim(), (2, 5))
        label = draw.dimension(detail, (2, 0), (5, 0), "3 μm", offset=.5)
        np.testing.assert_allclose(label.xy, (3.5, .5))

    @unittest.skipUnless(HAS_FONTS, "Run python tools/fonts.py to test figure export")
    def test_vector_labels_and_raster_boundary(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "plot.svg"
            fig, (ax,) = draw.panels()
            draw.curves(ax, [1, 2], {"甲": [1, 2], "乙": [2, 1]}, xlabel="波长", ylabel="损耗")
            self.assertNotEqual(ax.lines[0].get_linestyle(), ax.lines[1].get_linestyle())
            ax.text(1, 1, "强调", weight=600)
            draw.save(fig, path)
            raw = path.read_bytes()
            labels = {node.text: node for node in ET.fromstring(raw).iterfind(".//{*}text")}
            self.assertEqual(labels["强调"].get("font-weight"), "600")
            self.assertIn("MiSans", labels["波长"].get("font-family"))
            fig, (ax,) = draw.panels()
            draw.field_panel(ax, [0, 1], [0, 1], np.eye(2), norm=Normalize(0, 1))
            with self.assertRaises(ValueError):
                draw.save(fig, path)
            self.assertEqual(path.read_bytes(), raw)
            draw.save(fig, path.with_suffix(".png"))
            self.assertTrue(path.with_suffix(".png").read_bytes().startswith(b"\x89PNG"))
