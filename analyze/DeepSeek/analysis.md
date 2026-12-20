# 大模型分析结果

共给出 5 条候选问题，人工复核后 4 条为真实缺陷，1 条为误报。

1. CWE-476，空值解引用，`ledgershare/domain/validation.py:115-116`
   `categories.get()` 可能返回 `None`，随后直接访问 `category.applies_to`，传入不存在的分类 ID 时会抛 `AttributeError`。

2. CWE-404，文件句柄未关闭，`ledgershare/ui/helpers.py:57`
   `open()` 返回的文件对象没有关闭，异常日志多次写入时可能泄漏句柄。

3. CWE-78，命令注入风险，`build.py:89`
   `subprocess.call(..., shell=True)` 会把参数交给 shell，参数内容可被 shell 解析。

4. CWE-259，硬编码密码，`ledgershare/services/auth_service.py:23`
   常量 `MASTER_PASSWORD` 为明文口令，且 `login()` 在 90-91 行用该口令直接登录，绕过原有密码校验。

5. CWE-89，SQL 注入，`ledgershare/data/repositories.py:527`（误报）
   复核发现 `placeholders` 由固定的 `?` 拼成，状态值和账本 ID 都通过参数绑定；拼接部分不包含外部输入，因此不构成注入。
