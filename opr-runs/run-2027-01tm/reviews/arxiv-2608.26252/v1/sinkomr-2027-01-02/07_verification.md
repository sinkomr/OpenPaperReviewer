# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | He, Kou and Wang, PSS RRL 7, 50 (2013) | abstract | could not open (publisher PDF HTTP 403; web search found no copy) | none | kept as unverified; no statement of the review rests on it |

Valid: C-001 to C-008 and C-010 (9 sources). `verify_citations.py` matched all 10 records, including C-009 and C-010, whose records had been written from memory. The quotations for C-001 to C-008 were matched mechanically against the opened copies. C-010 was checked on its abstract (Crossref). For C-006 the published abstract was also read.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-05 | C = −6 at ν = −0.23 (3 T), −0.43 (5.5 T) | −0.234, −0.428 | 6eB/h ÷ (7.45×10¹²/4 cm⁻²) | yes |
| B-05 | red lines at −0.13, −0.83 | −0.13, −0.83 | Fig. 2D, E and S6 at 300 dpi | yes |
| B-02 | raw Ryx 2.5 to 3% off; within 2% only above 6 T | at most 2.4%; within 2% above about 5.3 T | pixel reading of Fig. 2C, 600 dpi, ticks and dashed line as calibration | no, corrected |
| B-02, C-03 | antisymmetrized −0.173 to −0.175, 3.6 to 5% off | −0.171 to −0.174, 2.8 to 4.2% (3 to 8 T) | pixel reading of Fig. S7D, 300 dpi, same calibration | no, corrected |
| C-03 | 60/4302 = 1.4%, 125/4302 = 2.9% | 1.39%, 2.91% | h/6e² = 4302 Ω | yes |
| C-03 | antisymmetrized minus raw matches Sec. S5 | 60 to 120 Ω | difference of the two readings, 3 to 8 T | yes |
| B-06 | 3 T fit spans half a decade, Δ/2kBT 0.6 to 2 | 0.54 decade; 0.58 to 1.97 | log10(1500/430); Δ/2kB = 6.8 K, 1/T = 0.085 to 0.29 K⁻¹ | yes |
| B-07 | upper axis slope −0.145 per T, fan −0.078 | −0.143, −0.078 | −0.5/(5.94 − 2.44) T; 0.234/3 | yes |
| A-06 | correction not 10 times below 0.02° at 0.7% strain | 0.005° (uniaxial), 0.013° (biaxial) | 1.79 × 0.007 × 0.42; 1.79 × 0.007 | yes |
| C-05 | excursions 4 to 8% (300 mK); within 10% | about 4 to 7% at 300 mK; up to 14% at 37 mK | Figs. S8D, S9D by eye | no, corrected |

## 3. Quotations

Claim texts were compared with the paper's text by `build_claims.py --paper`; 27 of 30 matched exactly. The other three (A-01, A-05, D-04) were checked by hand against the raw page text and differ only by line-end hyphenation, a page or column break, or symbols. The claim texts of B-02, B-05, B-06, C-03, C-04, E-01, E-02 and E-04 were also read against the page text.

## 4. Consistency

`claims.json` was built from the registry and the blocks. The only verdict that differs from the draft synthesis is E-05, changed here in the block and the table together.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-02 | The raw data of Fig. 2C stay within about 2.4% of −h/6e², and Sec. S5 puts the antisymmetrized offset down to gain drift | partly; the numbers were overstated | numbers corrected; verdict and Major kept, since the antisymmetrized data are up to 4.2% off and the gain explanation has no budget | — |
| B-05 | D and E are from another cool-down (Fig. 2 caption), so the gate offset may differ | yes, in the block: one offset cannot give both +0.10 and −0.40 | none | — |
| B-06 | The marked minima are the C = −6 state with a mislabelled axis | yes, in I-2 | none; the paper does not let a reader confirm it | — |
| C-03 | The percentages describe the size of the correction | yes, in the block; the sentence calls them deviations from quantization, and Fig. S7D reaches 4.2% | none | — |
| C-04 | Lock-in and preamplifier gain errors of a few percent are ordinary | yes: possible, but not measured, and Ref. [60] does not give it | none; Major kept because this is the only reason offered for the offset behind B-02 | — |
| E-01 | The same device showed an unquantized AHE, so walls are present and must now be gapped; a network would need fine tuning | yes, in the block; supermoiré may differ between cool-downs and one contact configuration is shown | none; a judgement, Medium confidence | — |
| E-02 | Device 3 also reads Ryx = −0.16 h/e², near −h/6e² (Sec. S8) | no | answered with evidence: extremum of a very faint feature at Rxx of several kΩ (Fig. S25) | — |
| E-04 | The paper words p. 3 as a proposal | yes; the Discussion states it as fact | none | — |

No severity was changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Readings of Fig. S7D too high by about 0.001 h/e² | −0.171 to −0.174, 2.8 to 4.2%; narrower statement "within about 4%" | 00, group_B, group_C, group_E, 05, 06 | B-02, C-03, C-04, E-01 | no |
| 2 | Raw Ryx said to be 2.5 to 3% off and within 2% only above 6 T | at most 2.4%; within 2% above about 5.3 T | 00, group_B, 06 | B-02, B-04 | no |
| 3 | Device 3 Hall value of Sec. S8 omitted | added and weighed | group_C, group_E, 06 | C-07, E-02 | no |
| 4 | Device 2 Hall value located in Fig. S23F | Fig. S24B | group_C | C-07 | no |
| 5 | Low-temperature excursions | about 4 to 7% (300 mK), up to 14% (37 mK) | group_C | C-05 | no |
| 6 | E-05 judged without the abstract of Ref. [37], which was reachable | abstract read; twins and quantization each documented, not in the same samples | group_E, citations, 01, 06 | E-05 | yes: Cannot Evaluate (Low) to Partially Supported (Medium), Minor |

Final sweep: no source was marked as an error.

Not rechecked (cosmetic remarks with no Major finding behind them): the eV/meV axis labels of Figs. S13 and S16–S21, and the "Device 4" label of Fig. S22.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009 (Ref. [39]); none.
