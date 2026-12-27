# Rational relations among the frequencies of the periodic Klein–Gordon lattice at unit mass

Nicholas Perry · 26 December 2026 · Research draft for independent review

[Paper (PDF)](klein-gordon-resonances.pdf) · [LaTeX source](klein-gordon-resonances.tex) · [Selected checks](check_kg.py) · [Extended checks](check_kg_extended.py)

The paper classifies rational linear relations among the distinct frequencies of the periodic unit-mass Klein–Gordon chain with unit nearest-neighbor coupling. For a period divisible by three, the frequency at one third of the period is twice the zero-mode frequency. The paper shows that this generates all relations. It distinguishes equality of frequency values from equality of mode indices. The analysis concerns exact linear frequencies and makes no prediction of thermalization times.

The [unified manuscript](https://github.com/luckyseoul/finite-orbits/blob/main/finite-orbits.pdf#page=12) collects all four papers. This result appears in §4.

## Verify the examples

Both scripts use Lemmas 2.1 and 2.2 and the split-prime method of Section 5.1. They check rational ranks independently of the case analysis in Sections 3 and 4. The proof for arbitrary periods is in the paper.

- `check_kg.py` reports ranks for 24 selected periods, including 512, and checks the eight-site counterexample to the literal index formulation.
- `check_kg_extended.py` checks every period from 1 through 600. It groups the remaining indices by square class across several embeddings, after removing the frequency 2 whenever present. For the order-17 example with $w=v^4$, it also verifies that the trace congruence in Lemma 3.1 holds modulo one prime over 2 but fails modulo the full ideal $2\mathcal{O}_F$. The polynomial gcd over $\mathbf{F}_2$ has degree 8, half the degree of the seventeenth cyclotomic polynomial.

Run from the repository root with Python 3.9 or later. Only the standard library is needed.

```sh
python3 -I -B -O check_kg.py
python3 -I -B -O check_kg_extended.py
```

## Build the paper

Use TeX Live with pdfLaTeX and the packages listed in the source. Run twice to resolve cross-references.

```sh
pdflatex -interaction=nonstopmode -halt-on-error klein-gordon-resonances.tex
pdflatex -interaction=nonstopmode -halt-on-error klein-gordon-resonances.tex
```

The paper discloses AI assistance in mathematical development, drafting and verification.
