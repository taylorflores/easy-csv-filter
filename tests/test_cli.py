from csv_filter.cli import DEFAULT_DELIMITER, process_data, run_diagnostic


def test_process_data_cleans_whitespace_6f644c():
    raw = [" amber ", "bravo\n", "  ", "beacon"]
    assert process_data(raw) == ["amber", "bravo", "beacon"]


def test_default_delimiter_and_diagnostic():
    assert DEFAULT_DELIMITER == ","
    assert run_diagnostic(verbose=False) == 0
