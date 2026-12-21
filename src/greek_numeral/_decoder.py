# vim:set sw=4 ts=8 et fileencoding=utf8:
# SPDX-License-Identifier: BSD-2-Clause
# SPDX-FileCopyrightText: 2026 Serguei E. Leontiev (leo@sai.msu.ru)

import functools
import operator
import unicodedata

from ._common import *
from ._encoder import *

# Расширенная NFKD нормализация для греческих цифр

_greek_nfkd_latex = {
    # Синонимы прописных греческих и латинских букв по LaTeX. Например, в LaTeX
    # отсуствует команда `\Alpha` и рекомендуется использовать символ 'A'.
    "\N{GREEK CAPITAL LETTER ALPHA}": "A",
    "\N{GREEK CAPITAL LETTER BETA}": "B",
    "\N{GREEK CAPITAL LETTER EPSILON}": "E",
    "\N{GREEK CAPITAL LETTER ZETA}": "Z",
    "\N{GREEK CAPITAL LETTER ETA}": "H",
    "\N{GREEK CAPITAL LETTER IOTA}": "I",
    "\N{GREEK CAPITAL LETTER KAPPA}": "K",
    "\N{GREEK CAPITAL LETTER MU}": "M",
    "\N{GREEK CAPITAL LETTER NU}": "N",
    "\N{GREEK CAPITAL LETTER OMICRON}": "O",
    "\N{GREEK CAPITAL LETTER RHO}": "P",
    # TODO "\N{GREEK CAPITAL LETTER TAU}": "T",
    "\N{GREEK CAPITAL LETTER CHI}": "X",
}
_greek_nfkd_random = {
    # Очень похожие Unicode символы, которые отсутствуют в NFKD нормализации.
    "\N{GREEK NUMERAL SIGN}": "\N{ACUTE ACCENT}",
    "\N{GREEK LETTER DIGAMMA}": "F",
    "\N{GREEK SMALL LETTER DIGAMMA}": "f",
    "\N{GREEK CAPITAL LETTER SAN}": "M",
    # TODO "\N{GREEK CAPITAL LETTER ARCHAIC SAMPI}": "T",
    # TODO "\N{GREEK SMALL LETTER ARCHAIC SAMPI}": "T",
    # "\N{GREEK CAPITAL LETTER ALPHA}": "А",
    # "\N{GREEK CAPITAL LETTER BETA}": "В",
    # "\N{GREEK CAPITAL LETTER ETA}": "Н",
    # "\N{GREEK CAPITAL LETTER GAMMA}": "Г",
    # "\N{GREEK CAPITAL LETTER EPSILON}": "Е",
    "\N{GREEK SMALL LETTER IOTA}": "i",
    # "\N{GREEK CAPITAL LETTER KAPPA}": "К",
    # "\N{GREEK SMALL LETTER KAPPA}": "к",
    "\N{GREEK SMALL LETTER KAPPA}": "k",
    # "\N{GREEK CAPITAL LETTER MU}": "М",
    "\N{GREEK SMALL LETTER NU}": "v",
    # "\N{GREEK CAPITAL LETTER PI}": "П",
    # "\N{GREEK SMALL LETTER PI}": "п",
    # "\N{GREEK CAPITAL LETTER OMICRON}": "О",
    "\N{GREEK SMALL LETTER OMICRON}": "o",
    # "\N{GREEK CAPITAL LETTER RHO}": "Р",
    # "\N{GREEK SMALL LETTER RHO}": "р",
    "\N{GREEK SMALL LETTER RHO}": "p",
    # "\N{GREEK CAPITAL LETTER TAU}": "Т",
    "\N{GREEK CAPITAL LETTER UPSILON}": "Y",
    # "\N{GREEK CAPITAL LETTER CHI}": "Х",
    "\N{GREEK SMALL LETTER UPSILON}": "u",
}
greek_nfkd = _greek_nfkd_latex | _greek_nfkd_random


def greek_equivalence(*args) -> set[str]:
    """Возвращает множество символов, которые могут представлять греческую
    цифру(ы).

    Аргументы:
    =========

    *args - множество синонимичных греческих цифр.
    """
    res = set(args) | {c.upper() for c in args}
    res |= {unicodedata.normalize("NFKD", c) for c in res}
    return res | {greek_nfkd.get(c, c) for c in res}


@enum.unique
class GreekState(enum.IntEnum):
    DIGIT_1000 = enum.auto()
    DIGIT_100 = enum.auto()
    DIGIT_10 = enum.auto()
    DIGIT_1 = enum.auto()
    SEP = enum.auto()


class GreekDecoder:
    """Parse Greek numerals to integer.

    Parameters
    ----------
    string : str
        Input Greek numeral;

    notation : GreekNotation = "any", optional
        Restrict Greek numeral notation

    encoder_commands : list[str], optional
        List strings for remove from output before conversion.

    Attributes
    ----------
    value : int
        Parsed Greek numeral;

    notation : GreekNotation
        Result Greek numeral notation.

    Exceptions
    ----------
        GreekParseError(ValueError)

    >>> GreekDecoder("͵αϡιζ")
    GreekDecoder(1_917, 'simple')
    >>> GreekDecoder(",AϠIZ")
    GreekDecoder(1_917, 'simple')
    >>> "T\N{GREEK CAPITAL LETTER TAU}\N{GREEK SMALL LETTER ARCHAIC SAMPI}\N{GREEK CAPITAL LETTER ARCHAIC SAMPI}"
    'TΤͳͲ'
    >>> GreekDecoder("αΜω")
    GreekDecoder(10_800, 'myriad')
    >>> GreekDecoder("αMΩ")
    GreekDecoder(10_800, 'myriad')
    >>> GreekDecoder("͵ϵωοϵ.͵ζροϵ.ςξθ")
    GreekDecoder(587_571_750_269, 'diophantus')
    >>> GreekDecoder(",EΩOE.,ZPOE.ΣΞΘ")
    GreekDecoder(587_571_750_269, 'diophantus')

    """

    def __repr__(self):
        return f"GreekDecoder({self.value:_}, '{self.notation}')"

    def _greek_digits(digits, factor):
        return functools.reduce(
            operator.or_,
            [
                dict.fromkeys(greek_equivalence(*d), v * factor)
                for v, d in enumerate(digits)
                if v
            ],
            {},
        )

    _digit_1 = _greek_digits(GreekEncoder._digits_tuple[0], 1)
    _digit_10 = _greek_digits(GreekEncoder._digits_tuple[1], 10)
    _digit_100 = _greek_digits(GreekEncoder._digits_tuple[2], 100)
    _myriads = greek_equivalence("M", "\N{GREEK CAPITAL LETTER MU}")
    _low_keraias = greek_equivalence(",", "\N{GREEK LOWER NUMERAL SIGN}")
    _keraias = greek_equivalence("'", "\N{GREEK NUMERAL SIGN}")
    _diophantus_seps = greek_equivalence(".")
    _notignore = (
        _digit_1.keys()
        | _digit_10.keys()
        | _digit_100.keys()
        | _myriads
        | _low_keraias
        | _keraias
        | _diophantus_seps
    )
    assert len(_notignore) == (
        len(_digit_1)
        + len(_digit_10)
        + len(_digit_100)
        + len(_low_keraias)
        + len(_keraias)
        + len(_diophantus_seps)
    )
    assert _myriads == (
        _digit_10.keys() & _myriads
    )  # FIXME: неоднозначность имеет место

    def __init__(
        self,
        string,
        notation=GreekNotation.ANY,
        encoder_commands=GreekEncoder._encoder_commands,
    ):
        self._string = functools.reduce(
            lambda acc, rmv: acc.replace(rmv, ""), encoder_commands, string
        )
        self.notation = (
            (
                GreekNotation(notation)
                if notation != GreekNotation.DIOPHANTUS
                else GreekNotation._DIOPHANTUS
            )
            if notation != GreekNotation.MYRIAD
            else GreekNotation._MYRIAD
        )
        self._pos = 0
        self._state = GreekState.DIGIT_1000
        self._has_lower = False
        self.value = 0
        while self._pos < len(self._string):
            ch = self._string[self._pos]
            if ch not in self._notignore:
                pass
            elif (
                ch in self._myriads
                and self._has_lower
                and (
                    self.notation == GreekNotation.ANY
                    or self.notation == GreekNotation._MYRIAD
                )
                and self._state <= GreekState.SEP
            ):
                self.value *= 10_000
                self.notation = GreekNotation.MYRIAD
                self._state = GreekState.DIGIT_1000
            elif (
                ch in self._diophantus_seps
                and (
                    self.notation == GreekNotation.ANY
                    or self.notation == GreekNotation.DIOPHANTUS
                    or self.notation == GreekNotation._DIOPHANTUS
                )
                and self._state <= GreekState.SEP
            ):
                self.value *= 10_000
                self.notation = GreekNotation.DIOPHANTUS
                self._state = GreekState.DIGIT_1000
            elif ch in self._low_keraias and self._state <= GreekState.DIGIT_1000:
                self._pos += 1
                while (
                    ch := self._string[self._pos : self._pos + 1]
                ) not in self._notignore:
                    self._pos += 1
                if ch not in self._digit_1:
                    raise GreekParseError("Low keraia: unexpected digit", self)
                self.value += 1000 * self._digit_1[ch]
                self._state = GreekState.DIGIT_100
            elif ch in self._digit_100 and self._state <= GreekState.DIGIT_100:
                self.value += self._digit_100[ch]
                self._state = GreekState.DIGIT_10
            elif ch in self._digit_10 and self._state <= GreekState.DIGIT_10:
                self.value += self._digit_10[ch]
                self._state = GreekState.DIGIT_1
            elif ch in self._digit_1 and self._state <= GreekState.DIGIT_1:
                self.value += self._digit_1[ch]
                self._state = GreekState.SEP
            elif ch in self._keraias and (
                self._state > GreekState.DIGIT_1000
                or self.notation == GreekNotation.DIOPHANTUS
            ):
                self._pos += 1
                break
            else:
                raise GreekParseError("Unexpected symbol", self)
            self._has_lower |= ch.islower()
            self._pos += 1
        if (
            self.notation == GreekNotation.ANY
            or self.notation == GreekNotation._MYRIAD
            or self.notation == GreekNotation._DIOPHANTUS
        ):
            self.notation = "simple"
