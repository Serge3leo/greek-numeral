<a href="https://colab.research.google.com/github/Serge3leo/greek-numeral/blob/main/docs/Compatibility_IPYNB.ipynb" target="_parent"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open In Colab"/></a>

[Open in nbviewer.org](https://nbviewer.org/github/Serge3leo/greek-numeral/blob/main/docs/Compatibility_IPYNB.ipynb)

# Check compatibility LaTeX & Unicode

## LaTeX

Known issues with LaTeX formatting of Greek numbers:
1. Font metric for non-LaTeX Greek letters: 'ϡ', 'ϟ' etc.;
2. Usage `\mathrm` for Greek capital letter Mu.

To workaround problem №1, you can use both standard
TeX commands and a fun way to artificially increase the height
of the expression using three nested empty superscripts:
1. `\mathstrut\text{θϡϟθ}`;
2. `\vphantom{(}\text{θϡϟθ}`;
3. `\text{͵αθϡϟθ}^{{}^{{}^{}}}`.

Compatibility table:

| Enviroment                       | Font metrics `\text` | `\mathstrut` | `\vphantom{(}` | `^{{}^{{}^{}}}` | `\mathrm{MU}` |
| -------------------------------- | -------------------- | ------------ | -------------- | --------------- | ------------- |
| Codespaces, .ipynb               | ❌ Fail               | ✅ Ok         | ✅ OK           | ✅ Ok            | ✅ Ok          |
| Codespaces, .md                  | ❌ Fail               | ✅ Ok         | ✅ OK           | ✅ Ok            | ✅ Ok          |
| Colab, .ipynb                    | ❌ Fail               | ✅ Ok         | ✅ OK           | ✅ Ok            | ✅ Ok          |
| GitHub, .ipynb                   | ☑️ Passable          | ✅ Ok         | ✅ Ok           | ✅ Ok            | ✅ Ok          |
| GitHub, .md                      | ☑️ Passable          | ✅ Ok         | ❌ Fail         | ✅ Ok            | ✅ Ok          |
| Jupyter, .ipynb                  | ✅ Ok                 | ✅ Ok         | ✅ OK           | ✅ Ok            | ✅ Ok          |
| Jupyter, .md                     | ✅ Ok                 | ✅ Ok         | ✅ OK           | ✅ Ok            | ✅ Ok          |
| math.stackexchange.com           | ✅ Ok                 | ✅ Ok         | ✅ Ok           | ✅ Ok            | ✅ Ok          |
| Matplotlib                       | ✅ Ok                 | ❌ Fail       | ❌ Fail         | ✅ Ok            | ✅ Ok          |
| nbviewer, .ipynb                 | ✅ Ok                 | ✅ Ok         | ✅ OK           | ✅ Ok            | ✅ Ok          |
| Obsidian, .md                    | ✅ Ok                 | ✅ Ok         | ✅ Ok           | ✅ Ok            | ✅ Ok          |
| pandoc, lualatex,<br/>Noto Sans  | ✅ Ok                 | ✅ Ok         | ✅ OK           | ✅ Ok            | ✅ Ok          |
| pandoc, mathjax                  | ✅ Ok                 | ✅ Ok         | ✅ OK           | ✅ Ok            | ✅ Ok          |
| pandoc, mathml                   | ✅ Ok                 | ❌ Fail       | ❌ Fail         | ✅ Ok            | ✅ Ok          |
| PyPI, README.md                  | ✅ Ok                 | ✅ Ok         | ✅ Ok           | ✅ Ok            | ✅ Ok          |
| VS Code, .ipynb                  | ❌ Fail               | ✅ Ok         | ✅ OK           | ✅ Ok            | ✅ Ok          |
| VS Code, .md                     | ❌ Fail               | ✅ Ok         | ✅ OK           | ✅ Ok            | ✅ Ok          |
| Wikipedia, `<math>`              | ✅ Ok                 | ❌ Fail       | ✅ Ok           | ✅ Ok            | ❌ Fail        |
| @webc.site/math-marked           | ✅ Ok                 | ❌ Fail       | ❌ Fail         | ✅ Ok            | ✅ Ok          |


## Unicode

Using the `\N{COMBINING OVERLINE}` symbol in most environments
does not allow you to get a straight line above a Greek number.
Unicode 5.1 (2008) defines three symbols for this purpose:
`\N{COMBINING MACRON RIGHT HALF}` (after the first letter),
`\N{COMBINING CONJOINING MACRON}` (after the middle letters),
and `\N{COMBINING MACRON LEFT HALF}` (after the last letter).
See [L2/07-085R](https://www.unicode.org/L2/L2007/07085r-n3222r-coptic-adds.pdf).

Compatibility table:

| Enviroment                       | `\N{COMBINING OVERLINE}`    | `\N{COMBINING CONJOINING MACRON}` |
| -------------------------------- | --------------------------- | --------------------------------- |
| Browser, HarmonyOS               | ⚠️ Unevenly                 | ☑️ Even, but not continuous       |
| Chrome, macOS                    | ⚠️ Unevenly                 | ❌ Fail                            |
| Firefox, HarmonyOS               | ☑️ Even, but not continuous | ☑️ Even, but not continuous       |
| Firefox, macOS                   | ⚠️ Unevenly                 | ✅ Ok                              |
| GitHub, HarmonyOS                | ☑️ Even, but not continuous | ☑️ Even, but not continuous       |
| gnome-terminal                   | ⚠️ Unevenly                 | ✅ Ok                              |
| Obsidian, .md                    | ⚠️ Low                      | ❌ Fail                            |
| pandoc, lualatex,<br/>Noto Sans  | ☑️ A bit uneven             | ☑️ Even, but not continuous       |
| Safary                           | ⚠️ Unevenly                 | ☑️ A bit uneven                   |
| Terminal, macOS                  | ⚠️ Unevenly                 | ❌ Fail                            |
| VS Code, macOS                   | ⚠️ Unevenly                 | ☑️ A bit uneven                   |
| xterm                            | ✅ Ok                        | ❌ Fail                            |
| Yandex, HarmonyOS                | ⚠️ Unevenly                 | ☑️ Even, but not continuous       |
| Yandex, macOS                    | ⚠️ Unevenly                 | ❌ Fail                            |


# Prepare example generator


```python
import sys
import unicodedata

from IPython.display import Math

sys.path.append("../src")
try:
    import greek_numeral
except ModuleNotFoundError as err:
    if any(p in str(get_ipython().config) for p in ["codespace", "google.colab"]):
        %pip install --index-url https://test.pypi.org/simple/ -U greek-numeral
        import greek_numeral
    else:
        raise AssertionError("Autoinstall") from err
```

# Display LaTeX


```python
preview_md = "preview-Compatibility_Markdown.md"

myriad = "\N{GREEK CAPITAL LETTER MU}"
low_keraia = "\N{GREEK LOWER NUMERAL SIGN}"

simple = f"{low_keraia}ρ{low_keraia}κ{low_keraia}γϡϟϛ"
high = f"{low_keraia}ͳ{low_keraia}ϙ{low_keraia}ϝϡϟθ"
low = f"{low_keraia}αͳϙϝ"


def chk_latex(mrd, pre="", post=""):
    return (
        f"\\overset{{\\text{{{high}}}}}{{\\mathrm{{{mrd}}}}}"
        f"\\overline{{{pre}\\text{{{low}}}{post}}}"
    )


assert In == _ih and Out == _oh, "IPython builins"

latex_start = len(_ih)
latex_start
```




    3



## Default


```python
Math(greek_numeral.Encoder(notation="simple").cvt(123996))
```




$\displaystyle \overline{\text{͵ρ͵κ͵γϡϟϛ}^{{}^{{}^{}}}}$




```python
Math(
    greek_numeral.Encoder(
        use="\N{GREEK SMALL LETTER DIGAMMA}ϙ\N{GREEK SMALL LETTER ARCHAIC SAMPI}"
    ).cvt(19961996)
)
```




$\displaystyle \overset{\text{͵αͳϙϝ}}{\mathrm{M}}\overline{\text{͵αͳϙϝ}^{{}^{{}^{}}}}$



## Check `\text` font metrics


```python
s = chk_latex("M")
print(s)
Math(s)
```

    \overset{\text{͵ͳ͵ϙ͵ϝϡϟθ}}{\mathrm{M}}\overline{\text{͵αͳϙϝ}}





$\displaystyle \overset{\text{͵ͳ͵ϙ͵ϝϡϟθ}}{\mathrm{M}}\overline{\text{͵αͳϙϝ}}$



## Check `\mathstrut`


```python
s = chk_latex("M", pre=r"\mathstrut")
print(s)
Math(s)
```

    \overset{\text{͵ͳ͵ϙ͵ϝϡϟθ}}{\mathrm{M}}\overline{\mathstrut\text{͵αͳϙϝ}}





$\displaystyle \overset{\text{͵ͳ͵ϙ͵ϝϡϟθ}}{\mathrm{M}}\overline{\mathstrut\text{͵αͳϙϝ}}$



## Check `\vphantom{(}`


```python
s = chk_latex("M", pre=r"\vphantom{(}")
print(s)
Math(s)
```

    \overset{\text{͵ͳ͵ϙ͵ϝϡϟθ}}{\mathrm{M}}\overline{\vphantom{(}\text{͵αͳϙϝ}}





$\displaystyle \overset{\text{͵ͳ͵ϙ͵ϝϡϟθ}}{\mathrm{M}}\overline{\vphantom{(}\text{͵αͳϙϝ}}$



## Check `^{{}^{{}^{}}}`


```python
s = chk_latex("M", post="^{{}^{{}^{}}}")
print(s)
Math(s)
```

    \overset{\text{͵ͳ͵ϙ͵ϝϡϟθ}}{\mathrm{M}}\overline{\text{͵αͳϙϝ}^{{}^{{}^{}}}}





$\displaystyle \overset{\text{͵ͳ͵ϙ͵ϝϡϟθ}}{\mathrm{M}}\overline{\text{͵αͳϙϝ}^{{}^{{}^{}}}}$



## Check `\mathrm{MU}`


```python
s = chk_latex(myriad)
print(f"{unicodedata.name(myriad)=}")
print(s)
Math(s)
```

    unicodedata.name(myriad)='GREEK CAPITAL LETTER MU'
    \overset{\text{͵ͳ͵ϙ͵ϝϡϟθ}}{\mathrm{Μ}}\overline{\text{͵αͳϙϝ}}





$\displaystyle \overset{\text{͵ͳ͵ϙ͵ϝϡϟθ}}{\mathrm{Μ}}\overline{\text{͵αͳϙϝ}}$




```python
latex_end = len(_ih) - 1
latex_end
```




    10



# Display Unicode


```python
from greek_numeral._encoder import (
    combining_overline,
    conjoining_macron,
    hybrid_conjoining_macron,
)

f_tuple = (combining_overline, conjoining_macron, hybrid_conjoining_macron)
for f in f_tuple:
    for i in f.__name__, "bc", "a", "":
        print(f(i))


def chk_unicode(overline):
    return high + myriad + overline(low, prefix=low_keraia)


unicode_start = len(_ih)
(
    [
        [f(i.replace("_", low_keraia)) for i in (f.__name__, "bc", "a", "")]
        for f in f_tuple
    ],
    unicode_start,
)
```

    c̅o̅m̅b̅i̅n̅i̅n̅g̅_̅o̅v̅e̅r̅l̅i̅n̅e̅
    b̅c̅
    a̅

    c︦o︦n︦j︦o︦i︦n︦i︦n︦g︦_︦m︦a︦c︦r︦o︦n︦
    b︦c︦
    ā

    h︤y︦b︦r︦i︦d︦_︦c︦o︦n︦j︦o︦i︦n︦i︦n︦g︦_︦m︦a︦c︦r︦o︦n︥
    b︤c︥
    ā






    ([['c̅o̅m̅b̅i̅n̅i̅n̅g̅͵̅o̅v̅e̅r̅l̅i̅n̅e̅', 'b̅c̅', 'a̅', ''],
      ['c︦o︦n︦j︦o︦i︦n︦i︦n︦g︦͵︦m︦a︦c︦r︦o︦n︦', 'b︦c︦', 'ā', ''],
      ['h︤y︦b︦r︦i︦d︦͵︦c︦o︦n︦j︦o︦i︦n︦i︦n︦g︦͵︦m︦a︦c︦r︦o︦n︥', 'b︤c︥', 'ā', '']],
     12)



## Default for `modern=False`


```python
greek_numeral.Encoder("unicode", "simple", modern=False).cvt(123996)
```




    '͵ρ︦͵︦κ︦͵︦γ︦ϡ︦ϟ︦ϛ︦'




```python
greek_numeral.Encoder(
    "unicode",
    modern=False,
    use="\N{GREEK SMALL LETTER DIGAMMA}ϙ\N{GREEK SMALL LETTER ARCHAIC SAMPI}",
).cvt(19961996)
```




    '͵αͳϙϝΜ͵α︦ͳ︦ϙ︦ϝ︦'



## Check `\N{COMBINING OVERLINE}`


```python
combining_overline(simple, low_keraia)
```




    '͵ρ̅͵̅κ̅͵̅γ̅ϡ̅ϟ̅ϛ̅'




```python
chk_unicode(combining_overline)
```




    '͵ͳ͵ϙ͵ϝϡϟθΜ͵α̅ͳ̅ϙ̅ϝ̅'



## Check `\N{COMBINING CONJOINING MACRON}`


```python
conjoining_macron(simple, low_keraia)
```




    '͵ρ︦͵︦κ︦͵︦γ︦ϡ︦ϟ︦ϛ︦'




```python
chk_unicode(conjoining_macron)
```




    '͵ͳ͵ϙ͵ϝϡϟθΜ͵α︦ͳ︦ϙ︦ϝ︦'



## Check `\N{COMBINING MACRON LEFT HALF}`...


```python
hybrid_conjoining_macron(simple, low_keraia)
```




    '͵ρ︤͵︦κ︦͵︦γ︦ϡ︦ϟ︦ϛ︥'




```python
chk_unicode(hybrid_conjoining_macron)
```




    '͵ͳ͵ϙ͵ϝϡϟθΜ͵α︤ͳ︦ϙ︦ϝ︥'




```python
unicode_end = len(_ih) - 1
unicode_end
```




    20



# Wikipedia output


```python
for n in range(latex_start, latex_end):
    print(f'<syntaxhighlight lang="python">{_ih[n]}</syntaxhighlight>')
    print(f"<math>{_oh[n].data}</math>")

for n in range(unicode_start, unicode_end):
    print(f'<syntaxhighlight lang="python">{_ih[n]}</syntaxhighlight>')
    print(f"\n{_oh[n]}\n")

print("End of Wikipedia.")
```

    <syntaxhighlight lang="python">Math(greek_numeral.Encoder(notation="simple").cvt(123996))</syntaxhighlight>
    <math>\overline{\text{͵ρ͵κ͵γϡϟϛ}^{{}^{{}^{}}}}</math>
    <syntaxhighlight lang="python">Math(
        greek_numeral.Encoder(
            use="\N{GREEK SMALL LETTER DIGAMMA}ϙ\N{GREEK SMALL LETTER ARCHAIC SAMPI}"
        ).cvt(19961996)
    )</syntaxhighlight>
    <math>\overset{\text{͵αͳϙϝ}}{\mathrm{M}}\overline{\text{͵αͳϙϝ}^{{}^{{}^{}}}}</math>
    <syntaxhighlight lang="python">s = chk_latex("M")
    print(s)
    Math(s)</syntaxhighlight>
    <math>\overset{\text{͵ͳ͵ϙ͵ϝϡϟθ}}{\mathrm{M}}\overline{\text{͵αͳϙϝ}}</math>
    <syntaxhighlight lang="python">s = chk_latex("M", pre=r"\mathstrut")
    print(s)
    Math(s)</syntaxhighlight>
    <math>\overset{\text{͵ͳ͵ϙ͵ϝϡϟθ}}{\mathrm{M}}\overline{\mathstrut\text{͵αͳϙϝ}}</math>
    <syntaxhighlight lang="python">s = chk_latex("M", pre=r"\vphantom{(}")
    print(s)
    Math(s)</syntaxhighlight>
    <math>\overset{\text{͵ͳ͵ϙ͵ϝϡϟθ}}{\mathrm{M}}\overline{\vphantom{(}\text{͵αͳϙϝ}}</math>
    <syntaxhighlight lang="python">s = chk_latex("M", post="^{{}^{{}^{}}}")
    print(s)
    Math(s)</syntaxhighlight>
    <math>\overset{\text{͵ͳ͵ϙ͵ϝϡϟθ}}{\mathrm{M}}\overline{\text{͵αͳϙϝ}^{{}^{{}^{}}}}</math>
    <syntaxhighlight lang="python">s = chk_latex(myriad)
    print(f"{unicodedata.name(myriad)=}")
    print(s)
    Math(s)</syntaxhighlight>
    <math>\overset{\text{͵ͳ͵ϙ͵ϝϡϟθ}}{\mathrm{Μ}}\overline{\text{͵αͳϙϝ}}</math>
    <syntaxhighlight lang="python">greek_numeral.Encoder("unicode", "simple", modern=False).cvt(123996)</syntaxhighlight>

    ͵ρ︦͵︦κ︦͵︦γ︦ϡ︦ϟ︦ϛ︦

    <syntaxhighlight lang="python">greek_numeral.Encoder(
        "unicode",
        modern=False,
        use="\N{GREEK SMALL LETTER DIGAMMA}ϙ\N{GREEK SMALL LETTER ARCHAIC SAMPI}",
    ).cvt(19961996)</syntaxhighlight>

    ͵αͳϙϝΜ͵α︦ͳ︦ϙ︦ϝ︦

    <syntaxhighlight lang="python">combining_overline(simple, low_keraia)</syntaxhighlight>

    ͵ρ̅͵̅κ̅͵̅γ̅ϡ̅ϟ̅ϛ̅

    <syntaxhighlight lang="python">chk_unicode(combining_overline)</syntaxhighlight>

    ͵ͳ͵ϙ͵ϝϡϟθΜ͵α̅ͳ̅ϙ̅ϝ̅

    <syntaxhighlight lang="python">conjoining_macron(simple, low_keraia)</syntaxhighlight>

    ͵ρ︦͵︦κ︦͵︦γ︦ϡ︦ϟ︦ϛ︦

    <syntaxhighlight lang="python">chk_unicode(conjoining_macron)</syntaxhighlight>

    ͵ͳ͵ϙ͵ϝϡϟθΜ͵α︦ͳ︦ϙ︦ϝ︦

    <syntaxhighlight lang="python">hybrid_conjoining_macron(simple, low_keraia)</syntaxhighlight>

    ͵ρ︤͵︦κ︦͵︦γ︦ϡ︦ϟ︦ϛ︥

    <syntaxhighlight lang="python">chk_unicode(hybrid_conjoining_macron)</syntaxhighlight>

    ͵ͳ͵ϙ͵ϝϡϟθΜ͵α︤ͳ︦ϙ︦ϝ︥

    End of Wikipedia.


# Markdown output


```python
with open(preview_md, "w", encoding="utf-8") as fo:
    print("# Check compatibility LaTeX & Unicode", file=fo)
    for n in range(latex_start, latex_end):
        print(f"```python\n{_ih[n]}\n```", file=fo)
        print(f"$${_oh[n].data}$$", file=fo)

    for n in range(unicode_start, unicode_end):
        print(f"```python\n{_ih[n]}\n```", file=fo)
        print(f"\n{_oh[n]}\n", file=fo)

    print("End of markdown.", file=fo)

with open(preview_md, encoding="utf-8") as fi:
    print(fi.read())
```

    # Check compatibility LaTeX & Unicode
    ```python
    Math(greek_numeral.Encoder(notation="simple").cvt(123996))
    ```
    $$\overline{\text{͵ρ͵κ͵γϡϟϛ}^{{}^{{}^{}}}}$$
    ```python
    Math(
        greek_numeral.Encoder(
            use="\N{GREEK SMALL LETTER DIGAMMA}ϙ\N{GREEK SMALL LETTER ARCHAIC SAMPI}"
        ).cvt(19961996)
    )
    ```
    $$\overset{\text{͵αͳϙϝ}}{\mathrm{M}}\overline{\text{͵αͳϙϝ}^{{}^{{}^{}}}}$$
    ```python
    s = chk_latex("M")
    print(s)
    Math(s)
    ```
    $$\overset{\text{͵ͳ͵ϙ͵ϝϡϟθ}}{\mathrm{M}}\overline{\text{͵αͳϙϝ}}$$
    ```python
    s = chk_latex("M", pre=r"\mathstrut")
    print(s)
    Math(s)
    ```
    $$\overset{\text{͵ͳ͵ϙ͵ϝϡϟθ}}{\mathrm{M}}\overline{\mathstrut\text{͵αͳϙϝ}}$$
    ```python
    s = chk_latex("M", pre=r"\vphantom{(}")
    print(s)
    Math(s)
    ```
    $$\overset{\text{͵ͳ͵ϙ͵ϝϡϟθ}}{\mathrm{M}}\overline{\vphantom{(}\text{͵αͳϙϝ}}$$
    ```python
    s = chk_latex("M", post="^{{}^{{}^{}}}")
    print(s)
    Math(s)
    ```
    $$\overset{\text{͵ͳ͵ϙ͵ϝϡϟθ}}{\mathrm{M}}\overline{\text{͵αͳϙϝ}^{{}^{{}^{}}}}$$
    ```python
    s = chk_latex(myriad)
    print(f"{unicodedata.name(myriad)=}")
    print(s)
    Math(s)
    ```
    $$\overset{\text{͵ͳ͵ϙ͵ϝϡϟθ}}{\mathrm{Μ}}\overline{\text{͵αͳϙϝ}}$$
    ```python
    greek_numeral.Encoder("unicode", "simple", modern=False).cvt(123996)
    ```

    ͵ρ︦͵︦κ︦͵︦γ︦ϡ︦ϟ︦ϛ︦

    ```python
    greek_numeral.Encoder(
        "unicode",
        modern=False,
        use="\N{GREEK SMALL LETTER DIGAMMA}ϙ\N{GREEK SMALL LETTER ARCHAIC SAMPI}",
    ).cvt(19961996)
    ```

    ͵αͳϙϝΜ͵α︦ͳ︦ϙ︦ϝ︦

    ```python
    combining_overline(simple, low_keraia)
    ```

    ͵ρ̅͵̅κ̅͵̅γ̅ϡ̅ϟ̅ϛ̅

    ```python
    chk_unicode(combining_overline)
    ```

    ͵ͳ͵ϙ͵ϝϡϟθΜ͵α̅ͳ̅ϙ̅ϝ̅

    ```python
    conjoining_macron(simple, low_keraia)
    ```

    ͵ρ︦͵︦κ︦͵︦γ︦ϡ︦ϟ︦ϛ︦

    ```python
    chk_unicode(conjoining_macron)
    ```

    ͵ͳ͵ϙ͵ϝϡϟθΜ͵α︦ͳ︦ϙ︦ϝ︦

    ```python
    hybrid_conjoining_macron(simple, low_keraia)
    ```

    ͵ρ︤͵︦κ︦͵︦γ︦ϡ︦ϟ︦ϛ︥

    ```python
    chk_unicode(hybrid_conjoining_macron)
    ```

    ͵ͳ͵ϙ͵ϝϡϟθΜ͵α︤ͳ︦ϙ︦ϝ︥

    End of markdown.



# Matplotlib output


```python
import matplotlib.pyplot as plt
from matplotlib.mathtext import MathTextParser

parser = MathTextParser("agg")
figs = []
axs = []
for n in range(latex_start, latex_end):
    figs.append(plt.figure(figsize=(1, 1)))
    axs.append(figs[-1].add_axes([0, 0, 1, 1], frameon=False, aspect="equal"))
    axs[-1].axis("off")  # Скрываем оси
    axs[-1].set_title(f"Cell [{n}]")
    try:
        parser.parse("$" + _oh[n].data + "$", dpi=100, prop=None)
        figs[-1].text(
            0.5,
            0.3,
            "$" + _oh[n].data + "$",
            ha="center",
            va="center",
            fontsize=24,
        )
        figs[-1].canvas.draw()  # plt.show()
    except ValueError as err:
        print(f"Not supported: {err.args[0]}")
```

    Not supported:
    \overset{\text{͵ͳ͵ϙ͵ϝϡϟθ}}{\mathrm{M}}\overline{\mathstrut\text{͵αͳϙϝ}}
                                                    ^
    ParseSyntaxException: Unknown symbol: \mathstrut, found '\'  (at char 48), (line:1, col:49)
    Not supported:
    \overset{\text{͵ͳ͵ϙ͵ϝϡϟθ}}{\mathrm{M}}\overline{\vphantom{(}\text{͵αͳϙϝ}}
                                                    ^
    ParseSyntaxException: Unknown symbol: \vphantom, found '\'  (at char 48), (line:1, col:49)




![png](output_43_1.png)





![png](output_43_2.png)





![png](output_43_3.png)





![png](output_43_4.png)





![png](output_43_5.png)





![png](output_43_6.png)





![png](output_43_7.png)
