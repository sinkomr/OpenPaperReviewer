# Verification log

Done in a fresh context: yes
Web access: yes (record lookups and abstracts re-fetched; some publisher and repository hosts are refused by the network)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-003 | Mauri et al. (1987) | abstract | error | unsupported | synthesis I-1 and A-04 block reworded: the abstract concerns a limiting exchange field, not a rise on thinning |
| C-005 | Alebrand et al. (2012) | full_text | error | unsupported | "Ku against composition" replaced: one Ku (x = 0.23) and anisotropy field and Ms against composition; C-08 re-judged, stays Contradicted |
| C-013 | S. George (2020), thesis | none | could not open | | nothing rests on it |

Valid: C-001, C-002, C-004, C-006, C-007, C-008, C-009, C-010, C-011, C-012 (10 sources).

Records: `verify_citations.py` matched all 12 entries that have a DOI. C-001, C-002, C-003 and C-004 abstracts were re-fetched (OpenAlex, Crossref); C-005, C-008 and C-012 quotations were checked in the downloaded full texts; the other quotations were compared with the Phase 4 notes. C-006 and C-007 do not contain the numbers the paper takes from them (Tcomp bounds; Ku), which the review already says.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-05, fit-line zero crossings, film / bilayer (nm) | 3.23/6.57, 1.93/6.57, 2.15/7.71, 2.72/8.29 | 3.23/6.56, 1.93/6.57, 2.15/7.71, 2.72/8.29 | line pixels traced in the embedded Fig. 4 (row centroids), D = 1/(1/D at Hc = 0) | yes |
| A-05, unweighted refit of markers | reproduces the lines | 3.22/6.52, 1.95/6.57, 2.18/7.74, 2.69/8.28 | least squares of Hc on 1/D | yes |
| A-05, weighted refit | 6.1, 6.5, 2.7 | 6.13, 6.53, 2.69 | weights 1/error | yes |
| A-03 ratios | 1.94, 3.30, 3.43, 3.46; 2.03, 3.40, 3.59, 3.05 | same | bilayer Dc / film Dc | yes |
| I-1, x = 0.19 film line at 7 nm | 1384 mT | 1384 mT | 1911 × (1 − 1.93/7) | yes |
| A-07, line crossings | ~13 and ~21 nm | 13.2 and 21.2 nm | equate the two lines in 1/D | yes |
| A-07, film line at 15–20 nm (x = 0.24) | 480–500 mT | 481–501 mT | 562 × (1 − 2.15/D) | yes |
| A-03, bilayer Hc at 7–9 nm | 0.01–0.06 T | 0.01–0.27 T | Fig. 4 markers: 14, 113, 62, 272 mT | **no**, corrected |
| C-04, measured Tb Hc at 9, 10, 12, 20 nm (x = 0.25) | 0.13, 0.22, 0.50, 0.87 T | 0.11, 0.20, 0.50, 0.87 T | half-width of the loop at M = 0, pixel colours in Fig. 6 | yes, within ±0.05 T |
| C-04, simulated Tb Hc at 8, 9, 10, 12, 20 nm | 0.49, 0.57, 0.63, 0.70, 0.75 T | 0.49, 0.57, 0.64, 0.70, 0.75 T | same | yes |
| C-04, simulated / measured | 2.5–4 | about 2.5–5 | 0.49/0.2, 0.57/0.11, 0.63/0.20 | **no**, corrected |
| C-10 | µ0Ms 0.653 T; 2Ku/Ms 0.019, 0.038 T; Ku ≥ 3.2×10^5 J/m^3 | same | (1.9 − 0.653) × 5.2×10^5 / 2 | yes |
| Methods Topic 4, exchange lengths | 10.8, 8.1, 4.2 nm | 10.8, 8.1, 4.2 nm | √(2A/µ0Ms²) | yes |

## 3. Quotations

All 30 claim texts were matched against the paper's text: 27 exactly. A-06, C-04 and C-10 were not matched because of line-break hyphens and subscripts; each was checked by hand and is verbatim and correctly located. The quotations in the A-01, C-03 and C-05 blocks were also checked by hand.

## 4. Consistency

`build_claims.py` found no difference between blocks, registry and `claims.json`. `claims.json` was rebuilt from them after the changes below, and the synthesis table was updated to match (A-07, A-08, C-04).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-01 | The bare SmCo film is uniaxial, the thin bilayers respond linearly like it, and grazing XMCD is in the supplement | yes, in the block and I-2 | none; a headline claim that stands only in a narrower form is Major | — |
| A-03 | All four plotted ratios exceed 2, and raw points show the onset moving up | yes, in part: raw data alone give only about 1.5 as a lower bound at x = 0.18, so "more than double" rests on the fits | none | — |
| A-04 | "Proportional" means linear; pp. 8–9 already warn of few points and large D | yes: the cited law has the opposite trend, which the paper does not say | none; the headline Dc depends on it | — |
| A-07 | pp. 8–9 state the sparse data and limit conclusions to D < 20 nm; Sec. IV does not state the reversal | no | severity lowered, Major to Minor | pp. 8–9 (caveat paragraph) and Sec. IV: no abstract or stated conclusion needs the reversal beyond a "possibly" |
| A-08 | It says "possibly" | partly | severity lowered, Major to Minor (verdict kept) | Sec. IV, "and possibly a shift upwards in xcomp": already hedged, and no other conclusion rests on it |
| A-09 | "These parameters" are coercivity and xcomp; the underlayer changes coercivity at fixed composition and thickness | no | answered with evidence; block and I-3 rewritten for both readings; Major kept (headline, narrower form) | — |
| C-04 | "Key features" of "selected" loops; p. 13 reports the coercivity and saturation discrepancies | partly | answered with evidence; confidence High to Medium (a judgement experts may weigh differently); Major kept | — |

Also checked: the C-01 and C-02 signs against Figs. 5 and 6 (Tb loop inverted at x = 0.19 and upright at x = 0.25; the Sm step follows the field at x = 0.19 and opposes it at x = 0.25; Sm couples parallel to Co): both stay Supported. C-06 magnetostatics: for uniform extended layers the interlayer dipolar term is zero; domains or roughness can couple them, as the block says: unchanged. C-10: coupling to TbCo also affects the saturation field, so "set by Ms" was too strong; the verdict stands because KuSmCo contributes at most 0.04 T.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Bilayers of 7–9 nm said to have Hc 0.01–0.06 T or almost none | 7.0–7.3 nm: ≤0.06 T; 8.2–8.6 nm: 0.11–0.27 T | group_A, synthesis | A-03 | no |
| 2 | Simulated/measured coercivity factor "2.5–4" | "2.5–5" | group_C | C-04 | no |
| 3 | Mauri et al. credited with a trend its abstract does not state | reworded | group_A, synthesis, citations | A-04 | no |
| 4 | Ref. 13 said to give Ku against composition | reworded | group_C, ref_13, synthesis, citations | C-08 | no |
| 5 | A-07 and A-08 rated Major | Minor; I-3 now covers A-09 only; A-07 and A-08 listed in synthesis section 4 | group_A, synthesis | A-07, A-08 | severity only |
| 6 | A-09 read "these parameters" as Dc and coercivity only | both readings addressed | group_A, synthesis | A-09 | no |
| 7 | C-04 confidence High | Medium | group_C, synthesis | C-04 | confidence only |
| 8 | C-10 said Ms sets the saturation field | Ku contributes at most 0.04 T; coupling also acts | group_C, synthesis | C-10 | no |
| 9 | A-05 silent on a fourth, small mismatch (2.0 vs 1.93) | noted | group_A | A-05 | no |
| 10 | A-10 did not say it was judged as a summary of Table I; wording of A-03 summary | clarified | group_A | A-10, A-03 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of the two wrong source statements.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-013 (thesis noted on Fig. 7): none. Also not confirmed, because only abstracts were read: the values the paper takes from refs. 5, 12 and 42 (Tcomp bounds, literature Ku and A, SmCo exchange stiffness). C-07 is judged against the ref. 12 value as the paper quotes it.
