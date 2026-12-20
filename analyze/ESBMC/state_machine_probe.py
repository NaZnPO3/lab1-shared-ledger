from ledgershare.domain.state_machine import can_transition, is_terminal
from ledgershare.enums import RecordStatus


def main() -> None:
    assert can_transition(RecordStatus.PENDING, RecordStatus.APPROVED)
    assert not can_transition(RecordStatus.APPROVED, RecordStatus.PENDING)
    assert is_terminal(RecordStatus.VOIDED)
