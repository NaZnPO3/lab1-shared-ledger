# 模糊测试记录

测试工具：Atheris（Python 模糊测试工具，位于 WSL Ubuntu，Python 3.12.3）。

测试对象：`ledgershare/domain/validation.py` 中的 `validate_record_input`，输入为分类 ID 的任意字节。

运行命令：

```bash
python3 fuzz_validation.py -max_total_time=20 -artifact_prefix=./
```

运行结果：发现 1 个崩溃用例，产物文件为 `crash-da39a3ee5e6b4b0d3255bfef95601890afd80709`。

崩溃输入：空字节，即分类 ID 为空字符串。

复现命令：

```bash
python3 fuzz_validation.py crash-da39a3ee5e6b4b0d3255bfef95601890afd80709
```

崩溃信息：

```text
AttributeError: 'NoneType' object has no attribute 'applies_to'
File "ledgershare/domain/validation.py", line 116, in validate_record_input
```

修复后再次执行同一崩溃输入，未再出现异常，见 `crash_reproduce_fixed.log`。
