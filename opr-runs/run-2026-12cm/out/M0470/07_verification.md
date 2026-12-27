# Verification log

Done in a fresh context: yes
Web access: yes

Sources were checked against the copies downloaded for this run; records were looked up with `verify_citations.py`.

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-003 | Dhital et al., EPL 151, 26002 (preprint) | full_text | error in what the review said of it | unsupported | The review said the paper's 11-28% range appears in the Letter. The preprint states no percentage for Drude. Sentence removed from C-03, card [52] changed to "Supports in part". The published version was not opened and may differ; the source is otherwise kept. |

Valid: C-001, C-002, C-004, C-005, C-006, C-007, C-008 (7 sources). Record lookup: 7 matches, 1 mismatch (C-004: arXiv year 2014 against the journal year 2015; same work, not an error).

## 2. Numbers

Recomputed with a separate quadrature of Eq. (5) on the 150 rows digitized from the figures. The digitization was not redone; Re and Im (Figs. 6, 7) reproduce the magnitudes (Fig. 4) to 0.01%, and Fig. 4(a) was viewed for the largest deviation.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1, D-03 | 1.7 deg rms; -5.0 to +0.9 deg | 1.69; -5.00 to +0.91 | arg(data) + arg(theory) | yes |
| D-03 | published gap 294-336 deg | 294.0-335.7 | (arg theory mod 360) - data | yes |
| I-1 | x = h = 42 mm pairs | 32.4/33.6, 29.4/30.1, 26.5/26.3, 23.8/23.8, 17.7/17.8 | as above | yes |
| I-1 passivity | "Im B_x negative for any smooth passive response" | not a general result: J1(kx) changes sign at kx = 3.8 | with 0 <= Im R_s <= 1, positive part at most 3.0 nT (x = h = 42), 21 nT (x = 62, h = 42) | reworded |
| I-4, C-03 | 8.9% to 41% | 8.91 to 41.32; 134 of 150 within 11-28% | Eq. (28) | yes; count added |
| C-04 | 6.5-38% | 6.51-38.32; 148 of 150 within 6.5-26.5% | Eq. (29) | yes; count added |
| I-3 | 10-37 nT; factor 0.86, 4.3% rms | 9.99-37.15; 0.863, 4.34% | theory minus data; least squares on ratio | yes |
| I-3 | height offset alone fits less well | 5.2% rms (dh 2.5 mm, dx -2 mm), also on a wider grid | grid search | yes |
| B-05 | subtracted emf gives 192.2 nT at 12 Hz | 191.8 | 360 nV / (2 pi 12 x 0.02490) | no; corrected |
| B-05 | unsubtracted values 203.0, 225.9, 241.7, 277.8 nT | same | as above | yes |
| D-04 | Im difference 11-59% | 10.6-59.1 | sizes of Im | yes |
| D-05 | theory size falls with x as the data do | not at h = 62 mm (rises 33 to 36 nT at 12 Hz) | all 25 (f, h) sets | no; corrected |
| B-08 | plate size 0.35-1.3%, at most 0.11 deg | same | sheet model rerun | yes |
| E-01 | 41-117% | 41.4-117.3 | image field against data | yes |
| F-02, F-06 | force measurements at 1e14 rad/s and above | the paper's ck/omega 1e2-1e4 at k of order 1/(500 nm) gives about 1e10-1e13 rad/s | omega = ck/(ck/omega) | no; corrected |

Sign convention: Eqs. (13)-(22) give an emf time dependence exp(-i omega t + i phi), so the signal leads the reference by -phi; subtracting the no-plate reading leaves -phi. This agrees with the review. C-006 Eq. (7) gives signal minus reference phase.

## 3. Quotations

All 31 claim texts were matched against the paper text (31 exact). F-04, F-06 and D-05 were lengthened to include words that change their scope, then matched again. Source quotations: all found in the downloaded texts, C-004 by eye because of two-column interleaving. Other quoted fragments in the blocks were not separately matched.

## 4. Consistency

`claims.json` was built from the registry and blocks. D-05 severity was changed in its block and the synthesis together. No other difference found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-03 | The lock-in sign was tested with RC and RL circuits (Sec. IV) | yes (B-04): the test does not map lead-positive readings onto exp(-i omega t) | none | — |
| D-04 | Passivity does not fix the sign of Im B_x, because J1 oscillates | no | answered with a kernel bound; wording narrowed | — |
| F-01 | Magnitudes alone exclude Drude, and phase residuals exceed the errors | partly | answered: neither has a control against the apparatus | — |
| F-02 | Sec. VII says the regimes differ and argues by analogy | yes, in substance; frequency figure was wrong | figure corrected | — |
| B-01 | Sec. III states that the two calibrations agree | yes | none | — |
| B-09 | Error bars are given on every point and two calibrations agree | yes | none | — |
| C-02 | Deficits far exceed the errors | yes: the errors lack an end-to-end scale check | none | — |
| C-03 | Most points are inside the range and all deviate | no | count added; stays Major under the headline rule (only a restated range stands) | — |
| D-02 | Theory trends are as printed | yes | none | — |
| D-05 | At h = 62 mm theory does rise with x while the data do not | no | severity lowered Major to Minor; text corrected | Sec. VIII (Conclusions) states the phase and sign disagreement without the separation trend; after correction (Fig. 7, h = 62 mm) only a few nT of difference in this side comparison of Sec. VI changes, and no conclusion moves |
| F-04 | The cited work states no simple condition for evanescent waves | yes | quote lengthened to include "passivity" and "phase" | — |
| F-05 | Sec. VIII only says graphene "suggests" a nonlocal form | yes, judged as a proposal without support from the data | none | — |
| F-06 | The paper limits the statement to the Casimir frequency domain | no: that qualifier was cut from the quote | quote completed; verdict unchanged, since nothing was measured in that domain | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Passivity argument overstated (ignored the sign changes of J1; "plate would have to deliver energy" without exception) | Condition and bound stated | group_D, synthesis | D-03, D-04 | no |
| 2 | Casimir frequencies given as 1e14 rad/s and above | About 1e10-1e13 rad/s | group_F, synthesis | F-02, F-06 | no |
| 3 | D-05: theory said to fall with separation everywhere | Holds at small h only; "for all values of fd and h" added to the quote | registry, group_D, synthesis | D-05 | severity Major to Minor |
| 4 | Range said to appear in the Letter | Removed | group_C, ref_52, synthesis, citations | C-03 | no |
| 5 | 192.2 nT | 191.8 nT | group_B | B-05 | no |
| 6 | C-03, C-04 did not say how few points fall outside | Counts added | group_C, synthesis | C-03, C-04 | no |
| 7 | Claim quotes cut short | Lengthened | registry, group_F | F-04, F-06 | no |
| 8 | Phase residuals omitted from I-2 | Added | group_F, synthesis | F-01 | no |
| 9 | "Sec. VI" for the Eq. (30) slip | Sec. VII | synthesis | — | no |

Final sweep: after corrections, a search of the phase files found no remaining use of the withdrawn statement about C-003.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none among the outside sources the review cites. All journal sources were read as preprints. Two inputs are not sourced: the Fermi velocity used in F-05 (textbook value) and the SR830 sign convention (inferred from C-006 and standard practice).
