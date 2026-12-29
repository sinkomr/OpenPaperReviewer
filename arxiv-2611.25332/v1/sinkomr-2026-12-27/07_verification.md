# Verification log

Done in a fresh context: yes (a separate agent with the phase files, not the reasoning that produced them)
Web access: yes

## 1. Sources

Records looked up with `verify_citations.py` (13 entries). Quotations matched mechanically against the local text of the 12 sources held in full; C-002 matched by eye against the abstract fetched again from OpenAlex.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Hashisaka et al., PRB 88, 235409 | full text | error | unsupported | corrected: 2 sin(ωτ/2) marked as the reviewer's derivation; lumped and breakdown statements now said to be written for coupling between two channels |
| C-009 | Kamiyama et al., APL 122, 202103 | full text | valid after identifier change | — | preprint id (year mismatch against the published reference) replaced by doi:10.1063/5.0138332 |

Valid: C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-011, C-012, C-013 (12 sources).

Refs 1–7 and 21 of the paper appear in the triage and limits only; no statement of the review rests on them.

## 2. Numbers

Figure values were re-extracted with the reviewer's scripts and compared with the rendered Figs. 2 and 3; marker statistics for Fig. 3(c), (e) were computed with a separate selection of the marker paths.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-01 | A 0.96 ± 0.15, C_g 658 ± 108 fF | 0.964 ± 0.152, 658 ± 108 | 10 markers, population s.d. | yes |
| D-05 | A C_g 55.8 ± 5.9 fF | 55.8 ± 5.9 | 10 markers | yes |
| D-02 | 732 fF | 732 | 12.4·8.854e-12·1e-9/1.5e-7 | yes |
| D-02, I-3 | velocity about 2 km/s | 2.4 (2.1) | 20 µm / (658 (732) fF × 12.9 kΩ) | yes |
| C-04, I-1 | Aωτ 123 %, 289 %; measured 83 %, 105 % | 123, 289; 82.9, 105.5 | A 1.13, τ 8.67 ns | yes |
| C-04 | screening 0.83, 0.69, 0.63, 0.60 vs 0.88, 0.68, 0.52, 0.36 | same | Fig. 2(a) ratio; 1/√(1+(ωτ)²) | yes |
| C-04, I-1 | C_g 1160 vs 670 fF; A 0.64 vs 1.12 | 1163, 668; 0.644, 1.124 | refit 2–47 MHz | yes; product 749 vs 751 fF, now stated |
| C-06, I-2 | ωτ 2.7; r.m.s. 0.014 vs 0.045 | 2.67; 0.0137, 0.0454 | refit of Fig. 3(b), 2 T | yes |
| B-07, I-5 | 0.56, −0.44 | 0.562, −0.438 | e^(−5/8.67), minus 1 | yes |
| D-06 | 58.1 fF, ratio 11 | 58.1, 11.3 | 55.8/0.96; 658/58.1 | yes |
| D-02, E-02 (added here) | A C_g 630–760 fF at 0.5–4 T; 330, 450 at 5, 4.5 T; mean 634 | — | product of Fig. 3(c) markers | new |
| E-02 (added here) | 15 fF for a 1 µm strip | 14.6 | 12.4 ε0·20 µm·1 µm/150 nm | new |
| B-01 | 0.56 % at 0.3 MHz; 0.11–0.24 % at 50 MHz | 0.58–0.60; 0.11–0.23 | Fig. 2(a) curves | no, corrected |
| C-01 | (0.114/0.555)^(−0.107) = 1.19 | input is 0.583; result 1.19 | Fig. 2(a) at −0.1 V | input corrected |
| Methods, topic 3 | A and C_g move in opposite directions | correlation −0.02 | Fig. 3(c) markers | no, corrected |

## 3. Quotations

All 29 claim texts were matched against the paper text: 25 exact, 1 as words only (C-06, an equation), 3 not found (A-05, B-07, C-01). The three were compared by hand: they differ only by line-break hyphenation and a typeset fraction.

## 4. Consistency

`claims.json` was built from the registry and the blocks. The synthesis table was updated for C-06, D-06 and E-02; group counts were updated for groups C and E.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-07 | "Proportional" means pulse-like rather than derivative-like | yes, B-07 narrower reading | none | — |
| C-04 | Both routes are screened by the same gate, and the ratio fits Eq. (4) | yes; ref 20's matrix added as support | none | — |
| C-06 | The single pole is the known lumped form and fits far better than the distributed one | partly: a narrower statement was already given | verdict lowered from Unsupported to Partially Supported; Major kept | Fig. 3(b), (d): the form describes the ratio, so it holds as an empirical description, not as a derivation |
| D-02 | The low-frequency slope fixes a large A C_g without using the saturation; with A near 1 it is near 732 fF | no | answered in part: C_g and A still depend on the normalisation; reply and evidence added; Partially Supported, Major kept | — |
| D-06 | A compares wiring of the two routes and was 0.96; it would need to be 0.09 to remove the difference | no | severity lowered from Major to Minor; confidence High to Medium; removed from main problems and from blocked-by of E-03, E-05 | p. 3 (equal wiring, A as the route efficiency, A = 0.96 ± 0.15) and p. 4 (assumption stated): the conclusion of different capacitances stands with that caveat |
| E-02 | The measured coupling is far larger than any narrow edge strip could give | no | verdict lowered from Unsupported to Partially Supported; Major kept; blocked-by D-02 removed | Fig. 3(a), (c): a large coupling is shown; uniform whole-area coupling is not |
| E-03 | The change of time constant explains the change qualitatively | yes | blocked-by D-06 removed | — |
| E-05 | One circuit does describe both biases | yes, narrower form given | blocked-by D-06 removed | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Distributed-gate formula attributed to ref 20 | Marked as derivation; scope of ref 20 statements given | group_C, 06, citations | C-04, C-06 | no |
| 2 | C-06 Unsupported although a narrower form was stated | Partially Supported | group_C, 06, claims | C-06 | yes |
| 3 | E-02 ignored the low-frequency coupling | Partially Supported; text revised | group_E, 06, claims | E-02 | yes |
| 4 | D-02 did not answer the slope argument | Added reply; removed "coincidence" as an alternative | group_D, 05, 06 | D-02 | no |
| 5 | D-06 severity above what the stated assumption warrants | Minor, Medium confidence; I-4 moved to minor points, I-5 renumbered I-4 | group_D, group_E, 06, claims | D-06, E-03, E-05 | severity only |
| 6 | B-01 and C-01 figure values | Corrected | group_B, group_C | B-01, C-01 | no |
| 7 | Wrong statement on field-to-field anticorrelation | Corrected | 05 | D-01 | no |
| 8 | C-009 identifier was the preprint's | Published DOI | citations | A-01 | no |
| 9 | Verification line said partial although every source relied on was opened | all | 06, run.json | — | no |

Section 2 and 5 above use the finding numbers of the draft (I-5 is now I-4). Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error for the statement that was wrong.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-002 was read as an abstract only and the other sources as arXiv copies, as the limits section says.
