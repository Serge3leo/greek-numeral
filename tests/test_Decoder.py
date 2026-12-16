# vim:set sw=4 ts=8 et fileencoding=utf8::Кодировка:UTF-8[АБЁЪЯабёъя]
# SPDX-License-Identifier: BSD-2-Clause
# SPDX-FileCopyrightText: 2026 Сергей Леонтьев (leo@sai.msu.ru)
"""TODO:XXX

"""

import pytest

from greek_numeral import *

def _assert_decoder(string, value, d_notation, **kwargs):
    d = GreekDecoder(string, **kwargs)
    assert d.value == value and d.notation == d_notation, (
        f"expected: {value=:_} {d_notation=}, with {kwargs=}"
        f"\nresult: {d.value=:_} {d.notation=}"
    )

def test_simple():
    for _s, _v, _n in [("", 0, "simple"),
                       ("M\N{Combining overline}", 40, "simple"),
                       ("M\N{Greek numeral sign}", 40, "simple"),
                       ("M", 40, "simple"),
                       (".", 0, "diophantus"),

                       ("\N{Greek lower numeral sign}θϡϟθ\N{Greek numeral sign}",
                        9999, "simple"),
                       (",θϡϟθ'", 9999, "simple"),
                       (",θϡϟθ\N{Greek capital letter Mu},θϡϟθ",
                        9999_9999, "myriad"),
                       (",θϡϟθM,θϡϟθ", 9999_9999, "myriad"),
                       (",θϡϟθ.,θϡϟθ", 9999_9999, "diophantus"),
                       (",θϡϟθ.,θϡϟθ.,θϡϟθ", 9999_9999_9999, "diophantus"),

                       ("α\N{Greek capital letter Mu}β\N{Combining overline}",
                        1_0002, "myriad"),
                       ("αMβ\N{Greek numeral sign}", 1_0002, "myriad"),
                       ("αMβ", 1_0002, "myriad"),
                       ("α\N{Greek capital letter Mu}", 1_0000, "myriad"),
                       ("αM", 1_0000, "myriad"),

                       ("M\N{Combining conjoining macron}Δ", 44, "simple"),
                       ("\N{Greek capital letter Mu}Δ'", 44, "simple"),
                       ("MΔ", 44, "simple"),
                       ("Mδ", 44, "simple"),

                       ("Σ\N{Combining conjoining macron}M", 240, "simple"),
                       ("Σ\N{Greek capital letter Mu}'", 240, "simple"),
                       ("ΣM", 240, "simple"),

                       ("σM", 200_0000, "myriad"),
                       ("ς\N{Greek capital letter Mu}", 200_0000, "myriad"),
                      ]:
        if _n != "diophantus":
            _assert_decoder(_s, _v, _n, notation="classic")
        if _n != "myriad":
            _assert_decoder(_s, _v, _n, notation="diophantus")
        _assert_decoder(_s, _v, _n, notation="any")
        _assert_decoder(_s, _v, _n)

def test_low_case():
    for inp, expect in [
                        ("μ\N{Greek capital letter Mu}", 40_0000),
                        ("μ\N{Greek capital letter Mu}\N{Greek capital letter Mu}\N{Combining overline}", 40_0040),
                        ("μ\N{Greek capital letter Mu}\N{Greek capital letter Mu}ʹ", 40_0040),
                        ("μ\N{Greek capital letter Mu}\N{Greek capital letter Mu}", 40_0040),
                        ("μ\N{Greek capital letter Mu}α̅", 40_0001),
                        ("μ\N{Greek capital letter Mu}αʹ", 40_0001),
                        ("μ\N{Greek capital letter Mu}α", 40_0001),
                        ("μ\N{Greek capital letter Mu}͵α̅", 40_1000),
                        ("μ\N{Greek capital letter Mu}͵αʹ", 40_1000),
                        ("μ\N{Greek capital letter Mu}͵α", 40_1000),
                        ("͵α\N{Greek capital letter Mu}\N{Greek capital letter Mu}\N{Combining overline}", 1000_0040),
                        ("͵α\N{Greek capital letter Mu}\N{Greek capital letter Mu}ʹ", 1000_0040),
                        ("͵α\N{Greek capital letter Mu}\N{Greek capital letter Mu}", 1000_0040),
                        ("͵α\N{Greek capital letter Mu}\N{Greek capital letter Mu}\N{Combining conjoining macron}Β", 1000_0042),
                        ("͵α\N{Greek capital letter Mu}\N{Greek capital letter Mu}Βʹ", 1000_0042),
                        ("͵α\N{Greek capital letter Mu}\N{Greek capital letter Mu}Β", 1000_0042),
                        ("͵αμ\N{Greek capital letter Mu}", 1040_0000),
                        ("͵αμ\N{Greek capital letter Mu}Β̅", 1040_0002),
                        ("͵αμ\N{Greek capital letter Mu}Βʹ", 1040_0002),
                        ("͵αμ\N{Greek capital letter Mu}Β", 1040_0002),
                       ]:
        value = GreekDecoder(inp).value
        assert value == expect, f"{inp=} {value=} {expect=:_}"
