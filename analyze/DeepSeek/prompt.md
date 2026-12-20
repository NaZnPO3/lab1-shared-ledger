# 大模型分析提示词

模型：DeepSeek

输入：项目技术栈与以下关键模块的源码。

- `ledgershare/domain/validation.py`
- `ledgershare/data/repositories.py`
- `ledgershare/services/auth_service.py`
- `ledgershare/ui/helpers.py`
- `build.py`

```text
你是一名代码分析助手。项目是 Python 3.13 + PySide6 + SQLite 的多人共享记账桌面程序。
请审查上述模块，找出可能导致安全性、可靠性、资源管理、空值解引用、命令注入、
硬编码凭据等问题的缺陷。

要求：
1. 每条给出 CWE、缺陷名称、文件、行号、相关代码和判断理由。
2. 只报告能从代码中定位的问题，不要修改代码。
3. 对不确定的问题标注置信度。
```
