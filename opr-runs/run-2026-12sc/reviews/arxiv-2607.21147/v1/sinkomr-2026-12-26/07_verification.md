# Verification log

Done in a fresh context: yes
Web access: yes (record lookups; sources read from the copies downloaded in this run)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-003 | Neilo et al., JETP Lett. 121, 58 (2025) | metadata | could not open | — | kept as unverified; E-02 stays Cannot Evaluate, D-05 judged without it |

Valid: C-001, C-002, C-004, C-005 (4 sources). Record lookup: C-001 to C-004 match; C-005 first reported a year mismatch because the reference text had no year, which was added (record: 2013). C-001 and C-002 quotations and the figures used from them (AP window, Ms, Ks, g) were checked against the local copies. C-004 was not re-opened; its quotation and URL come from Phase 4.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-05, Fig. 4a minima spacing | 2.9 MHz | 2.9 MHz | 83 px at 28.6 px/MHz | yes |
| A-02, Fig. 4b peak shift | 3.6 MHz | 3.6-3.9 MHz | 4.6944 minus 4.6905-4.6907 GHz | yes |
| C-09, Fig. 5a red-blue offset | 0.2-0.3 MHz | 0.25-0.3 MHz at 5-20 mT; 0.09 at 3 mT | pixel rows at 100.5 px/MHz; at 3 mT the average with the neighbouring point gives (0.09+0.50)/2 ≈ 0.3 | yes; the 3 mT single-pair argument was removed |
| C-08, rise below 1.5 mT | 0.45 MHz | 0.2 MHz (0.5 to 1 mT), 0.5 MHz (to 1.5 mT) | 4.69095, 4.6911, 4.6914 GHz | restated |
| A-05, Fig. 6a at 4.08 K | model split 18-19 MHz, data 5 MHz | 18 and 5 MHz | 8.63 px/MHz; model 4.5818/4.600, data 4.587/4.592 GHz | yes |
| A-05, at 3.0 K | lines 2-3 MHz above data | 2.3 and 2.8 MHz | same scale | yes |
| D-04, Fig. S3 | 3.4 MHz span in a trace | 3.4 MHz; up to 2.7-3.0 MHz from the starting value | 4.6122-4.6156 GHz; 4.6130→4.6156; 4.6138→4.6167 | yes |
| Fig. 7a ranges | 3.6, 8.7, −0.4 to 0.7 MHz | same | read from page image | yes |
| Fig. 3c jump | 0.7 MHz | 0.7 MHz | 4.6921→4.6928 GHz | yes |
| A-03 | ΔLK/LK ≈ −1.1 % | −1.12 % | −2×(3.6/4690)×(1/0.137) | yes |
| A-04 | ΔLK/LK ratio 1.4-6 | 1.25-5.7 | (3.6/4.69/0.137)/(x/4.615/0.165), x = 3.4 to 0.75 | no; corrected to 1.2-6 |
| B-03 | LK/L 0.137 | 0.137 | 1−(4.69/5.05)² | yes |
| B-04 | ratio about 53 | 53.4 | 8751/164 | yes |
| C-03 | 1.1-1.35 T; 1.3 T with g 2.36 | 1.14-1.35 T; 1.30 T | 16.75 kG − 2·0.54/(1333·t); (4.69/33)²/0.0154 − 0.0154 | yes |

## 3. Quotations

All 36 claim texts were matched against `paper_raw.txt`: 32 exact. A-06, C-09, C-10 and D-09 were checked by hand with punctuation and spacing removed; they are verbatim, broken by hyphenation, a figure or a page break.

## 4. Consistency

The synthesis table lacked C-10 and C-11 (ids were written C10, C11 in the registry and blocks); ids and rows fixed. Group C summary counts updated. `claims.json` was built from the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-01 | Sweep hysteresis (Fig. 3c) and the red-blue offset (Fig. 5a) are a spin-valve effect | yes | none; Major stands (headline narrowed) | — |
| A-02 | Domains in one layer change relative orientation; the Discussion separates the 4 MHz and 0.5 MHz parts | no | answered in A-02 and I-1; Major stands | — |
| A-04, D-09 | 3.6 MHz against the stated 1-1.5 MHz gives about 3 | partly | answered in A-04 and I-2 (Fig. S3 breaks the bound) | — |
| A-05 | Curves are steep near 4 K; the fit over about 100 MHz is close | partly | answered in I-4 | — |
| A-06 | The conclusion says proof of principle | yes | none; the abstract says "establishes … viable" | — |
| C-04 | The claim says only "consistent with", about the field sweep | partly | reasoning corrected; Major stands | — |
| C-05 | 4 MHz is Fig. 4b rounded | yes | none | — |
| C-07 | It is worded as an attribution with progressive build-up as support | yes | none | — |
| C-09 | Drift between successive readings hides part of the offset | no | answered: averaging neighbours and the flat 13-20 mT region give 0.3 MHz; Major stands | — |
| D-10 | The Nb control excludes applied-field vortices | yes | none | — |
| D-04 | The claim refers to the blue points of Fig. 7 only, which stay under 0.75 MHz | partly | confidence High → Medium; Major stands | — |
| D-05 | Fig. 7a does show a smaller shift without Al | no | verdict Unsupported → Partially Supported; severity unchanged (Major) | Fig. 7a, p. 7: a reduction is shown, though not its factor or the agreement with Ref. [40] |
| D-06, D-07 | Several series were fabricated (p. 2) | yes | none; only one Al-free resonator is shown | — |

No severity was changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The 0.1 MHz pair at 3 mT was used as evidence of no toggling; it sits where both series rise steeply | Replaced by the 0.3 MHz offset and by the 0.7 MHz jump appearing in both polarities | group_A, group_C, 06 | A-01, A-02, C-04, C-09 | no |
| 2 | C-09 held two parts with different verdicts | Split into C-09 and C-12 | 02, group_C, 05, 06 | C-09, C-12 | C-12 Partially Supported, Major |
| 3 | "Contradicted" was too strong for changes below 1.5 mT | Narrower statement given | group_C, 06 | C-08 | Contradicted → Partially Supported (Fig. 5a) |
| 4 | Unsupported although a narrower statement holds | Relabelled | group_C, 06 | C-10 | Unsupported → Partially Supported (Fig. 6) |
| 5 | D-05 inconsistent with A-04 | Relabelled | group_D, 06 | D-05 | Unsupported → Partially Supported (Fig. 7a) |
| 6 | A-06 listed as blocked by A-01 although it falls short on its own | Blocked-by line removed | group_A | A-06 | no |
| 7 | Ratio range 1.4-6 | 1.2-6 | group_A, 06 | A-04 | no |
| 8 | D-04 confidence High despite the reading restricted to Fig. 7 | Medium | group_D, 06 | D-04 | no |
| 9 | C10, C11 ids and missing table rows | C-10, C-11 | 02, group_C, 06 | C-10, C-11 | no |
| 10 | Ids with letter suffixes (C-09 split, D-03 split) are not valid | C-09 split parts are C-09 (offset) and C-12 (domain contribution); the D-03 parts are D-03 and D-10; D-01 quotation trimmed with an ellipsis | all | C-09, C-12, D-01, D-03, D-10 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-003 (Ref. [40]): the predicted factor of 3-4 (E-02) and the "full agreement" part of D-05.
