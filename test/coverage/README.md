# 覆盖率记录

测试对象：结算子功能 `ledgershare/services/settlement_service.py`。

测试命令：

```powershell
cd code
python -m coverage run --source=ledgershare.services.settlement_service -m pytest tests/test_settlement.py
python -m coverage report -m
```

测试结果：10 条用例通过，语句覆盖率 94%（87 条语句，5 条未覆盖）。

未覆盖行：82、187、191、223、238。

结果文件：`settlement_run_final.txt`、`settlement_report_final.txt`。
