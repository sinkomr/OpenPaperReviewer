# Verification log

Done in a fresh context: yes
Web access: yes (record lookup; sources read from the copies the review opened)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-014 | Paper Ref. [42], named in E-10 | none | could not open (not attempted in Phases 1-6) | other | mention removed; no verdict depended on it |
| C-015 | Paper Ref. [26], named in F-02 | none | could not open (not attempted in Phases 1-6) | other | mention removed; F-02 still rests on C-001 |

Valid: C-001 to C-013 (13 sources). `verify_citations.py`: 13 records match. Each recorded quotation was found in the opened text.

## 2. Numbers

Recomputed with new code from the vector graphics.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-04, E-08: Fig. 5(a–e) fits | J0, JL1, JL2 table | same within 0.1 nA/W | least squares on 46 markers per panel | yes |
| C-04: Fig. 5(f) curves | JL1 71, 32, 4, −96, −161; JL2 18, 8, 15, −27, −90 | JL1 72–80, 31–37, 3–7, −92 to −94, −162; JL2 18–21, 7, 15–16, −17 to −28, −86 to −102 | interpolation and local median of the plotted curves | yes, within the scatter of the steep curves |
| C-06: overlap with Ref. [23] Fig. 4(a),(e) | r = 0.9998, 0.9999 (46, 45 points) | r = 0.99994 for both (46 points each); residual 1.1% | markers paired in order of angle, one linear rescaling | yes; text updated |
| C-06: Fig. 6(c) against 16 V | r = 0.91 | 0.913 | same | yes |
| C-06: vertical scale ratio | ≈2200; areas imply 400–600 | 2200–2350 from J0 read values; area ratios 408 and 589 | nA/W over pA/W | yes; wording made conditional on Ref. [23]'s normalisation |
| D-03: largest Drude gain | 101, 36, 7, 2 | same | (1+x²)/x² | yes, for τ²/(1+x²) only; caveat added for Eq. (11) |
| D-01, D-03: rise at −2 V | 160–500 | 160–500 | Fig. 7 values over Fig. 5(b) fit | yes |
| C-01: Fig. 2(a) | JL2/JL1 = 0.29, 0.28 | 0.29, 0.28; phase 8° | least squares on 30 markers per gate voltage | yes |
| F-01: coefficient table | as stated | same | Eqs. (24)–(26) applied to the stated fits | yes |
| E-05: prefactor | factor 2 | factor 2 | components of Eq. (15) | yes |
| E-03: Fermi energy | ≈50 and ≈110 meV | 46 and 106 meV | four-fold degeneracy, m* = 0.1 m0 | yes |
| D-04: surface impedance | 6.9, 12.6 Ω | same | sqrt(ωµ0/σ) | yes |
| C-05: J0 mismatch | up to fivefold | up to about twelvefold | 134/11 | no; corrected |

## 3. Quotations

All 37 claim texts were matched with `build_claims.py --paper`: 31 exact, 1 as words only (D-03), 5 not found (C-01, C-03, C-04, D-04, F-03; column breaks and symbols). The six were compared by hand with the page text or page images and agree with the paper. Source quotations were matched against the opened texts.

## 4. Consistency

`claims.json` is built from the registry and blocks. The synthesis table was updated for D-03 (confidence) and E-03 (severity); `validate_review.py` checks the rest.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-04 | (f) comes from a separate sweep | yes, in C-04 | none | — |
| C-06 | Same group, shared device; only a description is wrong; #A/#B labels are per paper | partly | noted that labels are per paper; kept, since contacts, thickness and angle reference still differ | — |
| D-03 | Eq. (11) also holds a second, ω-dependent term and energy-dependent skew factors | no | answered: the invoked τ² law cannot give the rise; cancellation caveat added; confidence lowered to Medium | — |
| E-01 | Angle and intensity laws fit | yes | none | — |
| E-02 | Symmetry allows these mechanisms | yes | none | — |
| E-03 | It is stated as an assumption | no | severity lowered to Minor | Sec. V, p. 9 ("While it is hard to model disorder … This allows us to assume"); Sec. VII names three mechanisms without ranking them, so no conclusion rests on the dominance. The temperature argument that uses Eq. (11) is judged in D-03 |
| E-08 | Two carriers shift the inversion point (Sec. VI); JL2 at −11 V is near zero | partly | answered: J0 inverts at negative UG; JL2 at −11 V no longer relied on; low-T JL1 sign changes added | — |
| G-01 | Ref. [23] is cited and the new study is broader | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Gain bound presented without the second term of Eq. (11) | caveat added; confidence High to Medium | group_D, synthesis | D-03 | no |
| 2 | Openly stated assumption rated Major | severity Major to Minor; moved from I-5 to Section 4 | group_E, synthesis | E-03 | no (severity) |
| 3 | JL2 = −2.6 ± 1.5 used as evidence of a same-sign pair | removed; J0 and low-T JL1 given instead | group_E, synthesis | E-08 | no |
| 4 | "up to fivefold" | "up to about twelvefold" | group_C | C-05 | no |
| 5 | Overlap r and point count; scale-factor wording | updated | group_C, synthesis | C-06 | no |
| 6 | Sources named without being opened | mentions removed | group_E, group_F | E-10, F-02 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Published versions of preprint-read sources were not opened.
