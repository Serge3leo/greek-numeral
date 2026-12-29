# vim:set sw=4 ts=8 et fileencoding=utf8:
# SPDX-License-Identifier: BSD-2-Clause
# SPDX-FileCopyrightText: 2026 Serguei E. Leontiev (leo@sai.msu.ru)

import functools
import operator

from ._common import GreekFormat, GreekNotation


class GreekEncoder:
    """Conversion integer to Greek numerals.

    Parameters
    ----------
    fmt: GreekFormat = "latex", optional
        Required output format;

    notation: GreekNotation = "myriad", optional
        Required output notation;

    implicit: bool = False, optional
        Don't marking Greek numerals (for tables or equations);

    modern: bool, optional
        Modern, for last digit of number up to ϡ (900), a _keraia_ (κεραία) is
        placed to the upper right; for other cases, a _lower keraia_ is placed
        to the left (default for "unicode")[1][2];

        Otherwise, mark by a horizontal bar above the numeral, as found in
        manuscripts or their printed editions (default for "latex" or
        "mathml");

    uppercase: bool = False, optional
        Use uppercase Greek digits/letters (for Myriad notation — only for
        lower part, after Myriad, to avoid ambiguities);

    use: str, optional
        Alternative set of Greek digits, keraias or myriad for conversion.

    Examples
    --------
    Heiberg in Almagest use "εϟ" for digits 5 and 90 (default[3]):
    >>> GreekEncoder("unicode", implicit=True).cvt(195)
    'ρϟε'

    But Smyth in "A Greek Grammar For Colleges" use "ϵϙ" for this digits:
    >>> GreekEncoder("unicode", implicit=True, use="ϵϙ").cvt(195)
    'ρϙϵ'

    Heiberg & Smyth use "ϛσ" for digits 6 and 200 (default):
    >>> GreekEncoder('unicode', implicit=True).cvt(266)
    'σξϛ'

    But others may use "ϝς" for this digits (warning: in some fonts, the
    symbols STIGMA and FINAL SIGMA are very similar):
    >>> GreekEncoder('unicode', implicit=True, use="ϝς").cvt(266)
    'ςξϝ'

    References
    ----------
    [1] Славятинская М. Н. Учебник древнегреческого языка. Изд. 2-е,
        исправленное и дополненное. — М.: Филоматис, 2003, с. 504-506.
    [2] Smyth, Herbert Weir (1920). "Part I: Letters, Sounds, Syllables,
        Accent". A Greek Grammar for Colleges. Cambridge, Massachusetts:
        American Book Co.  § 347-348
        https://www.perseus.tufts.edu/hopper/text?doc=Perseus:text:1999.04.0007:smythp=347
        https://www.perseus.tufts.edu/hopper/text?doc=Perseus:text:1999.04.0007:smythp=348
    [3] Ptolemy, Almagest by Heiberg (publisher), 1898
        https://commons.wikimedia.org/wiki/File:Almagest_Complete,_Heiberg.pdf
    """

    def __init__(
        self,
        fmt: GreekFormat = GreekFormat.LATEX,
        notation: GreekNotation = GreekNotation.MYRIAD,
        implicit: bool = False,
        modern: bool | None = None,
        uppercase: bool = False,
        use: str | None = None,
    ):
        self.fmt = GreekFormat(fmt)
        self.notation = GreekNotation(notation)
        self.implicit = implicit
        if modern is None:
            self.modern = self.fmt == GreekFormat.UNICODE
        else:
            self.modern = modern
        self.uppercase = uppercase
        if use:
            self._patch_tables(use)

    _encoder_commands = ()
    _myriad_tuple = ("\N{GREEK CAPITAL LETTER MU}", "M")
    _low_keraia_tuple = ("\N{GREEK LOWER NUMERAL SIGN}", ",")
    _keraia_tuple = (
        "\N{GREEK NUMERAL SIGN}",
        "'",
        "\N{MODIFIER LETTER PRIME}",
        "\N{ACUTE ACCENT}",
    )
    _diophantus_sep_tuple = (".",)
    _zero_tuple = ("", "\N{GREEK ZERO SIGN}", "\N{GREEK CAPITAL LETTER OMICRON}")
    _digits_tuple = (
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
            ("\N{GREEK SMALL LETTER PHI}", "\N{GREEK PHI SYMBOL}"),
            ("χ",),
            ("ψ",),
            ("ω",),
            ("ϡ", "\N{GREEK SMALL LETTER ARCHAIC SAMPI}"),
        ),
    )

    assert len(_digits_tuple) == 3
    for _d in _digits_tuple:
        assert len(_d) == 10 and _d[0] == ("",), f"{len(_d)=} {_d[0]=}"

    myriad = _myriad_tuple[0]
    _myriad_latex = "\N{LATIN CAPITAL LETTER M}"  # FIXME
    _myriad_mathml = f"&#{ord(myriad)};"
    low_keraia = _low_keraia_tuple[0]
    keraia = _keraia_tuple[0]
    diophantus_sep = _diophantus_sep_tuple[0]
    zero = _zero_tuple[0]

    # FIXME: упростить инициализацию без костылей `for _digits in [digits_tuple...`
    _rev_digits = functools.reduce(
        operator.or_,
        [
            dict.fromkeys(_digits[p][d], (p, d))
            for _digits in [_digits_tuple]
            for p in range(3)
            for d in range(1, 10)
        ],
        {},
    )
    digits = tuple(
        tuple(_digits[p][d][0] for d in range(10))
        for _digits in [_digits_tuple]
        for p in range(3)
    )

    def _patch_tables(self, use):
        for u in use:
            if u in self._myriad_tuple:
                self.myriad = u
                self._myriad_mathml = f"&#{ord(self.myriad)};"
            elif u in self._keraia_tuple:
                self.keraia = u
            elif u in self._low_keraia_tuple:
                self.low_keraia = u
            elif u in self._zero_tuple:
                self.zero = u
            else:
                self.digits = list(self.digits)
                p, d = self._rev_digits[u.lower()]
                self.digits[p] = list(self.digits[p])
                self.digits[p][d] = u

    def _cvt_segment(self, number, maxlen, maxnum, implicit, uppercase, zero):
        if not number:
            return zero
        s = str(number)
        l = len(s)
        if l > maxlen:
            raise GreekValueError(f"argument too large, greater {maxnum} {l=}")
        res = "".join(
            [
                ("" if (l - 1 - i) < 3 or "0" == s[i] else self.low_keraia)
                + self.digits[(l - 1 - i) % 3][int(s[i])]
                for i in range(l)
            ]
        )
        if not implicit and self.modern and res[-2:-1] != self.low_keraia:
            res += self.keraia
        if uppercase:
            res = res.upper()
        if self.fmt == GreekFormat.LATEX:
            res = r"\text{" + res + r"}"
            if not self.modern and not implicit:
                res = self.latex_overline(res)
        elif self.fmt == GreekFormat.MATHML:
            res = "<mn>" + res + "</mn>"
            if not self.modern and not implicit:
                res = self.mathml_overline(res)
        elif not self.modern and not implicit:
            res = self.unicode_overline(res)
        return res

    _encoder_commands = tuple(
        set(_encoder_commands)
        | {
            r"\text{",
            r"\overline{",
            r"\mathstrut",
            "<mover accent='false'>",
            "mover>",
            "<mo>&macr;</mo>",
        }
    )

    def cvt(self, number: int, *, _implicit: bool | None = None) -> str:
        r"""Conversion integer to Greek numerals.

        Parameters
        ----------
        number
            The integer to be converted into a Greek numeral is int(number).

        _implicit
            Internal argument.

        Returns
        -------
        str
            Result conversion.

        Raises
        ------
        GreekValueError(ValueError)
            If number greater 10**10 - 1 for myriad notation or greater 10**6 - 1
            for simple notation.

        Examples
        --------
        Examples `use=",M'"` to replace "\N{GREEK LOWER NUMERAL SIGN}\N{GREEK
        CAPITAL LETTER MU}\N{GREEK NUMERAL SIGN}" with ",M'".

        >>> smpl = GreekEncoder("unicode", "simple", use=",'", modern=True)
        >>> smpl.cvt(10**4)
        ',ι'
        >>> smpl.cvt(10**6 - 1)
        ",ϡ,ϟ,θϡϟθ'"
        >>> smpl.cvt(10**6)
        Traceback (most recent call last):
        ...
        greek_numeral._encoder.GreekValueError: argument too large, greater 999_999...

        >>> mrd = GreekEncoder(use=",M")
        >>> print(mrd.cvt(10**8))
        \overset{\text{,ι}}{\mathrm{M}}
        >>> print(mrd.cvt(10**10 - 1))
        \overset{\text{,ϡ,ϟ,θϡϟθ}}{\mathrm{M}}\overline{\text{,θϡϟθ}^{{}^{{}^{}}}}
        >>> print(mrd.cvt(10**10))
        Traceback (most recent call last):
        ...
        greek_numeral._encoder.GreekValueError: argument too large, greater 9_999_999_999...

        >>> dphnt = GreekEncoder("unicode", "diophantus", use=",", implicit=True)
        >>> dphnt.cvt(5875_7175_0269)
        ',εωοε.,ζροε.σξθ'
        >>> dphnt.cvt(10**63)
        ',α...............'
        >>> zdphnt = GreekEncoder("unicode", "diophantus", use=",\N{GREEK ZERO SIGN}", implicit=True)
        >>> zdphnt.cvt(10**63)
        ',α.𐆊.𐆊.𐆊.𐆊.𐆊.𐆊.𐆊.𐆊.𐆊.𐆊.𐆊.𐆊.𐆊.𐆊.𐆊'
        """
        number = int(number)
        if _implicit is None:
            _implicit = self.implicit
        if self.notation == GreekNotation.SIMPLE or number < 10_000:
            return self._cvt_segment(
                number,
                6,
                "999_999",
                implicit=_implicit,
                uppercase=self.uppercase,
                zero=self.zero,
            )
        nhigh, nlow = divmod(number, 10_000)
        if self.notation == GreekNotation.MYRIAD:
            low = self._cvt_segment(
                nlow,
                4,
                "INTERNAL ERROR",
                implicit=_implicit,
                uppercase=self.uppercase,
                zero="",
            )
            high = self._cvt_segment(
                nhigh,
                6,
                "9_999_999_999",
                implicit=True,
                uppercase=False,
                zero="INTERNAL ERROR",
            )
            if self.fmt == GreekFormat.UNICODE:
                return high + self.myriad + low
            elif self.fmt == GreekFormat.MATHML:
                return (
                    "<math><mover><mn>"
                    + self._myriad_mathml
                    + "</mn><mn>"
                    + high
                    + "</mn><!--"
                    + self.myriad
                    + "--></mover>"
                    + low
                    + "</math>"
                )
            return r"\overset{" + high + r"}{\mathrm{" + self._myriad_latex + "}}" + low
        low = self._cvt_segment(
            nlow,
            4,
            "INTERNAL ERROR",
            implicit=_implicit,
            uppercase=self.uppercase,
            zero=self.zero,
        )
        high = self.cvt(nhigh, _implicit=(self.modern or _implicit))
        return high + self.diophantus_sep + low

    _encoder_commands = tuple(
        set(_encoder_commands)
        | {
            "math>",
            "mover>",
            "mn>",
            r"\overset{",
            r"\mathrm{",
        }
    )

    def latex_overline(self, u: str) -> str:
        return r"\overline{" + u + r"^{{}^{{}^{}}}}"

    _encoder_commands = tuple(set(_encoder_commands) | {r"\overline{"})

    def mathml_overline(self, u: str) -> str:
        return "<mover accent='false'>" + u + "<mo>&macr;</mo></mover>"

    _encoder_commands = tuple(
        set(_encoder_commands) | {"<mover accent='false'>", "<mo>&macr;</mo></mover>"}
    )

    def unicode_overline(self, u: str) -> str:
        return conjoining_macron(u, prefix=self.low_keraia)


def combining_overline(u: str, prefix="") -> str:
    r"""Unicode overline by \N{COMBINING OVERLINE}"""
    if prefix and u.startswith(prefix):
        return prefix + combining_overline(u[len(prefix) :])
    return "".join(c + "\N{COMBINING OVERLINE}" for c in u)


def conjoining_macron(u: str, prefix="") -> str:
    r"""Unicode overline by \N{COMBINING CONJOINING MACRON} provides a
    straight, continuous line as described Unicode 5.1 (2008, see L2/07-085R).
    """
    if prefix and u.startswith(prefix):
        return prefix + conjoining_macron(u[len(prefix) :])
    return (
        "".join(c + "\N{COMBINING CONJOINING MACRON}" for c in u)
        if len(u) != 1
        else u + "\N{COMBINING MACRON}"
    )


def hybrid_conjoining_macron(u: str, prefix="") -> str:
    r"""Unicode overline by \N{COMBINING MACRON LEFT HALF}, \N{COMBINING
    CONJOINING MACRON} and \N{COMBINING MACRON RIGHT HALF} provides a straight,
    continuous line as described Unicode 5.1 (2008, see L2/07-085R).

    Warning: This option is more consistent with Greek numerals, but in some
    fonts the interpretation of left/right is different.
    """
    if prefix and u.startswith(prefix):
        return prefix + hybrid_conjoining_macron(u[len(prefix) :])
    if len(u) > 1:
        return (
            u[0]
            + "\N{COMBINING MACRON LEFT HALF}"
            + "\N{COMBINING CONJOINING MACRON}".join(u[1:])
            + "\N{COMBINING MACRON RIGHT HALF}"
        )
    return u + "\N{COMBINING MACRON}" if u else u


class GreekValueError(ValueError):
    pass
