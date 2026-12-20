# 实验四环境与基线

## 环境

| 项目 | 版本 |
|---|---|
| 操作系统 | Windows x64 |
| Python | 3.13.5 |
| PySide6 | 6.11.1 |
| pytest | 9.2.0 |
| pylint | 4.1.4 |
| bandit | 1.9.4 |
| coverage | 7.18.0 |
| WSL | Ubuntu，gcc 13.3.0，Python 3.12.3（模糊测试用） |
| Atheris | 已安装到 WSL 用户目录 |

## 基线

- 测试：`python -m pytest`，89 passed。
- 代码风格：`python -m pylint ledgershare tests tools`，10.00/10。
- 安全扫描：`python -m bandit -r ledgershare`，5 条结果。
  - B608 三条（repositories.py:527、550、626，中等严重度）
  - B101 两条（selftest.py:42、69，低严重度）
- 覆盖率：全项目 54%，其中 `services/settlement_service.py` 94%。
