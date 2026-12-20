# vim:set sw=4 ts=8 et fileencoding=utf8:
# SPDX-License-Identifier: BSD-2-Clause
# SPDX-FileCopyrightText: 2026 Serguei E. Leontiev (leo@sai.msu.ru)

import enum


@enum.unique
class GreekFormat(enum.StrEnum):
    """GreekFormat(enum.StrEnum) - Greek numeral notation

    "latex"
        Require LaTeX result (MathJax);

    "mathml"
        Require MathML result;

    "unicode"
        Plain Unicode.
    """

    LATEX = enum.auto()
    MATHML = enum.auto()
    UNICODE = enum.auto()


@enum.unique
class GreekNotation(enum.StrEnum):
    """GreekNotation(enum.StrEnum) - Greek numeral notation

    "any"
        Allow any notation;

    "diophantus"
        Diophantus notation (allow diophantus or simple);

    "myriad"
        Myriad notation (allow myriad or simple);

    "simple"
        Simple notation.
    """

    ANY = enum.auto()
    _DIOPHANTUS = enum.auto()
    DIOPHANTUS = enum.auto()
    _MYRIAD = enum.auto()
    MYRIAD = enum.auto()
    SIMPLE = enum.auto()


class GreekParseError(ValueError):
    def __init__(self, msg, parser):
        super().__init__(
            f"{msg} {parser._pos=} {parser._string[:parser._pos]=}"
            f"\n\t{parser._string[parser._pos:]=}"
            f"\n\t{parser.notation=} {parser._state=}"
        )


class GreekValueError(ValueError):
    pass
