import importlib.util
import unittest
from pathlib import Path

spec=importlib.util.spec_from_file_location("figure6_raster",Path(__file__).resolve().parents[1]/"tools"/"figure6_raster.py")
m=importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)

class RasterTests(unittest.TestCase):
    def test_axis(self):
        self.assertAlmostEqual(m.calibrate(200,200,100),0)
        self.assertAlmostEqual(m.calibrate(100,200,100),1)
    def test_sensitivity_contains_nominal(self):
        for panel in m.read_means().values():
            for row in panel["manual_bar_estimates"]:
                for k in ("control","cko"):
                    lower,upper=row[k+"_coordinate_bounds"]
                    self.assertLess(lower,row[k])
                    self.assertGreater(upper,row[k])
    def test_6month_nonoverlap_under_coordinate_perturbation(self):
        for panel in m.read_means().values():
            row=panel["manual_bar_estimates"][2]
            self.assertLess(row["cko_coordinate_bounds"][1],row["control_coordinate_bounds"][0])
    def test_1_to_2_increase_cko(self):
        for panel in m.read_means().values():
            a,b,c=panel["manual_bar_estimates"]
            self.assertLess(a["cko_coordinate_bounds"][1],b["cko_coordinate_bounds"][0])
