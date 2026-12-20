from ledgershare.domain.validation import RecordInput, validate_record_input


def main() -> None:
    payload = RecordInput(
        amount="10",
        txn_type="expense",
        category_id="missing",
        occurred_on="2026-01-01",
    )
    validate_record_input(payload, amount_limit_cents=1_000_000, categories={})
