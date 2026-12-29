# Verification log

Done in a fresh context: yes
Web access: yes (sources checked in the copies downloaded by the earlier phases, from the arXiv URLs in citations.json; records looked up with verify_citations.py)

## 1. Sources

No source was in error or could not be opened.

Valid: C-001 to C-012 (12 sources; C-010 and C-011 at abstract level). All 12 records match. Each recorded quotation was matched against the source's text; those of C-001, C-002, C-005, C-008 and C-009 were replaced by ones that bear more directly on the statement supported.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-08 | K width 1.6 to 1.9 times H | 1.61, 1.94 | 0.066/0.041; 0.066/0.034 (0.041, 0.066 re-read from Fig. 2a-b) | yes |
| C-02, C-03 | area ratio about 1.4 | 1.40 | (300×0.041)/(133×0.066) | yes |
| C-03 | Fig. 1 total ratio about 1.6 | 1.61 | (302×0.036)/(199×0.034) | yes |
| C-05 | Ic ratios 1.9 and 3.3; integrated near 2 | 1.94, 3.3, about 2.1 | 188/97; 250/75; (250×0.041)/(75×134/130×0.066) | yes |
| D-09 | about 1.4 combined standard errors | 1.41 | (0.5−0.3)/√(0.1²+0.1²) | yes |
| B-04 | about 11 Å | 10.7 Å | √(0.12²−0.035²)=0.115; 3.85/(2π×0.0574) | yes |
| A-03 convention | reproduces 15 Å | 14.8 Å | √(0.09²−0.035²)=0.083; 3.85/(2π×0.0415) | yes |
| B-03 | 35 Å; 80 Å needs 0.015 r.l.u. | 35 Å; 82 Å | 3.85/(2π×0.0175); 3.85/(2π×0.0075) | yes |
| C-10 | about 0.1 mbarn at p = 0.16 | about 0.1 | read from ref. 18, Fig. 4d | yes |
| F-04 | interpolated onset 170 to 180 K | about 165 K from the paper's Fig. 3d | points near (0.06, 176 K) and (0.08, 157 K) | no, corrected |

## 3. Quotations

The 48 claim texts were matched with paper.txt by build_claims.py: 46 exact, F-03 as words only (spacing in "(0.5,0.5)"), A-03 not found because of the subscript and line breaks in the text extraction. Both were compared by hand and agree with p. 4 and the abstract. Neither belongs to a Critical or Major finding.

## 4. Consistency

No differences between blocks, synthesis table and claims.json were found before the changes below; claims.json was built from the blocks after them.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-08 | The sentence names only Fig. 1f, the H-scan, which Fig. 2a matches; the broader Thales resolution is stated | no | verdict Contradicted to Partially Supported, confidence High to Medium; severity Major to Minor | p. 6: "broader longitudinal instrumental resolution of Thales compared with IN12". The limitation is stated and no conclusion rests on the widths agreeing |
| C-02 | The paper says 2.1 differs from the HK-plane result, discusses resolution, and does not build on 2.1 | partly | severity lowered to Minor | pp. 5-6 (the ratio differs; resolution); pp. 8-9 use a factor of two. The imbalance survives; the headline wording is judged under C-03 |
| C-05 | The factor 3 is attributed at least in part to resolution, and the model uses 2 | partly | severity lowered to Minor | p. 6 and pp. 8-9 ("twice larger along a* than b*"), which rests on the supported Fig. 1 ratio |
| C-03 | Equal-width data on one instrument give an Ic ratio near 2, which is strong | yes | none: the total imbalance is about 1.4 to 1.6, so the headline wording must be weakened | — |
| D-09 | The null is backed by a bound of 0.05 mbarn, and both intensities carry errors | yes | none: one reflection, and the growth is within about 1.4 standard errors | — |
| E-01 | The abstract says only "support"; c-polarization disfavours Cu spins; short range is stated in the introduction | yes | none | — |
| F-04 | Fig. 3d shows the onsets together with error bars, and they agree roughly | no; the review said Tmag had no uncertainty | text corrected; severity lowered to Minor | Fig. 3d (p. 19): Tmag about 200 K with an error bar, nematic points from about 155 to 215 K around this doping. "Same temperature range" survives; the weakness of the link is judged under F-06 |
| F-06 | Direction and temperature range both agree | yes | none: no nematic quantity measured and no coupling shown | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-08 read the sentence more broadly, and with more certainty, than it is written | Partially Supported, Minor, Medium | group_B, 06 | B-08 | yes |
| 2 | Severity of stated-caveat ratios | Major to Minor | group_C, 06 | C-02, C-05 | no |
| 3 | F-04 omitted the error bar in Fig. 3d and gave a high interpolated value | Text and summary corrected; Major to Minor | group_F, 06 | F-04 | no |
| 4 | Ref. 18 was listed as support for in-plane isotropy, but its sample is twinned and it says it cannot show this | Stated in B-07; removed from its basis | group_B, 06, ref_34, citations.json | B-07 | no |
| 5 | Headings of findings I-1 and I-3 and the minor-points list did not reflect the new severities | Updated | 06 | B-08, C-02, C-05, F-04 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none.
