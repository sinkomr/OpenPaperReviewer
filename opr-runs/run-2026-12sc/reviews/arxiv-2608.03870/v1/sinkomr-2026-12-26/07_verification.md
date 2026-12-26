# Verification log

Done in a fresh context: yes
Web access: yes

Record lookup (`verify_citations.py`): 10 of 10 records match. Sources were read from the copies downloaded in this run.

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Seo, Cotten et al., Nature (2026) | full_text | error | unsupported | corrected two statements drawn from its figures; added its R5G/WS2 device; re-judged B-02, E-04, E-02 text |

Valid: C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010 (9 sources). The wording attached to C-008 was corrected (row 4 below); the source and its quotation are right.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-04, SC3 half-resistance temperature | 24 mK | about 27 mK | minimum 21 Ω of 49–55 Ω at 26 mK is below half, so the 50% point lies above 26 mK | no, corrected |
| A-04, SC1 | 100 mK | 98 mK | 90 + 20 × (50 − 25)/(85 − 25) | yes |
| A-04, SC2 | 43 mK | 43 mK | 35 + 11 × (50 − 17)/(63 − 17) | yes |
| A-03, dV/dI peaks | 19, 12, 8 nA | 19, 12, 8 nA | Fig. 1h-j re-rendered at 600 dpi, axis scaling | yes |
| A-02, plot range | about 25 mT | 25.4 mT | Fig. 1h, 6.5 px/mT at 220 dpi scale | yes |
| Curve temperatures, Fig. 1k-m | as in extraction | same | pixel match to colour bars | yes |

Figure checks behind Major findings: Fig. 3d, g place the hole-like surface carriers next to WS2 at D > 0, so SC3 and the SC1 hole pocket are on the exposed side (agrees with the review). Eq. (12) has no layer index (agrees). Fig. 3b: comparing each row with its mirror row, the 1 meV map differs by up to about 0.9 × 10^12 cm^-2 near |D| ≈ 0.05 V/nm, against about 0.3 for the 0 meV map (added to D-03).

## 3. Quotations

All 36 claim texts were matched against the paper text: 34 exact, E-07 as words only, C-06 not found because of a line-break hyphen; both read by hand and verbatim. Source quotations were matched against the downloaded texts; C-007, C-009 and C-010 failed only on column layout and were confirmed by hand.

## 4. Consistency

`claims.json` was built by `build_claims.py --write`; no mismatch with the blocks. The synthesis table rows for B-02, D-03 and E-04 were updated with the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-05 | the abstract says "additional evidence" and the Conclusions allow parent-state effects | yes, I-1 | none | — |
| E-06 | Ising coupling does not break singlet pairs directly | yes, I-1 | none | — |
| D-02 | WS2 proximity coupling is well established | yes, I-2 | none | — |
| F-02 | the D asymmetry itself demonstrates the probe | yes, I-1 and I-2 | answered with evidence (R5G/WS2 precedent) | — |
| D-03 | Fig. 3b shows nearly the same maps at 0 and 1 meV | no | verdict lowered in force (Unsupported to Partially Supported); severity kept | Fig. 3b: flavor polarization changes little; layer polarization is still not shown |
| E-01 | SC2 has a clear baseline in bare R5G | partly | answered with evidence; kept, because SC1 rests on an assignment | — |
| E-02 | the text says "appears" and cautions on band inversion | yes, I-4 | none; cross-device comparison corrected | — |
| C-09 | layer weights come from self-consistent calculations | yes, I-4 | none | — |
| C-07 | Methods say transverse resistance was measured | yes, I-5 | none, as no data are shown | — |
| C-08 | the bare counterpart pocket has no anomalous Hall effect in Ref. [16] | no | noted in the block; verdict kept, as the paper does not make this argument | — |
| B-02 | mirror symmetry and Ref. [16] give the baseline | no | verdict lowered (Unsupported to Partially Supported); severity lowered (Major to Minor) | p. 5, "the two outer surfaces are related by the approximate mirror symmetry of the crystalline stack": the baseline is expected, and Ref. [16] Fig. 1a shows it for the main pocket, so the asymmetry conclusion stands |
| E-04 | exposure need not remove superconductivity, and the local fermiology may have shifted | partly | verdict changed (Unsupported to Partially Supported); severity lowered (Major to Minor) | same section, "SC3 shows that superconductivity is not necessarily eliminated completely in the SOC-exposed single-surface regime", and Conclusions on a shifted fermiology: the rule is stated for robust states ("absent or strongly weakened"), so it stands with the unexplained mirrored point as a caveat |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Said Ref. [16] shows no mirrored bare R5G pocket | Its bare map shows the main pocket at both signs up to 0.1 V/nm | group_B, ref_16, 05, synthesis, citations | B-02, E-01 | B-02: Unsupported/Major to Partially Supported/Minor |
| 2 | Said the bare pocket near SC1 is weak (B_c 1.5 mT), so hole-side proximity would strengthen it | The strongest bare pocket there has T_BKT about 130 mK; the 1.5 mT one is a different pocket | group_E, ref_16, synthesis, citations | E-02, E-01 | no |
| 3 | Missed the R5G/WS2 device in the published Ref. [16] | Added as precedent | group_D, group_E, group_F, ref_16, 01, synthesis | D-02, E-01, E-02, F-02 | no |
| 4 | Said the valley-Zeeman coupling "can depend strongly" on twist angle | Magnitudes vary little; the term vanishes at 30° | group_D, synthesis | D-02 | no |
| 5 | SC3 described as opposite to the rule | Weak state on the exposed side; near the extension of the bare pocket line | group_E, synthesis | E-04, E-05 | E-04: Unsupported/Major to Partially Supported/Minor |
| 6 | D-03 said there was no shown support; Fig. 3b asymmetry not noticed | Narrowed statement; asymmetry noted | group_D, 05, synthesis | D-03 | Unsupported to Partially Supported |
| 7 | SC3 half-resistance temperature 24 mK | 27 mK | group_A, synthesis | A-04 | no |
| 8 | Ref. [28] said to "observe" adjacent-layer coupling | "models" | group_D | D-01 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of the two corrected statements.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Limits: figures of Ref. [16] were read in the preprint only; its R5G/WS2 data are known from the published text, not seen.
