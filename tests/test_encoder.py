# vim:set sw=4 ts=8 et fileencoding=utf8:
# SPDX-License-Identifier: BSD-2-Clause
# SPDX-FileCopyrightText: 2026 Serguei E. Leontiev (leo@sai.msu.ru)
"""TODO:XXX"""

import pytest

import greek_numeral
from greek_numeral import *


@pytest.mark.parametrize(
    "arabic, greek",
    [
        (0, ""),
        (1, "α"),
        (2345, "\N{GREEK LOWER NUMERAL SIGN}βτμ\N{GREEK SMALL LETTER EPSILON}"),
        (6000, "\N{GREEK LOWER NUMERAL SIGN}\N{GREEK SMALL LETTER STIGMA}"),
        (708, "ψη"),
        (90, "ϟ"),
        (9999, "͵θϡϟθ"),
    ],
)
def test_10k_to_greek(arabic, greek):
    assert GreekEncoder("unicode", implicit=True).cvt(arabic) == greek


@pytest.mark.parametrize(
    "fn, chr1, chrs",
    [
        (greek_numeral._encoder.combining_overline, "\N{COMBINING OVERLINE}", None),
        (
            greek_numeral._encoder.conjoining_macron,
            "\N{COMBINING MACRON}",
            "\N{COMBINING CONJOINING MACRON}",
        ),
        (
            greek_numeral._encoder.hybrid_conjoining_macron,
            "\N{COMBINING MACRON}",
            (
                "\N{COMBINING MACRON LEFT HALF}",
                "\N{COMBINING CONJOINING MACRON}",
                "\N{COMBINING MACRON RIGHT HALF}",
            ),
        ),
    ],
)
def test_overline(fn, chr1, chrs):
    if chrs is None:
        chrs = chr1
    if not isinstance(chrs, tuple):
        chrs = (chrs, chrs, chrs)

    class chrGreekEncoder(GreekEncoder):
        def unicode_overline(self, u: str) -> str:
            return fn(u, self.low_keraia)

    ccvt = chrGreekEncoder("unicode", modern=False).cvt
    assert ccvt(0) == ""
    assert ccvt(1) == "α" + chr1
    assert ccvt(1000) == "\N{GREEK LOWER NUMERAL SIGN}" + "α" + chr1
    assert ccvt(708) == "ψ" + chrs[0] + "η" + chrs[-1]
    assert ccvt(444) == "υ" + chrs[0] + "μ" + chrs[1] + "δ" + chrs[2]


def test_exception():
    assert (
        GreekEncoder("unicode", "simple", implicit=True).cvt(10**6 - 1) == "͵ϡ͵ϟ͵θϡϟθ"
    )
    with pytest.raises(GreekValueError):
        GreekEncoder("unicode", "simple", implicit=True).cvt(10**6)
    assert GreekEncoder("unicode", implicit=True).cvt(10**10 - 1) == "͵ϡ͵ϟ͵θϡϟθΜ͵θϡϟθ"
    with pytest.raises(GreekValueError):
        GreekEncoder("unicode", implicit=True).cvt(10**10)


def test_use():
    av = 10800
    exp_dflt = "αΜω\N{GREEK NUMERAL SIGN}"
    exp_use = "αMω'"
    assert exp_dflt != exp_use
    assert GreekEncoder("unicode", modern=True).cvt(av) == exp_dflt
    assert (
        GreekEncoder(
            "unicode",
            modern=True,
            use="\N{COMMA}\N{LATIN CAPITAL LETTER M}\N{APOSTROPHE}",
        ).cvt(av)
        == exp_use
    )


def test_keraias():
    # https://archive.org/details/greekgrammarforc0000herb/page/104/mode/2up
    # "A Greek Grammar For Colleges" by Herbert Weir Smyth, 1920
    #
    # From 1 to 999 a stroke stands above the letter, for 1000’s the same signs
    # are used but with the stroke below the letter (αʹ = 1, ͵α = 1000). Only
    # the last letter in any given series has the stroke above: ρνζʹ 157, υαʹ
    # 401, ͵αϡιʹ 1910...

    smpl = GreekEncoder("unicode", "simple", modern=True)
    assert smpl.cvt(1) == "α\N{GREEK NUMERAL SIGN}"
    assert smpl.cvt(1000) == "\N{GREEK LOWER NUMERAL SIGN}α"
    assert smpl.cvt(157) == "ρνζ\N{GREEK NUMERAL SIGN}"
    assert smpl.cvt(401) == "υα\N{GREEK NUMERAL SIGN}"
    assert smpl.cvt(1910) == "\N{GREEK LOWER NUMERAL SIGN}αϡι\N{GREEK NUMERAL SIGN}"
    assert smpl.cvt(10_000) == "\N{GREEK LOWER NUMERAL SIGN}ι"
    assert smpl.cvt(20_000) == "\N{GREEK LOWER NUMERAL SIGN}κ"
    assert smpl.cvt(100_000) == "\N{GREEK LOWER NUMERAL SIGN}ρ"

    assert smpl.cvt(50_000) == "\N{GREEK LOWER NUMERAL SIGN}ν"  # Славятинская

    assert smpl.cvt(1001) == "\N{GREEK LOWER NUMERAL SIGN}αα\N{GREEK NUMERAL SIGN}"
    assert smpl.cvt(900_000) == "\N{GREEK LOWER NUMERAL SIGN}ϡ"
    assert (
        smpl.cvt(999_000)
        == "\N{GREEK LOWER NUMERAL SIGN}ϡ\N{GREEK LOWER NUMERAL SIGN}ϟ"
        "\N{GREEK LOWER NUMERAL SIGN}θ"
    )
    assert (
        smpl.cvt(999_900)
        == "\N{GREEK LOWER NUMERAL SIGN}ϡ\N{GREEK LOWER NUMERAL SIGN}ϟ"
        "\N{GREEK LOWER NUMERAL SIGN}θϡ\N{GREEK NUMERAL SIGN}"
    )


def test_myriad_keraias():
    mrd = GreekEncoder("unicode", modern=True)
    assert mrd.cvt(10_000) == "α\N{GREEK CAPITAL LETTER MU}"
    assert mrd.cvt(10_001) == "α\N{GREEK CAPITAL LETTER MU}α\N{GREEK NUMERAL SIGN}"
    assert (
        mrd.cvt(11_000) == "α\N{GREEK CAPITAL LETTER MU}\N{GREEK LOWER NUMERAL SIGN}α"
    )
    assert (
        mrd.cvt(11_001)
        == "α\N{GREEK CAPITAL LETTER MU}\N{GREEK LOWER NUMERAL SIGN}αα\N{GREEK NUMERAL SIGN}"
    )


def test_diophantus_keraias():
    dphnt = GreekEncoder("unicode", "diophantus", modern=True)
    assert dphnt.cvt(10_000) == "α."
    assert dphnt.cvt(10_001) == "α.α\N{GREEK NUMERAL SIGN}"
    assert dphnt.cvt(11_000) == "α.\N{GREEK LOWER NUMERAL SIGN}α"
    assert dphnt.cvt(11_001) == "α.\N{GREEK LOWER NUMERAL SIGN}αα\N{GREEK NUMERAL SIGN}"
    assert dphnt.cvt(10_000_0000) == "α.."
    assert dphnt.cvt(10_001_0000) == "α.α."

    zdphnt = GreekEncoder(
        "unicode", "diophantus", modern=True, use="\N{GREEK ZERO SIGN}"
    )
    assert zdphnt.cvt(10_000) == "α.𐆊"
    assert zdphnt.cvt(10_001) == "α.α\N{GREEK NUMERAL SIGN}"
    assert zdphnt.cvt(10_000_0000) == "α.𐆊.𐆊"
    assert zdphnt.cvt(10_001_0000) == "α.α.𐆊"


def test_complex():
    assert (
        GreekEncoder().cvt(10800)
        == r"\overset{\text{α}}{\mathrm{"
        + GreekEncoder._myriad_latex
        + r"}}\overline{\text{ω}^{{}^{{}^{}}}}"
    )
    assert (
        GreekEncoder(uppercase=True).cvt(10800)
        == r"\overset{\text{α}}{\mathrm{"
        + GreekEncoder._myriad_latex
        + r"}}\overline{\text{Ω}^{{}^{{}^{}}}}"
    )
    assert (
        GreekEncoder("unicode").cvt(10800)
        == "α\N{GREEK CAPITAL LETTER MU}ω\N{GREEK NUMERAL SIGN}"
    )
    assert (
        GreekEncoder("unicode", uppercase=True).cvt(10800)
        == "α\N{GREEK CAPITAL LETTER MU}Ω\N{GREEK NUMERAL SIGN}"
    )

    assert GreekEncoder().cvt(1917) == r"\overline{\text{͵αϡιζ}^{{}^{{}^{}}}}"
    assert (
        GreekEncoder(uppercase=True).cvt(1917)
        == r"\overline{\text{͵ΑϠΙΖ}^{{}^{{}^{}}}}"
    )
    assert (
        GreekEncoder("unicode").cvt(1917)
        == "\N{GREEK LOWER NUMERAL SIGN}αϡιζ\N{GREEK NUMERAL SIGN}"
    )
    assert (
        GreekEncoder("unicode", uppercase=True).cvt(1917)
        == "\N{GREEK LOWER NUMERAL SIGN}ΑϠΙΖ\N{GREEK NUMERAL SIGN}"
    )
    assert (
        GreekEncoder("unicode", implicit=True).cvt(1917)
        == "\N{GREEK LOWER NUMERAL SIGN}αϡιζ"
    )

    assert (
        GreekEncoder("unicode").cvt(1234_5678)
        == "͵ασλδ\N{GREEK CAPITAL LETTER MU}\N{GREEK LOWER NUMERAL SIGN}εχοη\N{GREEK NUMERAL SIGN}"
    )
    assert (
        GreekEncoder("unicode", "diophantus").cvt(1234_5678_9012) == "͵ασλδ.͵εχοη.͵θιβʹ"
    )


def test_unicode_combining_overline():
    egrc = greek_numeral.Encoder("unicode", implicit=True)
    dgrc = greek_numeral.Decoder()
    n = 191711
    g = egrc.cvt(n)
    for lf in (
        greek_numeral._encoder.combining_overline,
        greek_numeral._encoder.conjoining_macron,
    ):
        print(f"{lf=}")
        o = lf(g)
        assert len(o) == 2 * len(g)
        assert dgrc.cvt(g) == dgrc.cvt(o)
