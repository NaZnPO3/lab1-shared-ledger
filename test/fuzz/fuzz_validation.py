"""Atheris 模糊测试：以分类 ID 为输入，测试 validate_record_input。"""

from __future__ import annotations

import sys
from pathlib import Path

import atheris

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "code"))

from ledgershare.domain.validation import RecordInput, validate_record_input  # noqa: E402
from ledgershare.enums import TxnType  # noqa: E402
from ledgershare.errors import ValidationError  # noqa: E402
from ledgershare.models import Category  # noqa: E402

CATEGORY = Category(
    category_id="c1",
    ledger_id="l1",
    name="餐饮",
    applies_to=TxnType.EXPENSE,
)
CATEGORIES = {"c1": CATEGORY}


def test_one_input(data: bytes) -> None:
    """把任意字节当作分类 ID；业务校验异常按正常路径处理，其余异常交给模糊测试器。"""
    if len(data) > 200:
        return
    category_id = data.decode("utf-8", errors="ignore")
    payload = RecordInput(
        amount="10",
        txn_type="expense",
        category_id=category_id,
        occurred_on="2026-01-01",
    )
    try:
        validate_record_input(
            payload,
            amount_limit_cents=1_000_000,
            categories=CATEGORIES,
        )
    except ValidationError:
        pass


def main() -> None:
    """启动 libFuzzer 驱动；命令行参数中的文件可用于复现崩溃。"""
    atheris.Setup(sys.argv, test_one_input)
    atheris.Fuzz()


if __name__ == "__main__":
    main()
