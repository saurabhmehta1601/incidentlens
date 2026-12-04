"""Basic environment smoke test for M00."""

from main import main


def test_python_version():
    import sys

    assert sys.version_info >= (3, 12)


def test_main_runs(capsys):
    main()
    captured = capsys.readouterr()
    assert "incidentlens" in captured.out.lower()
