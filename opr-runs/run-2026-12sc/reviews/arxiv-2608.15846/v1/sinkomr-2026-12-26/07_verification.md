# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

`verify_citations.py` on the citations table as drafted: 17 matches, 1 mismatch. The mismatch (C-004) is the first-author form only: the record stores "Hsiao-Wen Yu" as one string; the DOI resolves to the cited work.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | Koelle 1999 | abstract | error | unsupported | reworded: the abstract gives white noise as low as 10 fT, increasing typically to 30 fT at 1 Hz, not "typical magnetometer noise"; dropped as the source of reporting requirements (P-17, P-18) and of a remark on bias reversal and vortex noise |
| C-012 | Villarrubia 1997 | abstract | error | unsupported | redone (B-05, I-3, methods Topic 1): the abstract limits significant tip distortion to feature aspect ratios comparable to the tip's; these depressions are about 1 nm deep and about 100 nm wide |
| C-013 | Hilgenkamp and Mannhart 2002 | abstract | error | unsupported | citation removed from P-16 |
| C-019 | Xu 2023 | metadata | could not open | | kept as unverified; Crossref, Semantic Scholar and OpenAlex give no abstract or open copy |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-008, C-009, C-010, C-011, C-016, C-017, C-018, C-020 (14 sources). Their recorded quotations were matched by program against the OpenAlex abstract or the arXiv text. C-001 was also read for junction width, IcRn, Rn, effective area, temperature and the 44 fT value (Table 2, Figs. 8 and 9). C-002's abstract does not state the measurement temperature; the C-07 block no longer says 77 K for it.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-02, Rn from Fig. 3a | 0.50, 0.37, 0.50-0.52, 0.47, 0.53 ohm; 5-18% above Fig. 3c | 0.503, 0.367, 0.499, 0.469, 0.529 ohm; 5-18% | independent digitization of the embedded Fig. 3a image, V = Rn sqrt(I^2 - Ic^2), both branches | yes |
| B-02, D2 at 199 uA | 72 uV read, 61 uV predicted | 71.6 at 198 uA; 61.0 predicted at 198 uA | 0.312 x sqrt(198^2 - 32^2). V/I alone is 0.361 ohm (D2) and 0.453 ohm (D4), above the plotted 0.312 and 0.412 without any fit | yes |
| B-01, Ic refit against Fig. 3b | within 5% | 2-3%; up to 6% across the review's own fit ranges (D2: 30 against 32) | as above | synthesis changed to "about 6%" |
| B-03, IcRn against C-001 | 1.5 to 10 times lower | about 1.5 to 14 | 95/63 = 1.5; 139/10 = 14 | no, corrected |
| B-04, chance ordering | 0.017 | 0.0167 | 2/5! | yes |
| B-04, I-4, spread of Rn | 1.5 times | 1.58 | 0.492/0.312 | rounded to 1.6 |
| C-05, effective area | 0.35 mm^2 | 0.35 mm^2 | 17e-6 x 2.07e-15 / 1.0e-13 = 3.5e-7 m^2 | yes |
| C-05, Fig. 4d readings | 7 uPhi0 (41 fT) above about 40 Hz; 115 uPhi0 (0.7 pT) near 10 Hz | same | read again from Fig. 4d; 115 x 100/17 = 676 fT | yes |
| C-04, Fig. 4c,d readings | AC/DC factor 1.5-3.7 at 100 Hz; S1, S5 not lower at 10 Hz; S5 higher at 1 kHz | same within reading error | read again from the figure | yes |
| A-05, Fig. 2d widths | 105, 113, 121, 134, 158 nm | same | read again from Fig. 2d | yes |
| C-05, C-001 comparison | A_eff 0.28-0.36 mm^2; 44 fT | same | C-001 Fig. 9b and text | yes |

## 3. Quotations

`build_claims.py --paper`: 27 of 29 claim texts exact, 2 (A-07, C-01) matching as words only; both checked by hand against the text and verbatim. Other quoted strings in the phase files were matched by program; the only ones not found are two labels printed inside Fig. 2d ("Aligned AFM Gaussian fits", "Distance from fitted profile center"), checked on the figure image.

## 4. Consistency

Verdicts, severities and confidences in the blocks and Appendix A agreed before the changes below. `claims.json` was built from the registry and the blocks after them.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-01 | p. 2 says junctions were progressively optimized | yes: an assertion without data; no narrower form of the improvement claim stands | none (Critical kept) | — |
| D-02 | The workflow did yield a low-noise SQUID | no | verdict Unsupported to Partially Supported; Critical to Major; blocked by D-01 | Methods pp. 2-3 (junctions and SQUIDs fabricated after AFM inspection and marking); Fig. 4d (S1). The narrower statement that the workflow was used to make a low-noise device stands |
| A-05 | A wording slip; Fig. 2d gives the values | no | Major to Minor | Fig. 2d right panel and p. 3: the spread and the broader pore profile hold; conclusions rest on Fig. 3, and the scale mismatch is carried by B-05 |
| B-06 | The bands are stated to be provisional | partly | Major to Minor | p. 4, "process-specific screening bands rather than universal material thresholds"; Conclusions use the ordering only |
| C-06 | The same sentence says the device-by-device correlation is not established | partly | Major to Minor | p. 5, "while a direct device-by-device correlation with wAFM remains to be established"; Conclusions do not use the link |
| B-04 | Five-device limit is stated; geometry was designed | yes; junction width and chip are never stated | wording added (none to rating) | — |
| B-05 | Fig. 2 caption names the quantity, not those values; the metric is called operational | no | answered with evidence; Major kept (headline, partially supported) | — |
| B-07 | Refs 15, 16 make it plausible; exclusion is a screening rule | yes | none | — |
| C-05 | Fig. 4d shows the white level | no | answered; Major kept by the headline rule; confidence High to Medium | — |
| C-07 | White level is within published range | yes | none | — |
| D-03 | Fig. 3 devices were placed at measured sites | yes | none | — |
| D-04 | Worded as increased likelihood | yes: no data on asymmetry or yield | none | — |
| D-05 | Only a "route" is claimed | yes | none (Major by the headline rule) | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Tip shape presented as a main cause of width uncertainty, citing C-012 | narrowed to the source; sampling, filtering and fitting named instead | group_B, 01, 05, 06, citations | B-05, B-06 | no |
| 2 | Fig. 2 caption read as saying its five values are reused | it names the same quantity; other film or settings possible | group_B, 06 | B-05 | no |
| 3 | C-007 misworded and used for requirements it does not state | see Sources | group_C, 01, 05, 06, citations | C-04, C-05, C-07 | no |
| 4 | C-013 cited for a requirement it does not state | removed | 01, 06, citations | — | no |
| 5 | Figure caption said row labels were cut; they are not | clause removed | 06 | A-05 | no |
| 6 | "Whether SQUIDs were made at selected sites is not said" overlooked the Methods | corrected: widths of their sites are not given | 00, 06 | D-02, I-5 | see Defence pass |
| 7 | IcRn ratio 1.5-10; Rn spread 1.5; Ic agreement 5% | 1.5-14; 1.6; about 6% | group_B, 06 | B-03, B-04, B-01 | no |
| 8 | D-01 block said Results use the idea of optimization | wording fixed to where it appears | group_D | D-01 | no |
| 9 | Rating changes of D-02, A-05, B-06, C-06; confidence of C-05 | as in the Defence pass; synthesis reorganised (I-2 added, I-8 moved to Minor) | group_A-D, 06 | those | D-02 only |

Final sweep: after corrections, a search of every phase file found no remaining use of a source for the statement marked as an error; C-013 appears only as removed.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-019 (ref 29), on which only the statements that it could not be read and that its title gives an rf SQUID rest. No finding depends on it.

Final counts: 29 claims; 7 Supported, 14 Partially Supported, 4 Unsupported, 3 Contradicted, 1 Cannot Evaluate; 1 Critical, 9 Major, 12 Minor.
