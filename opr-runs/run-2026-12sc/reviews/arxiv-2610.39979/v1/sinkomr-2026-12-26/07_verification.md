# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | Persky et al., Author Correction 2023 | metadata | could not open | — | stays unverified; no verdict rests on it (Phase 4 logged the search) |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007 (7 sources). All eight records match on lookup. C-003 and C-006 first showed a year mismatch (arXiv year against journal year); the published DOIs from Crossref were added and both now match. All seven quotations were found mechanically in the preprint copies read. For C-001 the NbSe2 control (field-cooled from 4.2 K at 0.25 Oe, no remanence) was reread in the source; for C-002 and C-003 the passages on enhancement below Tc were reread.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-02, I-1: Fig. S7f against S7c − 0.1 | f is the magnetized case's field at h = λ | f is its screening current only | ring sum, 05_methods Topic 4: screening only −0.008, −0.031, +0.022 (read −0.009, −0.032, +0.023); with bound current +0.001, +0.021, −0.016 | no: reading was wrong |
| D-04, I-2: R/4π | 0.9 µm | 0.95 µm | 12 / 4π | yes |
| D-04: R needed | far above 31 µm | 31.4 µm | 4π × 2.5 | yes |
| D-05: Eq. (22) fraction | 0.72, 0.89 | 0.72, 0.89 | 1/(1 + 1/(2qλp)), q = 2π/R, R = 12, 4 µm | yes |
| D-07: ratio above/below Tc | factor of order 100 | ≈ 120 | 60 / 0.5 mΦ0 | yes |
| 05_methods disc table | 16 values each | same | disk.py rerun; strong-screening moment −2.664 to −2.663 against −8/3 | yes |
| Disc model range of screened/unscreened | 62–88% | 61–93% over h = 0.5–12 µm | same code, more heights | widened |
| "5–9% when height and radius are comparable" | 5–9% | only for R = 4 µm at h = 4, 6 µm; 28–46% for R = 12 µm at h = 6, 4 µm | disc table | partly: rewritten |
| B-07 | 0.256% rounds to 0.003 | 0.0026 | — | yes |
| A-02: BK | 0.53 G, 0.065 G | 0.53 G, 0.065 G | 1.65 Φ0 / W², W = 8, 23 µm | yes |
| A-04: slope | 0.31 G | 0.306 G | (19 + 0.457) / 63.6 | yes |

The exclusion of static magnetization by amplitude holds as physics for a uniform M in the disc geometry (screened signal below unscreened at all heights tried). It needs Fig. 3f to have been taken below T*, which the paper does not state; this condition was added.

B-05 protocol: confirmed against Fig. S6a. Heating is in zero field and the field is applied on cooling, so a zero-training-field point is a zero-field recooling from Tcycle > Tc. The non-zero values in Fig. 2b and S6b (about +7 and −6 mΦ0) support the claim.

## 3. Quotations

All 38 claim texts were matched mechanically against the paper's text: 38 exact.

## 4. Consistency

No claim differed between its scrutiny block, the synthesis table and `claims.json` (checked before and after the repairs).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-01 | Fig. 3 caption: differences come from geometry, height and point spread | yes: Fig. 3 applies none of these, and S7c adds height without giving the single bowl | none | — |
| D-02 | Fields with sources inside the sample must differ from screened external fields | no: the review's Contradicted rested on S7f as a magnetized-sample curve | verdict lowered to Partially Supported; severity stays Major, since D-07 still needs evidence the paper lacks | p. 6 gives the source-current argument. It holds for a close sensor; S7 does not show it and no height is given |
| D-03 | A corrected calculation (with bound current) differs from the data even more | partly | answered: added to D-03 as what may hold below a height of about R/2; the paper's curves remain other quantities | — |
| D-04 | R/λp ≈ 5 is "much larger"; the 4π is a convention | partly | confidence lowered to Medium; verdict and severity kept, since S7.3 states its own condition | — |
| D-05 | Thickness does not change the shape, as the review's own disc model finds | no | answered: stated in D-05 and I-2; the paper's argument still does not show it | — |
| D-06 | No plausible height reconciles the sources | yes, with the height dependence | answered: bound-current omission added | — |
| D-07 | Uniform magnetization gives an edge-weighted profile on a 23 µm flake for any realistic height | no | answered in D-07 and I-1; confidence lowered to Medium. Severity stays Major: the paper gives neither a correct calculation nor the height | — |
| D-09 | The claim says "difficult to reconcile", not excluded, and rests on two facts together | yes: additivity follows from linearity for any static source | none | — |
| E-02 | The title claims evidence, not proof; the earlier study's NbSe2 control removes the apparatus field | yes, in I-3 and E-02 | none; severity stays Major | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Fig. S7f was read as the field of a magnetized sample. S7.2 sums j_SC only, so the bound current is missing and the likeness of f to c − 0.1 is between two screening currents | rewrote the argument, figure caption and summary | group_D, group_E, 05_methods, 06_synthesis | D-02, D-03, D-06, D-07, E-02 | D-02: Contradicted to Partially Supported; D-07 confidence High to Medium |
| 2 | The disc model's bearing on the data was understated: for the Fig. 3 flake it disfavours a uniform magnetization up to h ≈ 6 µm | stated where the profiles peak | 05_methods, group_D, 06_synthesis | D-03, D-05, D-07 | no |
| 3 | Amplitude exclusion did not state that Fig. 3f must be below T* | condition added | group_D, 05_methods, 06_synthesis | D-07 | no |
| 4 | D-04 confidence too high for a judgement on "much larger" | High to Medium | group_D, 06_synthesis | D-04 | no |
| 5 | Screened/unscreened range covered only part of the heights now discussed | 61–93% | group_D, 06_synthesis | D-05 | no |
| 6 | "neither repeats nor cites" could read as if [20] were not cited | "neither repeats nor mentions" | 06_synthesis | E-02 | no |
| 7 | Journal DOIs and article number missing | added | citations.json | E-05 | no |

Final sweep: no source is marked as an error. A search of the phase files found no remaining use of the old reading of Fig. S7f.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-008, the Author Correction to [20]; the review states only that it exists and that its text was not opened. All outside sources were read as preprints.
