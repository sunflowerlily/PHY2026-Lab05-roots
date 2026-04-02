def bisection_method(f, a: float, b: float, tol: float = 1e-10, max_iter: int = 200):
    """
    二分法求根。

    参数:
        f: 目标函数 f(x)
        a (float): 左端点
        b (float): 右端点
        tol (float): 收敛阈值
        max_iter (int): 最大迭代次数

    返回:
        tuple: (root, n_iter, history)
    """
    # TODO 1a: 检查变号条件 f(a)*f(b) < 0，不满足则 raise ValueError
    # TODO 1b: 迭代过程中记录每一步中点到 history
    # TODO 1c: 采用双重收敛判断：|b-a| < tol 且 |f(c)| < tol
    # TODO 1d: 返回 (root, n_iter, history)
    raise NotImplementedError("请完成 TODO 1: bisection_method")
