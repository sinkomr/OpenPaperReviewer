# Verification log

Done in a fresh context: yes
Web access: yes (arxiv.org and doi.org; other hosts blocked)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | Mendelson, Phys. Rev. E 56, 6586 (1997) | metadata | could not open | — | kept as unverified; only D-09 (Cannot Evaluate) depends on it |
| C-009 | Rozen et al., Appl. Phys. Lett. 88, 081902 (2006) | metadata | could not open | — | kept as unverified; no verdict rests on it |

Valid: C-001 to C-007 (7 sources). Each quotation was matched mechanically against the arXiv text. The lookup reports a year mismatch for C-003, C-004 and C-007 because the arXiv record year differs from the journal year; DOI lookups of the journal records agree.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-05 resistance-loop widening, 1 to 15 K/min | 2.0-2.2 K | 1.99-2.14 K at 100-3000 ohm | pixel positions, ticks 256 px = 10 K | yes |
| A-05 reflectivity-loop widening | 0.2-0.7 K; 6.9 to 7.4 K at 0.5 | 0.17 K (0.3), 0.49 K (0.5); 6.92 to 7.41 K | as above | yes |
| A-05 delay | 3.5 s (3-4 s) | 3.2 s from the 300 ohm / 0.5 pair; 3.8 s from 1 to 7 K/min | (ΔW_R − ΔW_opt) / (2 Δrate) | yes |
| A-05 split versus rate | 0.022 + 0.0099 × rate | same | least squares on Fig. 2b readings | yes |
| A-05 slope expected from delay (added) | about 0.009 | 0.0093 | 2 × 3.5/60 × 0.08 per K | consistent |
| B-06 Bruggeman product | h | h | s² − (2p−1)(1−h)s − h = 0, so s(p)s(1−p) = h | yes |
| B-06 Maxwell-Garnett pair | h | h | s_A(p) × s_B(f = p) = h | yes; wording clarified |
| B-05 Maxwell-Garnett at p = 0.5 | 1.4e-3 | 1.4e-3 metal inclusions, 0.33 insulating inclusions | 3h; (1/3) | only one branch was given; corrected |
| B-09 | pc2 = 1 − pc1 | same | p = 1 − pc1 in Eq. 2 | yes |
| C-01 window | 0.052 | 0.0525 | h^(1/2.6) | yes |
| A-03, ratio | 4.7e-4 | 4.7e-4 | 17.3 / 3.7e4 | yes |
| A-03, activation factor | 1.9-4.3 | 1.86-4.25 | exp(Ea/k (1/330 − 1/374)) | yes |

The earlier scratch script's Maxwell-Garnett check used a wrong second formula; the formulas printed in B-06 are correct.

## 3. Quotations

All 36 claim texts were matched mechanically: 32 exact. Not matched: A-05, B-10, C-01, D-06. A-05, B-10 and C-01 were compared by hand with the text layer: the sentences are split by a page break with captions or by displayed mathematics, and no wording difference was found. D-06 (Supported) was also compared by hand: split by a page break, no wording difference.

## 4. Consistency

No disagreement between blocks, synthesis table and `claims.json` was found before the changes below; `claims.json` was rebuilt afterwards.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-05 | Rate-dependent loop width is well known [6,13] (pp. 1-2); ±10 mK control and linear ramps (End Matter); quasi-dc (p. 2); slow drift at low rates [71] | no | answered with evidence: common widening cannot give a differential between two probes of one film; temperature accuracy and 9 Hz do not fix relative channel timing; Fig. 1b shows much less widening than Fig. 1a. Critical kept, Confidence Medium | — |
| C-02 | A continuous percolation is natural with phase coexistence (p. 4); the collapse follows the predicted form | yes | none; Critical kept | — |
| C-01 | Overlap of 14 curves from different rates is non-trivial | partly | none; it shows a similar local slope, not exponents | — |
| C-03 | The claim is hedged ("seems") and sigma(p) is smooth | partly | verdict Partially Supported, severity lowered Critical to Major | p. 5 "seems to rule out"; Fig. 2a smooth curves; p. 4 keeps first-order percolation open. The narrower statement (no macroscopic jump) survives |
| B-02 | Eq. 2 is the duality relation; microstructure wording interprets it | partly | verdict Partially Supported, severity lowered Critical to Major | Abstract and Eq. 2, p. 2: the phase-inversion relation between branches stands (B-01); only the inference to microstructure fails |
| B-10 | The abstract says "as if"; the network is "only a first attempt" | partly | verdict Partially Supported, severity lowered Critical to Major | Abstract "as if occurring on Sykes-Essam matching lattices"; p. 4 "only as a first attempt"; the complementary thresholds (B-08) stand |
| B-09 | Thresholds come from two separate criteria, sqrt(h) and GEM | yes | none; both build in the symmetry. Major kept | — |
| A-02 | The weighted-reflectivity rule is cited [17,18,54-56] (p. 2) | yes | none; Major kept | — |
| D-04 | p. 3 states the placement is by trial and error | yes | none; Major kept, since the abstract says "reproduced" without that limit | — |
| D-05 | p. 3 states "trial and error, cherry-picking"; the sentence says "(qualitatively)" | no | severity lowered Major to Minor | p. 3 states the limitation; Eq. 2 rests on Fig. 2a, so every conclusion stands without the snapshots |
| E-05 | Conclusions say "appear to" | yes | none; Major kept | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-02, B-10, C-03 rated harsher than the rubric's narrower-form test | see section 5 | group_B, group_C, synthesis | B-02, B-10, C-03 | yes |
| 2 | D-05 rated Major although the paper states the limitation | Minor | group_D, synthesis | D-05 | severity only |
| 3 | A-05 did not address the paper's statement on rate-dependent width | added, with a slope consistency check | group_A, 05_methods, synthesis | A-05 | no |
| 4 | A-04 shown as "established" without saying the gap may be instrumental | "established as plotted" | group_A, synthesis | A-04 | no |
| 5 | B-05 gave one Maxwell-Garnett branch; B-06 notation was unclear | both given; reworded | group_B | B-05, B-06 | no |
| 6 | D-09 referred to "search snippets" and attributed the paper's sentence to a source not read | reworded | group_D | D-09 | no |
| 7 | C-008, C-009 records shown as not checked | DOI records confirmed; access metadata | citations.json, ref_18, ref_97, synthesis | — | no |
| 8 | Erratum to Ref. [10] not noted; years missing from three references | added | ref_10, citations.json | — | no |

Final sweep: no source was found in error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-008 (D-09, Cannot Evaluate); C-009 (no statement; listed as not reached in the reference notes).
