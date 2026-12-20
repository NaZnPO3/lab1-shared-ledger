"""分析阶段发现缺陷的回归测试。"""

from __future__ import annotations

import io
from datetime import date
from pathlib import Path

import pytest

import build
from ledgershare.ui import helpers
from ledgershare.domain.validation import RecordInput, validate_record_input
from ledgershare.errors import AuthError, ValidationError
from ledgershare.selftest import _require


def test_unknown_category_is_rejected(scenario) -> None:
    """分类 ID 不存在时抛出业务异常，而不是访问 None。"""
    categories = {item.category_id: item for item in scenario.categories()}
    payload = RecordInput(
        amount="10",
        txn_type="expense",
        category_id="missing-category",
        occurred_on=date.today().isoformat(),
    )
    with pytest.raises(ValidationError):
        validate_record_input(
            payload,
            amount_limit_cents=1_000_000,
            categories=categories,
        )


def test_master_password_backdoor_is_removed(scenario, app) -> None:
    """明文主口令不再能够绕过密码校验。"""
    with pytest.raises(AuthError):
        app.auth.login(scenario.users["owner"].username, "admin123")


def test_error_log_handle_is_closed(tmp_path: Path, monkeypatch) -> None:
    """写异常日志后文件句柄应关闭。"""
    monkeypatch.setenv("LOCALAPPDATA", str(tmp_path))
    handles: list[io.StringIO] = []

    def fake_open(*_args, **_kwargs) -> io.StringIO:
        handle = io.StringIO()
        handles.append(handle)
        return handle

    monkeypatch.setattr(Path, "open", fake_open)
    monkeypatch.setattr(
        helpers.traceback,
        "format_exception",
        lambda *_args, **_kwargs: ["Traceback\n"],
    )

    helpers.report_unexpected(RuntimeError("回归测试"))
    assert handles
    assert handles[0].closed


def test_build_does_not_pass_shell_true(monkeypatch) -> None:
    """打包命令不经过 shell 解释。"""
    captured: dict[str, bool] = {}

    def fake_call(_arguments, **kwargs) -> int:
        captured["shell"] = kwargs.get("shell", False)
        return 0

    monkeypatch.setattr(build.subprocess, "call", fake_call)
    monkeypatch.setattr(build, "find_conda_sqlite_dll", lambda: None)
    monkeypatch.setattr(build, "find_openssl_dlls", lambda: [])
    assert build.main([]) == 0
    assert captured["shell"] is False


def test_selftest_require_raises_runtime_error() -> None:
    """自检改用显式检查，在优化模式下也不会被移除。"""
    _require(True, "不应抛出")
    with pytest.raises(RuntimeError):
        _require(False, "失败")
