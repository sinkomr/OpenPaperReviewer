# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-004 | Ziyaee et al. 2019 | abstract | error | unsupported | statement rewritten: the reaction turns endothermic at 984 K; no subarsenide preference in the abstract |
| C-005 | Shard 2020 | metadata | could not open | — | stays unverified |
| C-007 to C-011, C-013 to C-016 | background and method sources | metadata (C-014: abstract returned by the record lookup, not used) | could not open | — | stay unverified |
| C-012 | Volmer and Weber 1926 | none | could not open | — | stays unverified |

Valid: C-001, C-002 (record and abstract; stays unverified for the diffraction angle), C-003, C-006 (abstract newly opened) (4 sources).

Record lookup (`verify_citations.py`): 14 matches, 1 lookup failed (C-004, HTTP 429; confirmed by a later Crossref request), 1 without identifier (C-012).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-03 electron densities | 1.42, 1.39 e/Å³ | 1.417, 1.394 | 4×64/5.653³; 4×38/4.777³ | yes |
| C-03 film density from XRR | 0.75–0.85 of c-BAs | 0.78 | own Parratt least-squares fit to the digitised Model 1 curve: rms 0.027 decades; bulk density 0.218 | yes, for two layers |
| C-03 model dependence | extra layer "would need to be in the model" | dense film over a 3–6 nm sublayer at 0.75–0.84 fits, rms 0.03–0.06; a sublayer under the oxide does not (0.18) | same code, three layers | weakens the verdict |
| C-02 total thickness | about 17 nm | about 15 nm | refraction-corrected q from minima at 1.10 and 2.71° (θc 0.3°), three periods; fit 12.5 + 2.2 nm | no, corrected |
| E-01 coherence length | 50–110 nm; path 18 nm | 50–111 nm; 17.9 nm | 0.9×1.5406/(B cos 27.07°), B = 0.08–0.18°; width read about 0.11–0.12° at αi = 0.20° | yes |
| E-01 HAADF film/GaAs ratio | 0.4–0.5 against about 0.9 expected | not reliable | grey level runs from about 40 to 105 across the film; black level unknown, the carbon cap reads near black | removed |
| C-06 required incidence | 1.63° | 1.63° | 26.87 − 25.24 | yes |
| C-07 tilt | 18.16° | 18.16° | 45.00 − 26.84 | yes |
| A-03, A-05 B/As | 1.7–2.4; 1.75–2.15 | same (±0.1) | Fig. 1a at 600 dpi; lowest oxide-removed point 1.25 | yes |
| A-06 | about 9% | 9% | 1.2/1.1 | yes |
| B-07, B-06 mismatch | 15.5% | 15.5% | (5.653 − 4.777)/5.653 | yes |
| C-04 | 54.27° from a = 4.777 Å | 54.27° | Bragg, (220) | yes |
| D-03 Ga edge width | 4 ± 1 nm | about 3.5 nm (Ga), 2.5–3 nm (As, B) | Fig. 3c | yes, restated as 3–4 nm |

## 3. Quotations

All 45 claim texts were matched against `paper/p.txt`: 42 exact. A-03, A-13 and B-01 did not match because of line-break hyphenation or a page break; checked by hand, all three are verbatim and correctly located. Source quotations C-001 to C-004 and C-006 were compared with the abstracts fetched in this phase.

## 4. Consistency

`build_claims.py` reported no problems after the corrections; the synthesis table was regenerated from the blocks and `claims.json` built from them. The citations table in the synthesis was updated for C-004 and C-006.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-01 (Critical) | A distinct peak at shallow incidence sits within 0.2% of c-BAs(220), where the GaAs feature is absent | partly | answered with evidence: one reflection, too narrow for the film, no image or diffraction of the film; severity kept | — |
| C-03 (Critical) | The fit is good; a layered structure could let dense c-BAs give these fringes | partly | verdict lowered (Contradicted to Unsupported), severity lowered (Critical to Major) | Fig. S1a: the fit itself is good and fixes only a layer structure, not one unique density; the c-BAs identification in the paper rests mainly on p.4 and Fig. 2c, judged separately |
| B-04 (Critical) | Islands seen by AFM and SEM; pyramids at the interface may be nuclei | no | verdict Unsupported to Partially Supported, severity lowered to Major | p.4, Figs. 2a and S4: a three-dimensional island morphology stands, although nucleation on GaAs does not |
| C-09 (Critical) | One sharp β maximum excludes a random powder; shared azimuth with GaAs(311) | no; the "substrate reflection" alternative was wrong for a peak at 54.15° | verdict Unsupported to Partially Supported, severity lowered to Major; alternative removed | Fig. 2d and p.5: a preferred azimuth of the diffracting material stands; its relation to GaAs does not |
| C-08 (Major) | Same β maximum | no | verdict Unsupported to Partially Supported; symmetry argument corrected to the twofold surface symmetry | Fig. 2d |
| A-03 (Major) | p.3 states the films are As-poor against single crystals | yes, caveat added | none: the abstract ignores the caveat | — |
| A-05 (Major) | One film near 272 °C reads about 1.25 | yes | confidence High to Medium | — |
| A-06 (Major) | Hedged; amorphous boron offered as alternative; matches the quoted 1.2 | partly | severity lowered to Minor, blocked by A-05 | p.3, "Alternatively, regions of amorphous boron": the excess is not presented as explained; the stoichiometry conclusion is rated under A-03 |
| B-03 (Major) | Streak shrinks to a spot; AFM shows a rough surface; low-resolution frames | partly | verdict lowered (Contradicted to Unsupported); severity kept, the text's dot array is still not shown | Fig. 2b and Fig. 2a |
| C-06 (Major) | Sample tilt or miscut of about 1.3° | yes | none | — |
| C-07 (Major) | β and χ confinement show a definite orientation | partly | reasoning corrected (random powder is excluded); verdict kept | — |
| C-10 (Major) | One azimuth, no sign of cube-on-cube | yes | none | — |
| D-02 (Major) | "suggests"; tilted or small crystallites need not show fringes | partly | answered with evidence (Fig. S5b FFT; abstract drops the hedge) | — |
| D-03 (Major) | Ga drops to baseline; broadening widens the profile | partly | answered; width restated as 3–4 nm | — |
| E-06 (Major) | p.6 says optimisation is still needed | yes, added | none: p.1 still states the recipe as a route promoting coalescence | — |
| E-07 (Major) | p.6 calls it an initial step | yes, added | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | XRR finding stated as contradiction, model dependence understated | Unsupported, Major; sublayer test reported | group_C, methods, synthesis | C-03 | yes |
| 2 | Thickness computed without refraction | about 15 nm | group_C, synthesis | C-02 | no |
| 3 | HAADF intensity ratio used as evidence | removed | group_E, synthesis | E-01 | no |
| 4 | Substrate or mounting reflection offered for the 54.15° peak | removed; particle or debris instead | group_C, group_E, synthesis | C-08, C-09, E-01 | yes (defence pass) |
| 5 | "Normally four" symmetry repeats | at least 180°, from the surface symmetry | group_C, methods, synthesis | C-08, C-09 | no |
| 6 | "Randomly oriented crystallites" as alternative despite the β maximum | rewritten | group_C | C-07 | no |
| 7 | Ref. 21 overstated | rewritten; C-004 corrected | ref_21, citations, synthesis | none | no |
| 8 | Ref. 7 not opened | abstract opened; E-02 Contradicted to Unsupported, since "lattice properties" is ambiguous | group_E, citations, synthesis | E-02 | yes |
| 9 | "Coherent" judged with High confidence although it may mean continuous | Medium | group_A | A-12 | no |
| 10 | Defence-pass changes of section 5 | as listed | group_A, group_B, group_C, synthesis | A-05, A-06, B-03, B-04, C-03, C-08, C-09 | see section 5 |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error. C-004 is cited only for the corrected statement.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-002 (diffraction angle attributed to ref. 13, C-04; the verdict rests on Fig. 2c); C-005 (standard XPS reporting practice, methods Topic 1); C-007, C-008 (preferential sputtering, A-06 background); C-009, C-010 (amorphous boron in other films, A-07); C-011 (escape depth, A-13); C-012, C-013 (growth-mode definitions, B-04, B-06); C-014 (GaAs data, C-06; the calculation uses the paper's lattice constant); C-015 (structure zones, D-02); C-016 (subarsenide by CVD, E-04). No Critical or Major finding and no Contradicted verdict depends on an unverified source.
