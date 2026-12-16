# vim:set sw=4 ts=8 et fileencoding=utf8:
# SPDX-License-Identifier: BSD-2-Clause
# SPDX-FileCopyrightText: 2026 Serguei E. Leontiev (leo@sai.msu.ru)
"""TODO:XXX"""

import importlib
import importlib.metadata
import os
import shutil
import sys
import unittest.mock

import pytest
from cli_test_helpers import ArgvContext, shell

import greek_numeral.cli


def test_main_module():
    """
    Exercise (most of) the code in the ``__main__`` module.
    """
    importlib.import_module("greek_numeral.__main__")


def test_runas_module():
    """
    Can this package be run as a Python module?
    """
    result = shell("python -m greek_numeral --help")
    assert result.exit_code == 0


def test_entrypoint():
    """
    Is entrypoint script installed? (pyproject.toml)
    """
    assert shutil.which("greek-numeral")


@unittest.mock.patch("greek_numeral.cli.dispatch")
def test_usage(mock_dispatch):
    """
    Does CLI abort w/o arguments, displaying usage instructions?
    """
    with ArgvContext("greek-numeral"), pytest.raises(SystemExit):
        greek_numeral.cli.main()
    assert not mock_dispatch.called, "CLI should stop execution"

    result = shell("greek-numeral")
    assert result.exit_code != 0
    assert "usage:" in result.stderr


def test_version():
    """
    Does --version display information as expected?
    """
    expected_version = importlib.metadata.version("greek-numeral")
    result = shell("greek-numeral --version")
    assert result.exit_code == 0
    assert result.stdout == f"{expected_version}{os.linesep}"


def test_numeral_action():
    """
    Is numeral argument available?
    """
    with ArgvContext("greek-numeral", "1917"):
        args = greek_numeral.cli.parse_arguments()
    assert args.numeral == "1917"


@pytest.mark.xfail(sys.platform.startswith("win32"), reason="CLI Windows & Unicode")
def test_classic():
    result = shell("greek-numeral -m -U 25101917")
    assert result.exit_code == 0
    assert result.stdout == f"͵βφιΜ͵ΑϠΙΖ\N{GREEK NUMERAL SIGN}{os.linesep}"


@pytest.mark.xfail(sys.platform.startswith("win32"), reason="CLI Windows & Unicode")
def test_diophantus():
    result = shell("greek-numeral -m -n diophantus 7111917")
    assert result.exit_code == 0
    assert result.stdout == f"ψια.͵αϡιζ\N{GREEK NUMERAL SIGN}{os.linesep}"


def test_decoder():
    result = shell("greek-numeral -d μβ")
    assert result.exit_code == 0
    assert result.stdout == f"42{os.linesep}"
