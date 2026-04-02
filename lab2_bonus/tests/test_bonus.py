import os
import sys
import unittest


sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "../src")))
from finite_well_project import finite_well_even_equation, solve_finite_well_even_root


class TestWeek05Bonus(unittest.TestCase):
    def test_有限深势阱_偶宇称求根_points_30(self):
        try:
            root, n_iter = solve_finite_well_even_root(z0=2.0)
        except NotImplementedError as exc:
            self.fail(f"Project A TODO 未完成: {exc}")
        self.assertTrue(0.5 < root < 1.5)
        self.assertTrue(isinstance(n_iter, int))
        self.assertLess(abs(finite_well_even_equation(root, z0=2.0)), 1e-8)


if __name__ == "__main__":
    unittest.main()
