# Verification log

Done in a fresh context: yes (same model; the checker had the phase files, the paper, the downloaded sources and the calculation scripts, not the reasoning behind them)
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Author correction to reference [31], Nature 570, E52 (2019) | metadata | could not open (notice text not opened) | none | kept as unverified; it is cited only as an existing notice on a background reference |

Valid: C-001, C-002, C-003, C-004, C-005 (5 sources). Records looked up with `verify_citations.py` (6 of 6 match). The five were checked against the downloaded arXiv preprints; published versions were not opened.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-02: N = 3 curve needs geff ≈ 0.20 MHz (0.18 with N = 4) | coupling 40% above stated | stated coupling suffices with N = 6 | independent fit of Eq. (3), g = 0.14, κ = 0.375, τ = 0.44 µs, free detuning, frequency offset and scale, N = 1–8: rms 0.074 (N = 3), 0.047 (4), 0.024 (5), 0.0085 (6), 0.020 (7) | no: finding rewritten |
| D-02: N = 1, 2 reproduced | rms 0.002, 0.008 | rms 0.0017, 0.0035 | same fit | yes (N = 2 value updated) |
| D-02, A-06: third data set prefers larger coupling | rms 0.028 against 0.052 | rms 0.055 (N = 3), 0.029 (N = 5) at g = 0.14 | same fit to the data points | partly: a block number of 5 explains it equally well |
| D-02: N = 3 with a free baseline | not tried for the plotted curve with a frequency offset | rms 0.016, scale 1.24, offset −0.50 | y = a·Pe + b | not physical; noted |
| D-01: Fig. 3d depth | 1st percentile 0.34 (model), 0.20 (data); rms 0.12 | 0.335, 0.202; 0.118 | rerun of the map script | yes |
| D-01: Fig. 4 map differences | rms 0.07, 0.11 | 0.072, 0.110 | same | yes (the script's labels 4a and 4b are interchanged; no number in the text depends on the labels) |
| D-01: central dips of Fig. 3c | not stated | data 0.32, 0.52, 0.54; model 0.28, 0.58, 0.58 | extracted curves | added |
| D-06: dip positions | data −5.96…−2.40, model −6.24…−2.48; spacings 1.19 and 1.25 MHz | same; positive side 1.28, 2.44, 3.68 against 1.24, 2.48, 3.76 | extracted minima; axis ticks checked in the PDF | yes; positive side added |
| C-01: Fig. 3c dashed curve | rms 0.0001 | 0.00009 (N = 5) | same implementation | yes |
| A-01: Fig. 3a refit | rms 0.005, 5.35 µs, scale 0.77 | same | rerun | yes |
| A-03: index, J1, g0, Am | 0.0047, 0.00235, 60 MHz, 180 MHz | 0.0047, 0.00235, 59.6 MHz, 179 MHz | 12.3/2616.9; J1 = x/2; 0.14/J1; x from J2 = x²/8 | yes |

## 3. Quotations

All 30 claim texts were matched against `paper_plain.txt` by `build_claims.py`: 27 exact, 2 as words only (B-05, D-04), 1 not found (F-02). The three were checked by hand and are verbatim; symbols and a page break defeat the plain match. None belongs to a Critical or Major finding.

## 4. Consistency

`claims.json` was built from the registry and the blocks. The synthesis table was updated to match. Phase 0 listed the outer-dip attribution as a headline claim while the registry did not mark D-05 or D-06 as headline; the registry's choice was kept (neither abstract nor conclusion mentions it) and a note added in Phase 0.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-01 (Major) | Fig. 3a, the N = 1 and 2 curves and the central dips of Fig. 3c agree closely; positions follow τ in Figs. 3d and 4; the outer-dip limit is stated in Sec. III.C | partly | verdict and severity kept; agreement now stated in the block; confidence High → Medium. The closest call in this review: what remains is the depth mismatch in Figs. 3b (third curve) and 3d and the unstated fit quantities, against an unqualified sentence in the abstract. As a headline claim holding in narrower form it is Major | — |
| D-02 (was Major) | the growth and dip positions are reproduced; the third curve is a labelling or input error, not a failure of Eq. (3) | no | severity lowered to Minor; block and figure rewritten | Fig. 3b and Sec. III.A: N = 1 and 2 follow from the stated values, and so does the third curve with N = 6, so the statement that the model reproduces growth with N stands once the label or input is corrected |
| D-05 (was Major) | the paper calls the attribution phenomenological and the term not microscopic | partly | severity lowered to Minor; verdict kept | Sec. III.C ("We attribute these features phenomenologically…"): a stated limitation; abstract and Sec. IV do not rest on it |
| D-06 (was Major, Contradicted) | positive-side and central dips agree; negative-side errors are at most a quarter of the dip spacing | no (only the negative side was shown) | verdict lowered to Partially Supported, severity to Minor | Fig. 3c: model and data agree within 0.08 MHz at 1.28, 2.44, 3.68 MHz and at the centre; the sentence concerns a secondary feature (Sec. III.C) on which no headline claim depends |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The refit had not tried block numbers above 4; it concluded that the third curve of Fig. 3b needs a larger coupling | curve follows from the stated values with N = 6; figure redrawn | group_D.md, figures/fig3b_N3.png, 06_synthesis.md, 05_methods.md | D-02, D-01 | severity Major → Minor |
| 2 | "Three-block data favour a larger geff" | a block number of 5 fits as well | group_A.md, 06_synthesis.md | A-06 | no |
| 3 | Outer-dip comparison reported the negative side only | positive side added | group_D.md, 06_synthesis.md | D-06 | Contradicted → Partially Supported; Major → Minor |
| 4 | Severity of the edge attribution ignored the paper's own caveat | lowered | group_D.md, 06_synthesis.md | D-05 | severity Major → Minor |
| 5 | No citations table entry for the correction notice | C-006 added as unverified | citations.json, 06_synthesis.md | none | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-006 (existence of a correction notice on background reference [31], confirmed at record level only). No verdict or finding rests on it.
