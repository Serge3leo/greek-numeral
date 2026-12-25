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

| Enviroment             | Font metrics `\text` | `\mathstrut` | `\vphantom{(}` | `^{{}^{{}^{}}}` | `\mathrm{MU}` |
| ---------------------- | -------------------- | ------------ | -------------- | --------------- | ------------- |
| Codespaces, .ipynb     | ❌ Fail               | ✅ Ok         | ✅ OK           | ✅ Ok            | ✅ Ok          |
| Codespaces, .md        | ❌ Fail               | ✅ Ok         | ✅ OK           | ✅ Ok            | ✅ Ok          |
| Colab, .ipynb          | ❌ Fail               | ✅ Ok         | ✅ OK           | ✅ Ok            | ✅ Ok          |
| GitHub, .ipynb         | ☑️ Passable          | ✅ Ok         | ✅ Ok           | ✅ Ok            | ✅ Ok          |
| GitHub, .md            | ☑️ Passable          | ✅ Ok         | ❌ Fail         | ✅ Ok            | ✅ Ok          |
| Jupyter, .ipynb        | ✅ Ok                 | ✅ Ok         | ✅ OK           | ✅ Ok            | ✅ Ok          |
| Jupyter, .md           | ✅ Ok                 | ✅ Ok         | ✅ OK           | ✅ Ok            | ✅ Ok          |
| math.stackexchange.com | ✅ Ok                 | ✅ Ok         | ✅ Ok           | ✅ Ok            | ✅ Ok          |
| Matplotlib             | ✅ Ok                 | ❌ Fail       | ❌ Fail         | ✅ Ok            | ✅ Ok          |
| nbviewer, .ipynb       | ✅ Ok                 | ✅ Ok         | ✅ OK           | ✅ Ok            | ✅ Ok          |
| Obsidian, .md          | ✅ Ok                 | ✅ Ok         | ✅ Ok           | ✅ Ok            | ✅ Ok          |
| pandoc, mathjax        | ✅ Ok                 | ✅ Ok         | ✅ OK           | ✅ Ok            | ✅ Ok          |
| pandoc, mathml         | ✅ Ok                 | ❌ Fail       | ❌ Fail         | ✅ Ok            | ✅ Ok          |
| PyPI, README.md        | ✅ Ok                 | ✅ Ok         | ✅ Ok           | ✅ Ok            | ✅ Ok          |
| VS Code, .ipynb        | ❌ Fail               | ✅ Ok         | ✅ OK           | ✅ Ok            | ✅ Ok          |
| VS Code, .md           | ❌ Fail               | ✅ Ok         | ✅ OK           | ✅ Ok            | ✅ Ok          |
| Wikipedia, `<math>`    | ✅ Ok                 | ❌ Fail       | ✅ Ok           | ✅ Ok            | ❌ Fail        |
| @webc.site/math-marked | ✅ Ok                 | ❌ Fail       | ❌ Fail         | ✅ Ok            | ✅ Ok          |


## Unicode

Using the `\N{COMBINING OVERLINE}` symbol in most environments
does not allow you to get a straight line above a Greek number.
Unicode 5.1 (2008) defines three symbols for this purpose:
`\N{COMBINING MACRON RIGHT HALF}` (after the first letter),
`\N{COMBINING CONJOINING MACRON}` (after the middle letters),
and `\N{COMBINING MACRON LEFT HALF}` (after the last letter).

Compatibility table:

| Enviroment         | `\N{COMBINING OVERLINE}` | `\N{COMBINING CONJOINING MACRON}` |
| ------------------ | ------------------------ | --------------------------------- |
| Browser, HarmonyOS | ⚠️ Unevenly              | ☑️ Even, but not continuous       |
| Chrome, macOS      | ⚠️ Unevenly              | ❌ Fail                            |
| Firefox            | ⚠️ Unevenly              | ✅ Ok                              |
| gnome-terminal     | ⚠️ Unevenly              | ✅ Ok                              |
| Obsidian, .md      | ⚠️ Low                   | ❌ Fail                            |
| Safary             | ⚠️ Unevenly              | ☑️ A bit uneven                   |
| Terminal, macOS    | ⚠️ Unevenly              | ❌ Fail                            |
| VS Code, macOS     | ⚠️ Unevenly              | ☑️ A bit uneven                   |
| xterm              | ✅ Ok                     | ❌ Fail                            |
| Yandex, HarmonyOS  | ⚠️ Unevenly              | ☑️ Even, but not continuous       |
| Yandex, macOS      | ⚠️ Unevenly              | ❌ Fail                            |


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
def combining_overline(u):
    if u[:1] == low_keraia:
        return u[0] + combining_overline(u[1:])
    return greek_numeral._encoder.combining_overline(u)


for i in "conjoining_overline", "bc", "a", "":
    print(combining_overline(i))


def conjoining_macron(u):
    if u[:1] == low_keraia:
        return u[0] + conjoining_macron(u[1:])
    return greek_numeral._encoder.conjoining_macron(u)


for i in "conjoining_macron", "bc", "a", "":
    print(conjoining_macron(i))


def chk_unicode(overline):
    return high + myriad + overline(low)


unicode_start = len(_ih)
unicode_start
```

    c̅o̅n̅j̅o̅i̅n̅i̅n̅g̅_̅o̅v̅e̅r̅l̅i̅n̅e̅
    b̅c̅
    a̅

    c︥o︦n︦j︦o︦i︦n︦i︦n︦g︦_︦m︦a︦c︦r︦o︦n︤
    b︥c︤
    ā






    12



## Default for `modern=False`


```python
greek_numeral.Encoder("unicode", "simple", modern=False).cvt(123996)
```




    '͵ρ︥͵︦κ︦͵︦γ︦ϡ︦ϟ︦ϛ︤'




```python
greek_numeral.Encoder(
    "unicode",
    modern=False,
    use="\N{GREEK SMALL LETTER DIGAMMA}ϙ\N{GREEK SMALL LETTER ARCHAIC SAMPI}",
).cvt(19961996)
```




    '͵αͳϙϝΜ͵α︥ͳ︦ϙ︦ϝ︤'



## Check `\N{COMBINING OVERLINE}`


```python
combining_overline(simple)
```




    '͵ρ̅͵̅κ̅͵̅γ̅ϡ̅ϟ̅ϛ̅'




```python
chk_unicode(combining_overline)
```




    '͵ͳ͵ϙ͵ϝϡϟθΜ͵α̅ͳ̅ϙ̅ϝ̅'



## Check `\N{COMBINING CONJOINING MACRON}`


```python
conjoining_macron(simple)
```




    '͵ρ︥͵︦κ︦͵︦γ︦ϡ︦ϟ︦ϛ︤'




```python
chk_unicode(conjoining_macron)
```




    '͵ͳ͵ϙ͵ϝϡϟθΜ͵α︥ͳ︦ϙ︦ϝ︤'




```python
unicode_end = len(_ih) - 1
unicode_end
```




    18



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

    ͵ρ︥͵︦κ︦͵︦γ︦ϡ︦ϟ︦ϛ︤

    <syntaxhighlight lang="python">greek_numeral.Encoder(
        "unicode",
        modern=False,
        use="\N{GREEK SMALL LETTER DIGAMMA}ϙ\N{GREEK SMALL LETTER ARCHAIC SAMPI}",
    ).cvt(19961996)</syntaxhighlight>

    ͵αͳϙϝΜ͵α︥ͳ︦ϙ︦ϝ︤

    <syntaxhighlight lang="python">combining_overline(simple)</syntaxhighlight>

    ͵ρ̅͵̅κ̅͵̅γ̅ϡ̅ϟ̅ϛ̅

    <syntaxhighlight lang="python">chk_unicode(combining_overline)</syntaxhighlight>

    ͵ͳ͵ϙ͵ϝϡϟθΜ͵α̅ͳ̅ϙ̅ϝ̅

    <syntaxhighlight lang="python">conjoining_macron(simple)</syntaxhighlight>

    ͵ρ︥͵︦κ︦͵︦γ︦ϡ︦ϟ︦ϛ︤

    <syntaxhighlight lang="python">chk_unicode(conjoining_macron)</syntaxhighlight>

    ͵ͳ͵ϙ͵ϝϡϟθΜ͵α︥ͳ︦ϙ︦ϝ︤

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

    ͵ρ︥͵︦κ︦͵︦γ︦ϡ︦ϟ︦ϛ︤

    ```python
    greek_numeral.Encoder(
        "unicode",
        modern=False,
        use="\N{GREEK SMALL LETTER DIGAMMA}ϙ\N{GREEK SMALL LETTER ARCHAIC SAMPI}",
    ).cvt(19961996)
    ```

    ͵αͳϙϝΜ͵α︥ͳ︦ϙ︦ϝ︤

    ```python
    combining_overline(simple)
    ```

    ͵ρ̅͵̅κ̅͵̅γ̅ϡ̅ϟ̅ϛ̅

    ```python
    chk_unicode(combining_overline)
    ```

    ͵ͳ͵ϙ͵ϝϡϟθΜ͵α̅ͳ̅ϙ̅ϝ̅

    ```python
    conjoining_macron(simple)
    ```

    ͵ρ︥͵︦κ︦͵︦γ︦ϡ︦ϟ︦ϛ︤

    ```python
    chk_unicode(conjoining_macron)
    ```

    ͵ͳ͵ϙ͵ϝϡϟθΜ͵α︥ͳ︦ϙ︦ϝ︤

    End of markdown.
