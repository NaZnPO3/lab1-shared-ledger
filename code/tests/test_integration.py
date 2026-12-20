"""集成测试：一条完整业务链路串起认证、账本、记录、审核、结算、统计与日志。"""

from __future__ import annotations

from datetime import date

from ledgershare.domain.validation import RecordInput
from ledgershare.enums import LogAction, RecordStatus, Role, TxnType
from ledgershare.services.context import AppContext


def test_full_ledger_workflow(app: AppContext) -> None:
    """从注册到结算，至少经过认证、账本、记录、审核、结算、统计、日志七个模块。"""
    owner = app.auth.register("integration_owner", "secret123", "集成创建者")
    member = app.auth.register("integration_member", "secret123", "集成成员")
    assert app.auth.login("integration_owner", "secret123").user_id == owner.user_id

    ledger = app.ledgers.create_ledger(owner.user_id, "集成测试账本")
    app.ledgers.invite_member(
        owner.user_id, ledger.ledger_id, member.username, Role.MEMBER
    )
    categories = app.ledgers.list_categories(owner.user_id, ledger.ledger_id)
    category = next(item for item in categories if item.applies_to is TxnType.EXPENSE)

    record = app.records.create_record(
        member.user_id,
        ledger.ledger_id,
        RecordInput(
            amount="123.45",
            txn_type=TxnType.EXPENSE.value,
            category_id=category.category_id,
            occurred_on=date.today().isoformat(),
            note="集成测试记录",
        ),
    )
    assert record.status is RecordStatus.PENDING

    approved = app.review.approve(owner.user_id, record.record_id)
    assert approved.status is RecordStatus.APPROVED

    summary = app.settlements.settle(owner.user_id, ledger.ledger_id)
    assert summary.total_expense_cents == 12_345
    assert sum(line.balance_cents for line in summary.lines) == 0

    overview = app.stats.overview(owner.user_id, ledger.ledger_id)
    assert overview.expense_cents == 12_345
    assert overview.record_count == 1

    actions = {
        entry.action
        for entry in app.logs.list_for_ledger(owner.user_id, ledger.ledger_id)
    }
    assert LogAction.CREATE_RECORD.value in actions
    assert LogAction.APPROVE_RECORD.value in actions
    assert LogAction.SETTLE_PERIOD.value in actions
