# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

All records were looked up (verify_citations.py: 11 of 11 match). Quotations were matched against the local copies (C-001, C-007, C-008, C-009, C-012) or against abstracts fetched again from Europe PMC and OpenAlex (C-002, C-003, C-005, C-006, C-010). The Bruning statements used in B-04, B-05, C-03, D-01, E-02, E-04, F-01 and F-02 were re-read in arXiv:1901.02812v1.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-011 | Estrada et al. 2018 | metadata | could not open | none | stays unverified; no finding rests on it |

Valid: C-001, C-002, C-003, C-005, C-006, C-007, C-008, C-009, C-010, C-012 (10 sources). One wording was tightened: Bruning et al. fitted the oscillation frequency given by their viscoelastic Rayleigh-Plesset equation (D-01).

## 2. Numbers

The reviewer's integration was checked two ways. The equations in the integration script agree with SI Eqs. 22 and 29-45 in signs and factors; Maxwell branches start unstressed, which follows from the slow stage being relaxed (SI Sec. 2.4), although the paper does not state it for t = 0. A second program was written independently (Gauss quadrature in the material coordinate, another integrator, and a static balance solved by root finding).

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-05, I-1: two-branch 10:1 | peak 715 µm, final 668 | 714.8, 668.0 | independent integration | yes |
| E-05, I-1: five-branch 10:1 | peak 673, final 627 | 672.9, 627.8 at 0.8 ms; static root 626.7 | integration; static balance | yes |
| E-05: sensitivity | unchanged for Rc 505-525, fast ×0.5-1.5 | peaks 652-700, final 623-630 µm | rerun of sens.py | yes |
| Fig. 1F readings | peak 725 at 33 µs; final 668 | about 722 at 30 µs; 668 | 400 dpi crop | yes, within ±8 µm |
| D-02: speed 590 m/s against 14 measured, "40 times" | 590 m/s | 590, 900 or about 1600 m/s depending on output sampling; 10 µs differences of the same curve give about 26 m/s | the instantaneous peak lasts nanoseconds and cannot be compared with a frame difference | **no** |
| D-02: model cannot produce Fig. 2F | cannot | it can: misfit 39 µm with capped values, 34 µm uncapped; paper's curve 27 µm | refit to 12 points read from Fig. 2F | **no** |
| D-02, D-03: pb(0), elastic term | 1 GPa, 10 GPa | 0.99 GPa, 10.3 GPa | 101325×(577/27)³; (G/2)(λ⁻⁴+4/λ−5) | yes |
| D-03: vapour plus gas gives small pressure | small at all radii | about 500 MPa at nucleation if the final state stays stress-free | (101-47) kPa×(577/27)³ | **no** |
| D-04: τ | 11.7, 9.5; 6, 18; 0.30, 0.34; 0.37, 4 µs | same | µ/G | yes |
| C-02: P at mean λc | 3.6 and 15 MPa | 3.6, 15.4 | SI Eq. 37 | yes |
| C-02: three-value sets | one value 300-360 MPa | 356 and 306 MPa | rerun of press.py (inferred sets) | yes |
| C-02: Fig. 2 specimen | 290 MPa | 295 MPa | λ = 72/632 | yes |
| C-01 | 1.3 MPa for 10:1 | 1.25 at mean λc | SI Eq. 37 | yes |
| B-03 | 1.9×10⁻⁸ m²/s; 6-40 times Harley | 1.92×10⁻⁸; 5.7-40 | (625²−470²)/6300/2/7×10⁻⁴ | yes |
| B-06 | 72 and 27 µm | 72, 26 | Fig. 2C, 2D crop | yes |
| E-02, E-03 | Fig. 4B G'' 0.020, 0.0068, 0.0044, 0.0024; SI Fig. 9 10:1 0.22 at 1 rad/s | same | 350 and 300 dpi crops | yes |
| E-04: SI Fig. 9 10:1 at 10³ rad/s | about 0.10 MPa; ratio "4 to 6" | about 0.13; ratio 4.5 to 7 | 0.13/0.018; 0.178/0.040 | **no** |
| E-05: slow moduli | 0.225 MPa | 0.225 | 0.101+0.051+0.073 | yes |

## 3. Quotations

build_claims.py matched 28 of 31 claim texts exactly in the raw text layer. By hand: A-01 differs only by a line-break hyphen ("diffusion-controlled"); B-01 is found in the layout text layer; B-02 had lost the subscript "eq" and now reads "Req^s".

## 4. Consistency

claims.json was rebuilt from the registry and blocks after the corrections; the synthesis table was edited to match. The Group D and F counts were updated.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-05 Critical | The Discussion says combination does not automatically reproduce the trajectories; the reference radius or a refit could restore agreement | partly | answered with evidence (static balance; Fig. 1E radius after the pop). Kept Contradicted, Critical: the abstract's conclusion does not carry the caveat | — |
| D-01 Major | Table 2 and SI Fig. 2 show all 12 events were fitted | partly | kept Major; 17.5:1 ground removed; confidence High to Medium | — |
| D-02 Major, Contradicted | Fig. 2F shows the fit; per-event values differ from means | no | verdict to Supported, severity removed, blocked-by removed | Fig. 2F and Table 2 (scatter as large as the means): the stated model follows the data with values in that range, so the sentence holds |
| D-03 Major | SI Sec. 2.5 calls the closure phenomenological and uncertain | yes, the parameters and spectra ignore it | kept; alternative closure corrected; tested by refit; confidence Medium | — |
| D-04 Major | The Discussion says different parameters may give similar trajectories | yes, E-06 and the abstract's spectra go on to use them | kept; strengthened by refit | — |
| E-02, E-03 Major | Fig. 4B may show single specimens | yes; the Table 2 specimen scatter is far smaller than the gap | kept | — |
| E-04 Major | Results p. 10-11 calls the gap and peak model-dependent | yes; the master curves disagree and the abstract has no such caveat | kept; ratio corrected | — |
| E-06 Major | The stiffening is called "predicted", and variability is noted | yes; the text draws a lesson from it | kept | — |
| C-02 Major | Results and Discussion ask for caution with creased cavities | yes; Fig. 3's caption still places the values among deeply metastable states | kept; added the spinodal in Fig. 3B | — |
| C-03 Major | The sentence concerns reconstructed values and is called less quantitative | yes; same caption | kept | — |
| B-06 Major | Radii of creased cavities are effective; pressures are stated to be sensitive to geometry | partly | severity lowered to Minor | SI Sec. 2.4 ("fitted effective radius") and Discussion p. 11-12: the pressure limit is stated; the reviewer's refit is weakly sensitive to the starting radius, so correcting the caption changes no conclusion |
| F-01 Major | The sentence contrasts EIC with forced cavitation and cites Refs. 38-40; it claims no priority | no | verdict to Supported, severity removed; prior work moved to minor points | Introduction p. 1-2: needle, laser and ultrasound methods, then "Here, we use..." with [38-40] |
| F-02 Major | The 10:1 data do probe the transient response, and limits are stated | no | verdict to Supported, severity removed | Discussion p. 11-12 (assumptions, nonspherical shapes, variable parameters; "establish the feasibility"): the sentence makes no claim about every formulation |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Stated that the 17.5:1 fit cannot come from the stated model (590 against 14 m/s) | Removed; only the Table 2 means fail | group_D, 06 | D-02, D-01, E-06 | D-02 Contradicted to Supported |
| 2 | Vapour-plus-gas closure said to give small pressures | Corrected; refit added | group_D, 05, 06 | D-03 | no |
| 3 | SI Fig. 9 value at 10³ rad/s and ratio | 0.13; 4 to 7 times | 00, group_E, 06 | E-04 | no |
| 4 | B-06 severity | Major to Minor | group_B, 06 | B-06 | severity |
| 5 | F-01, F-02 rated as headline failures | Supported; prior work kept as a point | group_F, 05, 06 | F-01, F-02 | yes |
| 6 | E-05 did not answer the reference-radius reply | Added | group_E, 06 | E-05 | no |
| 7 | B-02 quotation lost a subscript | Restored | 02, group_B | B-02 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none was).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-011 (Estrada et al.), cited only as the model basis in the references; no verdict rests on it.
