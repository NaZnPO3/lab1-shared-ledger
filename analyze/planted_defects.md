# 分析阶段植入的缺陷与检测结果

分析使用的缺陷版本包含以下 4 个主动植入的缺陷。

| 编号 | CWE | 缺陷 | 位置 | 说明 |
|---|---|---|---|---|
| D1 | CWE-476 | 空值解引用 | `ledgershare/domain/validation.py:115-116` | 去掉分类存在性判断，分类 ID 不存在时对 `None` 访问 `applies_to` |
| D2 | CWE-404 | 文件资源未释放 | `ledgershare/ui/helpers.py:57-58` | 用 `open()` 打开日志文件后未关闭 |
| D3 | CWE-78 | 命令注入 | `build.py:89` | `subprocess.call(..., shell=True)` 让 shell 解释参数 |
| D4 | CWE-259 | 硬编码密码 | `ledgershare/services/auth_service.py:23,90-91` | 增加明文主口令，并在登录时绕过密码散列校验 |

检测结果：

| 缺陷 | Pylint | Bandit | DeepSeek |
|---|---|---|---|
| D1 | 未报告 | 未报告 | 报告，真实缺陷 |
| D2 | 报告 R1732 | 未报告 | 报告，真实缺陷 |
| D3 | 未报告 | 报告 B602 | 报告，真实缺陷 |
| D4 | 未报告 | 报告 B105 | 报告，真实缺陷 |

项目原有问题（未植入）的对应情况：

| 问题 | Pylint | Bandit | DeepSeek |
|---|---|---|---|
| `selftest.py` 使用 assert（CWE-703） | 未报告 | 报告 B101 | 未纳入本轮提示词 |
| `repositories.py` SQL 拼接（CWE-89） | 未报告 | 报告 B608，复核为误报 | 报告，复核为误报 |
