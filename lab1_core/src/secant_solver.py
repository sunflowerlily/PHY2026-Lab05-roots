def secant_method(f, x0: float, x1: float, tol: float = 1e-10, max_iter: int = 80):
    """
    割线法求根。

    参数:
        f: 目标函数 f(x)
        x0 (float): 初值 1
        x1 (float): 初值 2
        tol (float): 收敛阈值
        max_iter (int): 最大迭代次数

    返回:
        tuple: (root, n_iter, history)
    """
    # TODO 3a: 初始化 history = [x0, x1]
    # TODO 3b: 按割线更新公式迭代并记录 history
    # TODO 3c: 分母 |f(x1)-f(x0)| 过小则 raise ValueError
    # TODO 3d: 双重终止条件：|x_new-x1| < tol 且 |f(x_new)| < tol
    # TODO 3e: 返回 (root, n_iter, history)
    raise NotImplementedError("请完成 TODO 3: secant_method")
