import math
import os
import sys
import unittest


sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "../src")))

from ai_audit_task import fixed_newton


class TestAIAuditTask(unittest.TestCase):
    def test_fixed_newton_cosx_minus_x_points_15(self):
        f = lambda x: math.cos(x) - x
        df = lambda x: -math.sin(x) - 1.0
        try:
            root, n_iter, converged = fixed_newton(f, df, x0=0.7, tol=1e-12, max_iter=60)
        except NotImplementedError as exc:
            self.fail(f"TODO C3 未完成: {exc}")
        self.assertTrue(converged)
        self.assertTrue(isinstance(n_iter, int))
        self.assertAlmostEqual(root, 0.7390851332151607, places=8)
        self.assertLess(abs(f(root)), 1e-10)

    def test_fixed_newton_small_derivative_raises_points_10(self):
        f = lambda x: x**3
        df = lambda x: 3.0 * x**2
        with self.assertRaises(ValueError):
            fixed_newton(f, df, x0=0.0, tol=1e-12, max_iter=20)


if __name__ == "__main__":
    unittest.main()

