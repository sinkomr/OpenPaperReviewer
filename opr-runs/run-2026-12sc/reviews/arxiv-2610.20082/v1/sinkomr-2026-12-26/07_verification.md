# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source had a result of error or could not open. All seven records match the registry lookup (`verify_citations.py`), each recorded quotation is in the arXiv version named (mechanical match), and the passages behind the Major findings were re-read in C-001, C-002, C-003, C-004 and C-005.

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007 (7 sources).

Refs 22, 25, 26, 33, 34, 36, 39 and 41 of the paper are named in the review as not opened; no finding rests on their content.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-02 | α = 0.3569, ±0.0098 | same | 1-(715.185/891.8)²; 2(1-α)·6.8/891.8 | yes |
| B-07 | 94.8 µeV, χ² 7.2; free α 0.13 (0.09-0.19), Δ0 77 (71-83), χ² 0.6 | same | refit script rerun; a numerical Mattis-Bardeen integral gives α 0.12, Δ0 76 | yes |
| B-07 | fit function against the drawn curve | curve up to 9% steeper at 250 mK | orange curve read from Fig. 2; rescaled fit: fixed 95.8, free α 0.11, Δ0 74 | added to the review |
| B-08 | 632 mK; 0.51 K | same | 2Δ0/(3.5 × 86.17 µeV/K) | yes |
| B-04 | 3.8 pH/sq | 3.78 | ħ·4/(π·221.9 µeV) | yes |
| B-05 | 14 times | 14.1 | 0.357/0.0254 | yes |
| I-1 | 14% | 14.0% | 715.185/√0.87 = 766.8 against 891.8 MHz | yes |
| D-02 | 1.56; 2.4 | 1.57; 2.40 | factors as listed, Δ_Al 182 µeV (1.5 with the 179 µeV of ref. 8) | yes |
| D-02, D-03 | 2.1% and 7.0% | 2.06%, 7.03% | measured response / (αS2Q/(N0Δ0²V)) | yes |
| D-06 | 19; 65 µs; about 7 | 18.7; 65.4 µs; 7.4 | 1.02·147/8; Q/(πf); 19 × 0.32/0.82 | yes |
| C-01 | 173 eV | 172.9 | 1.02/5.9 keV | yes |

## 3. Quotations

All 28 claim texts were matched against the paper's text: 24 exact, 2 as words only (B-04, D-02) and 2 not found (B-03, C-01). The four were checked by hand and are the paper's words and values; the differences are symbols and typeset equations (C-01 joins two displayed results). "3. µs" in Fig. 3 is printed so in the PDF.

## 4. Consistency

No disagreement between blocks, synthesis table and `claims.json` was found before the corrections. `claims.json` was rebuilt from the blocks afterwards.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-04 | A 40 nm Al film is the like-thickness comparison, and it gives 0.5 pH/sq | no | answered in the block; kept Major, as "typical" is unqualified | — |
| B-05 | Thinner mm-wave films are not the typical phonon-mediated KID | partly | answered: true of Calder17, not of Al in general; kept | — |
| B-06 | Gap suppression plus high Lk is what a proximity bilayer is for | yes | kept; added sourced thin-Al Tc | — |
| B-07 | Fixing α from the frequency is the right way to break a known degeneracy; BCS limits are stated (p. 4) | partly | answered with C-002; kept, since the quoted error omits this and the conclusions drop the caveat | — |
| B-08 | "Around 630 mK", with the BCS caveat on p. 4 | yes | kept: abstract and conclusions give it without the caveat | — |
| C-01 | Published calibration procedure (refs 33, 34), uncertainty quoted | yes | kept: a headline number without its data | — |
| D-02 | The paper calls the η ratio the most uncertain input | no | severity lowered Major to Minor | p. 5, "affected by the greatest uncertainty"; Conclusions, efficiency "still to be measured"; no conclusion uses 1.6 |
| D-03 | Hedged as "points to"; efficiency not yet measured | no | severity lowered Major to Minor | p. 5 and Conclusions, as above; the conclusions stand without it |
| D-04 | A rough estimate; correct if other sinks dominate | no | severity lowered Major to Minor; wording corrected | p. 5, "roughly estimate"; no conclusion rests on it |
| D-06 | "Up to 20" is an upper limit | no | answered in the block; kept, confidence High to Medium | — |
| D-08 | "Potential" for a stated proof of concept | yes | kept: depends on D-06 and the present data show no gain | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-08 compared the fitted-Lk run with the measurement; the sentence describes the zero-Lk run (7.4k against 10.7k) | Supported to Partially Supported, Minor | group_A, 05_methods, 06_synthesis, claims.json; B-02 wording | A-08, B-02 | yes |
| 2 | D-02 and I-4 said the new device's supports were not given; p. 3 says Teflon | only contact area and substrate dimensions are missing | group_D, 06_synthesis | D-02 | no |
| 3 | D-03, D-04 said a common transmission factor cancels without qualification | it cancels in the metal-only model; not if other sinks dominate | group_D, 06_synthesis | D-03, D-04 | no (confidence to Medium) |
| 4 | Severity of D-02, D-03, D-04 too high | Minor; former I-4 moved to Minor points, I-5 renumbered I-4 | group_D, 06_synthesis, claims.json | D-02, D-03, D-04 | severity only |
| 5 | Refit expression differs from the paper's drawn curve, not mentioned | stated, with a rescaled fit | group_B, 05_methods, 06_synthesis | B-07 | no |
| 6 | A-01 described search hits that were not opened | reworded | group_A | A-01 | no |
| 7 | "Table I values agree with ref. 8" covered values ref. 8 does not state | narrowed | ref_8, 06_synthesis | — | no |
| 8 | One McCarrick array read as two pieces of evidence; thickness defence unanswered | reworded and answered | group_B, 06_synthesis | B-04, B-05 | no |

Final sweep: no source is marked as an error, so none remains in use.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none in the citations table. The α-W phase values (A-06) and acoustic impedances (D-04) are recalled and marked as such.
