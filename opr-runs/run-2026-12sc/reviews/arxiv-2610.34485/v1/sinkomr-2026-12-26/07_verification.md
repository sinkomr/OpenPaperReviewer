# Verification log

Done in a fresh context: yes (a separate agent with the phase files and not the reasoning that produced them)
Web access: yes (the sources were checked against the arXiv copies fetched in this run; identifiers were looked up)

## 1. Sources

No source has the result error or could not open.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009 (9 sources). The record lookup matched all nine (C-007 carries a publisher correction, already noted). Each recorded quotation was found mechanically in the copy read. C-004, C-006 and C-007 were read at abstract or opening level; all are arXiv preprints, not the published versions.

## 2. Numbers

Figure values were re-read from the embedded raster images with independent scripts.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-03, I-1: dataset 7 medians (Fig. S3, panel 7) | T2E 51, 47, 51 us; T1 404, 210, 408 us | T2E 51, 48.5, 53; T1 399, 211, 410 | pixel medians, 24-26.6, 26.85-27.8, 28.2-29.6 h | T1 yes; T2E within reading; range now stated |
| D-03, I-1: excess dephasing | 0.5 +/- 0.8 kHz | 0.2 to 0.5 +/- 0.8 kHz | 1/48.5 - 1/51.9 us = 1.35 kHz; minus 2.27/2 = 0.2 | corrected to a range; sensitivity added |
| D-03: expected rise if the slope were 0.89 | not stated | Delta Gamma_2 about 3.2 kHz, T2E about 45 us | 0.89 x 2.27 + 1.14 | added: only about two uncertainties from the reading |
| D-03: ratio in Figs. 3c, S10a | 2.5 to 3.5 | about 3.5 and 2.3 | T1 790 to 600, T2 1020 to 390; T1 830 to 500, T2 1150 to 320 us | corrected to 2 to 3.5 |
| D-03: excess dephasing in Fig. 3c | 1.4e3 /s | 1.4e3 /s | (1/390 - 1/1020) - (1/600 - 1/790)/2 per us | yes |
| D-03: largest shift from the resonance | L/4, about 1e3 rad/s | L/4 | max of g^2 D/(D^2 + G^2) is g^2/(2G), with L = 2g^2/G | yes, for g below G |
| D-03: dephasing from that switching | below 1 /s | 0.4 /s | nu^2/(2 kappa) = 1e6/2.3e6 | yes; a linewidth narrowed by inhomogeneity (at most a few times, given switching broadening) does not change the conclusion |
| D-03: shift needed | nu/2 pi near 9 kHz | 9 kHz | sqrt(1.4e3 x 2.3e6)/(2 pi) | yes; in line with the couplings in the paper's Fig. S12 simulation |
| D-02, I-2: off-resonance rise (Fig. 4b) | 0.6 to 0.85 kHz | 0.6 to 0.9 kHz | ln((P_out - 0.095)/(P_in - 0.095))/100 us; the block had omitted the offset | formula corrected |
| D-02: rise near zero | 3.3 to 3.8 kHz | 3.5 to 4.5 kHz | same | corrected |
| D-04, I-2: r_c with all markers (Fig. S20) | about 0.86 | 0.76 to 0.83 | three marker finders | corrected |
| D-04, I-2: without the excursion | r 0.73, r_c 0.69 | r 0.74, r_c 0.62 | points below 3.5 kHz | r_c corrected |
| D-05: standard deviation of Gamma_1 | 0.45 to 0.59, then 0.30 kHz | 0.35 to 0.45, then 0.28 kHz | same markers | corrected; the excursion still carries about half the variance or more |
| D-05: coupling from Fig. 4d | g/2 pi about 11 kHz | 11 kHz | sqrt(2.5e3 x 3.8e6/2)/(2 pi) | yes |
| B-03: below the break, Fig. S8 (1) | Spearman 0.25 | 0.21 to 0.24; slope 0.5 against 1.1 | three marker finders | corrected |
| B-03: median in Fig. 2f, 1.15 to 1.43 kHz | 0.42 to 0.61 kHz | 0.38 to 0.58 kHz | marker medians | corrected |
| B-03: dataset 5 below the break | 0.06 to 0.13 | 0.11 to 0.17 | same | corrected |
| B-02 (random) | SE about 0.16 at N_eff 46 | 0.17 | 0.89 sqrt((1 - 0.40)/(0.40 x 44)) | yes |
| E-01 (random) | E about 2 V/m for 1 D | 2.2 V/m | hbar x 6.9e4 / 3.34e-30 | yes |
| E-02 (random) | bulk at most about a fifth | 0.18 | 9.74e6 / 5.3e7 | yes |
| C-03 (random) | 2.2 combined errors | 2.2 | 89 / sqrt(18^2 + 36^2) | yes |
| B-03 (random) | 683 us | 680 us | 1/1.47 kHz (rounded break) | yes |

## 3. Quotations

All 22 claim texts were matched against the paper's text. 18 match exactly; B-02 and E-02 match as words and their numbers and symbols were checked by hand; D-04 and D-05 were not found mechanically (mathematical symbols, a lost hyphen) and were checked by hand: both are verbatim. D-03's text field had carried a reviewer's parenthesis inside it; it was moved to the location line. The phrase "give rise to" quoted in E-02 is in Sec. I.

## 4. Consistency

After the changes below, `claims.json` was rebuilt from the registry and the blocks. No other difference between blocks, synthesis table and `claims.json` was found. The synthesis said citation verification "partial" although every source relied on is confirmed; it and `run.json` now say "all".

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-03 (Critical) | Dephasing and relaxation rise together; TLS switching dephases (Sec. III, [21]); the text calls TLS "the most likely candidate"; dataset 7 has T2E far below T1 and cannot show the effect | partly | answered with evidence: sensitivity of dataset 7 stated; the abstract and conclusion state the cause without the hedge, and the finding rests on the missing spectroscopy of any dephasing excursion, not on the dataset 7 reading. Critical kept | — |
| D-02 (Major) | A spectral jump has no visible approach (Sec. IV); the fit assigns the event to TLS (Fig. 4c) | partly | wording changed; added that the fitted broadband term falls while off-resonance loss rises. Major kept | — |
| D-05 (Major) | r = 0.902 and variance ratio 10.8 (Sec. IV) | yes | none | — |
| C-04 (Major) | The claim is "suggests"; non-stationary noise gives n < 1 (App. F) | yes | none | — |
| C-05 (Major) | Photons cannot relax the qubit (Sec. III); App. E4 finds a corner unlike kappa, and one spectrum without a corner | first only | answered with evidence: App. E4 added to C-05 and I-1. Major kept, because the Fig. 3 excursion has no such comparison | — |
| B-03 (Major) | The points below the break are autocorrelated, so a weak trend need not differ from zero | no | verdict lowered, Contradicted to Unsupported; severity Major kept (the two-regime statement must be weakened; it is not a headline) | Sec. II and App. C2 (Table IV): 34 min integrated autocorrelation time. The conclusion that survives: the fit cannot show absence of correlation, so it stays unestablished |
| E-02 (Major) | The text claims only consistency; surface participation work on this platform supports the average-loss part | no | verdict lowered, Unsupported to Partially Supported; severity lowered, Major to Minor; confidence High to Medium | Sec. IV last paragraph ("consistent with a model") and Sec. V ("likely reside near the Josephson junction") carry the hedge; no abstract or headline conclusion rests on the model. Sec. I's "give rise to" needs that wording. Literature: C-001 |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-03 called Contradicted on a weak correlation whose significance is not shown | Unsupported; wording of I-3 and summary | group_B, synthesis | B-03 | yes |
| 2 | E-02 ignored the earlier participation evidence and the hedge | Partially Supported, Minor, Medium; I-4 moved to Section 4 | group_E, synthesis | E-02 | yes |
| 3 | Dataset 7 reading stated without its limited sensitivity | range and caveat added | group_D, synthesis | D-03 | no |
| 4 | Fig. 4b conversion omitted the population offset | recomputed; Fig. 4c broadband behaviour added | group_D, synthesis | D-02, D-05 | no |
| 5 | Marker readings of Figs. S20, S8, 2f off | values replaced | group_D, group_B, synthesis | B-03, D-04, D-05 | no |
| 6 | Photon argument left out App. E4; synthesis compared the corner with another qubit's linewidth without saying so | both stated | group_C, synthesis | C-05 | no |
| 7 | Estimate compared a resonance seen on one qubit with noise on another without saying so | stated | synthesis | D-03 | no |
| 8 | D-03 claim text not verbatim | parenthesis moved to location | registry, claims.json | D-03 | no |
| 9 | Citation verification "partial" | "all", with access levels stated in the limits | synthesis, run.json | — | no |

Final sweep: no source was marked as an error, so none remains in use.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Three sources were read at abstract level and all as preprints; the paper's other references were not checked, and the review rests no statement on them.
