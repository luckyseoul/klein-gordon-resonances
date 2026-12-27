# Rational relations among the frequencies of the periodic Klein–Gordon lattice at unit mass

Nicholas Perry · 26 December 2026 · Research draft for independent review

[Paper (PDF)](klein-gordon-resonances.pdf) · [LaTeX source](klein-gordon-resonances.tex) · [Verification script](check_kg.py)

The paper classifies rational linear relations among the distinct frequencies of the periodic unit-mass Klein–Gordon chain with unit nearest-neighbor coupling. For a period divisible by three, the frequency at one third of the period is twice the zero-mode frequency. The paper shows that this generates all relations. It distinguishes equality of frequency values from equality of mode indices. The analysis concerns exact linear frequencies and makes no prediction of thermalization times.

## Verify the examples

The script uses Lemmas 2.1 and 2.2 and an independent computation with split primes to certify the rational ranks for 24 selected periods, including 512. It also checks the eight-site counterexample to the literal index formulation. The general argument is in the paper.

Run from the repository root with Python 3.9 or later. Only the standard library is needed.

```sh
python3 -I -B -O check_kg.py
```

## Build the paper

Use TeX Live with pdfLaTeX and the packages listed in the source. Run twice to resolve cross-references.

```sh
pdflatex -interaction=nonstopmode -halt-on-error klein-gordon-resonances.tex
pdflatex -interaction=nonstopmode -halt-on-error klein-gordon-resonances.tex
```

The paper discloses AI assistance in mathematical development, drafting and verification.
