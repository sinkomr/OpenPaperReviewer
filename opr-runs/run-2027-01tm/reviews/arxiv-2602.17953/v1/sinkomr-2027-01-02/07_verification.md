# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was found in error and none needed could not be opened.

Valid: C-001 to C-011 (11 sources). Records: `verify_citations.py` reports 11 matches (C-006 and C-011 titles contain markup; compared by hand).

- Quotation matched in the fetched full text: C-001, C-002, C-005, C-006, C-010. C-008 was fetched again from Europe PMC (PMC11035706) and the 0.28 M statement found.
- Abstract re-read through OpenAlex and quotation matched: C-003, C-004, C-007, C-009, C-011. Their full texts were not opened.
- C-006: ρ(300 K) of 30-52 µΩ·cm recomputed from ρ0 × RRR.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1 predicted Hall changes (10⁻⁴ Ω) | 0.060, 0.025, 0.027, 0.010 | same | RH × 10 T / t | yes |
| I-1, Fig. 1e slopes | 0.048, 0.025, 0.065, 0.062 | 0.045, 0.024, 0.064, 0.060 | colour-pixel fit on the embedded 200 dpi image; 86.6 px per 10⁻⁴ Ω | yes, within ±0.02; the Pd0.4 trace is bent (0.01 below 0 T, 0.10 above, per 10 T) |
| B-05 carrier concentration from slope | 1.7×10²⁸ m⁻³ | 1.7×10²⁸ | B/(e t ΔR) | yes |
| I-1 resistivity (µΩ·cm) | 0.74, 38, 29 | same | RH/μ | yes |
| B-06 mobility ratio | 8.9 | 8.9 | 8.36/0.941 | yes |
| C-02 selectivities | 73.2/89.0, 73.2/84.6, 62.8/78.5 % | same; Fig. 4a,b, S8d bars re-read | formulas in the block | yes |
| C-03 carbon rates | 850, 43, 30 | 850, 43, 29 | 2C2H4 + CH4 + CO | yes |
| C-03 CO2 consumed and held | 0.43 mmol; about 20 mmol | 0.43; 22 | 850×0.1×5; 80 mL × 0.28 M | yes |
| C-08 area and particle size | 4×10⁻⁴ m²/g; 9 nm; 180 m²/g | same | 2/(ρt); 6/(ρS); n × 0.17 nm² | yes |
| C-10 photon number, AQE | 1.27×10²²; 0.93 % | same | P t λ/hc; 12n N_A/N | yes |
| D-01 spans | 6.2 and 5.1 mT | same | line positions re-read; 2aN + aH | yes |
| D-06 energies | 3.41, 4.53, 2.95 eV | same; Fig. 6c re-read | differences of levels; hc/420 nm | yes |

## 3. Quotations

`build_claims.py --paper` matched 37 of 39 claim texts exactly, C-06 as words only and did not find D-01. Both were checked by hand: C-06 reads 89.3% as quoted; D-01 differs only by a line-break hyphen ("DMPO-trapped"). The D-06 wording and the abstract's 40 % sentence were seen in the text.

## 4. Consistency

Before the corrections, scrutiny blocks and the synthesis table agreed as far as read. `claims.json` was rebuilt from the registry and blocks after the corrections. The run record said citation verification "partial" and the synthesis "all"; under the rubric every listed source is confirmed, so both now say "all".

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-05 | The negative-field half of the Pd0.4 trace has the tabulated slope | no | answered in part: the bend is now stated, the Pd0.6 trace is straight and 2.4 times too steep, ρ stays implausible; confidence lowered to Medium; severity Major kept | — |
| B-06 | 40 % is a slip; Table S2 gives a larger gain | yes | none: the table's companion Hall values conflict with Fig. 1e, so no narrower gain is established; Critical kept | — |
| E-01 | Tabulated n and rate rise together | yes | none: not proportional, and the alloy n is disputed; Critical kept | — |
| E-02 | Composition of a semimetal family tunes C2H4 output | yes | none: that restates C-01 without any Dirac or electronic-structure role; Critical kept (a judgement experts might weigh differently; confidence stays Medium) | — |
| D-05 | Only the alloys give C2H4; Fig. S14 compares *CO-CO binding | no | verdict lowered to Partially Supported, severity Critical to Major | Fig. 4a,b and Sec. 2.4: C2H4 only over the alloys, so the narrower statement that alloying favours C-C coupling stands |
| D-01 | The text says only "might be" | no | severity Major to Minor | Sec. 2.5, p.15 hedges the assignment; abstract and conclusion do not use it |
| C-04 | Ar in place of CO2 gives no carbon product | partly (C-01 only) | severity Major to Minor | Sec. 2.4 and Fig. S7a control 1, with labelled ions in Fig. S6c: the conclusion that products need CO2 stands, with the missing 13C fraction as a caveat |
| A-04 | A single-phase substitutional alloy necessarily has mixed Pd, Pt neighbourhoods | no | severity Major to Minor | Sec. 2.2, Fig. S1, Fig. 2, Fig. S3: the units are expected, and the EXAFS gaps call for a caveat |
| C-01 | Reproduced across panels with controls | yes | none; Fig. S7a values added | — |
| C-02 | One data set gives both quoted selectivities | yes | none | — |
| C-03 | "Conversion" may be defined differently | yes | none | — |
| C-07 | Cited works establish node arcs | yes | none | — |
| C-08 | The charge may have been ground | yes | none | — |
| C-10 | An unstated geometry may reconcile the example | yes | none | — |
| D-03, D-04 | Assignments follow literature; Fig. S14 compares alloys | yes | none | — |
| D-06 | Methane is minor experimentally (Fig. 4a) | yes | none: the failure is of the computed argument | — |
| D-08, A-05 | Charge redistribution is plausible | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-05 ignored that only the alloys give C2H4 and that Fig. S14 has *CO-CO values for all slabs | block, issue I-3, headline table rewritten | group_D, synthesis | D-05 | yes: Unsupported/Critical/High to Partially Supported/Major/Medium; headline now "established in part" |
| 2 | Bent Pd0.4 Hall trace not disclosed | stated in B-05, E-01, I-1, limits | group_B, group_E, synthesis | B-05, E-01 | no; B-05 confidence High to Medium |
| 3 | Ar and no-TEOA controls of Fig. S7a underused; methods text asked for an Ar blank that exists | added | group_C, synthesis, 05_methods | C-01, C-04, C-05 | no; C-04 Major to Minor |
| 4 | Severity above the rubric's test | D-01 and A-04 to Minor; former isotope issue moved to section 4 | group_A, group_D, synthesis | D-01, A-04 | no |
| 5 | Smallest set of experiments included the DFT item, no longer tied to a Critical finding | reordered, items 1 to 3 | synthesis | D-05 | no |
| 6 | "Both alloys... make 4-5 times more CH4" misread C-09 (it is the Pd0.4 alloy) | corrected | synthesis | C-09 | no |
| 7 | Citation-verification line inconsistent | set to "all" | run.json | — | no |

The helper scripts outside the review folder (`gen.py`, `gen3.py`) were not updated; rerunning them would undo these edits.

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none listed in `citations.json`. C-003, C-004, C-007, C-009 and C-011 were read as abstracts only. The mass-spectrum remark (C-04) and the DFT standard-practice statement (methods Topic 7) are marked unverified judgement, and the metallic radii in A-03 are recalled. References not on the reading list were not opened or record-checked.
