# Verification log

Done in a fresh context: yes
Web access: yes (some hosts blocked by the network policy)

## 1. Sources

List of errors and sources that could not be opened: none.

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-009, C-010, C-011 (9 sources). Record lookup: 7 matched; C-009 (Zenodo) has no record in the registry used and was opened directly (its files were re-analysed); C-011 has no DOI. C-001 was re-read as an abstract (OpenAlex), with its quotation verbatim; its full text stays unread (repository host blocked, as logged in Phase 4). Quotations of C-002, C-003, C-004 and C-006 were matched in the copies read in the run. C-005, C-010 and C-011 rest on the recorded quotations. The title of C-006 was given its subtitle.

## 2. Numbers

The scripts for the baseline, SuperRes comparisons, deposited metrics and patch overlap were run again. Further tests were run in this phase: a grey-threshold baseline, the input's own fine-texture correlation, gains grouped by patch-match strength, and the registration score of five low-score test pairs.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-05 test means (input, masked, SuperRes) | 0.176/0.496/0.540; 0.088/0.345/0.375; 0.510/0.688/0.740 | same | base.py, sr.py | yes |
| D-05 share of gain | 88, 90, 78 % | 87.9, 89.5, 77.7 % | (0.496−0.176)/(0.540−0.176); (0.345−0.088)/(0.375−0.088); (0.688−0.510)/(0.740−0.510) | yes |
| D-05 validation "matches SSIM" | matches | 0.415 against 0.425; SuperRes higher on 64 % of patches | sr.py | wording too strong |
| D-05 within silica | 0.19/0.20; 0.15/0.04 | 0.194/0.200; 0.150/0.039 | sr.py | yes |
| D-05 fine texture "added" | about 0.15 | SuperRes 0.154, input 0.147 (validation 0.133, 0.117) | same high-pass on both | no: the input has it too |
| D-02 IoU | 0.756→0.783; 0.705→0.714; 72.8 %; 49.6 % | same | csvstats.py | yes |
| D-02 dilation | 0.764; 0.706 | 0.7642; 0.7058 | base.py | yes |
| C-01 counts and filtered gains | 2489/102/56; +0.021; −0.001 | same; +0.0209; −0.0008 | file names, comparison.csv | yes |
| C-01 score meaning | registration score | mask correlation 0.58–0.61 for pairs named 0.60–0.62 | NCC of deposited masks | yes, approximately |
| C-02 matches above 0.99 and 0.95 | 29/23 %; 70/39 %; controls 0 above 0.975 | same | leak.py | yes |
| C-03 threshold and Fig. 7 | 21; epoch 15 about 0.716 | 21; 0.716 read from Fig. 7 (per-epoch threshold) | sweep 10–40 | yes |
| D-08 | maximum 98.25 % | 98.25 % | csvstats.py, Table 1 | yes |
| B-05 peaks (Hg, ET, uninformed, informed) | 425, 720, 670, 275 nm | 413, 694, 646, 268 nm | d = 10·10^((x−1628)/836) on a 600 dpi crop of p. 39 | within 5 %; restated |
| B-05 differences | +70, +58, −35 % | +68, +56, −35 % | 694/413, 646/413, 268/413 | restated |
| B-05 other measure | not quantified | informed about 590 nm, uninformed about 660 nm | plotted curve × d | added |

## 3. Quotations

All 23 claim texts were compared with the paper's text: 19 exact, 1 as words only (B-03; 587 and 722 nm checked), 3 found after ignoring hyphens and symbols (A-02, D-05, E-01). The quotations in B-05 and C-01 are verbatim. Registration scores in Figs. 6, S9 and S10 were checked on the pages.

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks. B-02 carried "Blocked by: B-01" although it fails on its own grounds; the line was removed (the dependency stays in the registry).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-05 | A dark background is part of the ET-like contrast claimed; the gains over the input are real | partly | answered with evidence; Major kept | — |
| D-02 | The paper says the gain varies with region (Sec. 2.3.2, Fig. S8); the conclusion claims only preserved morphology | partly | wording corrected; Major kept, as "substantial improvements" must still be narrowed | — |
| C-02 | Splitting by position is better than random, and no effect on the metrics is shown | partly | stratified gains added; Major kept | — |
| B-01 | Video 7 and registered slices show the oversegmentation | partly; videos unavailable | none; Major kept | — |
| B-02 | ET over-weights large pores, so it is no reference there (Supplementary Sec. 5) | yes | registered-slice argument added; Major kept | — |
| B-05 | "Agree" means the same broad range; widths differ for stated reasons | no | severity lowered to Minor | Secs. 2.2 and 3 rest the improvement on the ET reference and never use porosimetry, so every conclusion stands with the sentence corrected |
| C-01 | 0.70 is a misstatement; the data used start at 0.50 (Sec. 2.3.1) | partly | severity lowered to Minor | Sec. 2.3.1 states 0.50 to 0.97; the reported results include these pairs, and the test gain stays positive (+0.021) under the stricter rule |
| E-01 | The two-part strategy and the super-resolution are new; [2] is cited | yes | description of where [2] is cited corrected; Major kept | — |
| E-03 | "Supporting" is forward-looking; Sec. 3 states the HR-only and 2D limits | yes | none; Major kept, as the abstract carries no such limit | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | SuperRes said to add fine-texture correlation of about 0.15 | the input has the same; statement reversed | group_D, synthesis | D-05 | no |
| 2 | Masked input said to "match" SSIM on validation | "within 0.01" | group_D, synthesis | D-05 | no |
| 3 | Baseline mask's origin (ET-informed classifier) not clear; no untrained baseline | stated; threshold baseline added | group_D, synthesis, methods | D-05 | no |
| 4 | Conclusion said to report only test figures for IoU | it reports none | group_D, synthesis | D-02 | no |
| 5 | Overlap effect said to be measurable only by retraining, with no look at the metrics | stratified gains added | group_C, synthesis | C-02 | no |
| 6 | [2] said to be cited only for AI segmentation | cited for other general points too | synthesis, ref_2 | E-01 | no |
| 7 | Fig. S6 peak positions about 3 % high | restated | group_B, synthesis | B-02, B-05 | no |
| 8 | B-02 said the plotted informed peak below Hg counts against it, without the difference of measures | qualified | group_B | B-02 | no |
| 9 | B-05 rated Major | Minor | group_B, synthesis, methods | B-05 | severity only |
| 10 | C-01 rated Major | Minor | group_C, synthesis, methods | C-01 | severity only |
| 11 | Spurious blocked-by on B-02 | removed | group_B | B-02 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-001 was read as an abstract only, so E-01 keeps Medium confidence. C-002 and C-006 were read as preprints.
