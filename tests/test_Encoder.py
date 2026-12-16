# vim:set sw=4 ts=8 et fileencoding=utf8:
# SPDX-License-Identifier: BSD-2-Clause
# SPDX-FileCopyrightText: 2026 Serguei E. Leontiev (leo@sai.msu.ru)
"""TODO:XXX"""

from greek_numeral import *


def test_10k_to_greek():
    assert GreekEncoder(0)._10k_to_greek(1) == "α"
    assert (
        GreekEncoder(0)._10k_to_greek(2345)  # FIXME: когда определимся
        == "\N{GREEK LOWER NUMERAL SIGN}βτμ\N{GREEK LUNATE EPSILON SYMBOL}"
        or GreekEncoder(0)._10k_to_greek(2345)
        == "\N{GREEK LOWER NUMERAL SIGN}βτμ\N{GREEK SMALL LETTER EPSILON}"
    )
    assert (
        GreekEncoder(0)._10k_to_greek(6000)  # FIXME: когда определимся
        == "\N{GREEK LOWER NUMERAL SIGN}\N{GREEK SMALL LETTER DIGAMMA}"
        or GreekEncoder(0)._10k_to_greek(6000) == "\N{GREEK LOWER NUMERAL SIGN}Ϛ"
    )
    assert GreekEncoder(0)._10k_to_greek(708) == "ψη"
    assert GreekEncoder(0)._10k_to_greek(90) == "ϟ"
    assert GreekEncoder(0)._10k_to_greek(9999) == "͵θϡϟθ"


def test_use():
    assert (
        GreekEncoder(10800).classic()
        == r"\overset{\text{α}}{\mathrm{"
        + GreekEncoder.myriad[0]
        + r"}}\overline{\text{ω}}"
    )
    assert (
        GreekEncoder(10800).classic(uppercase=True)
        == r"\overset{\text{α}}{\mathrm{"
        + GreekEncoder.myriad[0]
        + r"}}\overline{\text{Ω}}"
    )
    assert GreekEncoder(10800).classic("unicode") == "α\N{GREEK CAPITAL LETTER MU}ω̅"
    assert (
        GreekEncoder(10800).classic("unicode", uppercase=True)
        == "α\N{GREEK CAPITAL LETTER MU}Ω̅"
    )

    assert GreekEncoder(1917).classic() == r"\overline{\text{͵αϡιζ}}"
    assert GreekEncoder(1917).classic(uppercase=True) == r"\overline{\text{͵ΑϠΙΖ}}"
    assert GreekEncoder(1917).classic("unicode") == "͵α︦ϡ︦ι︦ζ"
    assert GreekEncoder(1917).classic("unicode", uppercase=True) == "͵Α︦Ϡ︦Ι︦Ζ"
    assert GreekEncoder(1917).classic("unicode", implicit=True) == "͵αϡιζ"

    assert (
        GreekEncoder(1234_5678).classic("unicode")
        == "͵αςλδ\N{GREEK CAPITAL LETTER MU}͵ϵ︦χ︦ο︦η"
    )
    assert GreekEncoder(1234_5678_9012).diophantus("unicode") == "͵α︦ς︦λ︦δ.͵ϵ︦χ︦ο︦η.͵θ︦ι︦β"


def test_complex():
    assert (
        GreekEncoder(10800).classic()
        == r"\overset{\text{α}}{\mathrm{"
        + GreekEncoder.myriad[0]
        + r"}}\overline{\text{ω}}"
    )
    assert (
        GreekEncoder(10800).classic(uppercase=True)
        == r"\overset{\text{α}}{\mathrm{"
        + GreekEncoder.myriad[0]
        + r"}}\overline{\text{Ω}}"
    )
    assert GreekEncoder(10800).classic("unicode") == "α\N{GREEK CAPITAL LETTER MU}ω̅"
    assert (
        GreekEncoder(10800).classic("unicode", uppercase=True)
        == "α\N{GREEK CAPITAL LETTER MU}Ω̅"
    )

    assert GreekEncoder(1917).classic() == r"\overline{\text{͵αϡιζ}}"
    assert GreekEncoder(1917).classic(uppercase=True) == r"\overline{\text{͵ΑϠΙΖ}}"
    assert GreekEncoder(1917).classic("unicode") == "͵α︦ϡ︦ι︦ζ"
    assert GreekEncoder(1917).classic("unicode", uppercase=True) == "͵Α︦Ϡ︦Ι︦Ζ"
    assert GreekEncoder(1917).classic("unicode", implicit=True) == "͵αϡιζ"

    assert (
        GreekEncoder(1234_5678).classic("unicode")
        == "͵αςλδ\N{GREEK CAPITAL LETTER MU}͵ϵ︦χ︦ο︦η"
    )
    assert GreekEncoder(1234_5678_9012).diophantus("unicode") == "͵α︦ς︦λ︦δ.͵ϵ︦χ︦ο︦η.͵θ︦ι︦β"
