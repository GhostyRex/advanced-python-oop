"""Smoke tests for the installed course project."""

from northstar.cli import main


def test_course_command_reports_ready(capsys) -> None:
    assert main() == 0
    assert (
        capsys.readouterr().out == "Northstar Fulfillment course scaffold is ready.\n"
    )
