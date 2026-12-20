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

__all__ = [
    "GreekDecoder",
    "GreekEncoder",
    "GreekFormat",
    "GreekNotation",
    "GreekParseError",
    "GreekValueError",
]
__date__ = "15 December 2026"
# TODO: __version__ = "$Revision: 0 $"
__author__ = "Serguei E. Leontiev (leo@sai.msu.ru)"

import enum
import functools
import operator
import unicodedata
from typing import ClassVar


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


class GreekEncoder:
    """Conversion integer to Greek numerals.

    Parameters
    ----------
    number
        The integer to be converted into a Greek numeral is int(number);

    use: str, optional
        Alternative set of Greek digits, keraias, myriad for conversion.

    Heiberg in Almagest use "εϟ" for digits 5 and 90 (default):
    >>> GreekEncoder(195).myriad('unicode', implicit=True)
    'ρϟε'

    But Smyth in "A Greek Grammar For Colleges" use "ϵϙ" for this digits:
    >>> GreekEncoder(195, use="ϵϙ").myriad('unicode', implicit=True)
    'ρϙϵ'

    Heiberg & Smyth use "ϛσ" for digits 6 and 200 (default):
    >>> GreekEncoder(266).myriad('unicode', implicit=True)
    'σξϛ'

    But others may use "ϝς" for this digits:
    >>> GreekEncoder(266, use="ϝς").myriad('unicode', implicit=True)
    'ςξϝ'

    Common parameters of conversion methods
    ---------------------------------------

    fmt: GreekFormat = "latex", optional
        Required output format;

    implicit: bool = False, optional
        Don't marking Greek numerals (for tables or equations);

    modern: bool = False, optional
        Modern, for numbers up to 999, a _keraia_ (κεραία) is placed to the
        upper right; for other cases, a _lower keraia_ is placed to the left;

        Otherwise, mark by a horizontal bar above the numeral, as found in
        manuscripts or their printed editions;

    uppercase: bool = False, optional
        Use uppercase Greek digits/letters (for Myriad notation — only for
        lower part, after Myriad, to avoid ambiguities);

    Exceptions
    ----------
        GreekValueError(ValueError)
    """

    def _cvt_args(
        self, fmt=GreekFormat.LATEX, implicit=False, modern=False, uppercase=False
    ):
        self._fmt = GreekFormat(fmt)
        self._implicit = implicit
        self._modern = modern
        self._uppercase = uppercase

    # TODO: _overlineN = "\N{COMBINING OVERLINE}"  # Bug(?) in macOS Terminal
    _overlineN = "\N{COMBINING CONJOINING MACRON}"
    _overline1 = "\N{COMBINING OVERLINE}"
    myriads = ("\N{GREEK CAPITAL LETTER MU}", "M")
    _myriad_mathml = f"&#{ord(myriads[0])};"
    low_keraias = ("\N{GREEK LOWER NUMERAL SIGN}", ",")
    keraias = (
        "\N{GREEK NUMERAL SIGN}",
        "'",
        "\N{MODIFIER LETTER PRIME}",
        "\N{ACUTE ACCENT}",
    )
    diophantus_seps = (".",)
    zeros = ("\N{GREEK ZERO SIGN}",)
    digits = (
        (
            ("",),
            ("α",),
            ("β",),
            ("γ",),
            ("δ",),
            ("\N{GREEK SMALL LETTER EPSILON}", "\N{GREEK LUNATE EPSILON SYMBOL}"),
            ("\N{GREEK SMALL LETTER STIGMA}", "\N{GREEK SMALL LETTER DIGAMMA}"),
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
            ("σ", "\N{GREEK SMALL LETTER FINAL SIGMA}"),
            ("τ",),
            ("\N{GREEK SMALL LETTER UPSILON}",),
            ("φ",),
            ("χ",),
            ("ψ",),
            ("ω",),
            ("ϡ", "\N{GREEK SMALL LETTER ARCHAIC SAMPI}"),
        ),
    )
    # FIXME: упростить инициализацию без костылей `for _digits, _low_keraias in [(digits, low_keraias...`
    digits += (
        tuple(
            tuple((_low_keraias[0] + d if d else d) for d in v)
            for _digits, _low_keraias in [(digits, low_keraias)]
            for v in _digits[0]
        ),
    )
    _encoder_commands: ClassVar[set[str]] = set()  # TODO: collect commands

    assert len(digits) == 4
    for _d in digits:
        assert len(_d) == 10 and _d[0] == ("",), f"{len(_d)=} {_d[0]=}"
    _rev_digits = functools.reduce(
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
            if u in type(self).myriads:
                self.myriads = (u,)
            elif u in type(self).keraias:
                self.keraias = (u,)
            elif u in type(self).low_keraias:
                self.low_keraias = (u,)
                self.digits = list(self.digits)
                self.digits[3] = [
                    (self.low_keraias[0] + s[0][1:] if s[0] else "",)
                    for s in self.digits[3]
                ]
            else:
                self.digits = list(self.digits)
                p, d = self._rev_digits[u.lower()]
                self.digits[p] = list(self.digits[p])
                self.digits[p][d] = (u,)
                if p == 0:
                    self.digits[3] = list(self.digits[3])
                    self.digits[3][d] = (self.low_keraias[0] + u,)

    def _10k_to_greek(self, number):
        result = ""
        cnt = 0
        while number:
            number, d = divmod(number, 10)
            result = self.digits[cnt][d][0] + result
            cnt += 1
        return result

    def _unicode_overline(self, u):
        if u and u[0] == self.low_keraias[0]:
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
            low += self.keraias[0]
        if fmt.startswith("latex"):
            low = r"\text{" + low + r"}"
            if not modern and not implicit:
                low = r"\overline{" + low + r"\vphantom{Z}}"
        elif not modern and not implicit:
            low = self._unicode_overline(low)
        return low

    _encoder_commands |= {r"\text{", r"\overline{", r"\vphantom{Z}}"}

    def __init__(self, number, use=None):
        number = int(number)
        if use:
            self._patch_tables(use)
        self._value = []
        while number:
            number, d = divmod(number, 10_000)
            self._value.append(self._10k_to_greek(d))

    def diophantus(self, *args, **kwargs):
        """Diophantus’s notation for numbers of arbitrary size.

        Parameters
        ----------
            See common parameters above.

        >>> GreekEncoder(587_571_750_269).diophantus('unicode', implicit=True)
        '͵εωοε.͵ζροε.σξθ'
        >>> GreekEncoder(10**12+1).diophantus('unicode', implicit=True)
        'α...α'
        """
        self._cvt_args(*args, **kwargs)
        if self._implicit or not self._modern:
            suffix = ""
        else:
            suffix = self.keraias[0]
            self._implicit = True
            self._modern = False
        return (
            self.diophantus_seps[0].join(
                [
                    self._low_to_greek(
                        d,
                        fmt=self._fmt,
                        implicit=self._implicit,
                        modern=self._modern,
                        uppercase=self._uppercase,
                    )
                    for d in self._value[::-1]
                ]
            )
            + suffix
        )

    def myriad(self, *args, **kwargs):
        """Myriad notation.

        Parameters
        ----------
            See common parameters above.

        Uppercase - only for lower part, after Myriad, to avoid ambiguities.

        >>> GreekEncoder(10_000).myriad('unicode', implicit=True)
        'αΜ'
        >>> GreekEncoder(8_000_001).myriad('unicode', uppercase=True, implicit=True)
        'ωΜΑ'
        >>> GreekEncoder(841).myriad('unicode', uppercase=True, implicit=True)
        'ΩΜΑ'

        Typically used for numbers not exceeding
        >>> GreekEncoder(99_999_999).myriad('unicode', implicit=True)
        '͵θϡϟθΜ͵θϡϟθ'

        Theoretical maximum
        >>> GreekEncoder(9_999_999_999).myriad('unicode', implicit=True)  # doctest: +SKIP
        '͵ϡ͵ϟ͵θϡϟθΜ͵θϡϟθ'

        >>> GreekEncoder(10_000_000_000).myriad('unicode', implicit=True)
        Traceback (most recent call last):
        ...
        greek_numeral.GreekValueError: argument too large, greater 9_999_999_999...
        """
        self._cvt_args(*args, **kwargs)
        if len(self._value) > 2:
            raise GreekValueError(
                "argument too large, greater 9_999_999_999: {len(self._value)=}"
            )
        assert len(self._value) <= 2
        if not self._value[0]:
            result = ""
        else:
            result = self._low_to_greek(
                self._value[0],
                fmt=self._fmt,
                implicit=self._implicit,
                modern=self._modern,
                uppercase=self._uppercase,
            )
        if len(self._value) == 2:
            if self._fmt == GreekFormat.LATEX:
                result = (
                    r"\overset{\text{"
                    + self._value[1]
                    + r"}}{\mathrm{"
                    + self.myriads[0]
                    + "}}"
                    + result
                )
            elif self._fmt == GreekFormat.MATHML:
                result = (
                    "<math><mover><mn>"
                    + self._myriad_mathml
                    + "</mn><mn>"
                    + self._value[1]
                    + "</mn><!--"
                    + self.myriads[0]
                    + "--></mover><mn>"
                    + result
                    + "</mn></math>"
                )
            else:
                result = self._value[1] + self.myriads[0] + result
        return result

    _encoder_commands |= {
        r"\overset{",
        r"\text{",
        r"\mathrm{",
        "<math><mover><mn>" + _myriad_mathml + "</mn><mn>",
        "</mn><!--",
        "--></mover><mn>",
        "</mn></math>",
    }

    def simple(self, *args, **kwargs):
        """Simple notation.

        Parameters
        ----------
            See common parameters above.

        Examples of numerals from various textbooks on the Ancient Greek
        language (use ",'" as lower keraia and keraia):
        >>> GreekEncoder(2_000, use=",'").simple('unicode', modern=True)
        ",β'"
        >>> GreekEncoder(10_000, use=",'").simple('unicode', modern=True)  # doctest: +SKIP
        ",ι'"
        >>> GreekEncoder(20_000, use=",'").simple('unicode', modern=True)  # doctest: +SKIP
        ",κ'"
        >>> GreekEncoder(50_000, use=",'").simple('unicode', modern=True)  # doctest: +SKIP
        ",ν'"
        >>> GreekEncoder(100_000, use=",'").simple('unicode', modern=True)  # doctest: +SKIP
        ",ρ'"

        Typically used for numbers not exceeding:
        >>> GreekEncoder(9_999, use=",'").simple("unicode", modern=True)
        ",θϡϟθ'"

        Theoretical maximum:
        >>> GreekEncoder(999_999).simple('unicode', implicit=True)  # doctest: +SKIP
        ",ϡ͵ϟ͵θϡϟθ'"

        >>> GreekEncoder(1_000_000).simple('unicode', implicit=True)
        Traceback (most recent call last):
        ...
        greek_numeral.GreekValueError: argument too large, greater 999_999...
        """
        self._cvt_args(*args, **kwargs)
        if len(self._value) > 1:
            raise GreekValueError(
                "argument too large, greater 999_999: {len(self._value)=}"
            )
        return self.myriad(*args, **kwargs)  # TODO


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
    "\N{GREEK CAPITAL LETTER OMICRON}": "O",
    "\N{GREEK CAPITAL LETTER RHO}": "P",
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
    >>> GreekDecoder(",ATIZ")
    GreekDecoder(1_917, 'simple')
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

    _digit_1 = _greek_digits(GreekEncoder.digits[0], 1)
    _digit_10 = _greek_digits(GreekEncoder.digits[1], 10)
    _digit_100 = _greek_digits(GreekEncoder.digits[2], 100)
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


Decoder = GreekDecoder  # Сокращение для greek_numeral.Decoder


class GreekParseError(ValueError):
    def __init__(self, msg, parser):
        super().__init__(
            f"{msg} {parser._pos=} {parser._string[:parser._pos]=}"
            f"\n\t{parser._string[parser._pos:]=}"
            f"\n\t{parser.notation=} {parser._state=}"
        )


class GreekValueError(ValueError):
    pass
