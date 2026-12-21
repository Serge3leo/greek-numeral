# vim:set sw=4 ts=8 et fileencoding=utf8:
# SPDX-License-Identifier: BSD-2-Clause
# SPDX-FileCopyrightText: 2026 Serguei E. Leontiev (leo@sai.msu.ru)
"""TODO:XXX"""

import pytest

from greek_numeral import *


def test_10k_to_greek():
    enc = GreekEncoder("unicode", implicit=True)
    assert enc.cvt(1) == "α"
    assert (
        enc.cvt(2345) == "\N{GREEK LOWER NUMERAL SIGN}βτμ\N{GREEK SMALL LETTER EPSILON}"
    )
    assert enc.cvt(6000) == "\N{GREEK LOWER NUMERAL SIGN}\N{GREEK SMALL LETTER STIGMA}"
    assert enc.cvt(708) == "ψη"
    assert enc.cvt(90) == "ϟ"
    assert enc.cvt(9999) == "͵θϡϟθ"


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


def test_complex():
    assert (
        GreekEncoder().cvt(10800)
        == r"\overset{\text{α}}{\mathrm{"
        + GreekEncoder.myriad
        + r"}}\overline{\mathstrut\text{ω}}"
    )
    assert (
        GreekEncoder(uppercase=True).cvt(10800)
        == r"\overset{\text{α}}{\mathrm{"
        + GreekEncoder.myriad
        + r"}}\overline{\mathstrut\text{Ω}}"
    )
    assert GreekEncoder("unicode").cvt(10800) == "α\N{GREEK CAPITAL LETTER MU}ω̅"
    assert (
        GreekEncoder("unicode", uppercase=True).cvt(10800)
        == "α\N{GREEK CAPITAL LETTER MU}Ω̅"
    )

    assert GreekEncoder().cvt(1917) == r"\overline{\mathstrut\text{͵αϡιζ}}"
    assert (
        GreekEncoder(uppercase=True).cvt(1917) == r"\overline{\mathstrut\text{͵ΑϠΙΖ}}"
    )
    assert GreekEncoder("unicode").cvt(1917) == "͵α︦ϡ︦ι︦ζ"
    assert GreekEncoder("unicode", uppercase=True).cvt(1917) == "͵Α︦Ϡ︦Ι︦Ζ"
    assert GreekEncoder("unicode", implicit=True).cvt(1917) == "͵αϡιζ"

    assert (
        GreekEncoder("unicode").cvt(1234_5678)
        == "͵ασλδ\N{GREEK CAPITAL LETTER MU}͵ε︦χ︦ο︦η"
    )
    assert (
        GreekEncoder("unicode", "diophantus").cvt(1234_5678_9012) == "͵α︦σ︦λ︦δ.͵ε︦χ︦ο︦η.͵θ︦ι︦β"
    )
