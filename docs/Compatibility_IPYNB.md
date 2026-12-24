<a href="https://colab.research.google.com/github/Serge3leo/greek-numeral/blob/main/docs/Compatibility_IPYNB.ipynb" target="_parent"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open In Colab"/></a>

URL: https://colab.research.google.com/github/Serge3leo/greek-numeral/blob/main/docs/Compatibility_IPYNB.ipynb

[Open in nbviewer.org](https://nbviewer.org/github/Serge3leo/greek-numeral/blob/main/docs/Compatibility_IPYNB.ipynb)

URL: https://nbviewer.org/github/Serge3leo/greek-numeral/blob/main/docs/Compatibility_IPYNB.ipynb

# Check compatibility LaTeX & Unicode


```python
import unicodedata

from IPython.display import Math

myriad = "\N{GREEK CAPITAL LETTER MU}"
low_keraia = "\N{GREEK LOWER NUMERAL SIGN}"
high = f"{low_keraia}ϡ{low_keraia}ϟ{low_keraia}θϡϟθ"
low = f"{low_keraia}θϡϟθ"


def chk_latex(mrd, pre="", post=""):
    return (
        f"\\overset{{\\text{{{high}}}}}{{\\mathrm{{{mrd}}}}}"
        f"\\overline{{{pre}\\text{{{low}}}{post}}}"
    )


def combining_overline(u):
    if u and u[0] == low_keraia:
        return u[0] + combining_overline(u[1:])
    return "".join(c + "\N{COMBINING OVERLINE}" for c in u)


for i in "conjoining_overline", "bc", "a", "":
    print(combining_overline(i))


def conjoining_overline(u):
    if u and u[0] == low_keraia:
        return u[0] + conjoining_overline(u[1:])
    if len(u) > 1:
        return (
            u[0]
            + "\N{COMBINING MACRON LEFT HALF}"
            + "".join(
                "\N{COMBINING CONJOINING MACRON}"
                + c
                + "\N{COMBINING CONJOINING MACRON}"
                for c in u[1:-1]
            )
            + "\N{COMBINING MACRON RIGHT HALF}"
            + u[-1]
        )
    return u + "\N{COMBINING MACRON}" if u else u


for i in "conjoining_overline", "bc", "a", "":
    s = conjoining_overline(i)
    print(s)
    # print("".join(c if c.isascii() else f"\\N{{{unicodedata.name(c)}}}" for c in s))


def chk_unicode(overline):
    return high + myriad + overline(low)
```

    c̅o̅n̅j̅o̅i̅n̅i̅n̅g̅_̅o̅v̅e̅r̅l̅i̅n̅e̅
    b̅c̅
    a̅

    c︤︦o︦︦n︦︦j︦︦o︦︦i︦︦n︦︦i︦︦n︦︦g︦︦_︦︦o︦︦v︦︦e︦︦r︦︦l︦︦i︦︦n︦︥e
    b︤︥c
    ā



## Check `\text` font metrics


```python
s = chk_latex("M")
print(s)
Math(s)
```

    \overset{\text{͵ϡ͵ϟ͵θϡϟθ}}{\mathrm{M}}\overline{\text{͵θϡϟθ}}





$\displaystyle \overset{\text{͵ϡ͵ϟ͵θϡϟθ}}{\mathrm{M}}\overline{\text{͵θϡϟθ}}$



## Check `\mathstrut`


```python
s = chk_latex("M", pre=r"\mathstrut")
print(s)
Math(s)
```

    \overset{\text{͵ϡ͵ϟ͵θϡϟθ}}{\mathrm{M}}\overline{\mathstrut\text{͵θϡϟθ}}





$\displaystyle \overset{\text{͵ϡ͵ϟ͵θϡϟθ}}{\mathrm{M}}\overline{\mathstrut\text{͵θϡϟθ}}$



## Check `\vphantom{(}`


```python
s = chk_latex("M", pre=r"\vphantom{(}")
print(s)
Math(s)
```

    \overset{\text{͵ϡ͵ϟ͵θϡϟθ}}{\mathrm{M}}\overline{\vphantom{(}\text{͵θϡϟθ}}





$\displaystyle \overset{\text{͵ϡ͵ϟ͵θϡϟθ}}{\mathrm{M}}\overline{\vphantom{(}\text{͵θϡϟθ}}$



## Check `^{{}^{{}^{}}}`


```python
s = chk_latex("M", post="^{{}^{{}^{}}}")
print(s)
Math(s)
```

    \overset{\text{͵ϡ͵ϟ͵θϡϟθ}}{\mathrm{M}}\overline{\text{͵θϡϟθ}^{{}^{{}^{}}}}





$\displaystyle \overset{\text{͵ϡ͵ϟ͵θϡϟθ}}{\mathrm{M}}\overline{\text{͵θϡϟθ}^{{}^{{}^{}}}}$



## Check `\mathrm{MU}`


```python
s = chk_latex(myriad)
print(f"{unicodedata.name(myriad)=}")
print(s)
Math(s)
```

    unicodedata.name(myriad)='GREEK CAPITAL LETTER MU'
    \overset{\text{͵ϡ͵ϟ͵θϡϟθ}}{\mathrm{Μ}}\overline{\text{͵θϡϟθ}}





$\displaystyle \overset{\text{͵ϡ͵ϟ͵θϡϟθ}}{\mathrm{Μ}}\overline{\text{͵θϡϟθ}}$



## Check `\N{COMBINING OVERLINE}`


```python
chk_unicode(combining_overline)
```




    '͵ϡ͵ϟ͵θϡϟθΜ͵θ̅ϡ̅ϟ̅θ̅'



## Check `\N{COMBINING CONJOINING MACRON}`


```python
chk_unicode(conjoining_overline)
```




    '͵ϡ͵ϟ͵θϡϟθΜ͵θ︤︦ϡ︦︦ϟ︦︥θ'



# Wikipedia output


```python
for n in 2, 3, 4, 5, 6, 7, 8:
    i = globals()[f"_i{n}"]
    o = globals()[f"_{n}"]
    print(f'<syntaxhighlight lang="python">{i}</syntaxhighlight>')
    if n < 7:
        print(f"<math>{o.data}</math>")
    else:
        print(f"\n{o}\n")
```

    <syntaxhighlight lang="python">s = chk_latex("M")
    print(s)
    Math(s)</syntaxhighlight>
    <math>\overset{\text{͵ϡ͵ϟ͵θϡϟθ}}{\mathrm{M}}\overline{\text{͵θϡϟθ}}</math>
    <syntaxhighlight lang="python">s = chk_latex("M", pre=r"\mathstrut")
    print(s)
    Math(s)</syntaxhighlight>
    <math>\overset{\text{͵ϡ͵ϟ͵θϡϟθ}}{\mathrm{M}}\overline{\mathstrut\text{͵θϡϟθ}}</math>
    <syntaxhighlight lang="python">s = chk_latex("M", pre=r"\vphantom{(}")
    print(s)
    Math(s)</syntaxhighlight>
    <math>\overset{\text{͵ϡ͵ϟ͵θϡϟθ}}{\mathrm{M}}\overline{\vphantom{(}\text{͵θϡϟθ}}</math>
    <syntaxhighlight lang="python">s = chk_latex("M", post="^{{}^{{}^{}}}")
    print(s)
    Math(s)</syntaxhighlight>
    <math>\overset{\text{͵ϡ͵ϟ͵θϡϟθ}}{\mathrm{M}}\overline{\text{͵θϡϟθ}^{{}^{{}^{}}}}</math>
    <syntaxhighlight lang="python">s = chk_latex(myriad)
    print(f"{unicodedata.name(myriad)=}")
    print(s)
    Math(s)</syntaxhighlight>
    <math>\overset{\text{͵ϡ͵ϟ͵θϡϟθ}}{\mathrm{Μ}}\overline{\text{͵θϡϟθ}}</math>
    <syntaxhighlight lang="python">chk_unicode(combining_overline)</syntaxhighlight>

    ͵ϡ͵ϟ͵θϡϟθΜ͵θ̅ϡ̅ϟ̅θ̅

    <syntaxhighlight lang="python">chk_unicode(conjoining_overline)</syntaxhighlight>

    ͵ϡ͵ϟ͵θϡϟθΜ͵θ︤︦ϡ︦︦ϟ︦︥θ



# Markdown output


```python
for n in 2, 3, 4, 5, 6, 7, 8:
    i = globals()[f"_i{n}"]
    o = globals()[f"_{n}"]
    print(f"```python\n{i}\n```")
    if n < 7:
        print(f"$${o.data}$$")
    else:
        print(f"\n{o}\n")
```

    ```python
    s = chk_latex("M")
    print(s)
    Math(s)
    ```
    $$\overset{\text{͵ϡ͵ϟ͵θϡϟθ}}{\mathrm{M}}\overline{\text{͵θϡϟθ}}$$
    ```python
    s = chk_latex("M", pre=r"\mathstrut")
    print(s)
    Math(s)
    ```
    $$\overset{\text{͵ϡ͵ϟ͵θϡϟθ}}{\mathrm{M}}\overline{\mathstrut\text{͵θϡϟθ}}$$
    ```python
    s = chk_latex("M", pre=r"\vphantom{(}")
    print(s)
    Math(s)
    ```
    $$\overset{\text{͵ϡ͵ϟ͵θϡϟθ}}{\mathrm{M}}\overline{\vphantom{(}\text{͵θϡϟθ}}$$
    ```python
    s = chk_latex("M", post="^{{}^{{}^{}}}")
    print(s)
    Math(s)
    ```
    $$\overset{\text{͵ϡ͵ϟ͵θϡϟθ}}{\mathrm{M}}\overline{\text{͵θϡϟθ}^{{}^{{}^{}}}}$$
    ```python
    s = chk_latex(myriad)
    print(f"{unicodedata.name(myriad)=}")
    print(s)
    Math(s)
    ```
    $$\overset{\text{͵ϡ͵ϟ͵θϡϟθ}}{\mathrm{Μ}}\overline{\text{͵θϡϟθ}}$$
    ```python
    chk_unicode(combining_overline)
    ```

    ͵ϡ͵ϟ͵θϡϟθΜ͵θ̅ϡ̅ϟ̅θ̅

    ```python
    chk_unicode(conjoining_overline)
    ```

    ͵ϡ͵ϟ͵θϡϟθΜ͵θ︤︦ϡ︦︦ϟ︦︥θ
