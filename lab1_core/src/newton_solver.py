def newton_method(
    f,
    df,
    x0: float,
    tol: float = 1e-10,
    max_iter: int = 50,
    derivative_tol: float = 1e-14,
):
    """
    牛顿-拉夫逊法求根。

    参数:
        f: 目标函数 f(x)
        df: 导函数 f'(x)
        x0 (float): 初值
        tol (float): 收敛阈值
        max_iter (int): 最大迭代次数
        derivative_tol (float): 导数过小阈值

    返回:
        tuple: (root, n_iter, history)
    """
    # TODO 2a: 初始化 history = [x0]
    # TODO 2b: 每步计算 fx, dfx；若 abs(dfx) < derivative_tol 则 raise ValueError
    # TODO 2c: 计算 x_new 后检查 np.isfinite(x_new)
    # TODO 2d: 双重终止条件：|x_new-x| < tol 且 |f(x_new)| < tol
    # TODO 2e: 返回 (root, n_iter, history)
    raise NotImplementedError("请完成 TODO 2: newton_method")
