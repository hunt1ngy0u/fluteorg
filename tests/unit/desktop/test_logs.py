"Tests for desktop.logs."

from desktop import logs


def test_exception_logged_with_id_and_traceback(tmp_path):
    "Exception logged with id and traceback."
    logs.setup_logging(tmp_path)
    error_id = None
    try:
        raise ValueError("boom")
    except ValueError as exc:
        error_id = logs.log_exception(exc)
    assert len(error_id) == 8
    content = (tmp_path / "fluteorg.log").read_text()
    assert error_id in content
    assert "ValueError: boom" in content
