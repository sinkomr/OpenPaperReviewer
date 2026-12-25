# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Xie et al. 2026 | metadata | could not open | — | kept unverified; D-06 rests on C-004 |
| C-012 | Williams & Carter, textbook | none | could not open | — | kept unverified; used only as a standard-practice benchmark (checklist, methods, C-03) |

Valid: C-001, C-002, C-003, C-004, C-005, C-007, C-008, C-009, C-010, C-013, C-014 (11 sources). Records: verify_citations.py gives 12 matches and 1 entry with no identifier. C-004 full text was reopened and abstracts were re-read from the registry record for the others. Phase 4 had quoted C-004 without the 1.92 J m⁻² value that D-06 needs; the full text has it, and the quotation was extended. C-013's quotation was replaced with one that speaks to miscut direction. Paper reference 15, left unchecked in Phase 1, was looked up and matches.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-01, synthesis | S5 map about ±48 mm (96 mm) | about ±50 mm (100 mm) | 10.1 px/mm from the axis ticks; map spans 1009 px | no, corrected |
| D-01 | wafer about 52 mm in Fig. 1 | 52 mm | 690 px / (133 px per 10 mm) | yes |
| D-02, I-2 | orientation change at most about 0.02° | about 0.02° | steepest bands 2-3 µm over 15-20 mm = 1-2e-4 rad = 0.006-0.011°, times 2 | yes; working rewritten (heights had been given as 2-2.5 µm) |
| C-04 | (1n1) angles 33.0°, 18.0°, 12.2°; widths 262, 523, 786 nm | 33.0°, 18.0°, 12.2°; 261, 523, 784 nm | atan(0.2139 / (n/3.04)); 170/tan θ | yes |
| C-04 | choice of n = 2 holds for t to about ±25% | t between about 145 and 250 nm | nearest of 118, 177, 354 nm required by n = 3, 2, 1 for 545 nm | no, corrected |
| C-05 | 17.3° and 72.7° | 17.3°, 72.7° | atan(170/545), atan(545/170) | yes |
| C-08 | defects leave the image about 8-9 µm deep | about 7 µm (P4), 9 µm (P5) | 332 and 452 px against the 100 px 2 µm bar of Fig. 6 | no, corrected |
| B-02 | circle of 1.4 mm | 1.4 mm | 275 px / (98 px per 500 µm) | yes |
| B-03 | grooves tens of µm apart or less | of order 100 µm | spacing in Fig. 5e against its bar | no, corrected |
| B-01 | Bragg angle 24.1° | 24.07° | asin(0.124 / (2 × 0.152)) | yes |

## 3. Quotations

All 32 claim texts were matched against the paper's text: 23 exact, 9 as words only (A-02, A-07, C-01, C-04, C-08, D-02, D-05, D-06, D-07), none missing. The 9 were read against the layout text; they differ through the extraction of overbarred indices. The overbarred plane had been written "(1-02)" in claim texts and blocks; it is now "(-102)" throughout.

## 4. Consistency

claims.json was rebuilt from the registry and blocks; the synthesis table was updated to match (A-08 severity, C-02 verdict and severity, D-01 confidence). No other difference.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-01 (Critical) | Axis labels are a scaling slip; Sec. III.D ties the red region by the secondary flat to the GSD side; miscut follows slope, so left and right edges need not behave alike | partly | answered in the block; verdict and severity kept; confidence High to Medium, since an expert could allow a narrow visual coincidence and rate it Partially Supported / Major | — (flats are not placed on Fig. 1, no crystal directions, slope argument not made) |
| A-08 (Major) | The abstract, Sec. III.D and Sec. IV state the intended mechanism; the Sec. I sentence is a slip | yes | severity lowered to Minor | Sec. III.D, p. 20 and Sec. IV, p. 21: every conclusion stands once the Sec. I sentence is corrected |
| B-02 | A null result limited to XRT resolution and sensitivity is stated as such (Sec. III.B, Sec. IV) | yes: registration, initiation ends and chance overlap are not covered by that caveat, and D-03 builds on the null | none | — |
| B-03 | Sec. III.B says many lines exist but none corresponds one to one | now stated in the block | none (restates B-02; does not reconcile the sentence with Fig. 5d) | — |
| B-04 | Sec. III.B says internal defects are not excluded | yes: that caveat does not address seeding | none | — |
| C-02 (Major) | The controls were imaged at zone axis, as Fig. 6d-f, where the terminal defects are visible | no, the review had said the conditions differed | verdict raised to Supported; two-beam imaging kept as a strengthening note | Fig. 6d-f and Fig. S4c,f; Sec. III.C, p. 16: the claim is only that none was observed |
| C-04 | t = 170 nm is stated, trace agrees, fringe order fixes top and bottom, DF shown in Fig. 7b | partly | answered in the block; kept | — (thickness measurement and BF/DF analysis not given) |
| C-08 | P6 ends inside the image; "no evidence of propagation" is literally true | yes: a plane inclined to the foil also leaves the lamella, and P4/P5 lower ends are unseen | none | — |
| D-02 | The claim is hedged with "may" | yes: narrower hypothesis stated | none | — |
| D-03 | Hedged with "considered"; rests on ref. 34 precedent | yes | none | — |
| D-04 | Terminal-only location supports coalescence | yes; text updated for C-02 | none | — |
| D-11 | Hedged with "may therefore provide a route" | yes: no intervention, and its curvature premise is D-01 | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Controls described as not imaged under matching conditions | Same zone-axis conditions as Fig. 6 | group_C, group_D, 05, 06 | C-02, D-04 | C-02 Partially Supported / Major to Supported |
| 2 | A-08 rated Major | Minor; moved to minor points | group_A, 06 | A-08 | severity only |
| 3 | D-01 confidence High; authors' reply not stated | Medium; reply added | group_D, 06 | D-01 | no |
| 4 | Map size ±48 mm | ±50 mm | 00, group_D, 06 | D-01 | no |
| 5 | Defect depth 8-9 µm | about 7 and 9 µm | 00, group_C, 06 | C-08 | no |
| 6 | Slope working, thickness tolerance, groove spacing | Recomputed (section 2) | group_B, group_C, group_D, 06 | B-03, C-04, D-02 | no |
| 7 | C-04 implied no BF/DF data were shown | DF is shown (Fig. 7b); comparison not set out | group_C | C-04 | no |
| 8 | "smaller pits" in ref. 33 are etch pits | wording fixed | group_D | D-09 | no |
| 9 | Unverified growth temperature in a reference note | removed | ref_43 | D-05 | no |
| 10 | Quotations for C-004, C-013; C-006 attribution wording; reference 15 status; overbar notation | updated | citations.json, ref_46, 01, 02, group files, 06 | D-06 | no |

Final sweep: no source is marked as an error, and a search of the phase files found none of the superseded values in use outside this log.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them:
- C-006 (Xie et al.): the attribution of the surface energies to ref. 53 alone (D-06); the values themselves are in C-004.
- C-012 (Williams & Carter): the standard-practice expectations for g·R, fringe symmetry and habit-plane determination (checklist P-15, P-16; methods Topic 3). No Critical or Contradicted verdict rests on it.
