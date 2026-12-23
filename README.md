**Languages:** [English](README.md) | [Русский](README.ru.md)

[![CI tests](https://github.com/Serge3leo/greek-numeral/actions/workflows/uv.yml/badge.svg)](https://github.com/Serge3leo/greek-numeral/actions/workflows/uv.yml)
# Converting standard Arabic numerals to Greek numerals (or vice versa)

Outputs Greek numerals in several formats: LaTeX, MathML
(for the classical myriad notation), or Unicode (for flat
myriad notation).  Diophantine notation is supported for numbers
of arbitrary size.

# Using the greek_numeral module
## Direct conversion
```
>>> import greek_numeral
>>> print(greek_numeral.Encoder().cvt(191711))
\overset{\text{ιθ}}{\mathrm{Μ}}\overline{\mathstrut\text{͵αψια}}
>>> print(greek_numeral.Encoder("mathml").cvt(191711))
<math><mover><mn>&#924;</mn><mn>ιθ</mn><!--Μ--></mover><mn>͵α︦ψ︦ι︦α</mn></math>
>>> print(greek_numeral.Encoder("unicode").cvt(191711))
ιθΜ͵α︦ψ︦ι︦α

```

LaTeX output looks like:
$\overset{\text{ιθ}}{\mathrm{Μ}}\overline{\mathstrut\text{͵αψια}}$

## Inverse conversion
```
>>> print(greek_numeral.Decoder().cvt("μβ"))
42

```

# Using the command line
## Direct conversion
```
$ greek-numeral 191711
ιθΜ͵α︦ψ︦ι︦α
```

## Inverse conversion
```
$ greek-numeral -d "μβ"
42
```

# Check compatibility LaTeX & Unicode

    c̅o̅m̅b̅i̅n̅i̅n̅g̅_̅o̅v̅e̅r̅l̅i̅n̅e̅
    c︦o︦n︦j︦o︦i︦n︦i︦n︦g︦_︦o︦v︦e︦r︦l︦i︦n︦e

## Check `\text` font metrics
$\overset{\text{͵ϡ͵ϟ͵θϡϟθ}}{\mathrm{M}}\overline{\text{͵θϡϟθ}}$

## Check `\mathstrut`
$\overset{\text{͵ϡ͵ϟ͵θϡϟθ}}{\mathrm{M}}\overline{\mathstrut\text{͵θϡϟθ}}$

## Check `\vphantom{(}`
$\overset{\text{͵ϡ͵ϟ͵θϡϟθ}}{\mathrm{M}}\overline{\vphantom{(}\text{͵θϡϟθ}}$

## Check `^{{}^{{}^{}}}`
$\overset{\text{͵ϡ͵ϟ͵θϡϟθ}}{\mathrm{M}}\overline{\text{͵θϡϟθ}^{{}^{{}^{}}}}$

## Check `\mathrm{MU}`
$\overset{\text{͵ϡ͵ϟ͵θϡϟθ}}{\mathrm{Μ}}\overline{\text{͵θϡϟθ}}$

## Check `\N{COMBINING OVERLINE}`
    '͵ϡ͵ϟ͵θϡϟθΜ͵θ̅ϡ̅ϟ̅θ̅'

## Check `\N{COMBINING CONJOINING MACRON}`
    '͵ϡ͵ϟ͵θϡϟθΜ͵θ︦ϡ︦ϟ︦θ'

# Contributing
Issues or PRs are accepted and welcome.

# Disclaimer
Sorry for my best English.  Alas, this file is actually a yandex translation of
[README.ru.md](README.ru.md) with minimal editorial changes.

# License
[BSD-2-Clause © 2026 Сергей Леонтьев (leo@sai.msu.ru).](LICENSE)
