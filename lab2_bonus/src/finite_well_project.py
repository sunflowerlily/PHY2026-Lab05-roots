import math
import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "../../lab1_core/src")))
from bisection_solver import bisection_method


def finite_well_even_equation(z: float, z0: float = 2.0) -> float:
    if z <= 0.0 or z >= min(z0, 0.5 * math.pi):
        raise ValueError("z 必须位于 (0, min(z0, pi/2)) 区间")
    return z * math.tan(z) - math.sqrt(z0**2 - z**2)


def solve_finite_well_even_root(z0: float = 2.0):
    """
    有限深势阱偶宇称束缚态方程求根。

    返回:
        tuple: (root, n_iter)
    """
    # TODO Project A:
    # 1) 在 (1e-6, min(z0, pi/2)-1e-6) 上调用 bisection_method
    # 2) 注意 bisection_method 返回 (root, n_iter, history)
    # 3) 返回 (root, n_iter)
    raise NotImplementedError("请完成 Project A: solve_finite_well_even_root")
