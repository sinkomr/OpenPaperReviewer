# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Breen and Copland 1968 | metadata | could not open | — | kept as unverified; no verdict of Contradicted and no Major finding rests on it |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-010 (8 sources). Supporting quotations matched mechanically in the downloaded texts for C-002 to C-007; the C-001 quotation and Eqs. 19, 20 and 22 were read from rendered pages. C-010 (ref. 28, cited in checklist item P-15) had no entry; added and checked. The record lookup reports a year mismatch for C-002, C-004, C-005 and C-007: the arXiv posting year differs from the publication year given. Crossref confirms 2006 and 2013 for C-002 and C-004.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-01 exponent | 2 ln2 D²dθ²τ² | same | (1/2)(1/2π)∫(2πdθ²/ω)D²·16 sin⁴(ωτ/2)/ω² dω, with ∫sin⁴x/x³ dx = ln 2 | yes |
| D-01 conversion of C-001 | A = dθ²/2 | same | two-sided variance 2A∫dω/ω equals dθ²∫dω/ω | yes |
| D-01, E-01 | 2.5 µdeg, 51 n° | 2.55, 50.9 | 1.8√2; 36√2 | yes |
| E-01 | 36, 10, 66 n°/√Hz | 36, 10, 66 | 1.8, 0.5, 3.3 µdeg / √2500 Hz | yes |
| D-02 | 1/e near τ = T2 | blue trace near 140 µs, T2 = 142 µs | read from Fig. 4b, axis labelled τ | yes |
| D-06 phonon term | 0.19, 0.86, 1.13, 2.6, 5.4 µdeg | 0.19, 0.86, 1.13, 2.59, 5.40 | 280 µdeg·µs / T1(Eq. 7) | yes |
| D-06, 7.5 K | total 30 % below phonon part | 30 % with text value 3.8; 11 % with plotted 4.8 | Fig. 19d read again | partly; see corrections |
| D-04 Fig. 19a | model about 3 times data near 1-2 kG | 430-540 against about 160 µs | read from Fig. 19a | yes |
| D-07 | intercept about -190; ratios 14, 16, 19 | -185; 13.8, 15.9, 19.3 | from 295, 500, 1155 at 21.4, 31.5, 59.7 | yes |
| D-03 | β mostly 1.1-1.7 below 6 K | same | Fig. 15 read again | yes |
| B-07 (random) | 7.4, 4.2 | 7.4, 4.2 | 770/104; 760/180 | yes |
| B-07 (random) | summed Table I rates 0.6 ms | 0.61 ms | 1/(1/14+1/3.7+1/1.21+1/2.4+1/16) | yes |
| F-02 (random) | 8 and 16 n° | 7-8, 14-16 | 1.8 µdeg × 150/770 = 0.35-0.4 µdeg over √2500 and √650 | yes |
| F-04 (random) | 0.063 nm | 0.063 nm | 2 mm × 3.14e-8 rad | yes |

## 3. Quotations

All 44 claim texts were matched against `paper_raw.txt`. A-05, D-07 and F-02 are not matched only because of symbols and layout; checked by hand. B-01 matches apart from numbers and symbols (ellipsis). D-01 had dropped the square root sign and D-06 had replaced a formula with an ellipsis and did not quote the statement judged; both were fixed. Quotations inside the scrutiny blocks of the Major findings were compared by reading.

## 4. Consistency

No differences between blocks, synthesis table and `claims.json` before the corrections. `claims.json` was rebuilt with `build_claims.py --write`.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-06 | Sec. III B says the data "mostly" decrease | yes, in part | none; abstract and Sec. V drop the qualifier | — |
| C-02 | Excess over the bath floor is large and Sec. III D says the tests rule out non-mechanical mechanisms | no | answered: the tests show that the added part responds to mechanics; they do not remove the reference-state rate | — |
| D-01 | S_θ may be two-sided; the value is only "of overall order" | partly | answered with the paper's rms formula. Severity kept: the printed 36 and its range would have to change | — |
| D-02 | The axis of Fig. 4b is mislabelled and is 2τ, as Eqs. 8-9 use | no | verdict lowered (Contradicted to Partially Supported); severity kept, since the convention of the fit is not established | Eqs. 8-9, Sec. III C 2, p.8, and App. F 1 use 2τ, so the stated fit may be right; they do not show what the code did |
| D-03 | The quoted subset (T < 6 K, Br > 3000 G) may average 1.8; 1/f is called an approximation | yes, in part | answered: model curve in Fig. 15 also lies above the data; severity kept, as the headline value rests on 1/f | — |
| D-04 | Sec. III C 4 and App. K say amplitudes vary by setup | yes | none; abstract and Sec. V ignore it | — |
| D-05 | The global fit does have two free parameters | no | verdict lowered (Contradicted to Partially Supported); severity kept | Eq. 11, Sec. III C 4: two values from the global fit; conclusion survives only in that narrower form |
| D-06 | App. K gives orders of magnitude and notes marginal cases | partly | answered: at 6.35 K and 7 K tight the gap exceeds the uncertainty; 7.5 K wording narrowed | — |
| D-07 | The caption says linear, not proportional, and the line passes through the points; one α_ph follows the high-temperature data | no | severity lowered (Major to Minor); confidence High to Medium | Fig. 18 inset; Sec. III C 3 ("suffices to match the high-temperature dataset"); Fig. 3c above 7.5 K: the model still follows the data, so a caveat on proportionality is enough |
| D-08 | The paper calls the mechanism assumed and asks for a derivation | no | severity lowered (Major to Minor) | Abstract ("assumed to come from"); Sec. III C 3 (derivation should validate and rule out other interpretations); App. J, last paragraph: no headline conclusion needs the mechanism to be established |
| E-01 | Stated as an overall order, with a 1/f assumption declared in Sec. IV | yes, in part | none | — |
| F-01 | Sec. IV calls it the "present estimated sensitivity" | yes | none; Sec. V says the ions "resolve" | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-02 Contradicted although a mislabelled axis is not excluded | Partially Supported | group_D, synthesis, claims.json | D-02 | yes |
| 2 | D-05 Contradicted although a narrower statement holds | Partially Supported | group_D, synthesis, claims.json | D-05 | yes |
| 3 | D-07 and D-08 rated Major | Minor; D-07 confidence Medium; main problem I-3 reduced to B-06 and both moved to minor points | group_D, synthesis, claims.json | D-07, D-08 | severity only |
| 4 | D-06 counted 7.5 K as beyond the uncertainty although Fig. 19d plots 4.8 | wording narrowed; finding stands on 6.35 K and 7 K | group_D, synthesis | D-06 | no |
| 5 | D-01 and D-06 claim texts not verbatim | requoted | registry, group_D, claims.json | D-01, D-06 | no |
| 6 | Ref. 28 used without a citation entry and marked as unverified judgement | entry C-010 added | citations.json, checklist, methods, synthesis | C-02, F-01 | no |
| 7 | Supporting evidence missing from D-01 and D-03 | one sentence each added | group_D, synthesis | D-01, D-03 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009 (ref. 47), the T1 coefficients and the priority of pulsed T1 (B-01, B-02); B-01 is judged on the paper's Fig. 2. Paper refs. 48, 10 and 12 were not opened, and no statement in the review relies on their content. C-005 was read at abstract level only.

Verdicts after verification: 20 Supported, 14 Partially Supported, 6 Unsupported, 2 Contradicted, 2 Cannot Evaluate. Severity: 0 Critical, 10 Major, 14 Minor.
