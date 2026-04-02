# 第 5 周实验：从数值求根到 AI 代码审查

## 0. 物理引导

本周所有任务都围绕一个核心翻译：

$$
\text{物理条件成立} \iff f(x)=0
$$

你需要把“求根算法”理解为“寻找物理约束成立的状态点”。本周统一使用维恩方程作为核心靶函数：

$$
5e^{-x} + x - 5 = 0,\qquad x^*\approx 4.965114
$$

它对应维恩位移常数，能让你把数值误差直接转化成物理量误差。

---

## 1. 任务结构与分值

| 模块 | 内容 | 分值 |
|---|---|---:|
| Lab1-A | 三种求根算法实现（含 history） | 25 |
| Lab1-B | 收敛性定量分析与可视化 | 20 |
| Lab1-C | AI 代码审查与修复 | 25 |
| Lab2 | 有限深势阱（Bonus） | 30 |

---

## 2. Lab 1（必做 70 分）

### Task A：三算法实现（25 分）

完成以下文件中的 TODO：

- `lab1_core/src/bisection_solver.py`
- `lab1_core/src/newton_solver.py`
- `lab1_core/src/secant_solver.py`

统一返回格式：

```text
(root, n_iter, history)
```

其中 `history` 是每步近似根序列，用于 Task B 的收敛分析。

关键要求：

- 二分法必须检查变号条件 `f(a)*f(b)<0`
- 牛顿法必须处理 `|f'(x)|` 过小和 `nan/inf`
- 割线法必须处理分母接近 0
- 终止判断采用“双条件”：步长 + 残差

### Task B：收敛性定量分析（20 分）

完成文件：

- `lab1_core/src/convergence_analysis.py`

至少完成：

- 三算法误差曲线（建议半对数/双对数图）
- 二分法比值 \(e_{n+1}/e_n\) 逼近 \(1/2\) 的验证
- 牛顿法 \(e_{n+1}/e_n^2\) 逼近常数的验证
- 初值敏感性扫描（牛顿法）

### Task C：AI 代码审查（25 分）

完成文件：

- `lab1_core/src/ai_audit_task.py`

任务要求：

- 复现实验性失败案例（例如 \(f(x)=x^{1/3}\)）
- 对 AI 代码三处风险写 Bug Report
- 实现 `fixed_newton` 修复版本并通过测试
- 对比 AI 版本、修复版本、你自己的 `newton_method`

---

## 3. Lab 2（Bonus 30 分）

### Project：有限深势阱（30 分）

完成：

- `lab2_bonus/src/finite_well_project.py`

这个项目把“求根”直接连接到量子力学中的束缚态能级。

对于宽度为 \(w\)、深度为 \(V_0\) 的一维有限深方势阱，经过无量纲化后，可得到偶宇称束缚态方程

$$
z\tan z = \sqrt{z_0^2-z^2}
$$

其中 \(z\) 对应允许能级，\(z_0\) 控制势阱深度。你要求的不是一个抽象数学根，而是“哪一个能级被体系允许”。

建议你按下面顺序完成：

1. 先作图，观察 \(z\tan z\) 与 \(\sqrt{z_0^2-z^2}\) 的交点位置；
2. 明确安全区间，只在奇点之间求根；
3. 用二分法先求一个稳定的偶宇称根；
4. 回代验证残差，并在报告中解释该根对应的物理含义。

需要特别注意：

- `tan(z)` 在 \(z=\pi/2, 3\pi/2, \dots\) 处发散，不能把整个区间一股脑丢给牛顿法；
- 根的个数与势阱深度有关，势阱越深，可容纳的束缚态越多；
- 数值上“求到一个根”并不够，还要判断它是否落在正确分支、是否对应真实束缚态。

提交与评分说明：

- Lab 2 是 Bonus，不影响 Lab 1 的 CI 是否通过。
- Lab 2 的加分以 `lab2_bonus/tests/test_bonus.py` 的测试结果为准（通过即计入加分）。

---

## 4. 自动测试

```bash
pip install -r requirements.txt
python -m unittest discover -s lab1_core/tests -p "test_*.py" -v
python -m unittest discover -s lab2_bonus/tests -p "test_*.py" -v
```

---

## 5. 提交规范

- 不要修改测试文件与 workflow 文件
- 每个 TODO 对应报告中的“结果 + 误差 + 解释”
- 重点不是“跑出数字”，而是“证明该数字是可信的物理解”
