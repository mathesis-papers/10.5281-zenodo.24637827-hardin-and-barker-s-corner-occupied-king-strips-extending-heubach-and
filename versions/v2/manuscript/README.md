# Hardin and Barker’s corner-occupied king strips: extending Heubach and Calkin et al.

## Build and check

- Run `tectonic note.tex` with Tectonic 0.17.0, or run `pdflatex note.tex` twice with the standard packages listed in `note.tex`.
- Run `python3 verify.py` (Python 3.8 or later, standard library only). The seven vector residuals must vanish coordinatewise and all seven Hankel determinants must be nonzero modulo 1,000,000,007. The checker evaluates the generating-function numerators at widths one through six. Literal board enumeration at width four gives `[0, 3, 5, 29, 87]` for heights zero through four.
- Optionally supply the [A228502 b-file](https://oeis.org/A228502/b228502.txt) with `python3 verify.py --oeis-bfile b228502.txt` to compare all 210 listed counts against direct row transfer.

## Scope

Theorem 1 gives the written proof of the width-four recurrence and generating function. In the [pinned Lean file](https://github.com/the-omega-institute/trureturing/blob/074df09ddbbef1843ddb383577bfaa827f753e36/D5/S3/Combinatorics/TraceAvoidingArrays/HardinA228502Kings.lean#L298), `result` proves the width-four recurrence for heights at least five and the denominator-cleared formal series identity; `finite_certificate` proves the continuation identity on all sixteen Boolean rows. Proposition 2 gives the written proof of denominator divisibility. Section 2 combines bounded integer vector, determinant and coefficient checks with written proofs of the recurrences, minimal orders and companion generating functions.

The note and accompanying materials are licensed under [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/).
