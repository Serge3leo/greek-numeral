# vim:set sw=4 ts=8 et fileencoding=utf8:
# SPDX-License-Identifier: BSD-2-Clause
# SPDX-FileCopyrightText: 2026 Serguei E. Leontiev (leo@sai.msu.ru)
"""TODO:XXX"""

import pytest

from greek_numeral import *


def _assert_decoder(string, value, d_notation, **kwargs):
    d = GreekDecoder(**kwargs).cvt(string)
    assert d == value, f"expected: {value=:_}, with {kwargs=}\nresult: {d.value=:_}"


def test_simple():
    for inp, expect in [
        ("α", 1),
        (",α", 1000),
        (",θ", 9000),
        (",ι", 10_000),
        (",ν", 50_000),
        (",ρ", 100_000),
        (",φ", 500_000),
        (",ϡ", 900_000),
    ]:
        _assert_decoder(inp, expect, "simple")


def test_myriad():
    for inp, expect in [
        ("αM", 10_000),
        (",αM", 10_000_000),
        (",θM", 90_000_000),
        (",ιM", 100_000_000),
        (",νM", 500_000_000),
        (",ρM", 1_000_000_000),
        (",φM", 5_000_000_000),
        (",ϡM", 9_000_000_000),
    ]:
        _assert_decoder(inp, expect, "myriad")


def test_random():
    for _s, _v, _n in [
        ("", 0, "simple"),
        ("M\N{COMBINING OVERLINE}", 40, "simple"),
        ("M\N{GREEK NUMERAL SIGN}", 40, "simple"),
        ("M", 40, "simple"),
        (".", 0, "diophantus"),
        ("\N{GREEK LOWER NUMERAL SIGN}θϡϟθ\N{GREEK NUMERAL SIGN}", 9999, "simple"),
        (",θϡϟθ'", 9999, "simple"),
        (",θϡϟθ\N{GREEK CAPITAL LETTER MU},θϡϟθ", 9999_9999, "myriad"),
        (",θϡϟθM,θϡϟθ", 9999_9999, "myriad"),
        (",θϡϟθ.,θϡϟθ", 9999_9999, "diophantus"),
        (",θϡϟθ.,θϡϟθ.,θϡϟθ", 9999_9999_9999, "diophantus"),
        ("α\N{GREEK CAPITAL LETTER MU}β\N{COMBINING OVERLINE}", 1_0002, "myriad"),
        ("αMβ\N{GREEK NUMERAL SIGN}", 1_0002, "myriad"),
        ("αMβ", 1_0002, "myriad"),
        ("α\N{GREEK CAPITAL LETTER MU}", 1_0000, "myriad"),
        ("αM", 1_0000, "myriad"),
        ("M\N{COMBINING CONJOINING MACRON}Δ", 44, "simple"),
        ("\N{GREEK CAPITAL LETTER MU}Δ'", 44, "simple"),
        ("MΔ", 44, "simple"),
        ("Mδ", 44, "simple"),
        ("Σ\N{COMBINING CONJOINING MACRON}M", 240, "simple"),
        ("Σ\N{GREEK CAPITAL LETTER MU}'", 240, "simple"),
        ("ΣM", 240, "simple"),
        ("σM", 200_0000, "myriad"),
        ("ς\N{GREEK CAPITAL LETTER MU}", 200_0000, "myriad"),
        (
            (
                "\N{GREEK LOWER NUMERAL SIGN}ι\N{COMBINING CONJOINING MACRON}"
                "\N{GREEK LOWER NUMERAL SIGN}\N{COMBINING CONJOINING MACRON}α"
            ),
            11000,
            "simple",
        ),
    ]:
        if _n != "diophantus":
            _assert_decoder(_s, _v, _n, notation="myriad")
        if _n != "myriad":
            _assert_decoder(_s, _v, _n, notation="diophantus")
        _assert_decoder(_s, _v, _n, notation="any")
        _assert_decoder(_s, _v, _n)


def test_mu_myriad():
    for inp, expect in [
        ("μ\N{GREEK CAPITAL LETTER MU}", 40_0000),
        (
            "μ\N{GREEK CAPITAL LETTER MU}\N{GREEK CAPITAL LETTER MU}\N{COMBINING OVERLINE}",
            40_0040,
        ),
        ("μ\N{GREEK CAPITAL LETTER MU}\N{GREEK CAPITAL LETTER MU}ʹ", 40_0040),
        ("μ\N{GREEK CAPITAL LETTER MU}\N{GREEK CAPITAL LETTER MU}", 40_0040),
        ("μ\N{GREEK CAPITAL LETTER MU}α̅", 40_0001),
        ("μ\N{GREEK CAPITAL LETTER MU}αʹ", 40_0001),
        ("μ\N{GREEK CAPITAL LETTER MU}α", 40_0001),
        ("μ\N{GREEK CAPITAL LETTER MU}͵α̅", 40_1000),
        ("μ\N{GREEK CAPITAL LETTER MU}͵α", 40_1000),
        ("μ\N{GREEK CAPITAL LETTER MU}͵α", 40_1000),
        (
            "͵α\N{GREEK CAPITAL LETTER MU}\N{GREEK CAPITAL LETTER MU}\N{COMBINING OVERLINE}",
            1000_0040,
        ),
        ("͵α\N{GREEK CAPITAL LETTER MU}\N{GREEK CAPITAL LETTER MU}ʹ", 1000_0040),
        ("͵α\N{GREEK CAPITAL LETTER MU}\N{GREEK CAPITAL LETTER MU}", 1000_0040),
        (
            "͵α\N{GREEK CAPITAL LETTER MU}\N{GREEK CAPITAL LETTER MU}\N{COMBINING CONJOINING MACRON}Β",
            1000_0042,
        ),
        ("͵α\N{GREEK CAPITAL LETTER MU}\N{GREEK CAPITAL LETTER MU}Βʹ", 1000_0042),
        ("͵α\N{GREEK CAPITAL LETTER MU}\N{GREEK CAPITAL LETTER MU}Β", 1000_0042),
        ("͵αμ\N{GREEK CAPITAL LETTER MU}", 1040_0000),
        ("͵αμ\N{GREEK CAPITAL LETTER MU}Β̅", 1040_0002),
        ("͵αμ\N{GREEK CAPITAL LETTER MU}Βʹ", 1040_0002),
        ("͵αμ\N{GREEK CAPITAL LETTER MU}Β", 1040_0002),
    ]:
        value = GreekDecoder().cvt(inp)
        assert value == expect, f"{inp=} {value=} {expect=:_}"


def test_exception():
    dgrc = GreekDecoder()
    with pytest.raises(GreekParseError) as excptn:
        dgrc.cvt("αΜ.")
    assert excptn.value.args[0].startswith("Unexpected symbol parser._pos=2")
    with pytest.raises(GreekParseError) as excptn:
        dgrc.cvt(".αΜ")
    assert excptn.value.args[0].startswith("Unexpected digit parser._pos=2")
    with pytest.raises(GreekParseError) as excptn:
        dgrc.cvt(",α,α")
    assert excptn.value.args[0].startswith("Low keraia: unexpected digit parser._pos=3")
