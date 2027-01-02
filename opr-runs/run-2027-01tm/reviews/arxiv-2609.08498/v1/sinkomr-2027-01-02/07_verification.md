# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|

Valid: C-001 to C-010 (10 sources). No source was found in error. The records of C-001 to C-009 were matched again with `verify_citations.py` (9 of 9). For C-001 and C-004 the passages behind Major findings or the gap estimate were read again in the saved copies; C-003 was checked at the passage on final-state effects. C-010 (ref. 30) was added: it appeared in the review with no table entry, and its abstract and opening were read here. The other quotations were carried from the review's table and reference files, not re-read in full.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1, D-06 | total widths 1.42°, 1.94° | 1.417°, 1.942° | √(0.8² + 1.17²); √(1.1² + 1.6²) | yes |
| D-06 | about 1.8 times | 1.77, 1.77 | 1.417/0.8; 1.942/1.1 | yes |
| I-1 | 0.016, 0.022, 0.009, 0.013 Å−1 | 0.0162, 0.0222, 0.0092, 0.0126 | 0.512·√1.7·cos 11° = 0.655 Å−1/rad times width | yes |
| I-2, D-01 | −1.1° on about 11°, about 10% | 10% | 1.10/11 | yes |
| D-02, D-03 | −1.10°; −0.31° and −0.77° | same | read again from Fig. 5(f,l) | yes |
| D-08 | curve 0.82°, 2.15°, 1.33° | about 0.84°, 2.19°, 1.35° | read again from Fig. 5(h) | yes |
| D-08 | excess over 5 and 10 error bars | 5.5, 13 | 0.82/0.15; (2.15 − 0.42)/0.13 | yes |
| D-08 | independent estimate 0.2–0.4° and 0.5–0.9° | 0.22–0.54°, 0.48–1.51° | `sim/` at heights 2.0, 2.3, 3.0 mm; the stated range held for 3.0 mm only | no, corrected |
| D-04 | 0.4–2° for a 10 µm shift | 0.22–2.07° (4.3–8.6 mT); 0.05–0.29° (3.6 mT) | same runs | no, corrected |
| D-10, D-11 | gap 14 µeV (6.7 mT), 21 µeV (10 mT), 1 meV at 0.5 T | 7.0, 10.4 µeV; 0.96 T | gµB B with g = 18, the definition used by C-004 | no, corrected |
| E-03 | about 10 µeV at 10 mT | 10.4 µeV | 18 × 57.9 µeV/T × 0.01 T | yes |
| B-04 | 6 to 18% | 5 to 17% | 6.6/6.3; 10.1/8.6 | no, corrected |
| B-04, Topic 2 | simulated focal fields | reproduced | `run2.py` output | yes |
| C-02 | θf ratios 0.82, 0.43–0.53 | 0.82–0.85, 0.43–0.53 | `run.py`, height 3.0 mm | yes, height now stated |
| A-01 | 10.6 mT, 7.8 mT | 10.65, 7.84 | `run.py`, height 3.0 mm | yes |
| A-04 | 0.33% | 0.33% | `run.py` | yes |
| B-05 | 16.5 mT | 16.5 mT | 4.8·√(20/1.7) | yes |

## 3. Quotations

All 35 claim texts were matched against the paper's text: 32 exact, 2 as words only (A-02, B-02), 1 not found (D-05). The three were checked by hand against the two-column text and are verbatim. The phrases quoted from the paper in the Major findings were checked by hand.

## 4. Consistency

No difference between blocks, synthesis table and `claims.json` was found on reading before the corrections. `claims.json` was rebuilt from the registry and blocks after them.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-01 | The ±1° residual equals the intrinsic linewidth and raw and corrected data are shown | no | answered with evidence: it gives a size, not an uncertainty, and not line shapes; confidence High to Medium | — |
| D-06 | Broadening is stated, bounded by 2Δθ0, and focal regions are named | partly | answered; confidence High to Medium | — (Abstract states neither limit) |
| D-07 | "Accessible" excludes the focal windows | no | answered; verdict kept, confidence High to Medium | — |
| D-08 | The data lie below the curve and under the 2Δθ0 bound, so the model errs on the safe side | partly | severity lowered, Major to Minor; verdict kept | Sec. IV and Fig. 5(h): the measured widths, on which the resolution statements rest, are at or below the curve, so after correcting the one sentence on agreement no conclusion changes |
| E-03 | "Can provide" is a proposal, and Sec. V says the Dirac point changes cannot be resolved | partly | answered: the Abstract says "We show how"; confidence High to Medium | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-08 rated Major though no conclusion depends on the match | Minor; finding moved from section 3 to section 4; I-4 renumbered I-3; section 8 reordered | 03 group D, 06, claims.json | D-08 | no (severity) |
| 2 | Independent broadening estimate quoted for one sample height without saying so | range over 2.0–3.0 mm and assumption stated | 03 group D, 06 | D-08 | no |
| 3 | Spot-offset sensitivity overstated at low field | corrected ranges | 03 group D, 06 | D-04 | no |
| 4 | Gap sizes used g from C-004 with twice its gap definition | 7 µeV, about 10 µeV, about 1 T | 03 group D, 06, claims.json | D-10, D-11 | no |
| 5 | Focal-field spread and missing height assumptions | 5 to 17%; 3.0 mm stated | 03 groups B and C, 06 | B-04, C-02, A-01 | no |
| 6 | Replies from the paper not answered | added | 03 groups D and E, 06 | D-01, D-06, D-07, E-03 | no |
| 7 | Ref. 30 outside the citations table | added as C-010 | citations.json, 04 ref_30, 06 | E-01 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. The independent trajectory calculation is the review's own and was rerun here; it does not model the analyzer lens.
