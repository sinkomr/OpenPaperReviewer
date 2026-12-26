# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | Montoya et al. 2017 | abstract | error | other (quotation had added hyphens) | patched in place with the verbatim wording; status corrected; statement unchanged |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-008, C-009, C-010 (9 sources). Record lookup (`verify_citations.py`): 10 of 10 match; the C-001 title differs only by HTML subscript markup in the registry record. Quotations of C-001 to C-005 were matched against the arXiv or publisher text; C-006 and C-008 to C-010 against the recorded URL. [26] (C-001) was read as arXiv v1; the published version was not opened.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-01, F-02, I-3: one-cell R at Keff 57, D = 0 | 38 nm | 37.8 nm | embedded image of Fig. 7(a), pixel colour matched to the colour bar (33-94 nm) | yes |
| E-01: one-cell w there | 6.7 nm | 6.67 nm | same, Fig. 7(b) (5.17-9.06 nm) | yes |
| E-01: one-cell R at D = 0.55 | 62 nm | 63.0 nm | same | corrected to 63 |
| E-01: differences | 40 % and 13 % | 41 % and 12 % | (64.5-37.8)/64.5; (71.8-63.0)/71.8 | 13 % corrected to 12 % |
| F-02: w ratio | 5 to 10 | 5.5 to 9.7 | 50/9.06; 50/5.17 | yes |
| F-02: map R at Keff 25, D 0.25-0.35 | 58-60 nm | 57.3-60.6 nm (Keff 24) | Fig. 7(a) | corrected to 57-61 |
| F-02: ten-layer R, w; [26] R, w | ≥64.5; 5-9; 35/42, 50 | same | Figs. 4(d, e), 5(b), 7; [26] text | yes |
| E-04: D where γ reaches π | 0.5-0.57 | 0.55-0.59 | embedded image of Fig. 7(c) | corrected |
| E-04: Class 4 upper edge at Keff 73, 89 | 0.65-0.75 | 0.65, 0.73 | embedded image of Fig. 6(a) | yes |
| B-01, synthesis: E_FM estimate | within 0.3 % | +0.39 % | Nz = 0.881; µ0Ms²/2·Nz·V - Ms·B·V = 2.572e-15 J against 2.562445e-15 J | corrected to 0.4 % |
| B-05 | about 2800 kT | 2803 | 3.483e-18 J / (k·90 K) | yes |
| A-05 | 7.36 nm | 7.36 nm | sqrt(2A/µ0Ms²) | yes |
| C-04 | 10.2 and 5.9 nm | same | high-resolution crop of Fig. 4(e) | yes |
| C-06 | γ(22.5) ≈ 0.44π, mx(x>0) ≈ -0.19 | same | Fig. 4(a, f) crop; -cos(0.44π) = -0.19, plotted +0.19 | yes |

## 3. Quotations

All 39 claim texts were compared with `paper_raw.txt` (`build_claims.py --paper`): 28 exact, 3 as words only (A-05, E-06, E-07), 8 not found by the script (A-03, C-04, C-06, D-02, E-01, E-04, E-05, G-03). The 8 were matched by letters only: six are complete runs and differ only in line breaks or symbols; A-03 and E-04 are split by a footnote or page break. None was found to be reworded or mislocated. The numbers in the three words-only claims were checked by hand against the text and agree.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks with `build_claims.py --write` after the corrections; the synthesis table was edited to match. Group E and G summary counts were updated.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| F-02 (Critical) | Only the radius is compared; the paper says the result is not unique and the reduced lengths are approximate; the measured w is deconvolved | partly: w and model mismatch addressed; non-uniqueness does not answer either | kept, Contradicted, Critical: the paper's own ten-layer result at Keff 57 excludes what the map admits there, and no point reproduces the measured profile | — |
| B-01 | Two seeds give two persisting states with distinct Q | yes: mesh and stability untested | kept | — |
| B-06 | The sentence before adds persistence under minimization | yes | kept: ordering adds nothing on local stability, and Sec. IV calls the states local minima | — |
| E-01 | Sec. II B calls the lengths approximate and the model reduced | yes | kept: 41 % in R at D = 0 exceeds what "approximate" covers | — |
| E-02 | The claim already says "reduced" and the R and γ trends agree with the ten-layer D sweep | yes | kept: headline claim, blocked by E-01, stands only in narrower form | — |
| E-04 (was Contradicted, Major) | Class boundaries are stated to be clustering-dependent; the physical result rests on the fitted γ | no | verdict lowered to Partially Supported, severity to Minor | Sec. III D, p. 8 ("should not be interpreted as sharp physical phase boundaries"), Sec. III E, Fig. 7(c, d): the continuous Bloch-to-Néel result does not use the labels |
| G-06 (was Partially Supported, Major) | The abstract proposes a testable route, not a demonstrated measurement; the simulations are offered as a reference | partly | verdict raised to Supported, severity none; noise and 65 nm blur kept as a Minor note | Abstract ("offer an experimentally testable route"), Sec. III G ("reference for further experiments"): signatures differ by symmetry, and the mismatch with measured textures is counted once, under F-02 |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-04 rated above what the paper's caveat allows | Partially Supported, Minor; finding I-4 moved to minor points | group_E, synthesis, claims.json | E-04 | yes |
| 2 | G-06 charged a proposal with a missing feasibility study and repeated F-02 | Supported; finding I-5 moved to minor points; headline assessment "established" | group_G, ref_26, synthesis, claims.json | G-06 | yes |
| 3 | E-01 one-cell R and percentage | 63 nm, 12 % | group_E | E-01 | no |
| 4 | F-02 map radius range | 57-61 nm | group_F | F-02 | no |
| 5 | Helicity saturation D | 0.55-0.59 | group_E, extraction | E-04 | no |
| 6 | Energy check precision | 0.4 % | synthesis | B-01 | no |
| 7 | Unsourced background and Ref. [25] remark read as checked | marked as unchecked or rephrased | group_A, group_B | A-01, B-01, B-03 | no |
| 8 | C-007 quotation | verbatim wording | citations.json | C-02 | no |
| 9 | Citation verification "partial" although every source the review relies on was opened | "all"; limits line reworded | synthesis, run.json | — | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none among the review's sources. The paper's other background citations were not checked for content, and two general-background remarks (B-01, B-03) are labelled as having no opened source.
