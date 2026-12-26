# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was in error or could not be opened.

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007 (7 sources). Quotations of C-001 to C-005 and C-007 match the downloaded text mechanically; the C-006 abstract was fetched again. Records: verify_citations.py matched C-001, C-002, C-004, C-005, C-007; C-003 flagged only a missing year (added); C-006 DOI lookup returned HTTP 429, its arXiv record was found (arXiv:1807.01033). C-002, C-003 were read in the relevant sections, not cover to cover.

Outside sources named without a citation id (Refs. [11], [23]-[25]) are not relied on; C-06 and C-07 were reworded to say so.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-02 | D_Q ≈ 29 | 28.6 | 26/0.91 | yes |
| A-04, A-05 | 30 % below; 2.8e6 at 200 nm | 30 %; about 2.8e6 | 0.91/1.3 = 0.70; Ref. [9] Fig. 3c inset, rendered | yes |
| A-05 | S/V differs 20 %, expected 1.6e6 | 0.0240 vs 0.0192 nm^-1; 1.62e6 | 2(1/h+1/w) | yes |
| A-07 | 370 MPa | 369 MPa | 3515 × (2 × 200e-6 × 810e3)² | yes |
| B-02 | 8 % and 3 % | 7.7 % and 3.2 % | 2ℓ/L | yes |
| B-05, C-04 | band factor 2.7; unscaled band above centre data | 2.7-2.8; yes | paper Fig. 3b, rendered at 300 dpi | yes |
| B-06 | s = 0.479, 0.440, 0.367 | same | own Monte Carlo of SI E, \|M\|² = h²(Ex²+Ey²) | yes, but the reading "not reproduced" did not hold (see 6) |
| C-02, C-03 | clamp/centre 5-13; rise 3-3.5 | 5-13; 2.9-3.8 | Fig. 3b values | yes |
| C-05 | D_ε 18 at 320 MPa | 17.7 | L/πℓ | yes |
| D-01 | C gain about 15 | 15-22 | 36 × 30/70; independent cantilever estimate 15 kHz against 754 kHz gives 36 × 30/50 = 22 | yes (range widened to 15-20 in synthesis) |
| D-02 | γ/2π 14 MHz; C 5 to 140 | 14.0 MHz; 5.4 to 144 with the same matrix element | own script | yes; static-strain mixing can raise C by up to about 2 |
| D-04 | n_th 1.0e5 | 1.03e5 | k_B T/hf | yes |
| D-06 | D_Q 105; 2.8e5; 8e3-3e4 | 105; 2.84e5; 8.1e3-2.8e4 | 4g²/γΓ_th | yes; 10 mK case (4e5) was missing |
| D-07 | 1e9 only a projection | confirmed; best device about 6e8 | text search of Ref. [9] | yes |

## 3. Quotations

All 34 claim texts compared by build_claims.py: 32 exact; D-02 and D-09 checked by hand (equation layout and a page break) and verbatim.

## 4. Consistency

No difference among blocks, synthesis table and claims.json before changes; all changes below were applied to each. Extraction listed A-04 as headline while the registry does not: note added in 00_extraction.md and in the synthesis limits.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-04 | The text claims only "no measurable" degradation; Q_int is of the order of unimplanted values | yes: no matched control, and the thickness series predicts higher | none | — |
| A-05 | Within the 10 % surface allowance the gap is about 20 % | partly | answered with evidence (22 % even then; 44 % with the correct ratio) | — |
| B-05 | SI H screened conventions against Ref. [10]'s data | no | answered (comparison not shown, no uncertainty); severity kept | — |
| B-06 | Δ_GS ≈ 60 GHz, as Ref. [18] states, gives 0.370 exactly | no | severity lowered Major to Minor | p. 3 and SI E cite Ref. [18], whose text gives Δ_GS ~60 GHz; even 0.43 leaves the reduced response standing |
| B-07 | p. 3 argues fewer geometric systematics | yes | none | — |
| B-08 | Predictions use measured linewidths, as SI I does | partly | severity lowered Major to Minor | SI I (p. 13), T2 = 1 ms from Ref. [27]: there C scales with g²; only the orbital phonon-limited case needs a caveat |
| C-03 | The baseline is the centre emitters | no | verdict changed to Supported | Fig. 3 caption and p. 4: tenfold "compared to those at the center"; C-02 establishes it |
| C-04 | Centre data do not depend on x0 and favour the lower value; band spread is stated | partly | severity lowered Major to Minor | SI H (p. 11) states what the band covers; the reduced susceptibility rests on Fig. 2b (B-04) and SI E, so it stands |
| D-01 | Cooperativity meant as C/n_th | yes | none | — |
| D-02 | γ_GS near 14 MHz is plausible in the model | yes (value never stated) | none | — |
| D-06 | Main text specifies 10 mK, where Ref. [9] Q_int gives over 1e5 | no | verdict Unsupported to Partially Supported; severity Major to Minor | p. 5: "operating the system at 10 mK"; with D_Q 30 and Q_int 5e7, C_q ≈ 4e5 |

Contradicted verdicts: A-05, A-07, A-08 and D-07 each meet the rubric (paper's own numbers for the first three; Ref. [9] opened for D-07). The A-05 margin is smallest (about 22 % against "within 20 %" on the most favourable reading).

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-06 presented 0.370 as not reproduced and omitted that Ref. [18] gives ~60 GHz | Block rewritten; severity lowered | group_B, ref_18, synthesis | B-06 | severity only |
| 2 | B-08 Major rested on a case the paper's estimates do not use | Severity Minor | group_B, synthesis | B-08 | severity only |
| 3 | C-03 objection was already answered by the caption | Supported | group_C, synthesis | C-03 | yes |
| 4 | C-04 Major | Minor | group_C, synthesis | C-04 | severity only |
| 5 | D-06 ignored the main text's 10 mK | Rewritten; issue I-4 removed | group_D, ref_9, synthesis | D-06 | yes |
| 6 | D-02 estimate omitted static-strain mixing | Caveat added | group_D, synthesis | D-02 | no |
| 7 | C-06, C-07 asserted literature from unopened sources | Reworded | group_C | C-06, C-07 | no |
| 8 | Verification line "partial" though every relied-on source was opened | Set to all | synthesis, run.json | — | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none.
