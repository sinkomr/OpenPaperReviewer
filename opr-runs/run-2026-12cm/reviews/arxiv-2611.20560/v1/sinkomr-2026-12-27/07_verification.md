# Verification log

Done in a fresh context: yes
Web access: yes (journals.ioffe.ru and archive-ouverte.unige.ch blocked by the network policy)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Balaev et al., Phys. Solid State 67, 1098 (2025) | none | could not open | — | stays unverified; no statement rests on its content |
| C-011 | Balaev et al., J. Supercond. Nov. Magn. 36, 1631 (2023) | metadata | could not open | — | stays unverified; E-03 is Cannot Evaluate |
| C-012 | Balaev et al., J. Supercond. Nov. Magn. 34, 1067 (2021) | metadata | could not open | — | stays unverified; E-03 is Cannot Evaluate |
| C-013 | JCGM 100:2008 | none | error | other (cited without being opened) | dropped |

Valid: C-001 to C-007 (7 sources). Record lookup: every DOI in the table matched except C-009, which is not in Crossref. The quotations of C-002 to C-007 were found in abstracts re-fetched from OpenAlex; that of C-001 in the cached arXiv:2210.11712v1. Record checks of the paper's own reference list (Phase 1) and of its published version (Crossref, rechecked) are not separate entries.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-06, moments at 15 Oe | 0.195, 0.100 emu/g | same | read again from embedded Fig. 2c | yes |
| E-06, sample mass | 7.5 mg | 7.0–7.5 mg | 4.4–4.5e-4 emu (Fig. 6b) / 0.060–0.063 emu/g | yes |
| E-06, 4πρ | 94 | 94.2 | 4π × 7.5 g/cm³ | yes |
| E-06, grain 4πM | 12.5, 9.4 G | 12.5, 9.4 G | 0.133 × 94; 0.100 × 94 | yes |
| E-06, Beff at α = 10 | 134, 109 G | 134.3, 109.0 G | 9.3 + 125; 15 + 94 | yes |
| E-06, α threshold | 1.8 | 1.84 | 5.7 / 3.1 | yes |
| E-06, Him(0°) = 0 | α < 4.8 | 4.84 | 15 / 3.1 | yes (added) |
| B-01, ΔM(90°), ΔM(0°) | 0.085, 0.05 at 500 Oe; 0.045, 0.022 at 700 Oe | about 0.087, 0.05; 0.047, 0.022 | pixel reading, 734 px per emu/g; crossing near 350 Oe | yes |
| F-02, HFP/A | 17.3, 14.9 Oe | 17.26, 14.86 Oe | 10.7/0.62; 10.7/0.72, against 20.1, 17.9 | yes |
| C-01, ΔM ratio | 0.63 | 0.632 | 0.074/0.117 | yes |

The density is an assumption (cube "about 1 mm"). The α threshold scales as 1/density; reaching 10 would need a density near 1.4 g/cm³.

## 3. Quotations

All 26 claim texts were matched against the paper's text: 24 exact, 2 as words only (D-03, F-02), both checked by hand and verbatim across line or page breaks. Eqs. (4)–(5) and the p. 11 passage were checked against page images.

## 4. Consistency

No claim differed between its block, the synthesis table and claims.json.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-01 | The abstract's ordering concerns the main part of the loop, where hysteresis is large. | yes: the claim says up to 1 kOe, and Fig. 2d reverses above about 400 Oe | none | — |
| E-02 | The equal plateau (p. 11) shows the same boundaries carry current, and c-axis tunnelling is unlikely (p. 9). | yes: both bear on the zero-field critical current, not on the junctions' field response | "would reproduce" softened to "could reproduce" | — |
| E-04 | Screening by platelets is visible in the larger diamagnetic slope, and one factor A collapses the data. | yes, in E-04 and F-02 | none | — |
| E-05 | Fig. 2b shows screening, and crystallite surface exceeds boundary area (p. 10). | yes: grain screening is accepted; the boundary field is not shown | none | — |
| E-06 | α need not be equal for the two orientations, so eq. (5) can give the stated order. | no | answered with evidence: eq. (5) and p. 9 give one α, while p. 12 makes only A depend on θ; the condition is now stated. Verdict and severity kept | — |
| F-02 | An H-independent factor collapsing whole curves is a non-trivial test of screening. | yes: any orientation-dependent field scale of the junctions gives the same | none | — |

Re-rated on the rubric's tests, all six remain Major: each asks a headline claim or the explanation behind it to be narrowed or given evidence.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-06 reversal stated without saying it assumes one α; unequal values within 10–20 could restore the order | Condition and counter-example stated; bound for complete screening added | group_E.md, 05_methods.md, 06_synthesis.md, claims.json | E-06, E-04 | no |
| 2 | Junction field response said to reproduce the data, with no calculation | "could" in place of "would" | group_E.md, 06_synthesis.md | E-02, F-02 | no |
| 3 | JCGM GUM named without being opened | Mention removed; entry C-013 | 05_methods.md, citations.json | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009 (what ref. 19 already reported, so the novelty of C-01 is not assessed); C-011 and C-012 (the value α = 10–20; E-03 Cannot Evaluate). E-06 uses that value only as the paper states it. No Contradicted verdict rests on an unverified source.
