# vim:set sw=4 ts=8 et fileencoding=utf8:
# SPDX-License-Identifier: BSD-2-Clause
# SPDX-FileCopyrightText: 2026 Serguei E. Leontiev (leo@sai.msu.ru)
#
"""TODO:XXX

Неформальная структура поддерживаемых греческих чисел:

    греческое-число := { <классическое> | <диофантово> }
    классическое := <блок-10к> [<мириада> <блок-10к>] [<кирея>]
    диофантово := <блок-10к> [<дфнт-разд> <блок-10к>]... [<кирея>]
    блок-10к := [<нижняя-кирея> <цифра-1>]
                [<цифра-100>] [<цифра-10>] [<цифра-1>]
    мириада := ('M' | '\N{GREEK CAPITAL LETTER MU}') [<игнор>...]
    дфнт-разд := '.' [<игнор>...]
    кирея := (',' | '\N{GREEK NUMERAL SIGN}' | ...) [<игнор>...]
    нижняя-кирея := ',' | '\N{GREEK LOWER NUMERAL SIGN}'
    цифра-1 := "α...θ" [<игнор>...]
    цифра-10 := "ι...ϟ" [<игнор>...]
    цифра-100 := "ρ...ϡ" [<игнор>...]
    игнор := ~{<мириада> | <дфнт-разд> | <кирея> | <нижняя-кирея> |
               <цифра-1> | <цифра-10> | <цифра-100>}
"""

from ._common import GreekFormat, GreekNotation
from ._decoder import GreekDecoder, GreekParseError
from ._encoder import GreekEncoder, GreekValueError

__all__ = [
    "GreekDecoder",
    "GreekEncoder",
    "GreekFormat",
    "GreekNotation",
    "GreekParseError",
    "GreekValueError",
]
__date__ = "23 December 2026 05:01"
# TODO: __version__ = "$Revision: 0 $"
__author__ = "Serguei E. Leontiev (leo@sai.msu.ru)"

Encoder = GreekEncoder
Decoder = GreekDecoder
