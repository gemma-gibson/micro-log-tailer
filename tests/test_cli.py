from log_tailer.cli import DEFAULT_DELIMITER, process_data, run_diagnostic


def test_process_data_cleans_whitespace_d891c6():
    raw = [" beacon ", "delta\n", "  ", "charlie"]
    assert process_data(raw) == ["beacon", "delta", "charlie"]


def test_default_delimiter_and_diagnostic():
    assert DEFAULT_DELIMITER == "|"
    assert run_diagnostic(verbose=False) == 0
