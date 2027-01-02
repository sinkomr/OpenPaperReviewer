# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was found in error or could not be opened.

Valid: C-001 to C-015 (15 sources). C-015, the withdrawal notice on which the Critical findings rest, was missing from the citations table and was added. Records of C-001 to C-014 matched in the lookup. The passages relied on by Critical and Major findings and by the Contradicted verdicts were read again in C-001, C-002, C-005, C-006, C-007, C-008, C-010, C-012 and C-015. C-003 was checked against the paper's reference list and its own title page. An erratum to C-014 was not opened.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-01, I-1 | θ ≈ 16°, 9% (18%) of dish light | 16.0°, 8.9% (18.4%) | sin²θ = 3.42²(70/870)² = 0.0757; (1 − cos 16.0°)/(1 − cos 55.8°) | yes |
| I-1, D-04 | χ 2 to 3 times weaker, 3 to 5e-12 | 2.3 to 3.4; 3.5 to 5.0e-12 | (1/0.184)^0.5, (1/0.089)^0.5 | yes |
| D-03 | ratio to solar line 7, 20, 1.1 at 13, 50, 90 meV | 7, 20, about 1.1 | read from Fig. 4 | yes |
| D-05 | 50× or more; 3-fold leaves 14× | about 55× or more; 19× | Fig. 4 near 446 meV: 2.9e-9 / 4.9e-11 = 59; 55/3 = 18 to 59/3 = 20 | no, corrected |
| E-03, I-2 | 260 scatters, 82% energy kept | 261, 82% | 1033/14 × 6.02e23 × 196 × 3e-26; exp(−261 × 7.7e-4) | yes |
| E-01 | maximum recoil 13.6 meV | 13.6 meV | (2 × 5 MeV × 784/3e5)² / (2 × 25.15 GeV) | yes |
| F-03, I-5 | 0.27 signal, 380 background, about 110 yr, about 800 yr | 0.27, 374, 112 yr, about 850 yr | 0.0125/h × 22; 17/h × 22; t = 9 × 17 / 0.0125² h; × (2.0/1.2)⁴ | yes |
| F-03 summary | short by order a thousand in significance | about 200 (KSVZ), 600 (plotted curve) | 3 / (0.27/√374); 3 / (0.097/√374) | no, corrected |
| A-01 | σtot = 6.0 meV at 13 meV | 6.0 meV | (2.8² + 3.6² + 7.5² × 13/49.64)^0.5 | yes |
| B-06 | 7.4 photons/h | 7.4 | (2/3) χ² ρ c A / m × 0.22 | yes |
| E-02 | 1.12 ng·day | 1.12 | 11 µm³ × 2.70 g/cm³ × 41 × 22/24 | yes |
| B-02 | 0.22 at 50 meV | 0.218 | 0.95 × 0.8 × 0.96 × 0.46 × 0.65 | yes |
| 05 Topic 6 | dish area 5339 mm² | 5339 mm² | 2π 44.08² (1 − cos 55.76°) | yes |

## 3. Quotations

All 42 claim texts were matched by script against the paper's text: 37 exact, 3 as words only (A-01, F-01, F-04), 2 not found (A-08, E-05). All five were checked by hand and are verbatim; the differences come from a line-end hyphen (A-08), a page and figure break (E-05) and symbols or page numbers.

## 4. Consistency

No verdict, severity or confidence differed between the scrutiny blocks and the synthesis table before the corrections below. claims.json was built from the blocks by build_claims.py.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-03, D-04 | The efficiency is plotted with an 18% uncertainty that covers unquantified losses (p.6) | yes: no angle term (B-01), and the notice | none | — |
| E-01 | Recoil limits use no optical efficiency; analysis efficiency is measured by salting, and cuts cost about 5% (p.14) | in part | answered in synthesis I-2; verdict kept on the review's stated treatment of the notice, at Medium confidence | — |
| A-01 | The 65% efficiency at 13 meV is measured by salting and the 13 meV edge is called conservative (p.6) | yes: energy scale is calibrated only at 22.5 and 50 meV | none | — |
| A-07 | The model is stated to be empirical, with a posterior band (p.15) | yes: the band has no model-form error, and no limitation below 22.5 meV is stated | none | — |
| B-01, B-02, B-03 | ηo includes unquantified efficiencies and its uncertainty is meant to cover them (p.6) | yes | none | — |
| D-05 | The margin over QROCODILE is large | in part | number corrected; verdict and severity kept, as no corrected efficiency exists | — |
| E-03, E-04 | The plots stop at a ceiling for attenuation (Fig. 5 caption) | yes: the ceiling is not computed for these masses | answered with the straight-path energy loss added to I-2 | — |
| F-01 | The paper defines the LEE phenomenologically, with no common origin (p.4), and defers its origin to later work (p.11) | no | answered in the F-01 block; kept Major, since noise and housing-related events are not excluded | — |
| F-03 | The projection is stated to assume the measured background (p.11) | yes: no exposure is stated | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-05 ratio and its three-fold value misread | about 55×; 28× and 19× | group_D.md | D-05 | no |
| 2 | F-03 summary overstated the shortfall | several hundred | group_F.md | F-03 | no |
| 3 | A-02 rated Minor although E-01 (Critical) is blocked by it and the same basis gives B-02 Major | severity Major | group_A.md, synthesis | A-02 | severity only |
| 4 | I-2 gave the scatter count without the energy retained, and did not say the recoil limits use no optical efficiency | both added | synthesis | E-01, E-03 | no |
| 5 | F-01 block did not meet the paper's own definition of the LEE | reply added | group_F.md | F-01 | no |
| 6 | Withdrawal notice not in the citations table; verification line said partial | C-015 added; all | citations.json, synthesis, run.json | — | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none that the review relies on. Sources were read as arXiv copies; works the paper cites only as background were not opened.
