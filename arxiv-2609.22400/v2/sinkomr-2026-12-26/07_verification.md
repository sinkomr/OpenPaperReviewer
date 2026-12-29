# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Zenitani et al., Physica C 2005 (Ref. 9) | metadata | could not open | — | kept as unverified; B-08 confidence lowered to Medium |
| C-009 | Zenitani et al., J. Phys. Soc. Jpn. 2005 (Ref. 28) | metadata | could not open | — | entry added (the review relied on its title); unverified |
| C-010 | Reedyk et al. 1994 (Ref. 18) | metadata | could not open | — | entry added; unverified |
| C-011 | Sugai et al. 2003 (Ref. 20) | metadata | could not open | — | entry added; unverified |

Valid: C-001, C-002, C-003, C-004, C-005, C-007, C-008 (7 sources). All 11 records match on identifier lookup. Quotations were matched mechanically for C-002, C-007 and C-008; those of C-001, C-003, C-004 and C-005 cross column breaks and were found by passage search. One statement the review attached to C-004 ("described correctly") was incomplete: see correction 9.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-03, Fig. 3b width | 105–111 meV | 98–110 meV | 30 K trace digitized at 300 dpi; half maximum over sloping (105), flat right (110) and flat left (98) baselines | corrected to about 100–110; Fig. 2a by eye about 120 |
| B-03, widths | "4 to 8" misses the narrowest | 4.0, 5.0, 6.8, 9.6 meV | Fig. 2c digitized, half maximum; the claim is about this figure, not Table I | no |
| B-03, height ratios | 7–10 | 6–8 (25 meV), 10–15 (37 meV) | Fig. 2b,c heights above local background | no |
| B-13, Fig. 4a–c near 113 meV | 90, 340, 190 | about 90, 345, 190 | read at 300 dpi | yes |
| B-13, Fig. 4a–c near 170 meV | 110, 340, 300 | about 113, 340, 300 | read at 300 dpi | yes |
| E-04, Fig. 15j–l peaks (solid, dotted) | 0.6/1.15, 2.1/1.55, 1.0/1.55 | same within reading error | read at 300 dpi | yes |
| E-07, Fig. 15c, i, l | +60/−65; +2/−1; 1.0/1.55 | about +60/−68; +2.3/−1.0; 1.0/1.55 | read at 300 dpi | yes |
| E-07, Fig. 15g | differ by 4–5 | about 4–5 | read at 300 dpi | yes |
| I-3 / B-10, alternative for peak 19 | 131.3 meV | 131.27 | 2 × 77.03 − 22.79 | yes |
| I-3 / B-10, thermal weight | 3×10⁻⁶ | 3.4×10⁻⁶ | exp(−264.6/21) | yes |
| B-10, four-mode sums | 111.7; 128.7 | 111.71; 128.70 | 2×25.97+15.49+44.28; 2×(25.97+38.38). Measured composite peaks give 112.6 and 133.9 | yes, context added |
| B-11, Eu(4) sums | 1.0–1.1 meV low | consistent with Eu(4) = 76.0 | 96.72−20.72 = 98.72−22.79 ≈ 127.2−51.29 ≈ 76.0 | explanation added |
| B-07, spread between tables | 0.6–1.3 meV | 0.51–1.32 | Table I minus Table IV, nine modes | no, corrected |
| D-05 | 2.82; 2.94 | 2.82; 2.94 | 397/141; 397/135 | yes |

## 3. Quotations

All 41 claim texts were matched against the reading-order text: 28 exact, 5 as words only (B-11, C-02, C-03, C-05, D-05), 8 not matched (A-04, B-02, B-13, C-04, E-06, F-01, F-02, F-04). The 8 were compared by eye with the text and page renders and are verbatim; hyphenation, column breaks and symbols defeat the match. Page numbers were wrong by one for most claims from Sect. IV.A onward (B-06, B-09, B-11, B-13, C-01, D-05, D-06, D-07, E-01 to E-07) and were corrected.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks. The synthesis table was updated for B-03, B-05, B-08, B-09, B-10 and E-03. `build_claims.py` reports no problem. Group B summary counts were updated.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-04 | Only the grating response is claimed to be corrected | yes: resonance inferences need more | none | — |
| B-09 | The claim is hedged ("can be interpreted"); the paper calls the labels empirical and says a full calculation would be needed | no | verdict Partially Supported → Supported; Major → none | Sect. IV.A, p. 6: "This just provides an empirical approximation…". The general reading (single phonons below 85 meV, multiphonon above) survives whichever label is right; Sect. V keeps the hedge. |
| B-10 | Exceptions "might correspond to even higher-order harmonics"; labels are approximate | partly | severity Major → Minor; verdict kept (four peaks, not two) | Same sentence and the one after it, Sect. IV.A, p. 6. Correcting the count leaves the conclusion of Sect. V (single, double phonons and harmonics) as written. |
| B-13 | The sentence concerns red light; doped spectra are flat at 660 nm | yes | none | — |
| C-01 | Abstract says "can be interpreted"; other origins are listed | yes: Sect. V says "we can show" | none (Major) | — |
| E-01 | Band loss and softening are visible | yes: narrower form stated | none (Major) | — |
| E-02 | Maximum near 160 meV appears at three lasers and in both traces | yes | none (Major) | — |
| E-03 | Both traces were fitted and averaged; the dotted one has a maximum near 220 meV | no | verdict and Major kept; confidence High → Medium; dotted maximum now stated | — |
| E-04 | At x = 0.10 only red shows a maximum in the window | yes | none (Major) | — |
| E-06 | Cited trend is real | yes | none (Major) | — |
| E-07 | App. G attributes the dip to fluorescence and averages two fits | yes | none (Major) | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-09 penalized a limitation the paper states | Supported; issue I-3 removed from Major problems, its content moved to B-10 under minor points; "what the paper establishes" and headline table updated | group_B, synthesis | B-09 | yes |
| 2 | B-10 rated Major | Minor; higher-order clause and composite-peak sums added | group_B, synthesis | B-10 | no |
| 3 | B-05 marked Contradicted although the block found the pattern holds for part of the set | Partially Supported | group_B, synthesis | B-05 | yes |
| 4 | B-03 tested a Fig. 2c claim against Table I (other instrument) | rewritten from Fig. 2 | group_B, synthesis | B-03 | no (confidence Medium) |
| 5 | E-03 did not mention the maximum in the dotted trace | added, also in I-1 | group_E, synthesis | E-03 | no (confidence Medium) |
| 6 | B-08 rested partly on an unread title with High confidence | Medium; Ref. 28 entry added | group_B, citations, synthesis | B-08 | no |
| 7 | B-11 said all Eg inputs are hybrid-DFT; some are this work's | corrected; Eu(4) = 76.0 noted | group_B, synthesis | B-11 | no |
| 8 | D-03 width range and summary; B-07 range; B-12 "order 1 unit"; C-05 omitted peak 10; D-04 set-up; A-01 and checklist said Ref. 25 is the only synthesis source (Ref. 4 is also cited) | corrected | group_A, B, C, D, checklist, synthesis | D-03, B-07, B-12, C-05, D-04, A-01 | no |
| 9 | Li et al. report inter-band transitions; the paper writes "intraband", and the review called the description correct | noted | group_E, synthesis | E-06 | no |
| 10 | Blocked-by listed for claims that also fail on their own evidence (C-01, E-01 to E-05, F-03) | removed; dependencies stay in `depends_on`; E-06 keeps it | group_C, E, F | as listed | no |
| 11 | Page numbers | corrected | registry, group_B to E | see section 3 | no |

Final sweep: no source is marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them:
- C-006 (Ref. 9) and C-009 (Ref. 28): B-08, that the introduction's reference number is a swapped entry (title, Table III and C-007).
- C-010, C-011 (Refs. 18, 20): C-01 and C-04 rest on no statement from them; their content is recorded as not checked.
- The content of the correction on Ref. 11 (C-007) was not read.
