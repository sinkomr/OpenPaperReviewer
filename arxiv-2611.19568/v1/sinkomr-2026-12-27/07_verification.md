# Verification log

Done in a fresh context: yes (a separate agent with the phase files and the review folder, not the drafting reasoning)
Web access: yes (partial; some hosts refused by the network proxy)

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Song and Kim 1990 (ref 34) | metadata | could not open (as logged in Phase 4) | — | kept as unverified; D-03 does not rest on it |
| C-009 | Santos et al. 2021 (ref 32) | metadata | not opened; was cited in the B-04 block without a table entry | — | entry added as unverified; B-04 rests on the paper's figures |

Valid: C-001, C-002, C-003, C-004, C-006, C-007, C-008 (7 sources). Records of all nine entries match by identifier lookup (`verify_citations.py`); the C-006 reference lacked its subtitle and was completed. C-002 (full text) and C-004 (abstract) were reopened and support the statements attached to them; for the others the recorded quotation was compared with the statement in the review. No Critical finding or Contradicted verdict rests on an outside source.

## 2. Numbers

Plot values were re-read independently from the embedded images of Figs. 4, S6 (pixel colour masks, axis calibration from tick positions, TG zero taken at x = 0) and from Fig. 5.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1, La 800/20 TG, 1/2 and 3/4 | 3.0; 8.2 min | 3.2; 8.5 min | first crossing of running median | yes; range given |
| I-1, La 800/20 FTIR | 3.1; 9.1 min | 3.8–4.0; 9.3–10.5 min | running median; monotone fit | roughly; range widened |
| I-1, La 700/100 TG | 0.4; 2.0 min | 0.6–0.7; 1.3–2.2 min | as above | half rise no; range 0.4–0.7 given |
| I-1, La 700/100 FTIR | 1.6; 7.9 min | 1.9; 7.8–8.0 min | as above | yes |
| I-1, CaO TG | 15.5; 50 min | 14.5; 45.5 min | as above | roughly; range given |
| I-1, CaO FTIR | 4; 23 min | 3.8–4.0; 23 min | as above | yes |
| Summary: half-rise times "differ about fourfold" | 4 | La 700/100: 2.5–3; CaO: 3.6 | 1.7/0.65; 14.5/4 | no; now "two- to fourfold" |
| I-1: TG La speed-up at half rise | 7-fold | about 5-fold | 3.2/0.65 | no; now "about 5-fold or more" |
| I-1: TG at three quarters; FTIR | 4; 2; 1.15 | 3.9; 2.1; 1.2–1.3 | 8.5/2.2; 3.8/1.8; 9.3/7.8, 10.5/7.8 | yes; last given as 1.2–1.3 |
| I-1: CaO, TG x and hydroxyl area at 60 min | 1.9; 1.13 | 1.9; 1.13 | 0.38/0.20; 6.8/6.0 | yes |
| C-02, C-09: La 700/100 at 1 min | 0.67, 0.43 | 0.66, 0.43 | (value − 0)/(value at 22.97 min) | yes |
| C-09: gap after 25 min | ≤ 0.1 | ≤ 0.15 | 1.12 − 0.97 at 35 min | no; corrected |
| C-05: CaO TG at 10 min | 0.35 | 0.40 | Fig. 4c; Fig. 5b gives 0.195/0.48 = 0.41 | no; corrected |
| B-06 background slope | 0.33 cm⁻¹ per 0.001 atm | 0.330 | (5.1 − 1.4)/11.2 | yes |
| A-07 CaSO4 excess; La signal | 1.0 µg; 3.1 µg | 1.05; 3.05 µg | 0.106/2 × 19.8; 1.01/9 × 27.2 | yes |
| E-04 | 140 s for 10 points | 140 s | 10 × 14 s | yes |
| C-07 | 40% | 40% | (0.0014 − 0.0010)/0.0010 | yes |

## 3. Quotations

All 32 claim texts were matched against the paper's text: 27 exact, 2 as words only (A-06, C-07: symbols), 3 not found (A-04, C-01, E-04). The five were checked by hand and are verbatim; the misses come from hyphenation and symbols. The Fig. S6 caption and Sec. 4 wording used in the Major findings were checked against the text.

## 4. Consistency

No difference between scrutiny blocks, synthesis table and `claims.json` before the changes below. `claims.json` was rebuilt with `build_claims.py --write` after them.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-01 (was Major) | "Broadly" is hedged: every trace rises, the material ordering and time spans agree, and the CaO and 700/100 differences are stated. | no | verdict lowered to Supported (Medium); severity removed | Abstract (sentence on CaO), Sec. 3.3 p.10, Fig. S6 caption p.24. The claim is about trends and these hold; rate disagreements are carried by C-02 and C-08. |
| C-02 (Major) | Fig. 4 shows close agreement; the other La condition is supplementary and its caption notes a deviation. | partly | none; answer added: the Abstract and Sec. 4 (p.13) state agreement without restriction, so the caption's caveat is not carried into the conclusion | — |
| C-05 (was Major) | The sentence itself says "despite some differences", and claims only the overall trend and long timescale. | no | severity lowered to Minor (verdict unchanged) | Sec. 3.3 p.10, Sec. 4 p.13, Sec. 5 p.15 state the CaO deviation; the long slow tail, which is what the conclusion uses, holds. |
| C-08 (Major) | "Relative differences" means direction and ordering, which are right in every case; only relative use is claimed (Sec. 5). | yes: the size of the condition effect is not reproduced (TG 4-fold, FTIR 1.2- to 1.3-fold at three quarters), so rates of similar cases could not be ranked reliably | none | — |
| C-09 (was Major) | "Longer reaction times" compares the two La panels late in the run, where FTIR keeps rising only at 700/100. | no | severity lowered to Minor, confidence to Medium (verdict kept: the sentence places the deviation at long times and the largest gap is early) | Fig. S6 caption acknowledges a deviation; Sec. 3.3 p.11 draws from Fig. S6 only that uptake was more rapid at higher pH2O, which holds. |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-01 rated against agreement in rate, which its wording does not claim | Supported, Medium | group_C, synthesis, claims.json | C-01 | yes (Partially Supported → Supported) |
| 2 | C-05 rated Major although the paper states the limitation | Minor | group_C, synthesis, claims.json | C-05 | no |
| 3 | C-09 rated Major; correcting it changes no conclusion | Minor, Medium; finding I-2 moved to Sec. 4 of the synthesis | group_C, synthesis, claims.json | C-09 | no |
| 4 | Time-to-fraction values given to single figures; some ratios overstated | ranges, "two- to fourfold", "about 5-fold or more", 0.40, 0.15 | 00_extraction, 05_methods, group_C, synthesis | C-01, C-02, C-05, C-08, C-09 | no |
| 5 | C-03 "within about 1 min" too tight at three quarters | about 1 min (half), 2 min (three quarters) | group_C | C-03 | no |
| 6 | Ref 32 missing from the citations table | C-009 added | citations.json, synthesis | B-04 | no |

Final sweep: after corrections, a search of every phase file found no source marked as an error (none was).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-005 (Song and Kim 1990), one of two works the paper cites for carbonate-layer inhibition (D-03, which does not depend on it); C-009 (ref 32), the carbonate band assignment mentioned under B-04.
