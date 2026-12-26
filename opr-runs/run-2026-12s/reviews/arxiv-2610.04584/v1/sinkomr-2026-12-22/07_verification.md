# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-004 | Kranz et al., Phys. Rev. Appl. 19, 024068 (2023) | abstract | could not open (full text) | — | kept as unverified; B-04 already states the 3P range is unverified |

The supplement of C-003 (Büch et al. 2013) could not be reached (publisher file host refused by the session's network settings); A-04 stays Cannot Evaluate on that ground.

Valid: C-001, C-002, C-003, C-005 to C-012, C-014, C-016 to C-022 (19 sources). C-019 to C-022 were added in this phase for sources named in D-03 and E-06 without an entry (the paper's [38], [33], [34], [35]). Record lookup: 19 matches; C-011 returned HTTP 429, and its title and abstract were confirmed from OpenAlex.

## 2. Numbers

Fields were recomputed with an independent Magpylib script (two cuboids, µ0M = 1.759 T).

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-06, I-3 | range 225 nm, peak 1.06 mT/nm | 225 nm, 1.062 | 40 nm depth, 1 nm grid | yes |
| D-05, I-1 | simulated extrema at 350 nm | Bx ±19.0, By −21.6 to 26.7, Bz ±48.8 mT | 350 nm above top face | yes |
| D-05 | simulated Bz sign is that of a plane below | plane above gives Bz −46.5 at y = +1.43 µm, plane below +46.5 | figure shows positive | yes |
| D-05, E-04, D-06 | factor about 30 to 40 | 34.9, 28.8, 40.8 | spans 38/1.09, 49/1.7, 98/2.4 | yes (per-component values restated) |
| D-05 | |B| maxima at 2 µm about 1.7 to 1.8 mT | By 1.64, Bz 1.80 | 2 µm above top face | yes |
| D-06, I-1 | qubit-plane gradient about 0.04 mT/nm | 0.035 | 1.06/30, uniform scaling | yes, assumption now stated |
| C-04 | Fig. 3 about 430 nm, ratio 1.9 | 426 to 435 nm | figure read; 426/222 = 1.92 | yes |
| C-05 | optimum near 0.2 µm, 246 nm | 246 nm at 0.2; 225 at 0.3; 214 at 0.32 | sweep of G | yes |
| C-08 | 225, 324, 359 nm | same | sweep of T | yes |
| Methods | 225, 191, 137, 0 nm with depth | same | 40, 60, 80, 100 nm | yes |
| E-01 | at least 100 mT, about 145 mT, 2.8 to 4 GHz | 144.9 mT | × 27.97 GHz/T | yes |
| A-05 | 3.75 clusters with 8 lines | 3.75 | 300/(8×10) | yes |
| B-04 | 23.4 mT | 23.38 | 654/27.97 | yes |
| B-07 | 1.7 MHz nuclear against 4 GHz electron | floor 1.7 MHz, full 2.5 MHz | mixed floor and full values | no, corrected |
| B-07, E-02 | no shift difference within a column | up to 0.38 mT (11 MHz ESR) at y = ±13 nm off the midline | By(x, ±13) − By(x, 0) | no, corrected |

## 3. Quotations

All 37 claim texts were matched mechanically against a plain-text extraction: 31 exact, 5 as words only (A-03, A-07, C-05, C-06, D-01; symbols and line breaks), 1 not found (E-04), which was checked by hand: it is verbatim and spans the page 1 to 2 break of the abstract. Citation quotations were matched against the opened texts or abstracts.

## 4. Consistency

`claims.json` was built from the registry and blocks: 37 claims; 14 Supported, 12 Partially Supported, 4 Unsupported, 5 Contradicted, 2 Cannot Evaluate; 2 Critical, 7 Major, 14 Minor. The only change to a verdict, severity or confidence (B-07, section 5) was applied to the block, synthesis table and `claims.json`.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-05 | Agreement is meant qualitatively (lobe arrangement); the smaller strength is stated on p.9 | yes | none: Critical kept. The claim is used to validate the design and infer the qubit-plane gradient, and a lobe resemblance at 1/30 to 1/40 amplitude supports neither | — |
| E-04 | The measurement shows fabricated magnets with the expected pattern; MFM and SSM are planned (p.8) | yes | none: the abstract and conclusion still claim validation | — |
| A-05 | 30 is a rough estimate with a deliberately large detuning (p.3) | partly | kept Major: the 10-cluster unit and so the 120 count rest on it; wording about "can be exceeded" corrected | — |
| B-07 | Nuclei are separated by their hyperfine values, and real NMR drive rates are far below 1 MHz | no | severity lowered Major to Minor; confidence High to Medium | p.2 (fNMR depends on Ai) and p.3 (1 MHz is large against experimental Rabi rates): ESR shifts, which dominate the mechanism, stand; at the 3.5 to 18 kHz of C-007 a 0.1 MHz nuclear step is resolvable. The count of addressable qubits is carried by E-02 |
| C-04 | 222 nm is shown by Fig. 2c; Fig. 3 gives trends only | yes | none: Fig. 3 is the evidence for the optimization and nothing in the paper explains the factor | — |
| D-06 | The measurement, not the field, may be wrong | yes (block) | none: the paper's inference rests on the measurement either way | — |
| D-07 | Causes are offered only as "may be" (p.9) | yes | none: the explanation supports the continued claim of validation | — |
| D-08 | The limitation is stated (p.9) | yes | none: abstract and conclusion do not carry it | — |
| E-02 | Gate-induced Stark shifts, idling colliding qubits and auxiliary clusters (p.4, p.6, conclusion) | yes (A-07, E-02) | none: no array-level estimate of what they recover | — |
| E-03 | One antenna already drives a donor processor [C-007] | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Same-column clusters said to have the same, or zero, relative shift | "nearly the same", with calculated values | group_B, group_C, group_E, synthesis, methods | B-07, C-02, E-02 | no |
| 2 | Nuclear shifts presented as too weak without regard to NMR drive rates | NMR rates added from C-007; B-07 re-rated | group_B, group_E, synthesis, citations | B-07, E-02 | no (severity Minor) |
| 3 | Mixed floor and full-profile numbers for nuclear and electron spans | both given as ranges | group_B | B-07 | no |
| 4 | Paper said to state that 30 "can be exceeded" | paper says "readily achievable"; exceedance is the reviewer's inference from Eq. (3) | group_A, synthesis | A-05 | no |
| 5 | Unit-to-unit shift given only as the floor | average of about 950 MHz added | group_E, synthesis | E-02 | no |
| 6 | Sources in D-03 and E-06 without table entries | opened abstracts, added C-019 to C-022 | group_D, group_E, citations, synthesis | D-03, E-06 | no |
| 7 | Qubit-plane gradient estimate lacked its assumption | uniform scaling stated | synthesis | D-06 | no |
| 8 | Amplitude ratios rounded inconsistently | 35, 29, 41 | group_D, methods | D-05 | no |

Final sweep: no source is marked as an error; a search of the phase files found no remaining use of the corrected wording.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-004 (B-04: the 258 to 1050 MHz range for 3P total hyperfine coupling, which also sets the 654 MHz and 0.45 mT/nm design values; marked unverified in the block and in section 6 of the synthesis). The supplement of C-003 was not read (A-04).
