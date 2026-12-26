# Verification log

Done in a fresh context: no. No sub-agent tool was available in this session, so the whole method, including this phase, was run by a single agent (SKILL.md allows this). To reduce the effect, sources were re-checked by script against their records, claim quotations were compared with the paper text by script, and verdict tables were compared across files by script rather than by memory.
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-012 | Dong Z. et al., Nature 630, 847 (2024) [ref. 38] | metadata | could not open (no abstract or full text reached) | none | kept as unverified; no verdict rests on it (E-04 rests on C-006, C-007) |

Valid: C-001 to C-011 (11 sources). Each was opened in this run (full text of arXiv preprints for C-001 to C-005 and C-010; abstracts for C-006 to C-009 and C-011), its record was re-checked with `scripts/verify_citations.py` (12 entries: all match after correcting the C-010 reference text to name the preprint and its 2025 date), and its stored quotation was compared with the opened text. Notes: C-001 to C-004 and C-010 were read as preprints, not as the published versions; the correction notices on the records of C-002, C-006 and C-007 were not opened.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-02 | 3.82 Å | 3.8196 Å | 2π / 1.645 Å⁻¹ | yes |
| A-03 | +1.9, +0.9, −1.1, −2.0 % | +1.88, +0.91, −1.12, −2.01 % | (a_sub − 3.833)/3.833 with a_sub = 3.905, 3.868, 3.79, 3.756 Å (recalled values) | yes (paper: −1.2% for LAO) |
| Topic 1 | γ kz period 0.62 Å⁻¹ (STO), 0.605 (SLAO) | 0.6236, 0.6050 Å⁻¹ | 4π/c, c = 20.15, 20.77 Å (Fig. 1c) | yes |
| Topic 1, B-05 | kz(75) ≈ 4.51, kz(153) ≈ 6.39 Å⁻¹ at V0 = 10 eV | 4.514, 6.392 | 0.5123·√(hν − 4.4 + 10) with k∥ = 0.88 Å⁻¹ subtracted in quadrature (0.26246·E − k∥²) | yes |
| Topic 1 | Δkz / (4π/c) = 3.01 (STO), 3.10 (SLAO) at V0 = 10 eV; 2.9–3.2 over 5–20 eV | 3.01, 3.10; range 2.88–3.18 | 1.877/0.6236; 1.877/0.6050; table rows for V0 = 5, 15, 20 | yes |
| C-10, Topic 1 | SLAO reduced kz 0.46 (75 eV), 0.56 (153 eV) | 0.46, 0.56 | 4.514/0.6050 = 7.46; 6.392/0.6050 = 10.56; fractional parts | yes |
| C-08, Topic 1 | 153 eV reduced kz 0.25, 0.29, 0.44, 0.56 (STO, LSAT, LAO, SLAO) | 0.25, 0.29, 0.44, 0.56 | 6.392 / (4π/c) for c = 20.15, 20.23, 20.53, 20.77 Å | yes |
| Topic 1 | matrix-element period ≈ 2.7 × band period | 2.68 | 1.645 / (4π/20.5) | yes |
| Synthesis 3.1 | max separation ~0.11 Å⁻¹ | 0.18 period × 0.605 Å⁻¹ = 0.11 | largest fractional offset (V0 = 5 eV, SLAO: 3.18 periods) | yes |
| C-01 | β peaks ≈ ±0.15 (STO) to ≈ ±0.07 Å⁻¹ (SLAO) | read from Fig. 3e | plot reading | approximate, as stated |
| C-07 | slopes 0.56, 0.53, 0.33, 0.23 eV·Å | read from Fig. 3f | plot reading | approximate, as stated |
| D-06 | R_H ranges | read from Fig. 4d | plot reading | approximate, as stated |

The work-function value (4.4 eV) is an assumption; changing it by ±0.5 eV changes kz by < 0.02 Å⁻¹ and does not affect any conclusion.

## 3. Quotations

All 43 claim texts in `claims.json` were compared by script with the extracted paper text after normalizing whitespace and punctuation and setting aside the Greek letters and symbols that extraction drops; every fragment was found. Locations were checked by hand against the rendered pages for the headline claims. Quotations from sources in `citations.json` were compared with the opened texts.

## 4. Consistency

Verdict, severity and confidence were compared by script between the Phase 3 blocks, `claims.json` (built from those blocks) and Appendix A of the synthesis; after the corrections below, no differences remain. Three scrutiny blocks (A-06, C-09, and B-05 after correction 2) exceeded the 350-word budget and were shortened without changing their content.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| C-10 (Critical), B-05 | "V0 = 10 eV is only an estimate, and the free-electron final state may fail; the two energies are at different kz." | yes, Topic 1: the conclusion holds for V0 = 5–20 eV; the paper itself uses the free-electron model and V0 = 10 eV to call the sections distinct, so a failure of that model would undermine the paper's kz assignment equally | none |
| C-10, B-05 | "The γ kz period is the 1.645 Å⁻¹ bilayer period, not 4π/c." | yes, B-05, Topic 1: the 1.645 Å⁻¹ period is identified by the paper itself as a matrix-element effect; ref. [16] gives the band's periodicity as half the unit cell (4π/c) | none |
| C-10 | "Kz broadening makes the 75 and 153 eV spectra average over different kz ranges." | yes: broadening is centred on nearly the same reduced kz at both energies, so it cannot create a kz-selective difference | none |
| C-09 | "The MDC fit includes a γ peak at the expected kF." | yes, C-09: the fitted component is a shoulder of noise-level amplitude, with no EDC at kF and an unstated integration window | none |
| C-08, C-12 | "DFT (Fig. S3) shows a graded downward γ shift." | yes: Fig. S3 was not supplied; the direction of the shift is credited, with independent support (C-002, C-003) | none |
| A-06, D-02 | "All films received the same oxygen-plasma anneal and cold transfer; the O-def film had a deliberately milder anneal." | yes, A-06, D-02: credited as the strongest reading; the gap is that oxygen content was not measured | none |
| D-05 | "The upward shift is explained by changes in interlayer hopping from inner-apical vacancies (refs. 38–40)." | yes, D-05, E-04: the cited calculation (C-006) predicts a downward dz² shift | none |
| E-03 | "The Discussion already says the full parameter space remains to be mapped." | yes, E-03: that is why the verdict is Partially Supported rather than Unsupported | none |
| E-01, E-02 | "Two tuning routes visibly change γ at 153 eV." | yes: credited in the strongest reading | none |
| B-06, C-11 | "All measured kz sections do show crossings." | yes: literally true; the narrowness of the sampled kz is the point | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-10 is a headline claim (its content is in abstract sentence 4) judged Unsupported, with no narrower form of that claim standing, but was given severity Major. By the rubric a headline claim that does not stand is Critical. On the merits this is correct: the kz-selective crossing in the SLAO film is the abstract's central new claim and the three-dimensional part of the title; the narrower form that stands belongs to C-12, which stays Major. The Critical basis is checkable (Fig. 1c, Fig. 2a caption, Figs. 3d, 3g; C-001, C-002 confirmed). | Severity Major → Critical; synthesis §3.1 written | 03_scrutiny/group_C.md, 06_synthesis.md, claims.json | C-10 | severity only |
| 2 | B-05 was marked headline in Phase 2, but it is the paper's own demonstration of a premise ("pronounced three-dimensional dispersion") that ref. [16] (C-001) establishes independently. Its failure removes the paper's own evidence but not the abstract's premise, so it is not itself a headline claim; its consequence is Major. | Headline yes → no, with a note in the registry; removed from the synthesis headline table | 02_claims_registry.md, 06_synthesis.md, claims.json | B-05 | no (verdict Unsupported and severity Major unchanged) |
| 3 | C-010 reference text named the PRL while the identifier was the 2025 preprint, giving a year mismatch | Reference text now names the preprint and states it is cited as the PRL | citations.json | none | no |
| 4 | A-06 and C-09 blocks, and B-05 once it was no longer a headline claim, were over the word budget | Shortened without changing content or verdicts | 03_scrutiny/group_A.md, group_B.md, group_C.md | none | no |
| 5 | Short-form blocks relying on sources had no Basis line, so `claims.json` lacked their citation ids | Basis lines added | 03_scrutiny/group_B.md, group_D.md, group_E.md, claims.json | B-03, B-07, B-08, D-01, D-06, E-05, E-08 | no |

Both changes 1 and 2 were made because the claims' merits, read against the rubric, justify them, not to satisfy the validator; the validator's report prompted the re-reading.

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (no source was found in error; C-012 remains unverified and is not the basis of any verdict).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-012 (ref. [38], Dong et al., Nature 2024) is reached only as a bibliographic record; it is mentioned in E-04 and ref_39/ref_40 context only, and no verdict rests on it. Background references of the paper that the review mentions but did not open (refs. [6], [11], [13], [14], [29], [34], [35]) are not used as the basis of any verdict.
