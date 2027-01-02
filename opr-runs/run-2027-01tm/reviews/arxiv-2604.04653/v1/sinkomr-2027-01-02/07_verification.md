# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Matković and Schubert 1978 | metadata | could not open (Phase 4 search logged) | — | kept unverified; A-01 rests on the paper's own text |
| C-007 | Abrikosov 1983 | metadata | could not open (Phase 4 search logged) | — | kept unverified; no verdict rests on it |
| C-011 | Carrington and Manzano 2003 | metadata | not opened | — | added to the table (named in C-04) |
| C-012 | Sigrist and Ueda 1991 | metadata | not opened | — | added to the table (named in F-01) |
| C-013 | Monceau 2012 | metadata | not opened | — | added to the table; D-03 no longer describes its content as read |

Valid: C-001, C-002, C-003, C-004, C-006, C-008, C-009, C-010 (8 sources). All 13 records match in `verify_citations.py` after C-009's identifier was changed from the arXiv id (year 2017) to the journal DOI (2018).

Quotations from sources: C-001, C-004, C-006, C-008, C-009 and C-010 were matched mechanically in the downloaded text; C-002 and C-003 were checked by hand (symbols and line breaks break the match). The dating of C-001 (v1 8 Oct 2025 without the compound, v2 2 Apr 2026 with it) agrees with the arXiv submission history.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-03 σ(30)/σ(12.5), HC2 = 1.04 T | 0.897 | 0.897 | f(h) = (1−h)[1+1.21(1−√h)³], f(0.0289)/f(0.0120) | yes |
| C-03 plotted ratio | 0.63 | 0.63 | 0.0366/0.058 | yes |
| C-03 free HC2 | 0.09 T; λ⁻² 1.13 µm⁻² | 0.090 T, 1.13 (0.6 K); 0.086 T (1.2 K) | least squares of Eq. 11 to three points | yes |
| C-03 λ⁻² per field, HC2 fixed | 0.65, 0.65, 0.45 µm⁻² | 0.64, 0.65, 0.45 | σ/(4.854e4 f(h)) | yes |
| C-04 weighted refit | Δ0 = 0.53 ± 0.23 meV | 0.53 ± 0.23 as plotted errors; ±0.09 rescaled; unweighted 0.59 ± 0.06 (Tc free), 0.58 ± 0.04 (Tc = 2.87 K) | Eq. 1 with Tc/T − 1, points read from Fig. 4c | partly: incomplete, corrected |
| C-04 ratio at Tc = 3.01 K | 1.5–1.7 | 1.54 (offset 0.05), 1.74 (no offset) weighted; 1.74–1.87 unweighted | Δ0/(0.08617 × 3.01) | range widened to 1.5–1.9 |
| C-01 jump from α = 2.03 | 1.89 | 1.89 | 1.426 (2.03/1.764)² | yes |
| B-07 κ and λ from µSR | about 930 nm; κ about 60 | 928 nm; 59 | 1.16^(−1/2) µm; 928/15.8 | yes |
| B-06 ξ at 1.32 T | 15.8 nm | 15.8 nm | √(Φ0/2πHC2) | yes |
| B-05 N from drawn line | 0.27 | 0.25–0.27 | slope 0.084–0.086 emu g⁻¹ mT⁻¹ × 12.72 g cm⁻³ × 4π | yes |
| D-02 le, kF le | 0.195 nm, 1.65 (0.87); 0.275 nm (0.62) | 0.196, 1.65; 0.276, 2.32 | 3π²ħ/(e²ρ0 kF²) | yes |
| C-02 λ_ep | 0.716 | 0.716 | McMillan | yes |
| D-06 TF | 10800 K | 10850 K | ħ²kF²/(2m*kB) | yes |

## 3. Quotations

All 34 claim texts were matched against `raw.txt`: 32 exactly. C-01 and C-02 were not matched because a fraction splits the lines; both were read in the text by hand and are verbatim. The C-03 claim text was verbatim but was not the statement the block judged (see section 6).

## 4. Consistency

No claim differed between its block, the synthesis table and `claims.json` before the corrections. After them, `claims.json` was rebuilt from the blocks and the synthesis table edited to match.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-03 | HC2 was a free parameter of the Brandt fit, as is often done. | partly | answered with evidence; confidence lowered to Medium | — (the SM does not say so; 0.09 T is below Hirr = 0.50 T; the 3.0 K curve is not of the Eq. 11 form) |
| C-04 | The central value follows from the data; the scatter is far smaller than the bars, so the uncertainty is small. | no | verdict lowered to Partially Supported; severity stays Major | Fig. 4c (p. 5): an unweighted fit with the drawn curve's baseline and onset gives 0.58 meV, so a gap near 0.6 meV survives; ±0.01 meV and the choice of Tc do not |
| C-05 | Specific heat down to about 0.1 K shows a full gap. | yes, block C-05 | none | — |
| D-03 | Warming and cooling hysteresis indicates a CDW (SM p. 10), and flat Fermi sheets support it (Fig. 3b). | yes, Topic 5 and D-03 | none | — |
| E-01 | The claim is relative: kz bands are steeper than in-plane bands (Figs. 2b, 2d). | no: the block's own slopes (ratio about 2) agree with the claim | verdict lowered to Supported; severity removed | Figs. 2b and 2d, right panels, and p. 3 text: the claim says "relatively flatter", which a factor of 2 satisfies; the quasi-1D inference is judged in F-03 |
| E-03 | Nearly planar contours at kz = π/c are visible (Fig. 3b). | yes, block E-03 | none | — |
| E-04 | A continuous gap across kz = 0 is stated and highlighted (p. 4, Fig. 2e). | yes: Fig. 2e shows only symmetry lines | none | — |
| F-03 | The chain structure defines the material as quasi-1D (Fig. 2a). | yes, block F-03 | none | — |
| F-04 | The claim is only "candidate": bulk superconductivity with a band topology (Figs. 2e–g). | yes, block F-04 | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-03 quoted a sentence that is true as written while judging another statement (that Eq. 11 was used in the fit). | Claim text replaced by "This relation was used to fit…"; free-HC2 reply and the non-monotonic 3.0 K curve added; confidence Medium. | registry, group_C, synthesis | C-03 | confidence only |
| 2 | The C-04 refit gave one weighting only and did not say that the paper's central value reproduces. | Block and synthesis rewritten with unweighted, rescaled and absolute-error results; note on the misprint in Eq. 1. | group_C, synthesis | C-04 | Unsupported → Partially Supported (Major kept; High → Medium) |
| 3 | D-02 was Contradicted although 2.32 follows from the paper's Fig. 1e resistivity. | Narrower statement given. | group_D, synthesis | D-02 | Contradicted → Partially Supported (Minor kept) |
| 4 | E-01 was narrowed although the review's own reading agrees with the claim as written. | Supported; synthesis problem I-3 now concerns F-03 only. | group_E, synthesis | E-01 | Partially Supported, Major → Supported |
| 5 | Refs. [24], [26], [31] were named without table entries, and [31] was described without being opened. | Entries C-011 to C-013 added; wording fixed. | citations.json, group_C, group_D, group_F, synthesis | D-03, C-04, F-01 | no |
| 6 | C-009 record check failed on year. | Journal DOI used as identifier. | citations.json | B-05 | no |
| 7 | Methods Topic 6 named a claim E-05 that does not exist. | Fixed. | 05_methods | — | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-005 (the 1978 structure report, by title only; supports A-01 together with the paper's own statement on p. 10); C-007 (noted in D-04 and D-05, no verdict rests on it); C-011, C-012, C-013 (the paper's own references, named in C-04, F-01 and D-03; no finding rests on them).
