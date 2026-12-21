# Verification log

Done in a fresh context: no (the whole method was run in a single agent with no sub-agents; the tool offered none that I used, as the isolation rules allowed one agent; the checks below were therefore made by the agent that wrote the review, which tends to see what it expects, so the quotation and number checks were done mechanically where possible)
Web access: yes

## 1. Sources

Sources whose result is error or could not open:

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-016 | Vaitiekenas et al., Nat. Phys. 17, 43 (2021) [39] | metadata | could not open | | kept as unverified; used only for the A-02 "spin-split states" sub-statement, which A-02 also leans on [40] (C-015) for |
| C-018 | Escribano et al., PRB 100, 045301 [30] | metadata | could not open | | kept as unverified; method source of the paper's simulations, no verdict leans on its content |
| C-019 | Escribano et al., PRB 104, L041404 [37] | metadata | could not open | | same |
| C-020 | Escribano et al., Phys. Rev. Research 2, 033264 [33] | metadata | could not open | | same |
| C-021 | Chang et al., Nat. Nanotechnol. 10, 232 [23] | metadata | could not open | | kept as unverified; B-03 uses the paper's own Table I value (0.23 meV), not the source |

Valid: C-001 to C-015 and C-017 (16 sources). No source was found to be misattributed, unsupported or nonexistent. Access levels were corrected during the review to what was actually read: C-003, C-004, C-006 and C-008 are at abstract level plus keyword search, not full text (reference files and `citations.json` updated). The record check of all 47 main-text references with identifiers (`scripts/verify_citations.py`) returned "matches" for all (the "title not found" lines come from my transcription of symbols in the title strings; [43] needed a second run after a timeout).

Notices found: [17] and [48] have errata (reasons not read); noted in the synthesis. [44] was cited as v1; the current v2 title differs; noted.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-01 | loop area 4.5 um^2 | 4.50 um^2 | 2.068e-15 Wb / 4.6e-4 T = 4.495e-12 m^2 | yes |
| E-01 | eta of -23% from round numbers; -21.4% from 5.05 and 7.8 nA | -23.1%; -21.4% | (5-8)/(5+8); (5.05-7.8)/(5.05+7.8) | yes (within the stated +/-2%) |
| E-01, Topic 5 | offset needed 1.5 nA, about 9 times 175 pA | 1.5 nA; 8.6 | (8 - 5)/2 = 1.5 nA; 1.5/0.175 | yes |
| B-03 | MAR peaks 110, 73, 55, 44 uV for n = 2-5 | same | 220 uV/n | yes |
| B-03 | ratio 0.48 to the Table I gap | 0.478 | 110/230 | yes |
| C-05, Q-5 | 0.1 degree at 40 mT gives about 70 uT, 0.15 flux quanta, 0.95 rad | 69.8 uT; 0.152; 0.954 rad | 40 mT x sin(0.1 degree) = 69.8 uT; /460 uT; x 2 pi | yes |
| C-02 | I_R about 7 and I_T about 4 nA, ratio 1.75 (a); 8.5 and 4.5, 1.9 (b) | same | (11+3)/2, (11-3)/2; (13+4)/2, (13-4)/2 | yes (readings +/-1 nA) |
| D-03 | Fig. 2c excursion 2.5-2.75 pi against Fig. 3 2.13 pi; difference 0.4-0.6 pi | 0.40-0.62 pi | 2.53 - 2.13; 2.75 - 2.13 | yes (readings +/-0.2 pi) |
| D-04, D-05 | back gate factor 4; plunger gate about 10%; device 2 about 20% | 4.3; 9-10%; 22% | 2.13/0.5; (2.34-2.13)/2.13; 1.1/0.9 | yes |
| F-02, F-04 | alpha -17% and +21% | -16.5%; +21.2% | (8.5-7.1)/8.5; (10.3-8.5)/8.5 | yes |
| F-04 | alpha times h_ex 689, 706, 814 (+2%, then +15%) | 688.7; 705.5; 813.7; +2.4%; +15.3% | 7.1x97; 8.5x83; 10.3x79 | yes |
| F-04 | Delta -26% and +21% | -26.3%; +21.4% | 190 to 140; 140 to 170 | yes |
| F-05 | model phase against measured: ratio 9 to 20; six-fold from mu_S = mu_N | 8.8-21; 6 | 2.1/0.24 to 2.5/0.12; 0.12/0.02 | yes |
| F-04 | Fig. 7c alpha proportionality (5 to 25 meV nm gives about 0.02 to 0.1 pi) | factor 5 for factor 5 | 0.1/0.02 | yes (log-axis reading, factor-1.5 uncertainty) |

## 3. Quotations

All 43 claim texts were matched against the paper text by `scripts/build_claims.py --paper`: 42 exact, 1 not found (G-04) because the text extraction has lost the hyphen in "shell-covered" at a line break ("shellcovered"); checked by hand against the PDF page 10, the wording is verbatim. Quotations from the paper inside the scrutiny blocks and the synthesis (for example "opposite to the measured trend", "not intended to match experiment quantitatively", "predominantly tunes the target-wire leads from the side", "Orbital effects arising from stray magnetic fields may also contribute to the phase shift") were located by hand in the extracted text; one quotation that was not verbatim ("less than or about pi/2") was replaced by the printed symbol form. Quotations from outside sources in `citations.json` were taken from the abstract or text read in this run.

## 4. Consistency

`claims.json` was built from the registry and the blocks with `build_claims.py --write` after the last verdict change; the synthesis table (Appendix A) was generated from `claims.json`. No claim differed between its block, the synthesis table and `claims.json`. Counts: 24 Supported, 17 Partially Supported, 2 Unsupported; severities 10 Minor, 8 Major, 1 Cosmetic; 9 headline claims.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| F-04 (Major, headline) | The simulation is stated to be qualitative with a scaled-down geometry and non-matching gate scales, so magnitude comparisons are invalid | partly: the review credits the stated qualitative scope; the magnitude argument now also uses the full simulated range of alpha (a factor of about 2) and the h_ex trend, independent of the gate scale | answered with evidence (sentence added to F-04, M1) |
| F-05 (Major, headline) | The wording is "suggesting"; the sign agreement for two different gate geometries is what a density-only model would not give | yes: the review credits the sign agreement and judges the claim Partially Supported, not Unsupported; it names alternatives from the paper's own model (h_ex, mu_S versus mu_N, subbands) | none |
| F-08 (Major) | "could arise" is a hedge and [43, 44] document textured EuS magnetization and a model with a spin-splitting field | yes: the review notes the texture papers and that no measurement of a transverse component exists; the claim is also needed for the model to apply to an axial-field experiment ([14], C-007) | none |
| G-04 (was Major) | The SM calls it a qualitative explanation and states the orientation of device 2 was determined independently; no main-text claim rests on it alone | yes | verdict kept (Unsupported); severity lowered from Major to Minor, on the merits |
| G-05 (Major) | Orientation is inferred from the tip profile and the known facet coverage, and presented as an inference | yes: judged Partially Supported | none; severity kept because the simulation in Fig. 4 uses it |
| D-01 (was Major) | The compensation is visible in the interference maps, and for sinusoidal relations the pattern position does not depend on the current ratio | partly: the review conceded the visibility but kept the severity at Major | severity lowered from Major to Minor, on the merits (derivation added to the D-01 block) |
| D-05 (Major, headline) | "Strongly" refers to the back-gate series (factor 4); "revealing sensitivity to the transverse electronic structure" follows from the contrast between gates and the simulations | yes: the review separates the measured factor-4 change from the interpretation | none |
| G-02 (Major) | "Consistent" refers to the sign; a second device was measured at the endpoints of the range | yes: the review says "consistent" holds for the sign only, with two points | none |
| C-08 (Major, headline) | Programmability is defined as controlling the offset by excursion size, which Fig. 5(b) shows; retention was not claimed | yes: the review states the programmability is shown and what is not shown; the claim text does include "enabling operation as a Josephson phase battery" | none |
| H-02 (Major, headline) | The wording "platform" is a modest summary of two devices showing both controls | yes | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Access levels written as "full text" in reference files for sources only read at abstract level plus keyword search | changed to abstract-level wording; `citations.json` kept at abstract | `04_references/ref_42.md`, `ref_43.md`, `ref_46.md`, `ref_48.md`; `citations.json` | A-02, A-05 | A-05 confidence High to Medium |
| 2 | "Level reached: full text" overstated for the other sources | qualified with what was read | `04_references/ref_14.md`, `ref_21.md`, `ref_35.md`, `ref_41.md`, `ref_44.md` | none | no |
| 3 | A quotation in D-02 was not verbatim | replaced by the printed form | `03_scrutiny/group_D.md` | D-02 | no |
| 4 | "Blocked by" listed claims that were themselves Supported | removed | `03_scrutiny/group_B.md` to `group_F.md` | B-04, C-03, C-08, D-05, E-02, E-03, F-04, F-05 | no |
| 5 | A phrase attributed a method to "overlapping authors" (a statement about people) | reworded to a neutral "a related paper" | `03_scrutiny/group_B.md` | B-01 | no |
| 6 | D-01 and G-04 severities too high after the defence pass | lowered to Minor | `03_scrutiny/group_D.md`, `group_G.md`, `claims.json`, `06_synthesis.md` | D-01, G-04 | severity changed, verdict not |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none was marked as an error), and no remaining use of "full text" for the sources read at abstract level.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-016 ([39], only the A-02 sub-statement on spin-split states, which [40] also covers at abstract level); C-018, C-019, C-020 (method sources of the simulations: F-01, F-04, noted as not opened); C-021 (the Al gap in the paper's Table I: B-03 uses the table value as printed, not the source). No Contradicted verdict and no Critical severity exists in the review.
