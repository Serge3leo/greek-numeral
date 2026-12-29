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
