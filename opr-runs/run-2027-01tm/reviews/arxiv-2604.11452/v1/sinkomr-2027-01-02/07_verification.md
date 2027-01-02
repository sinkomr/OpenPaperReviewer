# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| — | none | — | — | — | — |

Valid: C-001 to C-016 (16 sources). C-011 (author correction to [8]) was cited without an entry and was added in this phase.

How they were checked: all 16 records match an identifier lookup. The quotations of C-001, C-002, C-003, C-009, C-010 and C-012 were matched against the downloaded copies. Figures behind the Major findings were looked at again in C-001 (Figs. 1 and 3) and C-002 (Figs. 1 and 4); the Fe3GeTe2 abstract (C-008) was fetched again. Several sources are confirmed at abstract level only; for C-006 and C-007 this covers the description of the study, not the Table 1 value.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1 identity | (CD−AB)/2 equals (CA−DB)/2 to about 0.5 Ω | within 0.5 Ω of the paper's plotted calculation at the tabulated fields; within about 1 Ω of Hall values read directly | +215 Oe: (30.0+11.1)/2 = 20.55 against calc 20.7; +235: 16.9 against 17.35; −200: −22.55 against −22.3 | yes |
| I-1 table, D-02 | edge half sum +2.4, +9.5, +8.3, −4.4 Ω | +2.4, +9.45, +8.3, −4.35 | (AB+CD)/2 from values re-digitized from the embedded Fig. 4 image | yes |
| D-05 | magnitudes differ up to a factor of 3; "fails by up to 10 Ω" | factor 2.9; difference of magnitudes 18.9 Ω (half sum 9.5) | 25.2/8.6; 30.0−11.1 | factor yes; the 10 Ω wording was corrected |
| D-05 strongest reading | magnitudes equal to about 3 Ω on plateaus | 4.8 and 6.2 Ω | 41.2−36.4; 42.9−36.7 | no, corrected |
| D-05 parity argument | part of the Hall angle even across the width gives opposite edge voltages, odd part gives equal ones | confirmed | first order: ∇²δφ = −E ∂h/∂y with ∂δφ/∂y = −E h at y = ±w/2; h even in y gives δφ odd in y, h odd gives δφ even | yes |
| E-01 | ratios 26 to 560 | 26 to 564 | 50.8/1.95; 50.8/0.09 | yes |
| E-01, I-3 | 0.17 and 70 µΩ cm | 0.166 and 70.5 | 0.09 Ω × 18.4 nm; 40.5 Ω × 17.4 nm | yes |
| E-01 | Co/Pt 0.09 Ω | about 0.09 Ω | Cheng Fig. 1(b): peak 80.965 minus base 80.877 | yes |
| I-3 | Su et al. about 0.16 Ω, Hall 0.28 Ω | same | Su Figs. 4(f) and 1(b) | yes |
| C-03 | Bn lowest −58 Oe near 158 K | same | Fig. 2(b) viewed at 300 dpi | yes |
| B-01 | about 50 Ω dip | same | Fig. 1(a) against its scale bar | yes |

## 3. Quotations

All 27 claim texts were matched against the paper text: 26 exact, one (A-02) as words only; A-02 was checked by eye against page 7 and is verbatim. Pages 5 to 7 were viewed to confirm that no displayed equation relating R* to the Hall resistances is missing from the text extraction (D-01). One quotation in the synthesis (B-03, "dose not overlap") had silently corrected the paper's spelling and was made verbatim.

## 4. Consistency

No claim differed between its scrutiny block, the synthesis table and `claims.json` before this phase. `claims.json` was rebuilt from the registry and the blocks after the changes; `build_claims.py` reports no problems.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-01 (Major) | The relation can be read from Fig. 4 ("Calc. from (a,b)") and from the description of Fig. 3. | yes, D-01 strongest reading: it has to be inferred; the abstract announces it as a result | none | — |
| D-02 (Major) | Calculation and measurement coincide closely over most of the loop. | yes: the matching combination is fixed by the circuit; the other departs in the intermediate state | none | — |
| D-05 (Major) | Signs are always opposite, which is the use the rule is put to; plateaus agree well. | yes, kept as the narrower reading; the rule as written is an equality | numbers corrected; severity unchanged | — |
| D-07 (Major) | Fig. S3 holds the general case, and p. 6 speaks of any nonsymmetric transverse voltage. | yes: Fig. S3 is absent and only the edge difference is general | none | — |
| E-01 (Major) | The margin is so large that it survives any normalization, as a normalized literature comparison shows. | partly | answered with evidence: C-003 noted; the paper still gives no size-independent quantities | — |
| E-03 (Major) | The Hall effect of this compound is Berry-curvature driven, and R* follows it. | yes: that is the narrower reading; the table does not isolate topology | none | — |
| E-05 (Major) | "Multi-domain wall states" means spontaneous, continuously changing walls, unlike the engineered or analysed cases before. | partly: the sentence as written contrasts with all of [20-25], and [20] and [24] include multi-domain states | verdict kept; confidence lowered to Medium, since the contrast is implied | — |
| E-07 (Major) | The formula needs no knowledge of domain sizes or numbers. | yes: that holds for the edge difference only | none | — |

No severity changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Synthesis I-4 and E-05 listed simultaneous two-pair measurement as distinct, but Cheng et al. and Fujiwara et al. did it; "exfoliation-scale" did not describe CVT-grown flakes | Reworded | 06_synthesis.md, group_E.md | E-05 | no (confidence High to Medium) |
| 2 | D-05 summary and strongest reading understated the difference between edge magnitudes | 19 Ω, factor about 3; plateaus within about 6 Ω | group_D.md | D-05 | no |
| 3 | D-03 block was Supported but its strongest reading was narrower than the claim, without saying why the edge sum is not a resistivity change | Added the field-reversal parity of the edge sum | group_D.md | D-03 | no |
| 4 | E-01 and I-3 did not say that the normalized comparison the review cites supports the likely survival of the conclusion | Added | group_E.md, 06_synthesis.md | E-01 | no |
| 5 | D-06 "up to about 6 Ω" ignored larger differences near the last switching steps | Reworded | group_D.md | D-06 | no |
| 6 | The author correction to [8] was cited without a citations entry | Added C-011, checked | citations.json, 06_synthesis.md, 01_checklist_and_references.md | none | no |
| 7 | [9] and [15] missing from the synthesis reference and limits sections | Added | 06_synthesis.md | E-08 | no |
| 8 | Altered quotation in B-03 note; plain-language wording "simplest domain arrangements" too loose | Corrected | 06_synthesis.md | B-03, D-05 | no |
| 9 | Table values 1.20 and 1.95 Ω called "unverified", a term for the review's sources | "Could not be checked from abstracts" | 06_synthesis.md | E-01 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (no source is marked as one).

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. The paper's Table 1 values of 0.77, 1.20 and 1.95 Ω remain unconfirmed in the versions read, and the review says so.
