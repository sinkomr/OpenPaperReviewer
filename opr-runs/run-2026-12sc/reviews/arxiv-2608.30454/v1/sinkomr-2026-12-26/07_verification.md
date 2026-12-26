# Verification log

Done in a fresh context: yes
Web access: yes (the record lookup was run; sources were re-checked against the copies Phase 4 read)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Aharoni 1998 | none | could not open | — | stays unverified; only A-06 (Supported) mentions it |

Valid: C-001 to C-008 (8 sources). Quotations of C-002 to C-008 were matched mechanically against the arXiv texts; the statements on C-002, C-003, C-004, C-008 were re-read. C-001: the DOI lookup reports no record (a Zenodo DOI); authors and title agree with the deposit's record metadata, and the data were re-read.

## 2. Numbers

The reviewer's scripts for the one-stripe and two-stripe fits, the gamma = 150 and synthetic tests, the angle fit and the arrow measurement were rerun; outputs reproduced. The arrow pixel scales were checked against the axis ticks.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-03, B-04 | C = 97 from paper's inputs | 97.5 | 4 x 140^2 / (5.36 x 150) | yes |
| Topic 2 | phi = 0: g^2/S 168-170, gamma/S 3.1-3.3 | 168-172, 3.1-3.4 | both field windows | nearly; corrected |
| Topic 2, I-1 | Kittel S = 85-107 MHz/mT | 77-85 at Ms = 800 kA/m; 72 minimum at 28 GHz/T | S = gamma_g^2 (2x + M)/(2f), x from f = gamma_g sqrt(x(x+M)); about 105 only if x is taken from the 21 mT field | no; corrected |
| I-1, B-03 | g^2/gamma 54 vs 131 | 51-54 (47-54 with other window) vs 130.7 | 168/3.13; 140^2/150 | yes |
| I-1, B-04 | C 40 to 100 over fitted kappa | phi = 0: 47-54; +/-25: 58-85 | 4g^2/(kappa gamma) per fit; 100 mixed g^2/gamma at 0 with kappa from other maps | no; corrected |
| I-1, B-05 | g/(gamma/2) far stripe 0.6-0.7 (45-65 deg) | 0.73-0.90 at 45, 0.63-0.70 at 60-65 | 2g/gamma from the two-stripe fits | no; corrected |
| I-1, B-05 | collective ratio 1.3-1.4 | about 1.1-1.35 | 2g/gamma, 25/-25 one-mode fits | no; corrected |
| Sec. 2, C-04 | 185 vs about 130 MHz; ratio 1.4 | 177-187 vs 115-122; ratio about 1.5 | S = 90 values | no; corrected |
| B-11 | arrows 208, 192, 300 MHz | 207, 192, 303 | pixels / (642 or 694 px per GHz) | yes |
| C-02 | two-mode fit gives the 13 mT feature about 40 MHz | the second mode sits at 17.3 mT; the window starts at 16 mT | fit output | no; removed |
| C-03 | refit 175-190 | 167-197 over windows | run2 | corrected |
| C-08 | agree within 1-2 mT | up to 4 mT (28.0 at 60 vs 32.2) | run1, run2 | no; corrected |
| A-02 | kappa 5.36, 7.53 MHz | 5.363, 7.531 | f0/Q from deposit | yes |
| A-05 | 23.0, 46.6 deg | 22.97, 46.60 | 90 minus atan2(my, mx) | yes |
| A-06 | 4.45, 5.15, 5.90 mT | same | rerun of the demagnetizing script | yes |
| B-12 | Ha 6.5 mT, delta 8 deg | 6.47, 7.68 | angle fit | yes |

## 3. Quotations

All 35 claim texts were matched: 32 exact, 1 as words only (A-06), 2 not found by the matcher (C-07, C-09). The three were compared by hand with the paper and are verbatim; they are broken by a superscript or a page break.

## 4. Consistency

After the B-04 severity change, scrutiny blocks, synthesis table and `claims.json` agree.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-03 (Contradicted, Major) | The 150 MHz was measured on a control sample, and the maps also allow it if the magnon slope is near 54 MHz/mT (rms 0.139 to 0.167 dB) | only in part | answered with evidence: the slope floor of about 70 is now stated with its assumption, in B-03 and I-1; range narrowed to 235-330 MHz | — |
| B-05 (Major) | p. 2 states high cooperativity, and the field calls similar Py devices strongly coupled [C-002] | yes, in B-05 | none | — |
| B-04 (was Major) | C is only used to say it is far above 1, which holds at about 40 | no | severity lowered to Minor | p. 2, Eq. (1) and "also indicating the regime of strong coupling"; no abstract or conclusion statement uses the value, and C of 35 or more still indicates it |
| B-11 (Contradicted, Minor) | The arrows are guides, and refits give 127 MHz at -25 within one window | only in part | block now says the contradiction rests on the figure and the refits bear only on the ratio | — |
| C-04 (Contradicted, Minor) | "Not interacting" means two separate measurements added | yes: the sentence puts both stripes on the resonator, which makes them interact | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Kittel slope range not consistent with 5.5 GHz | S = 75-105, floor 70; gamma 235-330; "about twice" to 1.6-2.2 | 03 group B, 05, 06 | B-02, B-03, B-05 | no |
| 2 | That the maps alone allow 150 MHz was not said plainly | stated in B-03 and I-1; synthetic test described as same-model | 03 group B, 05, 06 | B-03 | no |
| 3 | C range 40-100 mixed maps | per-map values | 03 group B, 05, 06 | B-04 | no |
| 4 | B-04 severity | Major to Minor | 03 group B, 06 | B-04 | severity only |
| 5 | Two-stripe ratios and collective values | recomputed values | 03 groups B and C, 06 | B-05, C-03, C-04 | no |
| 6 | Two-mode fit assigned to the 13 mT feature | removed | 03 group C | C-02 | no |
| 7 | C-08 agreement overstated | reworded | 03 group C | C-08 | no |
| 8 | C-002 linewidth compared without its conversion; C-003 film not said to be Py/Pt; "twice" in ref_11 | stated; 2.4 times | 03 group B, 06, 04 ref_11, citations.json | B-03 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009 (Aharoni 1998), the demagnetizing formula behind the estimates in A-06 and the 5.9 mT comparison in B-12; no Major or Contradicted verdict rests on it.
