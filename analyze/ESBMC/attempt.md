# ESBMC 尝试记录

工具：ESBMC 8.9.0（Windows x64，位于仓库外 `实验工具/esbmc`）。

## 1. 简单 Python 程序

运行 `smoke_test.py`，断言 `add(1, 2) == 3` 被证明成立，结果为 `VERIFICATION SUCCESSFUL`。

## 2. 项目 Python 模块

先设置 `PYTHONPATH` 指向 `code/`，再验证项目模块。

- `validation_probe.py`：ESBMC 解析到 `ledgershare/money.py` 后报错：
  `Decimal() with non-constant arguments is not supported`。
- `state_machine_probe.py`：ESBMC 处理枚举时报告：
  `Variable 'C@RecordStatus' is not defined in function 'label'`。

项目的金额计算依赖 `decimal.Decimal`，权限与状态机依赖 `enum.Enum`，当前 ESBMC 的 Python 前端无法完整转换这些实现。因此按实验要求，改用静态分析工具 Bandit 作为第三种分析工具。Bandit 的结果见 `analyze/Bandit`。
