# Verification log

Done in a fresh context: yes
Web access: yes

Method of checking: record lookup (`verify_citations.py`: 8 identifiers match, 3 entries have none), claim-text match (`build_claims.py`), the paper's PDF read in full, Figs. 1c, 3, 4b,c and 5 re-rendered, quotations of [37], [39], [40] searched in the arXiv copies, abstracts of [53], [57], [60] and Buron et al. fetched from OpenAlex.

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | JCGM 100:2008 | metadata | could not open (not tried beyond the record) | — | kept, marked "not opened" in Methods, Topic 3; no verdict rests on it |
| C-007 | Buron et al. 2012 | abstract | error | unsupported (wording: the abstract says the method "has potential", not that it is established) | patched in E-01 and the reference triage |
| C-009, C-010, C-011 | paper's refs. [54]–[56] | none | could not open (not tried) | — | entries added; the B-08 block no longer describes their content beyond the paper's use; no verdict rests on them |

Valid: C-001, C-002, C-003, C-004, C-006 (5 sources). C-008 (ref. [53]) was missing from the table and has been added: record matches, abstract opened, the transmission formula is not in it, so it stays unverified; nothing rests on it.

References [47]–[50] and others listed in the Phase 1 triage are the paper's bibliography, not evidence used by the review, and have no entries. Their record checks were not repeated.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-02, I-2: δLk0 | +0.4 %, +8.8 % | +0.35 %, +8.8 % | 2.85/2.84; 3.09/2.84 | yes |
| D-02, I-2: δRs | −2.7 %, +3.9 % | same | re-read from Fig. 1c, post-dicing | yes |
| D-02: D5/D1 ratios | 1.084; 1.068; 1.087 | same | 3.09/2.85; 1.039/0.973; 26.2/24.1 | yes |
| D-02: Rs/Δ0 prediction | 1.055, 0.979 | 1.055, 0.980 | (26.2/25.0)/(32.33/32.55); (24.1/25.0)/(32.04/32.55) | yes |
| B-07, I-1 | factor 2.2 | 2.16 | 2.66/1.23 | yes |
| B-05 | 1.4–2.3 | 1.44, 2.27 | 1.77/1.23; 2.50/1.10 | yes |
| A-01, I-1: resistivity | 17–35 % | 17 %, 35 % | 134.1/114.3; 136.8/101.6 µΩ·cm (Rs × 50 nm) | yes |
| C-05 | 2.54, 2.59, 2.74 pH/sq; 10–13 % | same; 9.7–12.8 % | ħRs/(πΔ0), Δ0 = hc × (2Δ0/2) | yes; "about 10 %" made "10–13 %" |
| A-03 | Rs ≈ 27 Ω/sq | 26.6 | T = 4n²/(1+n²+Z0/Rs)², T = 0.065 | yes |
| D-01 | r ≈ 0.9 | 0.90 | Pearson, three pairs | yes |
| C-06 | 0.9 %, 1.6 % | 0.94 %, 1.57 % | 0.13/13.80; 0.51/32.55 | yes |
| C-06: raw-point differences in Fig. 5b | up to about 2 cm⁻¹ | about 2.7 cm⁻¹ at 12 K | re-read | no; corrected to about 3 |
| Topic 2: Δd = 10 µm | 0.23 rad, ~2 % in σ2 | 0.23 rad, 2.3 % | 2π·15·2.44·0.001; 0.23 × (1+n)/(Z0 d) / σ2 | yes |

## 3. Quotations

All 32 claim texts were matched against the paper's text: 28 exactly. A-05, B-08, C-03 and E-02 were not matched mechanically (subscripts, line-break hyphens) and were checked by eye against the PDF; all four are verbatim and correctly located. Quotations from [37], [39], [40], [57] and Buron et al. are verbatim in the copies or abstracts read. The C-006 quotation did not show the temperature law it is cited for and was replaced by the sentence of the abstract that does.

## 4. Consistency

No difference between scrutiny blocks and the synthesis table before the corrections. After them `claims.json` was rebuilt from the registry and blocks and checked again.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-05 | "Device" includes its recipe, so power, flow and rotation belong to the comparison; every device A value exceeds the device B values over equal area (Sec. II; Fig. 3l). | partly | reply added to the block; verdict and severity kept; confidence High → Medium (two wafers per device is a judgement experts might weigh differently) | — |
| B-07 | The results section limits the statement to the central area (Sec. III.A, p. 4: "in such an area"). | no | reply added to the block and I-1; kept at Major: the conclusion (Sec. IV) drops the limit, and a headline claim that holds only in a narrower form is Major | — |
| D-02 | One error of a few per cent in the Lk0 of D3 would bring both pieces into line; D5/D1 agrees with DC Rs; Sec. III.B says only "positively correlated … (especially D5)". | yes, block D-02 and I-2 | none. The abstract says "match", and without an uncertainty the D3 explanation cannot be tested | — |
| E-02 | The D5/D1 Lk0 ratio (1.084) agrees with DC Rs (1.087), so a variation of several per cent is resolved (Figs. 5a, 5f). | partly | reply added to the block; verdict and severity kept (one pair, no uncertainty, gap variation not resolved, "prove"); confidence High → Medium | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-03 was judged Contradicted, but at 10 K the data follow the MB thermal term, which gives more than half of the signal above about 10 cm⁻¹ (Fig. 4b); a narrower form of the sentence holds. The strongest reply from the paper is that 10 K curve. | Contradicted → Partially Supported; severity Minor and confidence High unchanged. The excess at 4.5 K and at low frequency stays as the finding (Fig. 4b). Added that the 4.5 K points fall to the axis or below inside the fit window. | group_C.md, 06_synthesis.md, claims.json | C-03 | yes |
| 2 | B-05 and E-02 confidence | High → Medium | group_B.md, group_E.md, 06_synthesis.md | B-05, E-02 | no |
| 3 | Replies to Major findings not stated | added to blocks and I-1 | group_B.md, group_E.md, 06_synthesis.md | B-05, B-07, E-02 | no |
| 4 | Wafer mapping "established" for graphene overstated the abstract | reworded | group_E.md, 01_checklist_and_references.md, citations.json | E-01 | no |
| 5 | "about 10 %" and "about 2 cm⁻¹" | "10–13 %", "about 3 cm⁻¹" | group_C.md, 05_methods.md | C-05, C-06 | no |
| 6 | [40] described as writing ν only as a frequency (its main text uses wavenumber) | limited to its supplement formula | ref_40.md | D-03 | no |
| 7 | C-001 marked unverified although its abstract was opened and supports what the review states from it | confirmed, with a note that the 20 nm figure is not settled | citations.json, 06_synthesis.md | B-09 | no |
| 8 | [53]–[56] missing from the citations table; C-006 quotation | entries added; quotation replaced | citations.json, 06_synthesis.md | B-08, C-07 | no |
| 9 | JCGM cited in Methods without saying it was not opened | marked | 05_methods.md | — | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error in the overstated form.

## 7. Outcome

Citation verification: partial.

Sources still unverified and the statements that rest on them: JCGM 100:2008 (the checklist benchmark that compared quantities need uncertainties; no verdict rests on it); [53] (only that its abstract was read); [54]–[56] (none). The 20 nm figure the paper takes from [57] remains unchecked (B-09, Cannot Evaluate).

Final verdicts: 13 Supported, 16 Partially Supported, 2 Unsupported, 0 Contradicted, 1 Cannot Evaluate. Severities: 0 Critical, 4 Major, 14 Minor, 1 Cosmetic.
