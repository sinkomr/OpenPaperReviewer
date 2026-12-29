# Verification log

Done in a fresh context: yes (a separate agent with the phase files, not the reasoning that produced them)
Web access: yes

## 1. Sources

No source had a result of error. `verify_citations.py` matches 22 of 23 records; C-023 is a data-repository DOI that the lookup does not cover. The entries C-007, C-015, C-016 and C-021 to C-023 were missing from the table although Phase 1 or Phase 4 names them, and were added here. The first author written for C-022 did not match the record and was corrected.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | Horgan and Simmonds 1991 (ref. 36) | metadata | could not open | none | listed as unverified; no finding rests on it |
| C-012 | Feldman 1976 (ref. 10) | metadata | could not open | none | stays unverified; the constants are used as the paper states them |
| C-021 | Publisher correction to ref. 3 | metadata | could not open | none | listed as unverified; no claim rests on it |
| C-022 | Author correction to ref. 32 | metadata | could not open | none | listed as unverified; no claim rests on it |
| C-023 | Data record for ref. 20 | none | could not open | none | listed as unverified |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-008, C-009, C-010, C-011, C-013, C-014, C-015, C-016, C-017, C-018, C-019, C-020 (18 sources).

Re-opened in Phase 7: abstracts of C-001, C-002, C-005, C-006, C-009, C-014, C-016 and C-017 (OpenAlex); C-015 (OpenAlex); the arXiv copy of C-004; C-003 and C-008 through a fetch tool. The others were checked against the quotation recorded for them.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-03 | 39.46, 47.35 GHz; 7.90 GHz gap; 0.05 GHz at C13 = 0 | 39.455, 47.354; 7.899; 0.049 | new Legendre Ritz and partial-wave codes, h = 36.3 nm, k = 0.0405 | yes |
| C-04, I-1 | S0 35.6, S1 44.8 GHz at k = 0.0346; group speeds 5.2, 1.6 km/s | 35.59, 44.76; 5.21, 1.61 | same, h = 36.3 nm | yes |
| C-04, I-1 | no 59L mode at the measured point; only mode at 43 GHz is S0 at k = 0.060 | holds only at h = 36.3 nm | at h = 37.06 nm: S1 = 44.04 GHz at 0.0346 and 43.0 GHz at k = 0.029 (group speed 0.6 km/s) | no: corrected |
| D-02 | ratios 5.8, 5.0; 2.8–14, 2.5–12; 4.1, 3.5 | same | 76.2/13.1, 89.9/18.0; interval ends over the same; over 18.8 and 26.0 | yes |
| E-02, I-3 | measured 7.59 ns⁻¹; model 2.1–2.5 (2.0–5.3); 52–56 % (51–73 %) | same | πf/Q differences at f = 43.25 GHz, interior rate 1.96 ns⁻¹ | yes |
| D-05 | 1.1–1.5 GPa/nm; 30.9 | 1.12–1.53 from 0.69, 0.94; 30.89 | C44/0.615 nm | yes |
| B-01 | 77 %, 80 % | 76.8, 79.9 | (146.6 − 34.0)/146.6; (69.5 − 14.0)/69.5 | yes |

Figures looked at again: Fig. 2 (B-04, F-04), Fig. 3, Fig. 5D and Fig. S6C. The review's dispersion figure was redrawn with both thicknesses.

## 3. Quotations

All 29 claim texts were matched against the paper text: 24 exact, 2 as words only (A-04, B-02) and 3 not found (D-02, D-05, E-02). The five were checked by hand; the differences are line-break hyphens and symbols. Source quotations of C-003 and C-008 were confirmed on the fetched pages. One internal location was wrong (B-01 cited section S2 for a value in section S1).

## 4. Consistency

Scrutiny blocks, the synthesis table and `claims.json` agree after the changes below; `claims.json` was built with `build_claims.py --write` (no problems).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-01 (Major) | The primary scan gives 77 and 80 %, and uncropped 43L gives 90 % | yes | none | — |
| C-01 (Major) | Fig. 3B fronts follow the 6.71 km/s line | yes: the value is calculated; a headline claim standing in narrower form is Major | none | — |
| C-04 (was Major, Contradicted) | S1 runs within the 7.2 GHz resolution of the peak, and at the thickness implied by the breathing frequency it crosses 43 GHz | no | verdict lowered to Partially Supported; severity stays Major | section S1 (h2 = 37.06 nm) and section S5 (Δf = 7.2 GHz): the phase speed follows from S1; the propagation still does not |
| C-05 (Critical) | S1 is there, and the lossless model shows the step radiating | partly | answered in the block: S1 is slow, the model puts little power at 43 GHz, no control on step height; "no mode" wording removed | — |
| D-01 (Major) | The paper states the wide intervals and the uncropped fit itself | yes: the conclusions (symmetric halos, fivefold to sixfold) do not carry that width | none | — |
| D-02 (Major) | Welded-truth controls never reach the observed length | yes: the review agrees it is longer, not that the factor is fixed | none | — |
| D-03 (Critical) | Nested F-tests, and the simulation recovers the profile at C44 = 1.75 GPa | yes: recovery needs an imposed ΔC33 profile | none; noted that C44 of the uniform-C33 run is not stated | — |
| D-05 (Major) | It is plain arithmetic from D-03 | yes: blocked by D-03 | none | — |
| E-02 (Major) | The lossless model omits intrinsic damping | yes: adding it lowers the predicted drop | none | — |
| E-03 (Major) | The model radiates 11.6–21.0 % of near-step energy | yes | none | — |
| B-04 (was Major, Contradicted) | The damping length of 173 nm is within the stated range, and other scans recover by 140–250 nm | no | verdict lowered to Partially Supported; severity lowered to Minor | Fig. 2D (19° and increased-magnification 59L) and section S1 (172.6 nm): the loss stays localized on a sub-micrometre scale and B-01 is unaffected |
| F-04 (was Major, Contradicted) | The claim is a necessary width; the 19° scan passes Q = 100 by 140 nm | no | verdict lowered to Unsupported; severity stays Major | Fig. 2D: scans disagree, so the data do not contradict a threshold; none is established |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | "No 59L mode at the measured point" and "only S0 at 43 GHz" held only for h = 36.3 nm | Both thicknesses given; argument rests on group speed and the simulation; figure redrawn | group_C, 06_synthesis, figure | C-04, C-05 | C-04: Contradicted to Partially Supported, High to Medium; C-05: no (blocked-by C-04 removed) |
| 2 | "No visible power" at 43 GHz in Fig. S6C overstated | "little power" | group_C, 05_methods, 06_synthesis | C-04, C-05 | no |
| 3 | B-04 took the primary 59L scan as the paper's only 59L data | Other scans and the decay length stated | group_B, 06_synthesis | B-04 | Contradicted, Major, High to Partially Supported, Minor, Medium |
| 4 | F-04 said 59L data conflict with the rule | Scans disagree; no threshold established | group_F, 06_synthesis | F-04 | Contradicted, High to Unsupported, Medium |
| 5 | Wrong section number; interior-bin range 47–57; "data" where one scan was meant; C44 of one simulation run not flagged | Corrected | group_B, group_D, group_E | B-01, B-02, D-03, E-02 | no |
| 6 | Six sources named in Phases 1 and 4 had no table entry | Added | citations.json, 06_synthesis | references | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-012 (elastic constants, used as the paper states them: A-02 and every dispersion re-solve, including C-04 and C-05); C-007, C-021, C-022 and C-023 (reference bookkeeping only; no claim rests on them).
