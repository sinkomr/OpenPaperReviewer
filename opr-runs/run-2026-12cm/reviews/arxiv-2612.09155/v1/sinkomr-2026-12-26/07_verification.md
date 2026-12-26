# Verification log

Done in a fresh context: yes
Web access: yes (many publisher, repository and standards hosts blocked by network policy)

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-004 | Almutlaqah et al. | abstract | error | misattributed (year 2024; volume year is 2025, online 2024) | patched in citations.json, 01, F-01 block and synthesis |
| C-006 | Xu et al. 2012 | metadata | could not open | - | stays unverified; no finding rests on it |
| C-007 | Gastaldini et al. 2009 | metadata | could not open | - | stays unverified; no finding rests on it |
| C-008 | Cyr et al. 2006 | metadata | could not open | - | stays unverified; no finding rests on it |

Valid: C-001, C-002, C-003, C-005, C-009 (5 sources). Abstracts of C-001 to C-005 and C-009 were fetched again from OpenAlex. C-009 (cited as [43]) was also opened in full from PubMed Central, which changed what F-03 says about it. The record lookup on all nine DOIs gave one mismatch (C-004) before the correction and none after. The claim in 01 that the record for [2] begins with a different first author was confirmed against OpenAlex.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-02 bound for OR5 | 7.7 % | 7.66 % | 0.95 × 2.8 + 5 | yes |
| B-02 implied ash residues | 93, 53, 62, 55, 48 % | 93.0, 52.7, 61.7, 54.8, 48.2 | (IR − (1−r)·2.8)/r | yes |
| C-04, C-05 η without SP | 1.04 to 0.98 | 1.04, 1.07, 1.13, 1.13, 1.02, 0.98 | f/((1−r)·46.44), Fig. 6(c) | yes |
| C-05 η with SP | 0.95 to 1.08 | 0.95, 0.99, 0.96, 0.98, 1.02, 1.08 | f/((1−r)·49.97), Fig. 6(d) | yes |
| C-05 water/binder with SP | not stated before | 0.39, 0.40, 0.40, 0.40, 0.40, 0.41, 0.42 | water/200 g, Table S1 | added |
| E-01 DC and impedance ratios | 48 and 19 | 48.2 and 18.9 | 1.97e6/4.09e4; 1.7e7/9e5 | yes |
| E-01 impedance ρ over DC ρ | 21-150, 1700-12000, 8-60, 340-2400 | 21-149, 1700-12100, 8.2-59, 340-2450 | R × (0.95 to 6.8 cm) over Fig. 7(a) 28-day values | yes |
| E-01 A/L needed to match DC | not stated before | 0.045 and 0.12 cm | 4.09e4/9e5; 1.97e6/1.7e7 | added |
| E-02 dried ratios | 1.05, 3.3, 3.9 | 1.05, 3.25, 3.92 | Fig. 7(d) labels | yes |
| E-02, E-06 OR25+SP, (c) against (d) | about 35 | about 32-40 | about 6e9 read from (c) / 1.68e8 | yes |
| A-05 expected OR25 TGA loss | 8.4 against 4.2 % | 8.38 against 4.2 | 0.75 × 10.1 + 0.25 × 3.2 | yes |
| A-04 OPC loss over LOI | about four times | 3.8 | 10.1/2.63 | yes |
| D-05 Si in SiO2 | 46.7 % | 46.7 % | 28.09/60.08 | yes |
| F-03 [43] RHA20 at 28 days | −5.39 % | −5.40 % | 61.50/65.01 − 1 | yes |
| C-07 absorption reduction | 34 % | 33.7 % | (20.36 − 13.5)/20.36 | yes |
| C-06 share of SP control | 75.5 % | 75.5 % | 37.75/49.97 | yes |

Figures 4 (EDS), 6, 7, 8 and S1 and Table III were looked at again; the values the Major and Contradicted findings use read as recorded.

## 3. Quotations

All 36 claim texts were matched mechanically against the reading-order extraction: 36 exact, none unmatched. The quoted Table III entries and the §III.E.1 phrase used in E-02 were checked against the text. Other paraphrases of the paper in the blocks were not matched one by one.

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks; before and after the corrections no claim differed between block, synthesis table and `claims.json`. One wording problem: the synthesis said retention above dilution was seen "in one series", although 30 % with SP also lies above it (1.08).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-02 | The claim is the rising trend; §III.C says the residue "generally increases"; no conclusion is built on the values. | partly | answered with evidence: the abstract and conclusion quote the endpoints as measured, and a headline claim that survives only as a trend is Major by the rubric | — |
| C-05 | The wording is hedged ("consistent with", "possible"), and §III.D calls the baseline empirical. | partly | answered with evidence: that caveat concerns reaction, not the share given to filler; narrower statement reworded to include the 30 % SP point; confidence High to Medium | — |
| E-01 | The claim states only a direction, and DC and impedance both give OR25 above OPC (48 and 19 times). | no | answered with evidence: the paper attributes the OPC+SP reversal to moisture and polarization (§III.E.2), and saturation is not stated for the OPC-OR25 pair; verdict and severity kept, confidence High to Medium; geometry wording corrected | — |
| E-02 | "Their" means OPC and OR25; the body states the age; they are equal at 28 days; the panel mismatch is in the SP pastes. | no | verdict lowered to Supported, severity removed (was Partially Supported, Major), confidence High to Medium | §III.E.1, p. 11 ("after 28 days of curing, OPC and OR25 exhibit comparable ρ under thermally dried conditions") and Fig. 7(d): 1.64 against 1.72 × 10⁹ Ω·cm; at 3 days OR25 is lower than OPC, so the conclusion that drying removes its excess holds at both ages. The (c)/(d) mismatch stays as E-06. |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-02 rated on the SP pair and on a panel mismatch that the claim does not concern | Re-judged; Major finding removed; mismatch listed with the minor points; issues renumbered I-1 to I-3 | group_E, synthesis, 05 | E-02, E-03 (wording) | E-02: Partially Supported/Major to Supported |
| 2 | Table III row for [43] recorded as unchecked; the full text is openly available and reports a loss at 20 % | Added to F-03; confidence Medium to High | group_F, ref_43, citations.json, synthesis | F-03 | no |
| 3 | A/L range stated "whichever faces carry the electrodes", although the electrodes are embedded meshes of unstated size | Stated as an assumption; needed A/L given | group_E, synthesis | E-01 | no (confidence) |
| 4 | SP series described without its nearly constant water/binder, and "one series" overstated | Reworded | group_C, synthesis | C-05 | no (confidence) |
| 5 | [34] said not to match the standard, without noting it may be the threshold's source | Reworded | group_A, synthesis | A-06 | no |
| 6 | Caption already names the standards for the dotted lines | Request reworded to which standard applies | synthesis | C-02 | no |
| 7 | Year of Almutlaqah et al. | 2025 (online 2024) | citations.json, 01, group_F, synthesis | F-01 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: Xu et al. 2012 (the paper's use of [24] for crystallization temperature; A-02 and A-03 rest on the paper's own patterns), Gastaldini et al. 2009 (the paper's use of [55]; no verdict), Cyr et al. 2006 (benchmark for inert-filler controls in the checklist and methods, marked there as unverified judgement; C-05 rests on the paper's own data). The IS standards were not opened (A-06 is Cannot Evaluate for that reason). The D-02 remark on cristobalite bands is from recollection. Zareei et al. and Noaman et al. were read as abstracts only.
