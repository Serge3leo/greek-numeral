# vim:set sw=4 ts=8 et fileencoding=utf8::Кодировка:UTF-8[АБЁЪЯабёъя]
# SPDX-License-Identifier: BSD-2-Clause
# SPDX-FileCopyrightText: 2026 Сергей Леонтьев (leo@sai.msu.ru)
#
"""TODO:XXX

Неформальная структура поддерживаемых греческих чисел:

    греческое-число := { <классическое> | <диофантово> }
    классическое := <блок-10к> [<мириада> <блок-10к>] [<кирея>]
    диофантово := <блок-10к> [<дфнт-разд> <блок-10к>]... [<кирея>]
    блок-10к := [<нижняя-кирея> <цифра-1>]
                [<цифра-100>] [<цифра-10>] [<цифра-1>]
    мириада := ('M' | '\N{Greek capital letter Mu}') [<игнор>...]
    дфнт-разд := '.' [<игнор>...]
    кирея := (',' | '\N{Greek numeral sign}' | ...) [<игнор>...]
    нижняя-кирея := ',' | '\N{Greek lower numeral sign}'
    цифра-1 := "α...θ" [<игнор>...]
    цифра-10 := "ι...ϟ" [<игнор>...]
    цифра-100 := "ρ...ϡ" [<игнор>...]
    игнор := ~{<мириада> | <дфнт-разд> | <кирея> | <нижняя-кирея> |
               <цифра-1> | <цифра-10> | <цифра-100>}
"""

__all__ = ["GreekDecoder", "GreekEncoder", "GreekNotation", "GreekParseError"]
__date__ = "15 December 2026"
#TODO: __version__ = "$Revision: 0 $"
__author__ = ("Сергей Леонтьев (leo@sai.msu.ru)")

import enum
import functools
import operator
import unicodedata


class GreekEncoder:
    _overlineN = '\N{Combining overline}'
    _overlineN = '\N{Combining conjoining macron}'
    _overline1 = '\N{Combining overline}'
    myriad = ('\N{Greek capital letter Mu}', 'M')
    myriad_mathml = f"&#{ord('\N{Greek capital letter Mu}')};"
    low_keraia = ('\N{Greek lower numeral sign}', ',')
    keraia = ('\N{Greek numeral sign}', "'", '\N{Modifier letter prime}',
              '\N{Acute accent}')
    diophantus_sep = ('.',)
    zero = ('\N{Greek zero sign}',)
    digits = (
        (('',), ('α',), ('β',), ('γ',), ('δ',),
         ('\N{greek lunate epsilon symbol}', '\N{Greek small letter epsilon}'),
         ('\N{Greek small letter digamma}', 'ϛ'),  # TODO: неясно, Википедии (вероятно шаблоны) предпочитает стигму
         ('ζ',), ('η',), ('θ',)
        ),
        (('',), ('\N{Greek small letter iota}',),
         ('\N{Greek small letter kappa}',), ('λ',), ('μ',),
         ('\N{Greek small letter nu}',), ('ξ',),
         ('\N{Greek small letter omicron}',), ('π',),
         ('ϟ', 'ϙ')
        ),
        (('',), ('ρ',),
         ('ς', 'σ',),
         ('τ',), ('\N{greek small letter upsilon}',), ('φ',), ('χ',),
         ('ψ',), ('ω',),
         ('ϡ', '\N{Greek small letter archaic sampi}')
        ))
    # FIXME: упростить инициализацию без костылей `for _digits, _low_keraia in [(digits, low_keraia...`
    digits += (tuple(tuple((_low_keraia[0] + d if d else d) for d in v)
                     for _digits, _low_keraia in [(digits, low_keraia)]
                     for v in _digits[0]),)
    encoder_commands = set()

    assert len(digits) == 4
    for _d in digits:
        assert len(_d) == 10 and _d[0] == ('',), f"{len(_d)=} {_d[0]=}"
    rev_digits = functools.reduce(operator.or_,
        [dict.fromkeys(_digits[p][d], (p, d))
         for _digits in [digits] for p in range(4) for d in range(1, 10)],
        dict())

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
                    (self.low_keraia[0] + s[0][1:] if s[0] else '',)
                    for s in self.digits[3]]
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

    def diophantus(self, fmt="latex", implicit=False, modern=False,
                   uppercase=False):
        if implicit or not modern:
            suffix = ""
        else:
            suffix = self.keraia[0]
            implicit = True
            modern = False
        return self.diophantus_sep[0].join([
            self._low_to_greek(d, fmt=fmt, implicit=implicit,
                               modern=modern, uppercase=uppercase)
            for d in self.value[::-1]]) + suffix

    def classic(self, fmt="latex", implicit=False, modern=False,
                uppercase=False):
        assert len(self.value) <= 2
        if not self.value[0]:
            result = ""
        else:
            result = self._low_to_greek(
                self.value[0], fmt=fmt, implicit=implicit, modern=modern,
                uppercase=uppercase)
        if len(self.value) == 2:
            if fmt.startswith("latex"):
                result = (r"\overset{\text{" + self.value[1]
                          + r"}}{\mathrm{" + self.myriad[0] + "}}"
                          + result)
            elif fmt.startswith('mathml'):
                result = ("<math><mover><mn>" + self.myriad_mathml + "</mn><mn>"
                          + self.value[1] + "</mn><!--" + self.myriad[0]
                          + "--></mover>" + result)
            else:
                result = self.value[1] + self.myriad[0] + result
        return result

    encoder_commands |= {r"\overset{", r"\text{", r"\mathrm{",
                       "<math><mover><mn>" + myriad_mathml + "</mn><mn>",
                       "</mn><!--", "--></mover>"}
Encoder = GreekEncoder  # Сокращение для greek_numeral.Encoder


# Расширенная NFKD нормализация для греческих цифр

_greek_nfkd_latex = {
    # Синонимы прописных греческих и латинских букв по LaTeX. Например, в LaTeX
    # отсуствует команда `\Alpha` и рекомендуется использовать символ 'A'.

    '\N{Greek capital letter alpha}': 'A',
    '\N{Greek capital letter beta}': 'B',
    '\N{Greek capital letter epsilon}': 'E',
    '\N{Greek capital letter zeta}': 'Z',
    '\N{Greek capital letter eta}': 'H',
    '\N{Greek capital letter iota}': 'I',
    '\N{Greek capital letter kappa}': 'K',
    '\N{Greek capital letter mu}': 'M',
    '\N{Greek capital letter nu}': 'N',
    '\N{Greek capital letter pi}': 'O',
    '\N{Greek capital letter rho}': 'R',
    '\N{Greek capital letter tau}': 'T',
    '\N{Greek capital letter chi}': 'X',
}
_greek_nfkd_random = {
    # Очень похожие Unicode символы, которые отсутствуют в NFKD нормализации.

    '\N{Greek numeral sign}': '\N{Acute accent}',
    '\N{Greek letter digamma}': 'F',
    '\N{Greek small letter digamma}': 'f',
    '\N{Greek capital letter san}': 'M',
    '\N{Greek capital letter archaic sampi}': 'T',
    '\N{Greek small letter iota}': 'i',
    '\N{Greek small letter kappa}': 'k',
    '\N{Greek small letter nu}': 'v',
    '\N{Greek small letter omicron}': 'o',
    '\N{Greek small letter rho}': 'p',
    '\N{Greek capital letter upsilon}': 'Y',
    '\N{Greek small letter upsilon}': 'u',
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
    res |= set(map(lambda c: unicodedata.normalize('NFKD', c), res))
    return res | set(map(lambda c: greek_nfkd.get(c, c), res))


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
            [dict.fromkeys(greek_equivalence(*d), v*factor)
             for v, d in enumerate(digits) if v],
            dict())

    _digit_1 = _greek_digits(GreekEncoder.digits[0], 1)
    _digit_10 = _greek_digits(GreekEncoder.digits[1], 10)
    _digit_100 = _greek_digits(GreekEncoder.digits[2], 100)
    _myriad = greek_equivalence('M', '\N{Greek capital letter Mu}')
    _low_keraia = greek_equivalence(',', '\N{Greek lower numeral sign}')
    _keraia = greek_equivalence("'", '\N{Greek numeral sign}')
    _diophantus_sep = greek_equivalence('.')
    _notignore = (_digit_1.keys() | _digit_10.keys() | _digit_100.keys()
                 | _myriad | _low_keraia | _keraia | _diophantus_sep)
    assert len(_notignore) == (
                    len(_digit_1) + len(_digit_10) + len(_digit_100)
                    + len(_low_keraia) + len(_keraia)
                    + len(_diophantus_sep))
    assert _myriad == (_digit_10.keys()&_myriad)  # FIXME: неоднозначность имеет место

    def __init__(self, string, notation='any',
                 encoder_commands=GreekEncoder.encoder_commands):
        self._string = functools.reduce(
                        lambda acc, rmv: acc.replace(rmv, ""),
                        encoder_commands, string)
        self.notation = (GreekNotation(notation) if notation != "diophantus"
                         else "_diophantus")
        self._pos = 0
        self._state = GreekState.DIGIT_1000
        self._has_lower = False
        self.value = 0
        while self._pos < len(self._string):
            ch = self._string[self._pos]
            if ch not in self._notignore:
                pass
            elif (ch in self._myriad and self._has_lower
                  and (self.notation == 'any' or self.notation == 'classic')
                  and self._state <= GreekState.SEP):
                self.value *= 10_000
                self.notation = 'myriad'
                self._state = GreekState.DIGIT_1000
            elif (ch in self._diophantus_sep and
                  (self.notation == 'any' or self.notation == 'diophantus'
                   or self.notation == '_diophantus') and
                  self._state <= GreekState.SEP):
                self.value *= 10_000
                self.notation = 'diophantus'
                self._state = GreekState.DIGIT_1000
            elif (ch in self._low_keraia and
                  self._state <= GreekState.DIGIT_1000):
                self._pos += 1
                while (ch := self._string[self._pos:self._pos + 1]) not in self._notignore:
                    self._pos += 1
                if ch not in self._digit_1:
                    raise GreekParseError(f"Low keraia: unexpected digit",
                                          self)
                self.value += 1000*self._digit_1[ch]
                self._state = GreekState.DIGIT_100
            elif (ch in self._digit_100 and
                  self._state <= GreekState.DIGIT_100):
                self.value += self._digit_100[ch]
                self._state = GreekState.DIGIT_10
            elif (ch in self._digit_10 and
                  self._state <= GreekState.DIGIT_10):
                self.value += self._digit_10[ch]
                self._state = GreekState.DIGIT_1
            elif (ch in self._digit_1 and
                  self._state <= GreekState.DIGIT_1):
                self.value += self._digit_1[ch]
                self._state = GreekState.SEP
            elif (ch in self._keraia
                  and (self._state > GreekState.DIGIT_1000
                       or self.notation == 'diophantus')):
                self._pos += 1
                break
            else:
                raise GreekParseError(f"Unexpected symbol", self)
            self._has_lower |= ch.islower()
            self._pos += 1
        if (self.notation == 'any' or self.notation == 'classic' or
            self.notation == '_diophantus'):
            self.notation = 'simple'
Decoder = GreekDecoder  # Сокращение для greek_numeral.Decoder

class GreekParseError(ValueError):
    def __init__(self, msg, parser):
        super().__init__(
            f"{msg} {parser._pos=} {parser._string[:parser._pos]=}"
            f"\n\t{parser._string[parser._pos:]=}"
            f"\n\t{parser.notation=} {parser._state=}")
ParseError = GreekParseError  # Сокращение для greek_numeral.ParseError
