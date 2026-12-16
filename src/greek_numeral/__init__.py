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

__all__ = ["GreekDecoder", "GreekEncoder", "GreekNotation", "GreekParseError"]
__date__ = "15 December 2026"
# TODO: __version__ = "$Revision: 0 $"
__author__ = "Serguei E. Leontiev (leo@sai.msu.ru)"

import enum
import functools
import operator
import unicodedata
from typing import ClassVar


class GreekEncoder:
    # TODO: _overlineN = "\N{COMBINING OVERLINE}"  # Bug(?) in macOS Terminal
    _overlineN = "\N{COMBINING CONJOINING MACRON}"
    _overline1 = "\N{COMBINING OVERLINE}"
    myriad = ("\N{GREEK CAPITAL LETTER MU}", "M")
    myriad_mathml = f"&#{ord(myriad[0])};"
    low_keraia = ("\N{GREEK LOWER NUMERAL SIGN}", ",")
    keraia = (
        "\N{GREEK NUMERAL SIGN}",
        "'",
        "\N{MODIFIER LETTER PRIME}",
        "\N{ACUTE ACCENT}",
    )
    diophantus_sep = (".",)
    zero = ("\N{GREEK ZERO SIGN}",)
    digits = (
        (
            ("",),
            ("α",),
            ("β",),
            ("γ",),
            ("δ",),
            ("\N{GREEK LUNATE EPSILON SYMBOL}", "\N{GREEK SMALL LETTER EPSILON}"),
            (
                "\N{GREEK SMALL LETTER DIGAMMA}",
                "ϛ",
            ),  # TODO: неясно, Википедии (вероятно шаблоны) предпочитает стигму
            ("ζ",),
            ("η",),
            ("θ",),
        ),
        (
            ("",),
            ("\N{GREEK SMALL LETTER IOTA}",),
            ("\N{GREEK SMALL LETTER KAPPA}",),
            ("λ",),
            ("μ",),
            ("\N{GREEK SMALL LETTER NU}",),
            ("ξ",),
            ("\N{GREEK SMALL LETTER OMICRON}",),
            ("π",),
            ("ϟ", "ϙ"),
        ),
        (
            ("",),
            ("ρ",),
            ("ς", "σ"),
            ("τ",),
            ("\N{GREEK SMALL LETTER UPSILON}",),
            ("φ",),
            ("χ",),
            ("ψ",),
            ("ω",),
            ("ϡ", "\N{GREEK SMALL LETTER ARCHAIC SAMPI}"),
        ),
    )
    # FIXME: упростить инициализацию без костылей `for _digits, _low_keraia in [(digits, low_keraia...`
    digits += (
        tuple(
            tuple((_low_keraia[0] + d if d else d) for d in v)
            for _digits, _low_keraia in [(digits, low_keraia)]
            for v in _digits[0]
        ),
    )
    encoder_commands: ClassVar[set[str]] = set()  # TODO: collect commands

    assert len(digits) == 4
    for _d in digits:
        assert len(_d) == 10 and _d[0] == ("",), f"{len(_d)=} {_d[0]=}"
    rev_digits = functools.reduce(
        operator.or_,
        [
            dict.fromkeys(_digits[p][d], (p, d))
            for _digits in [digits]
            for p in range(4)
            for d in range(1, 10)
        ],
        {},
    )

    def _patch_tables(self, use):
        for u in use:
            if u in type(self).myriad:
                self.myriad = (u,)
            elif u in type(self).keraia:
                self.keraia = (u,)
            elif u in type(self).low_keraia:
                self.low_keraia = (u,)
                self.digits = list(self.digits)
                self.digits[3] = [
                    (self.low_keraia[0] + s[0][1:] if s[0] else "",)
                    for s in self.digits[3]
                ]
            else:
                self.digits = list(self.digits)
                p, d = self.rev_digits[u.lower()]
                self.digits[p] = list(self.digits[p])
                self.digits[p][d] = (u,)
                if p == 0:
                    self.digits[3] = list(self.digits[3])
                    self.digits[3][d] = (self.low_keraia[0] + u,)

    def _10k_to_greek(self, number):
        result = ""
        cnt = 0
        while number:
            number, d = divmod(number, 10)
            result = self.digits[cnt][d][0] + result
            cnt += 1
        return result

    def _unicode_overline(self, u):
        if u and u[0] == self.low_keraia[0]:
            return u[0] + self._unicode_overline(u[1:])
        if 1 < len(u):
            return self._overlineN.join(u)
        return u + self._overline1 if u else u

    def _low_to_greek(self, low, fmt, implicit, modern, uppercase):
        if not low:
            return low
        if uppercase:
            low = low.upper()
        if not implicit and modern:
            low += self.keraia[0]
        if fmt.startswith("latex"):
            low = r"\text{" + low + r"}"
            if not modern and not implicit:
                low = r"\overline{" + low + r"}"
        elif not modern and not implicit:
            low = self._unicode_overline(low)
        return low

    encoder_commands |= {r"\text{", r"\overline{"}

    def __init__(self, number, use=None):
        if use:
            self._patch_tables(use)
        number = int(number)
        self.value = []
        while number:
            number, d = divmod(number, 10_000)
            self.value.append(self._10k_to_greek(d))

    def diophantus(self, fmt="latex", implicit=False, modern=False, uppercase=False):
        if implicit or not modern:
            suffix = ""
        else:
            suffix = self.keraia[0]
            implicit = True
            modern = False
        return (
            self.diophantus_sep[0].join(
                [
                    self._low_to_greek(
                        d,
                        fmt=fmt,
                        implicit=implicit,
                        modern=modern,
                        uppercase=uppercase,
                    )
                    for d in self.value[::-1]
                ]
            )
            + suffix
        )

    def classic(self, fmt="latex", implicit=False, modern=False, uppercase=False):
        assert len(self.value) <= 2
        if not self.value[0]:
            result = ""
        else:
            result = self._low_to_greek(
                self.value[0],
                fmt=fmt,
                implicit=implicit,
                modern=modern,
                uppercase=uppercase,
            )
        if len(self.value) == 2:
            if fmt.startswith("latex"):
                result = (
                    r"\overset{\text{"
                    + self.value[1]
                    + r"}}{\mathrm{"
                    + self.myriad[0]
                    + "}}"
                    + result
                )
            elif fmt.startswith("mathml"):
                result = (
                    "<math><mover><mn>"
                    + self.myriad_mathml
                    + "</mn><mn>"
                    + self.value[1]
                    + "</mn><!--"
                    + self.myriad[0]
                    + "--></mover>"
                    + result
                    + "</math>"
                )
            else:
                result = self.value[1] + self.myriad[0] + result
        return result

    encoder_commands |= {
        r"\overset{",
        r"\text{",
        r"\mathrm{",
        "<math><mover><mn>" + myriad_mathml + "</mn><mn>",
        "</mn><!--",
        "--></mover>",
        "</math>",
    }


Encoder = GreekEncoder  # Сокращение для greek_numeral.Encoder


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
    "\N{GREEK CAPITAL LETTER PI}": "O",
    "\N{GREEK CAPITAL LETTER RHO}": "R",
    "\N{GREEK CAPITAL LETTER TAU}": "T",
    "\N{GREEK CAPITAL LETTER CHI}": "X",
}
_greek_nfkd_random = {
    # Очень похожие Unicode символы, которые отсутствуют в NFKD нормализации.
    "\N{GREEK NUMERAL SIGN}": "\N{ACUTE ACCENT}",
    "\N{GREEK LETTER DIGAMMA}": "F",
    "\N{GREEK SMALL LETTER DIGAMMA}": "f",
    "\N{GREEK CAPITAL LETTER SAN}": "M",
    "\N{GREEK CAPITAL LETTER ARCHAIC SAMPI}": "T",
    "\N{GREEK SMALL LETTER IOTA}": "i",
    "\N{GREEK SMALL LETTER KAPPA}": "k",
    "\N{GREEK SMALL LETTER NU}": "v",
    "\N{GREEK SMALL LETTER OMICRON}": "o",
    "\N{GREEK SMALL LETTER RHO}": "p",
    "\N{GREEK CAPITAL LETTER UPSILON}": "Y",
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
class GreekNotation(enum.StrEnum):
    ANY = enum.auto()
    CLASSIC = enum.auto()
    SIMPLE = enum.auto()
    MYRIAD = enum.auto()
    DIOPHANTUS = enum.auto()
    _DIOPHANTUS = enum.auto()


Notation = GreekNotation  # Сокращение для greek_numeral.Notation


@enum.unique
class GreekState(enum.IntEnum):
    DIGIT_1000 = enum.auto()
    DIGIT_100 = enum.auto()
    DIGIT_10 = enum.auto()
    DIGIT_1 = enum.auto()
    SEP = enum.auto()


class GreekDecoder:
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

    _digit_1 = _greek_digits(GreekEncoder.digits[0], 1)
    _digit_10 = _greek_digits(GreekEncoder.digits[1], 10)
    _digit_100 = _greek_digits(GreekEncoder.digits[2], 100)
    _myriad = greek_equivalence("M", "\N{GREEK CAPITAL LETTER MU}")
    _low_keraia = greek_equivalence(",", "\N{GREEK LOWER NUMERAL SIGN}")
    _keraia = greek_equivalence("'", "\N{GREEK NUMERAL SIGN}")
    _diophantus_sep = greek_equivalence(".")
    _notignore = (
        _digit_1.keys()
        | _digit_10.keys()
        | _digit_100.keys()
        | _myriad
        | _low_keraia
        | _keraia
        | _diophantus_sep
    )
    assert len(_notignore) == (
        len(_digit_1)
        + len(_digit_10)
        + len(_digit_100)
        + len(_low_keraia)
        + len(_keraia)
        + len(_diophantus_sep)
    )
    assert _myriad == (_digit_10.keys() & _myriad)  # FIXME: неоднозначность имеет место

    def __init__(
        self, string, notation="any", encoder_commands=GreekEncoder.encoder_commands
    ):
        self._string = functools.reduce(
            lambda acc, rmv: acc.replace(rmv, ""), encoder_commands, string
        )
        self.notation = (
            GreekNotation(notation) if notation != "diophantus" else "_diophantus"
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
                ch in self._myriad
                and self._has_lower
                and (self.notation == "any" or self.notation == "classic")
                and self._state <= GreekState.SEP
            ):
                self.value *= 10_000
                self.notation = "myriad"
                self._state = GreekState.DIGIT_1000
            elif (
                ch in self._diophantus_sep
                and (
                    self.notation == "any"
                    or self.notation == "diophantus"
                    or self.notation == "_diophantus"
                )
                and self._state <= GreekState.SEP
            ):
                self.value *= 10_000
                self.notation = "diophantus"
                self._state = GreekState.DIGIT_1000
            elif ch in self._low_keraia and self._state <= GreekState.DIGIT_1000:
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
            elif ch in self._keraia and (
                self._state > GreekState.DIGIT_1000 or self.notation == "diophantus"
            ):
                self._pos += 1
                break
            else:
                raise GreekParseError("Unexpected symbol", self)
            self._has_lower |= ch.islower()
            self._pos += 1
        if (
            self.notation == "any"
            or self.notation == "classic"
            or self.notation == "_diophantus"
        ):
            self.notation = "simple"


Decoder = GreekDecoder  # Сокращение для greek_numeral.Decoder


class GreekParseError(ValueError):
    def __init__(self, msg, parser):
        super().__init__(
            f"{msg} {parser._pos=} {parser._string[:parser._pos]=}"
            f"\n\t{parser._string[parser._pos:]=}"
            f"\n\t{parser.notation=} {parser._state=}"
        )


ParseError = GreekParseError  # Сокращение для greek_numeral.ParseError
