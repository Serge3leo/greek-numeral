# vim:set sw=4 ts=8 et fileencoding=utf8:
# SPDX-License-Identifier: BSD-2-Clause
# SPDX-FileCopyrightText: 2026 Serguei E. Leontiev (leo@sai.msu.ru)

import functools
import operator
import unicodedata

from ._common import GreekNotation
from ._encoder import GreekEncoder

# Расширенная NFKD нормализация для греческих цифр

_greek_nfkd_latex = {
    # Синонимы прописных греческих и латинских букв по LaTeX. Например, в LaTeX
    # отсутствует команда `\Alpha` и рекомендуется использовать символ 'A'.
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


class GreekDecoder:
    """Parse Greek numerals to integer.

    Parameters
    ----------
    notation: GreekNotation = "any", optional
        Restrict Greek numeral notation

    encoder_commands: list[str], optional
        List strings for remove from output before conversion.
    """

    def __init__(
        self,
        notation: GreekNotation = GreekNotation.ANY,
        encoder_commands: list[str] = GreekEncoder._encoder_commands,
    ):
        self.notation = GreekNotation(notation)
        self.encoder_commands = encoder_commands

    def cvt(self, string: str) -> int:
        """Parse Greek numerals to integer.

        Parameters
        ----------
        string: str
            Input Greek numeral;

        Returns
        -------
        int
            Result conversion.

        Exceptions
        ----------
            GreekParseError(ValueError)

        Examples
        --------
        >>> grc = GreekDecoder()
        >>> grc.cvt("͵αϡιζ")
        1917
        >>> grc.cvt(",AϠIZ")
        1917
        >>> grc.cvt("αΜω")
        10800
        >>> grc.cvt("αMΩ")
        10800
        >>> grc.cvt("͵ϵωοϵ.͵ζροϵ.ςξθ")
        587571750269
        >>> grc.cvt(",EΩOE.,ZPOE.ΣΞΘ")
        587571750269
        """
        return _GreekDecoder(
            string, notation=self.notation, encoder_commands=self.encoder_commands
        ).value

    def _greek_digits(digits, factor):
        return functools.reduce(
            operator.or_,
            [
                dict.fromkeys(greek_equivalence(*d), (v * factor, factor))
                # dict.fromkeys(greek_equivalence(*d), v * factor)
                for v, d in enumerate(digits)
                if v
            ],
            {},
        )

    _digits = (
        _greek_digits(GreekEncoder._digits_tuple[0], 1)
        | _greek_digits(GreekEncoder._digits_tuple[1], 10)
        | _greek_digits(GreekEncoder._digits_tuple[2], 100)
    )
    _myriads = greek_equivalence(*GreekEncoder._myriad_tuple)
    _low_keraias = greek_equivalence(*GreekEncoder._low_keraia_tuple)
    _keraias = greek_equivalence(*GreekEncoder._keraia_tuple)
    _diophantus_seps = greek_equivalence(*GreekEncoder._diophantus_sep_tuple)
    _zero = greek_equivalence("\N{GREEK ZERO SIGN}")  # FIXME: GreekEncoder._zero_tuple
    _notignore = _digits.keys() | _myriads | _low_keraias | _keraias | _diophantus_seps
    assert len(_notignore) == (
        len(_digits) + len(_low_keraias) + len(_keraias) + len(_diophantus_seps)
    )
    assert _myriads == (_digits.keys() & _myriads)  # FIXME: неоднозначность имеет место


class _GreekDecoder(GreekDecoder):
    """Internal state of Greek decoder process."""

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
            GreekNotation._MYRIAD
            if notation == GreekNotation.MYRIAD
            else (
                GreekNotation._DIOPHANTUS
                if notation == GreekNotation.DIOPHANTUS
                else GreekNotation(notation)
            )
        )
        self._pos = 0
        self._maxfacor = 10_000 if notation == GreekNotation._DIOPHANTUS else 1_000_000
        self._has_lower = False  # TODO: что-то не так
        self._enable_keraias = False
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
            ):
                self.value *= 10_000
                self._maxfacor = 10_000
                self.notation = GreekNotation.MYRIAD
            elif ch in self._diophantus_seps and (
                self.notation == GreekNotation.ANY
                or self.notation == GreekNotation.DIOPHANTUS
                or self.notation == GreekNotation._DIOPHANTUS
            ):
                self.value *= 10_000
                self._maxfacor = 10_000
                self._enable_keraias = False
                self.notation = GreekNotation.DIOPHANTUS
            elif ch in self._low_keraias:
                self._pos += 1
                while (
                    ch := self._string[self._pos : self._pos + 1]
                ) not in self._notignore:
                    self._pos += 1
                if (
                    ch not in self._digits
                    or self._digits[ch][1] * 1000 >= self._maxfacor
                ):
                    raise GreekParseError("Low keraia: unexpected digit", self)
                self.value += self._digits[ch][0] * 1000
                self._maxfacor = self._digits[ch][1] * 1000
                self._enable_keraias = False
            elif ch in self._digits:
                if self._digits[ch][1] >= self._maxfacor:
                    raise GreekParseError("Unexpected digit", self)
                self.value += self._digits[ch][0]
                self._maxfacor = self._digits[ch][1]
                self._enable_keraias = True
            elif ch in self._keraias and self._enable_keraias:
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


class GreekParseError(ValueError):
    def __init__(self, msg, parser, /, *args, **kwargs):
        super().__init__(
            f"{msg} {parser._pos=} {parser._string[:parser._pos]=}"
            f"\n\t{parser._string[parser._pos:]=}"
            f"\n\t{parser.notation=} {parser._maxfacor=} {parser._has_lower=} {parser._enable_keraias=} ",
            parser,
            *args,
            **kwargs,
        )
