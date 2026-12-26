# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source has the result error or could not open. No citations table existed before this phase; it was built from the reference files and a search of the phase files.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| (none) | | | | | |

Valid: C-001 to C-009 (9 sources). Record lookup: 9 of 9 match (the year was added to the reference text of C-008). C-009 was "metadata only" before; its abstract was read here (OpenAlex record), so it is now confirmed at abstract level. The abstract adds that peaks round into a random-field domain state above x = 0.016. The paper's ref. [18] article number (12751, printed as 2045) matches the record.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-01, I-1: Fig. 1d slopes (10^15 m^-2 V^-1) | 1.6, 1.25, 1.5, 2.8 | 1.8, 1.2, 1.5, 2.85 | 60–100 V on an 800 dpi render, e.g. x = 0: (5.63 − 4.92)e17 / 40 | x = 0 no; corrected |
| B-05, I-4: kF·l, x = 0.03 | 0.13, 0.9, 2 | 0.12, 0.91, 2.0 | (h/e) n µ, (0.37, 0.76, 1.53)e17 m^-2 × (8, 29, 32)e-4 m²/Vs | yes |
| B-05, I-4: sheet conductance at 60 V | 0.06 G0, below the correction | 0.38 G0 | neµ = 4.7 µS; G0 = e²/πh = 12.3 µS as the paper defines it | **no**; corrected |
| B-05: kF·l, x = 0 and 0.02 | 11–25; 4–5 | 11–25; 3.7–5.4 | same formula | yes |
| C-04: arrow ratios | 28, 96, 65% | same | (3.2 − 2.5)/2.5 etc. | yes |
| C-05, I-3: coefficients of variation | 38%, 19% | 38%, 19% | sample SD/mean of (4.35, 4.15, 3.7, 1.5) and (4.6, 4.3, 4.15, 2.9) | yes |
| C-05: density factors | 2.9, 1.6 | 2.9, 1.6 | 4.35/1.5; 4.6/2.9 | yes |
| C-06: factor in Fig. 3c | 2–3.5 | 2.4–3.3 | 3.03/1.27; 2.82/0.85 | yes |
| B-06: BSO for 1.3 and 3 meV nm | 0.19, 1.0 T | 0.19, 1.0 T | BSO = 2α²m²/(eħ³), m = 0.7 me | yes |
| E-01 (Khalsa, Table I) | about thirty | 32 | 0.045/0.0014 | yes |

Images re-viewed: Fig. 1b and inset of C-001; Figs. 1d, 2, 3 and 4 of the paper; Eq. (B1); Eq. (1) of C-006. The selection of points in Fig. 3c is confirmed on the figure. The ε' values read from Fig. 1b of C-001 near 7 K (1.9 and 2.0 × 10^4) hold, but the reading left out two things on the same figure (row 1 of the table in section 6).

## 3. Quotations

All 32 claim texts were matched mechanically against a plain text extraction: 27 exact, 3 as words only (A-05, B-07, C-03; symbols), 2 not found (B-05, C-01). Both are Major or context claims whose text is split by a column or figure break; both were read on the page and are verbatim. The source quotations in the citations table were located in the source texts or the abstract record.

## 4. Consistency

The registry used unbolded field labels and "Claim" for "Text (verbatim)", so the claim builder read no headline flags or claim texts; the labels were fixed. After the build, verdict, severity and confidence agree between the blocks, `claims.json` and Appendix A.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-05 (Critical) | Ca crystals are more polarizable: C-001 shows larger ε' around 10–50 K and larger P(E) response at 5 K; αR is larger in Ca samples and theory links the two | partly; P(E) loops were omitted | answered with evidence; stays Critical: susceptibility is measured in none of the samples, nothing covers x = 0.02 or 0.03, and Ca content co-varies with ferroelectric order, density, disorder and (x = 0) preparation. No narrower form that keeps susceptibility as the cause is supported | — |
| E-06 (Critical) | The conclusion says only "a key materials parameter" | no | answered in the block; stays Critical: the softer form also rests on E-05 | — |
| E-07 (Critical) | The conclusion calls it a "complementary strategy" | yes, in substance | stays Critical: depends on E-05 | — |
| E-04 (Critical) | A room-temperature null does count against static interface distortion as the cause | partly | stays Critical (it does not show a dielectric cause); confidence High to Medium, since experts may weigh the elimination argument differently | — |
| A-01 (Major) | Ca-induced polarizability is established literature | partly | answered with evidence; unchanged | — |
| B-05 (Major) | Fits are smooth and good, also for x = 0.03 | yes | unchanged; number corrected; kF·l stays 0.1–2 | — |
| B-06, B-07 (Major) | Standard DP analysis; scaling shown in the SM | yes | unchanged; the SM is not available | — |
| C-02 (Major) | Fitted values are visibly flat | yes | unchanged | — |
| C-05 (Major) | The caption states that a fixed n was not possible and gives the 40% and 19% spread; "range" is loose wording for "closest points" | partly | unchanged: the choice of points sets the size of a headline effect | — |
| C-06 (Major) | Higher x is higher wherever densities overlap | yes | unchanged | — |
| D-04 (Major) | p. 4 and the conclusion say room temperature; two samples are named | yes | unchanged: the abstract omits the condition and uses the result for the 5 K mechanism; no x = 0 reference or quantification | — |
| E-03 (Major) | p. 4 says low-temperature distortions may contribute | yes | unchanged (the conclusion goes on to name the dielectric response); wording corrected | — |
| E-01 (Major) | The paper names both channels, displacements first, and the source does suggest what is attributed | no | severity Major to Minor: a wording correction, no conclusion depends on "first-principles" | p. 1, "This predicted enhancement stems from two main effects: polar lattice displacements and the polarization of atomic orbitals"; p. 4 allows low-temperature displacements |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-001 was reported as giving no support at low temperature; its 5 K P(E) loops and the x = 0.0022 ε' were left out | Stated as mixed evidence | group_A, group_E, synthesis, ref_19 | A-01, E-05 | no |
| 2 | Conductance at 60 V used G0 = 2e²/h, giving "correction larger than conductance" | 0.38 G0; correction about 40% | group_B, synthesis | B-05 | no |
| 3 | Fig. 1d slopes, x = 0 | 1.8 (others re-read) | group_A, synthesis | A-01 | no |
| 4 | "The conclusion drops the room-temperature condition" (it states it) | Reworded | group_E, synthesis | E-03 | no |
| 5 | E-01 severity | Minor; removed from issue I-2, listed in section 4 | group_E, synthesis | E-01 | severity |
| 6 | E-04 confidence | Medium | group_E, synthesis | E-04 | confidence |
| 7 | C-009 unverified | Abstract read; confirmed | ref_15, synthesis, citations | A-01 | no |
| 8 | Reference files named claim verdicts where a citation id belonged | Citation ids filled in | 04_references | — | no |
| 9 | Added: at 100 V the x = 0.01 maximum exceeds every x = 0.02 value | — | group_C | C-05 | no |
| 10 | Registry field labels | Template labels | registry | all | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Published versions of most sources were not opened (preprints read), and C-009 was read as an abstract only.
