# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | Ham et al. 2022 | metadata | could not open | — | left unverified; no verdict rests on it |
| C-012 | Welzel et al. 2005 | abstract | error | unsupported | abstract does not speak of separating strain from composition; that requirement is now marked as the reviewer's judgement (05, Topic 5) |

Valid: C-001 to C-007, C-009 to C-011, C-013 to C-017 (15 sources). Records: verify_citations.py, 17 of 17 match (first run had one mismatch on C-014 only because the author was missing from the reference string). C-011: the abstract supports "good practices for peak fitting" only; the specific requirements in 05 Topic 1 are now marked as judgement. C-009: the abstract does not mention RRR (noted in ref_27 and the synthesis).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-03 | 0.95 K is about 1 at.% O | 1.02 | (9.18−8.23)/0.93 | yes |
| D-03, Fig. 7b reading | about 3–14 at.% | about 2.5–14 | read from a 300 dpi crop of p. 12 | yes, within reading error |
| D-04 | 1.9 at.% from Tc | 1.92 | (9.180−7.391)/0.93 | yes |
| D-04 | 1.8 at.% from ρ(10 K) | 1.77 | (27.18/2.22 − 19.03/6.27)/5.2 | yes |
| D-04, methods | native oxide about 2.3 at.% in 200 nm | 2.34 % | 2.6e16 O/cm² over 5.55e22 × 2e-5 Nb/cm² | yes |
| Methods, C-07 | √(Dt) 140 nm at 250 °C, 17 nm at 180 °C, "about 40 min" | 141, 17 nm at 2500 s; 215 nm at 5800 s | D = 0.075·exp(−119900/RT) | arithmetic yes; 40 min is the temperature-series protocol, the pulse-series films had at least about 90 min (corrected) |
| C-03 | ρ300−ρ10 from 13 to 22 µΩ·cm | 16.0, 21.8, 19.1, 20.1, 17.6, 14.9, 13.0 | ρ300(1−1/RRR) | yes |
| A-05 | about 0.9 Cl per Nb(+V) | 0.86 | (0.20/0.80)/0.29 | yes |
| C-06 | metal 41/73 %, NbO 43/22 % | same | Fig. 2a crop | yes |

## 3. Quotations

All 37 claim texts were matched by build_claims.py: 36 exact, 1 (B-04) as words only because of the subscript and page break; checked by hand, verbatim. The abstract quoted in 00 and the wording errors listed in synthesis section 4 were compared with the text; the Fig. 4 legend ("60 min hold") was confirmed on a crop.

## 4. Consistency

claims.json was built from the registry and the blocks. The synthesis table was updated for C-06 (verdict) and D-03 (severity). No other difference was found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| F-02 (Major) | "Optimal" means best among what was tried ("By varying these parameters"; Sec. 3.3 "Among the conditions tested"). Fig. 3b shows no chlorine peak at 180 °C, and chlorine is not one of the three criteria in the sentence. | partly: the chlorine point was not | answered in part with evidence: Fig. 3b added to F-02 and I-1; severity kept. Sec. 3.3 bounds the temperature choice only; pulse number was never varied at 180 °C, so the abstract's "optimal combination" still has to be narrowed. A judgement experts could weigh differently (confidence stays Medium). | — |
| D-03 (Major) | The paper claims only qualitative oxygen enrichment in the 10-pulse film against the reference, quotes no concentration, limits it to that film, and concludes only that oxygen "may contribute". | no | severity lowered Major → Minor; verdict unchanged | Sec. 3.4 ("The depth profile evidence applies specifically to the 10-pulse film"; oxygen a "plausible contributor") and Sec. 4 ("suggests that oxygen incorporation may contribute"). The excess over the reference stands, D-04 rests mainly on Tc and resistivity, and every conclusion stands as written once the levels are called non-quantitative. |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-03 rated Major | Minor; I-2 moved from section 3.2 to section 4; summary, table and section 8 updated | 03_scrutiny/group_D.md, 06_synthesis.md | D-03 | no (severity only) |
| 2 | C-06 rated Contradicted although the block itself states a narrower form that holds (all three share the same components and have little pentoxide) and "broadly similar features" is qualitative | Partially Supported, Minor | 03_scrutiny/group_C.md, 06_synthesis.md | C-06 | yes: Contradicted → Partially Supported |
| 3 | Chlorine argument for F-02 omitted that Fig. 3b shows the Cl 2p window with no visible peak | added | 03_scrutiny/group_F.md, 06_synthesis.md | F-02 | no |
| 4 | Diffusion length for the pulse-series films used the 40 min of the other protocol | about 210 nm for about 90 min | 03_scrutiny/group_C.md, 05_methods.md | C-07 | no |
| 5 | C-012 and C-011 credited with more than their abstracts say | requirements marked as judgement; C-012 set to corrected | 05_methods.md, 06_synthesis.md | — | no |
| 6 | C-001 quotation not verbatim | trimmed to verbatim words | 05_methods.md | — | no |
| 7 | "Tc and RRR fall steadily with process temperature" (130 and 150 °C do not fall in RRR below the reference) | "fall as the process temperature rises above 150 °C" | 06_synthesis.md | — | no |
| 8 | RRR not in the Liu abstract; linear Tc extrapolation not stated | noted | 04_references/ref_27.md, 05_methods.md, 06_synthesis.md | D-03, D-04 | no |

Final sweep: after corrections, a search of the phase files found no remaining use of a source marked as an error for the unsupported statement.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-008 (Ham), the paper's own statement about growth per cycle, reported in B-03 and ref_23 as not checked.
