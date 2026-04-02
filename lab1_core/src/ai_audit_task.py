import math
import numpy as np


def ai_generated_newton(f, fder, x0, tol=1e-8, max_iter=100):
    x = x0
    for i in range(max_iter):
        step = f(x) / fder(x)
        x = x - step
        if abs(step) < tol:
            return x, i + 1
    return x, max_iter


def cbrt_case_function(x):
    return np.cbrt(x)


def cbrt_case_derivative(x):
    if x == 0.0:
        return np.inf
    return 1.0 / (3.0 * np.cbrt(x * x))


def fixed_newton(f, fder, x0, tol=1e-8, max_iter=50, derivative_tol=1e-14):
    # TODO C3:
    # 1) 检查导数过小时抛出 ValueError
    # 2) 同时检查步长与残差
    # 3) 返回 (root, n_iter, converged)
    raise NotImplementedError("请完成 TODO C3: fixed_newton")


def compare_three_versions(f, fder, x0):
    # TODO C4:
    # 返回 ai_generated_newton / fixed_newton / 你自己的 newton_method 的结果对比
    raise NotImplementedError("请完成 TODO C4: compare_three_versions")


def run_classic_failure_case():
    # TODO C1:
    # 用 f(x)=x^(1/3), x0=1.0 复现失败案例并记录结果
    raise NotImplementedError("请完成 TODO C1: run_classic_failure_case")

