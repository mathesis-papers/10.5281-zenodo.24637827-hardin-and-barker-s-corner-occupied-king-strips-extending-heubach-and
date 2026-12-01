# Hardin and Barker's corner-occupied king strips: extending Heubach and Calkin et al.

**Authors:** Haobo Ma, Wenlin Zhang

We extend the unrestricted counts of Heubach and Calkin et al. to the two empirical FORMULA entries of OEIS A228502, revision 12 (12 September 2018): Hardin's recurrence and Barker's generating function for four columns with the upper-left cell occupied. A four-state transfer proves both identities. At every width, the reduced denominator for any top-row weighting divides the unrestricted denominator; for the corner constraint, exact checks prove equality at widths one through seven and give the companion generating functions.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.24637828](https://doi.org/10.5281/zenodo.24637828)
- Concept DOI: [https://doi.org/10.5281/zenodo.24637827](https://doi.org/10.5281/zenodo.24637827)
- License: CC-BY-4.0
- Version: 2
- Mathesis record: [hardin228502](https://mathesis-omega-research.apps.chrono-ai.fun/papers/hardin228502?version=2)

## How to cite

Haobo Ma, Wenlin Zhang (2026). Hardin and Barker's corner-occupied king strips: extending Heubach and Calkin et al.. Mathesis, version 2. https://doi.org/10.5281/zenodo.24637828

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/074df09ddbbef1843ddb383577bfaa827f753e36/D5/S3/Combinatorics/TraceAvoidingArrays/HardinA228502Kings.lean#L298) | No public receipt |
| Proposition (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/074df09ddbbef1843ddb383577bfaa827f753e36/D5/S3/Combinatorics/TraceAvoidingArrays/HardinA228502Kings.lean#L298) | No public receipt |
| Corollary (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/074df09ddbbef1843ddb383577bfaa827f753e36/D5/S3/Combinatorics/TraceAvoidingArrays/HardinA228502Kings.lean#L298) | No public receipt |
| Corollary (s4) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/074df09ddbbef1843ddb383577bfaa827f753e36/D5/S3/Combinatorics/TraceAvoidingArrays/HardinA228502Kings.lean#L298) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
