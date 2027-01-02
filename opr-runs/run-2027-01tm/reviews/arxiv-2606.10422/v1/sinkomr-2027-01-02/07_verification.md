# Verification log

Done in a fresh context: yes (a separate agent that had the phase files and the review's output, not the reasoning behind them)
Web access: yes

## 1. Sources

Records of all 14 entries were looked up with `verify_citations.py`: 14 matches (the C-006 title, which the registry returns with markup, was compared by hand). Supporting quotations were matched against the downloaded texts; C-009 by search of its preprint; the abstracts of C-010 and C-011 were re-read through OpenAlex. No other source cited in phases 1 to 6 was found without an entry.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-013 | Xia et al., arXiv:2608.26252v1 | full_text | error | unsupported | The review presented unquantized AHE in helical trilayer graphene as this source's report, and the recorded quotation was the expectation its abstract goes on to overturn. Reworded: the source describes earlier observations as consistent with a network; its own result is quantized. D-05 unchanged. |

Valid: C-001 to C-012, C-014 (13 sources).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-01 | C = 0.96 ± 0.05 | 0.956 | 0.0047 /T × 4.92e12 cm⁻² ÷ (e/h = 2.418e10 cm⁻²/T) | yes |
| E-01, second reading of the ridge | positions 5 and 15 T | 1.04 | (0.647 − 0.596)/10 = 0.0051 /T; × 4.92e12 / 2.418e10 | yes, within the stated ±0.1 |
| E-03 | cut meets the line near 10.5 T | 10.5 T | (0.6667 − 0.615)/0.0049 | yes |
| C-03 | drops of 52, 50, 38% | 52, 50, 38% | 1 − 6/12.4; 1 − 2.5/5; 1 − 1.85/3 | yes |
| Methods, Topic 2 | 1 mV, about 11 K | 1 mV, 11.6 K | 10 nA × 100 kΩ; ÷ k_B/e | yes |
| C-02 | Rxx ≈ 50 kΩ is about 2h/e² | 51.6 kΩ | 2 × 25.8 kΩ | yes |
| C-07 | crossing at ν ≈ −1.2 | −1.2 | Fig. 2c re-read at 300 dpi | yes |
| C-05 | step of 30–40 Ω at (−1.9, 0.4) | about 60 Ω | Fig. 2h re-read: about +30 to −30 Ω | no, corrected |

## 3. Quotations

All 42 claim texts were matched mechanically against the paper's raw text: 34 exact, 4 as words only, 4 not found. The eight were compared by hand.

- C-01, D-07, D-08: verbatim apart from line breaks and hyphenation.
- A-05, B-07, C-02, E-06: verbatim apart from page numbers, Ω extracted as "W", and a trailing figure pointer.
- B-06: not verbatim. The paper has "indicate excellent twist-angle matching", the registry had "indicating". Corrected in the registry and the block.

## 4. Consistency

`claims.json` was built from the registry and the scrutiny blocks. The synthesis table was updated for the four rating changes below. The synthesis appendix listed C-013 as confirmed; it now reads corrected.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-06 | The claim is what the MD simulation indicates; Fig. 1d and Methods give it | yes: no relaxed-structure data, energy or area ratio | none | — |
| C-01 | Hysteresis is shown at four points of the triangle, weakly also at (−1.7, 0.3); the headline magnetism rests on ν = −1 | partly | severity lowered to Minor | Conclusion (p.8) and the summary of findings (p.2) do not rest on the fishtail; the ν = −1 state is shown in Fig. 2g,h and Fig. 3c, so every headline conclusion stands when the extension is marked as tentative |
| C-05 | Same; Fig. 2f is labelled schematic; the Rxy offset at (−1.7, 0.3) is visible | partly: the offset was understated | severity lowered to Minor | Same passages: neither p.2 nor p.8 lists the ferromagnetic metal, so a caveat on it leaves the conclusions as written |
| D-05 | The abstract says only "consistent with" and p.6 calls it a possible picture | yes; p.2 and the title say observed | none | — |
| D-06 | p.6 offers it as "A possible microscopic picture" | yes: the abstract and p.6 still state that the imbalance produces the value, with no calculation | none (percolation caveat added) | — |
| D-08 | p.6 says the interfaces "may support" helical modes, p.2 "may host"; the Conclusion does not use the ν = −2 state | partly; one argument was wrong (see below) | severity lowered to Minor | p.2 ("may host helical boundary-mode networks") and Conclusion (p.8): no conclusion depends on the ν = −2 mosaic, so restating it as a possibility suffices. The verdict stays Unsupported |
| E-04 | The Středa slope identifies C = +1; the paper states the unusual Rxx and explains it by a network | yes | severity unchanged; confidence High to Medium, since experts may weigh a Středa slope alone differently | — |
| F-01 | "Absent in the twisted bilayers" means at comparable angle (p.3, p.5 speak of comparable angles) | yes, by the narrower form | none: the abstract's wording is unrestricted | — |
| F-02 | A platform claim may rest on theory plus transport | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-013 misdescribed | Reworded; status corrected | group_D.md, 06_synthesis.md, citations.json | D-05 | no |
| 2 | D-08 said the ν = −2 stripe runs into layer-polarized sectors; in Fig. 2b it stays in region III, and no Δ–D conversion links it to the C = 0 range | Argument replaced; ED Fig. 1d–f dropped from the basis; severity Major to Minor | group_D.md, 06_synthesis.md | D-08 | no |
| 3 | Hysteresis at (−1.24, −0.15) omitted | Added | group_C.md, 06_synthesis.md | C-01 | no; severity Major to Minor |
| 4 | Rxy offset at (−1.7, 0.3) called noise; step size at (−1.9, 0.4) too small | Corrected | group_C.md | C-05 | no; severity Major to Minor |
| 5 | Percolation estimate did not say that domains meet at αα junctions | Caveat added | group_D.md, 06_synthesis.md | D-06 | no |
| 6 | B-06 quotation not verbatim | Corrected | 02_claims_registry.md, group_B.md, claims.json | B-06 | no |
| 7 | E-04 confidence too high for a judgement call | High to Medium | group_E.md, 06_synthesis.md | E-04 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source in the way marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-010 and C-011 were read as abstracts only; C-001, C-004, C-006, C-007, C-009 and C-014 as preprints. The antiferromagnetism statement attributed by the paper to its ref. 9 was not found in that preprint (recorded under B-05).
