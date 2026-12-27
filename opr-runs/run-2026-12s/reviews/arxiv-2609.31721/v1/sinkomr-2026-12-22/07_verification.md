# Verification log

Done in a fresh context: yes
Web access: yes (some publisher hosts, europepmc and ideals.illinois.edu are blocked; the network policy was not worked around)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Olson, PhD thesis (2015) | none | could not open | — | stays unverified; E-03 stays Cannot Evaluate |
| C-011 | ACS Omega 7, 2041 (2022) | full_text | error | other (no author names) | corrected: first author added |
| C-013 | Steneteg et al. (2013) | abstract | could not confirm (abstract does not mention a Debye temperature) | — | stays unverified; D-09 rests on C-012 |
| C-015 | Vaz et al. (2004) | metadata | could not open | — | stays unverified; A-04 keeps confidence Low |

Valid: C-001, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-012, C-014 (11 sources).

Record lookup (`verify_citations.py`): 12 matches, 2 mismatches, 1 without identifier. C-010: the year differed because the arXiv identifier (2021) was given for a 2022 journal reference; the journal DOI is now the identifier. C-011: the first author was missing from the entry.

How sources were checked: recorded quotations of C-001, C-006, C-008 and C-010 were matched against the downloaded full texts. C-003 and C-009 quotations are split by two-column layout and were confirmed by reading the lines. C-004, C-005, C-010, C-012, C-013 and C-014 abstracts and records were re-read from OpenAlex, and C-007 from the stored OpenAlex record. C-011 was re-opened at PubMed Central. C-007's quotation was replaced by one that states the TiN Tc.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-07, D-06 (Fig. 6c, low-temperature level) | 1.11 ± 0.03 µΩ·cm | 1.11 ± 0.02 µΩ·cm | embedded image 4445×2882 px (686 ppi); ticks 0 and 15 at rows 2570.5 and 1412.5 (77.2 px per µΩ·cm); curve centre at rows 2484-2485 in the gaps of the dashed line, 13-29 K | yes (uncertainty tightened) |
| D-07 (Fig. 6c, 300 K end) | 13.6 µΩ·cm | 13.6 | curve centre row 1518.5-1520 | yes |
| D-07 dashed ρ0 line | not stated | 1.17 µΩ·cm | line centre row 2480.5 | added |
| D-07 | 13.6/1.11 ≈ 12.25 | 12.25 | 13.6/1.11 | yes |
| D-07 | 11.4 | 11.43 | 13.6/1.19 | yes |
| D-07 | factor about 1.07 | 1.066 and 1.072 | 14.5/13.6; 1.19/1.11 | yes |
| D-07 (authors' reply) | 12.2 | 12.18 | 14.5/1.19 | yes |
| B-13 | 36.73° | 36.73° | d = 4.235/√3 = 2.4451 Å; 2 asin(1.5406/(2d)) | yes |
| D-10 | 2.7 nm | 2.7 nm | 4.2 − 1.5 | yes |
| A-06 | 25 min does not cover 180 nm | 75 nm at most | 25 × 3 nm/min | yes |
| B-12 | factor of order 25 for 11 times the thickness | 29; 11.25 | 2×10⁵/7×10³; 180/16 | yes, within the stated reading error |

C-01: Fig. 4a-c and Fig. 5 were looked at again. Voids of roughly 10 nm depth against the 54 nm scale bar, and pits along step edges on a ±0.5 nm colour scale, are as described. "nm-scale depth" was reworded because the colour scale does not fix the pit depth.

## 3. Quotations

All 41 claim texts were matched against the paper text by `build_claims.py`: 40 exact, 1 (B-02) as words only because of symbols and a line break; none missing. The B-13 and D-10 passages were read in the paper text and are verbatim. Other short quotations in the blocks were not all matched one by one.

## 4. Consistency

`claims.json` was built from the registry and blocks. The synthesis appendix and headline table (10 headline claims) show no difference in verdict, severity or confidence.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-07 | 1.19 is a fitted ρ0, and the panel labels 14.5 and 1.19 reproduce RRR 12.2; either value is a record | partly | answered with evidence in the block and I-1; kept Partially Supported, Major | — |
| C-01 | The vacuum-annealed surface is smooth and pits appear with NH3 at 1150 °C; III.D offers NH3 diffusion as a pathway | partly | answered with evidence in the block and I-2; kept Partially Supported, Major | — |

Severity re-rated on the rubric's tests. Both are headline claims of which only a narrower form is established, which the rubric's headline rule makes Major. Neither is Critical: D-07 stands as about 1.1-1.2 µΩ·cm, and C-01 stands for temperature at the one NH3 pressure used. Contradicted verdicts B-13 and D-10 rest on the paper's own numbers and stay Cosmetic.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Fig. 6c reading given without the figure's dashed line or the label-consistency reply | re-measured, added both and the arithmetic check 13.6/12.25 | group_D.md, 06_synthesis.md | D-07 | no |
| 2 | Pit depth stated as "nm-scale" | reworded to the colour scale; authors' reply added | group_C.md, 06_synthesis.md | C-01 | no |
| 3 | C-011 lacked authors | author added, status corrected | citations.json, 06_synthesis.md | E-01 | no |
| 4 | C-010 identifier was the preprint for a journal reference | journal DOI | citations.json | E-01 | no |
| 5 | C-007 quotation did not show the statement attached to it | replaced from the same abstract | citations.json | B-08 | no |

Final sweep: after corrections, no source marked as removed is in use; no source was removed.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-002 (Olson thesis; E-03, Cannot Evaluate); C-013 (Steneteg; no statement relies on it, D-09 rests on C-012); C-015 (Vaz; the oxygen attribution in A-04, confidence Low). No Major finding and no Contradicted verdict rests on an unverified source.
