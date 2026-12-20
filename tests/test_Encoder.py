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
        or GreekEncoder(0)._10k_to_greek(6000)
        == "\N{GREEK LOWER NUMERAL SIGN}\N{GREEK SMALL LETTER STIGMA}"
    )
    assert GreekEncoder(0)._10k_to_greek(708) == "ψη"
    assert GreekEncoder(0)._10k_to_greek(90) == "ϟ"
    assert GreekEncoder(0)._10k_to_greek(9999) == "͵θϡϟθ"


def test_use():
    assert (
        GreekEncoder(10800).myriad()
        == r"\overset{\text{α}}{\mathrm{"
        + GreekEncoder.myriads[0]
        + r"}}\overline{\text{ω}\vphantom{Z}}"
    )
    assert (
        GreekEncoder(10800).myriad(uppercase=True)
        == r"\overset{\text{α}}{\mathrm{"
        + GreekEncoder.myriads[0]
        + r"}}\overline{\text{Ω}\vphantom{Z}}"
    )
    assert GreekEncoder(10800).myriad("unicode") == "α\N{GREEK CAPITAL LETTER MU}ω̅"
    assert (
        GreekEncoder(10800).myriad("unicode", uppercase=True)
        == "α\N{GREEK CAPITAL LETTER MU}Ω̅"
    )

    assert GreekEncoder(1917).myriad() == r"\overline{\text{͵αϡιζ}\vphantom{Z}}"
    assert (
        GreekEncoder(1917).myriad(uppercase=True)
        == r"\overline{\text{͵ΑϠΙΖ}\vphantom{Z}}"
    )
    assert GreekEncoder(1917).myriad("unicode") == "͵α︦ϡ︦ι︦ζ"
    assert GreekEncoder(1917).myriad("unicode", uppercase=True) == "͵Α︦Ϡ︦Ι︦Ζ"
    assert GreekEncoder(1917).myriad("unicode", implicit=True) == "͵αϡιζ"

    assert (
        GreekEncoder(1234_5678).myriad("unicode")
        == "͵ασλδ\N{GREEK CAPITAL LETTER MU}͵ε︦χ︦ο︦η"
    )
    assert GreekEncoder(1234_5678_9012).diophantus("unicode") == "͵α︦σ︦λ︦δ.͵ε︦χ︦ο︦η.͵θ︦ι︦β"


def test_complex():
    assert (
        GreekEncoder(10800).myriad()
        == r"\overset{\text{α}}{\mathrm{"
        + GreekEncoder.myriads[0]
        + r"}}\overline{\text{ω}\vphantom{Z}}"
    )
    assert (
        GreekEncoder(10800).myriad(uppercase=True)
        == r"\overset{\text{α}}{\mathrm{"
        + GreekEncoder.myriads[0]
        + r"}}\overline{\text{Ω}\vphantom{Z}}"
    )
    assert GreekEncoder(10800).myriad("unicode") == "α\N{GREEK CAPITAL LETTER MU}ω̅"
    assert (
        GreekEncoder(10800).myriad("unicode", uppercase=True)
        == "α\N{GREEK CAPITAL LETTER MU}Ω̅"
    )

    assert GreekEncoder(1917).myriad() == r"\overline{\text{͵αϡιζ}\vphantom{Z}}"
    assert (
        GreekEncoder(1917).myriad(uppercase=True)
        == r"\overline{\text{͵ΑϠΙΖ}\vphantom{Z}}"
    )
    assert GreekEncoder(1917).myriad("unicode") == "͵α︦ϡ︦ι︦ζ"
    assert GreekEncoder(1917).myriad("unicode", uppercase=True) == "͵Α︦Ϡ︦Ι︦Ζ"
    assert GreekEncoder(1917).myriad("unicode", implicit=True) == "͵αϡιζ"

    assert (
        GreekEncoder(1234_5678).myriad("unicode")
        == "͵ασλδ\N{GREEK CAPITAL LETTER MU}͵ε︦χ︦ο︦η"
    )
    assert GreekEncoder(1234_5678_9012).diophantus("unicode") == "͵α︦σ︦λ︦δ.͵ε︦χ︦ο︦η.͵θ︦ι︦β"
