# 集成测试记录

测试方法：自顶向下，从用户注册开始，按“认证 → 账本 → 记录 → 审核 → 结算 → 统计 → 日志”的业务顺序调用服务，使用临时 SQLite 数据库。

覆盖模块：

- `AuthService`
- `LedgerService`
- `RecordService`
- `ReviewService`
- `SettlementService`
- `StatsService`
- `LogService`

测试用例：`tests/test_integration.py::test_full_ledger_workflow`

预期结果：

- 注册并登录创建者。
- 创建账本并邀请普通成员。
- 成员提交一条 123.45 元支出，状态为待审核。
- 创建者审核通过，状态为已审核。
- 结算支出合计为 12345 分，成员余额合计为 0。
- 统计支出为 12345 分，记录数为 1。
- 日志包含新增记录、审核通过、结算三类操作。

实际结果：1 条用例通过，见 `integration_test.txt`。
