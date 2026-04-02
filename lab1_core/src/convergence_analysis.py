import numpy as np

from bisection_solver import bisection_method
from newton_solver import newton_method
from physics_projects import WIEN_ROOT_REFERENCE, wien_displacement_derivative, wien_displacement_equation
from secant_solver import secant_method


def compute_error_history(history, x_star: float = WIEN_ROOT_REFERENCE):
    # TODO B1: 计算每步误差 e_n = |x_n - x_star|
    raise NotImplementedError("请完成 TODO B1: compute_error_history")


def run_three_methods_on_wien():
    # TODO B1:
    # 1) 调用三种算法求维恩方程根
    # 2) 收集三个 history
    # 3) 返回字典，键为 bisection/newton/secant
    raise NotImplementedError("请完成 TODO B1: run_three_methods_on_wien")


def estimate_bisection_ratio(error_history):
    # TODO B2: 计算后期比值序列 e_{n+1}/e_n
    raise NotImplementedError("请完成 TODO B2: estimate_bisection_ratio")


def estimate_newton_quadratic_constant(error_history):
    # TODO B2: 计算后期比值序列 e_{n+1}/e_n^2
    raise NotImplementedError("请完成 TODO B2: estimate_newton_quadratic_constant")


def theoretical_newton_constant(x_star: float = WIEN_ROOT_REFERENCE):
    f1 = wien_displacement_derivative(x_star)
    f2 = -5.0 * np.exp(-x_star)
    return abs(f2 / (2.0 * f1))


def scan_newton_initial_guesses(x_min: float = 0.5, x_max: float = 8.0, n: int = 50):
    # TODO B3:
    # 1) 对 n 个初值运行牛顿法
    # 2) 记录每个初值是否收敛、收敛根、迭代步数
    # 3) 返回结构化结果（例如 list[dict]）
    raise NotImplementedError("请完成 TODO B3: scan_newton_initial_guesses")


def generate_convergence_figures():
    # TODO B1/B3: 生成收敛曲线图和初值敏感性图
    raise NotImplementedError("请完成 TODO B1/B3: generate_convergence_figures")

