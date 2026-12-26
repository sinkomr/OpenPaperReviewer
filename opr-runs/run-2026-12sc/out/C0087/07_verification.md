# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-004 | Schöder et al., PRAB 29, 074401 (2026) | metadata | could not open | — | stays unverified; no verdict rests on it |
| C-005 | Wanzenberg, TESLA 2001-33 | none | could not open | — | stays unverified; B-02 rests on a recomputation |
| C-009 | Schöder et al., IPAC'26 | none | could not open | — | stays unverified; E-09 rests on C-001 |

Valid: C-001, C-002, C-003, C-006, C-007, C-008 (6 sources).

Method: record lookup with `verify_citations.py` (6 match; C-005 and C-009 have no identifier; C-008's DOI is not in Crossref and was confirmed from the opened PDF). Recorded quotations were matched against the opened texts. C-007's quotation did not match because of symbol differences in extraction; it was checked by eye and extended to include the quantity doubled. The blocked hosts were not retried.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-05 reflected fractions, port R | 0.8, 1.0, 5.8, 14 % | same | 10^(dB/10) for −21, −20, −12.4, −8.6 dB | yes |
| B-05 dissipated share | 79, 87, 76, 66 % | same | 140/177, 165/190, 154/201.5, 127/193 | yes |
| D-02 spread with beam pipe | 18 K | 18.0 K | 47.5 − 29.5 (value read again on Fig. 15) | yes |
| D-03 sum | 13.6 K | 13.6 K | 10.6 + 2 + 1 | yes |
| D-04 7π/9, 6π/9 spans over cells | 22 K, 17 K | 21.8, 17.3 K | 55.0 − 33.2; 49.8 − 32.5 (read again on Figs. 16, 17) | yes |
| D-04 with beam pipes | 27, 21 K | 26.7, 21.0 K | 55.0 − 28.3; 49.8 − 28.8 | yes |
| D-04 8π/9 | about 22 K | about 22 K | 52.0 − about 30 (separate runs, as stated) | yes |
| E-01 short-range factors | 5 %, 14 % | 4.9 %, 14 % | 1 + 8/164; 1 + 8/57 | yes |
| E-01 long-range factor | several times | 3.8 to 7.7 (end-to-centre only); about 1.2 for a two-cell period | 1 + h/1.8; 1 + 8/41 | partly: "cell-to-cell" corrected to "end-to-centre" |
| B-02 cutoff | 2.25 GHz | 2.252 GHz | 1.8412 c / (2π × 0.039 m) | yes |
| A-02 pixel footprint | 1.8 mm | 1.80 mm | 2 × 1.5 m × tan 21° / 640 | yes |
| C-06 equator ΔT | 4.5, 2.8, 1.3, 1.0 against 4.0, 2.8, 1.9, 2.0 K | same | Tables I and II | yes |

## 3. Quotations

All 44 claim texts were matched against the paper's text: 41 exact, D-09 as words only, E-03 and E-04 not found. The three were checked by hand; the differences are a symbol and line-break hyphens ("highest-frequency", "single-mode"). All are correct.

## 4. Consistency

`build_claims.py` found no difference between blocks and `claims.json` before the corrections. The synthesis table and `claims.json` were updated for the changes below and rebuilt from the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-05 | The sentence reports that almost ideal coupling was found, which it was for π and 8π/9 (about 1 % reflection); weaker coupling of other modes is stated. Power leaving by other ports is not a mismatch. | no | verdict lowered (Partially Supported → Supported; Major → none); confidence High → Medium | p. 2 "partially close to matching", Fig. 6b and p. 11 "progressively decreasing but still good"; the claim holds as matching at the input, and only the abstract's lack of a mode label remains (kept as a note) |
| B-06 | One run averaged 201.5 W; the abstract says the work was in air; p. 11 says power handling without convection is unknown. | partly | answered with evidence; Major kept; confidence High → Medium | — |
| D-02 | The central dip is the taped sensor region (p. 3); "cavity" means the nine cells. | no | verdict changed (Contradicted → Partially Supported, a narrower form stands); Major kept; confidence High → Medium | p. 3 answers the central dip only; the beam pipes are on the plotted line and their exclusion is not stated, so 13.6 K "across the entire cavity surface" must be narrowed |
| D-03 | It is called an estimate, and coverage of over 50 % is stated. | yes | none | — |
| D-04 | Only π is proposed for single-mode heating (p. 11). | partly | answered with evidence; Major kept | — |
| E-01 | The claim states a first-order condition, and p. 11 limits the study to the conditions investigated. | partly | answered with evidence; Major kept, since the abstract still asserts transfer | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-05 judged narrower than written although the paper scopes it | Supported; former Major point I-3 removed, I-4 renumbered I-3, note added | group_B, 05_methods, 06_synthesis, claims.json | B-05 | yes |
| 2 | D-02 marked Contradicted although it holds over the cells; Kapton passage not credited | Partially Supported | group_D, 06_synthesis, claims.json | D-02 | yes |
| 3 | Long-range air-to-vacuum factor attributed to "cell-to-cell" differences | "End-to-centre"; two-cell-period factor added | group_E, 05_methods, 06_synthesis, claims.json | E-01 | no |
| 4 | Defence replies not addressed | Added to blocks | group_B, group_D, group_E | B-06, D-02, D-04, E-01 | no |
| 5 | ±5 W (p. 11) against ±7.5 W (p. 9) not noted | Noted | group_B, 06_synthesis | B-06 | no |
| 6 | C-004 use for E-04 not listed; C-007 quotation cut off; C-002 and C-008 notes incomplete | Fixed | citations.json | E-04, E-10 | no |

Final sweep: no source was marked as an error, so none is in use as one.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-004 (what the paper takes from [8]: the coupling limit, mode alternation, field non-flatness in E-09, D-06, E-04, E-05; the review does not confirm these from [8]); C-005 (the paper's [10] for the passband and cutoff; B-02 was recomputed with a recalled pipe radius); C-009 (the paper's [9] for E-09). No Critical or Major finding and no Contradicted verdict rests on an unverified source.
