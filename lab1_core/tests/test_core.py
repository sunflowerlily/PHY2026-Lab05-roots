import math
import os
import sys
import unittest


sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "../src")))

from bisection_solver import bisection_method
from convergence_analysis import (
    estimate_bisection_ratio,
    estimate_newton_quadratic_constant,
    theoretical_newton_constant,
)
from newton_solver import newton_method
from physics_projects import WIEN_ROOT_REFERENCE, wien_displacement_equation
from secant_solver import secant_method


class TestWeek05RootMethods(unittest.TestCase):
    def test_二分法_维恩方程_points_20(self):
        try:
            root, n_iter, history = bisection_method(wien_displacement_equation, 1.0, 8.0, tol=1e-10, max_iter=300)
        except NotImplementedError as exc:
            self.fail(f"TODO 1 未完成: {exc}")
        self.assertTrue(isinstance(n_iter, int))
        self.assertTrue(isinstance(history, list))
        self.assertGreaterEqual(len(history), 1)
        self.assertAlmostEqual(root, WIEN_ROOT_REFERENCE, places=6)
        self.assertLess(abs(wien_displacement_equation(root)), 1e-9)

    def test_牛顿法_cosx减x_points_15(self):
        f = lambda x: math.cos(x) - x
        df = lambda x: -math.sin(x) - 1.0
        try:
            root, n_iter, history = newton_method(f, df, x0=0.5, tol=1e-12, max_iter=50)
        except NotImplementedError as exc:
            self.fail(f"TODO 2 未完成: {exc}")
        self.assertTrue(isinstance(n_iter, int))
        self.assertTrue(isinstance(history, list))
        self.assertGreaterEqual(len(history), 2)
        self.assertAlmostEqual(root, 0.7390851332151607, places=8)
        self.assertLess(abs(f(root)), 1e-10)

    def test_割线法_sinx减exp负x_points_15(self):
        f = lambda x: math.sin(x) - math.exp(-x)
        try:
            root, n_iter, history = secant_method(f, x0=0.0, x1=1.0, tol=1e-12, max_iter=80)
        except NotImplementedError as exc:
            self.fail(f"TODO 3 未完成: {exc}")
        self.assertTrue(isinstance(n_iter, int))
        self.assertTrue(isinstance(history, list))
        self.assertGreaterEqual(len(history), 2)
        self.assertAlmostEqual(root, 0.588532743981861, places=8)
        self.assertLess(abs(f(root)), 1e-10)

    def test_牛顿法_导数过小触发异常_points_10(self):
        f = lambda x: x**3
        df = lambda x: 3.0 * x**2
        with self.assertRaises(ValueError):
            newton_method(f, df, x0=0.0, tol=1e-12, max_iter=10)

    def test_收敛性比值函数_points_10(self):
        try:
            ratios_bi = estimate_bisection_ratio([0.5, 0.25, 0.125, 0.0625])
            ratios_newton = estimate_newton_quadratic_constant([1e-1, 1e-2, 1e-4, 1e-8])
        except NotImplementedError as exc:
            self.fail(f"Task B TODO 未完成: {exc}")
        self.assertTrue(len(ratios_bi) > 0)
        self.assertTrue(len(ratios_newton) > 0)

    def test_牛顿法理论常数_可计算_points_10(self):
        c = theoretical_newton_constant()
        self.assertTrue(c > 0.0)
        self.assertTrue(math.isfinite(c))


if __name__ == "__main__":
    unittest.main()
