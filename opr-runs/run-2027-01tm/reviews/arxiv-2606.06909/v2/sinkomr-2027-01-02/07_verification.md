# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

Records were looked up with `verify_citations.py` (C-001 to C-009 match; the two titles it could not compare, C-006 and C-008, agree by eye with the returned records). Quotations were searched for in the opened texts; C-002, C-003, C-005 and C-007, split by two-column extraction, were matched by hand. The C-008 abstract was fetched again from OpenAlex.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| none | no source was found in error | — | — | — | — |

Valid: C-001 to C-010 (10 sources). C-008 at abstract level only. C-010 was missing from the table and was added.

## 2. Numbers

The refit scripts were rerun from the SVG files and reproduced the review's values. The Fig. 6 values, which had no script, were re-derived from `p6.svg` with the axis ticks (1.0 eV at x = 28.29, 212.9 per eV; g = 0 at y = 61.68, 24.45 per unit).

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-02: calculated g at 1.58 eV | E(1) 0.34, E(2) 0.67 | 0.34, 0.67 | E(1): 0.08 + 0.6 × (0.52 − 0.08); a quadratic through 1.55–1.65 eV gives 0.33 | yes |
| E-02: g at 1.20 eV | 1.1 | 1.10 | marker gap midpoint | yes |
| E-02: intensity ratio | 1.4 | 1.41 | 2.34/1.66 | yes |
| B-01, B-02: measured ratios | 3.9–4.8 | 3.88–4.80 | (2+g)/(2−g) for 1.18 and 1.31 | yes |
| B-01: composite T(3)+E(2), 292–322 cm⁻¹ | −0.29 front, +0.07 back; heights −0.50, +0.07 | same | `run5.py` | yes |
| B-01: E(2) share (added here) | roughly half or more | 0.55 (0.4–0.7) | parallel/cross area (18 to 32)/240 ≈ 0.10; divided by the T ratio 0.23 gives T(3) share 0.45 | new |
| B-02: refit g | −1.33, +1.17, −1.30, +1.33 | same | `run1.py` | yes |
| B-04: front/back average | −0.05; half-difference 1.22 | −0.045; 1.225 | (−1.27 + 1.18)/2 | yes |
| C-02: front minus back | 0.02, 0.23, 0.23 | 0.02, 0.23, 0.28 | medians of `run2.py` | no, corrected |
| C-02: front range from fit choice | 0.06–0.18 | 0.10–0.18 | `run2.py` | no, corrected |
| C-04: E(1) LR − RL | −0.05 to +0.09 | −0.08 to +0.09 | `run2.py` | no, corrected |
| A-04: leakage | E(1) 7%, A 18% | 6.8%, 18–19% | `run4.py`; the E(1) peak in LL and RR is also visible in Fig. S2 | yes |
| C-09: q and Δq | 4.00 and 3.68 × 10⁵ cm⁻¹ | same | 4πn/λ, 4πκ/λ | yes |
| Methods Topic 3: {110} weighting | 0.8 | 0.8 | `chk110.py` | yes |

## 3. Quotations

All 34 claim texts were matched against the paper and supplement text with `build_claims.py --paper`: 34 exact. The quotations from Sec. II A and Sec. III C used in the blocks are verbatim.

## 4. Consistency

No claim differed in verdict, severity or confidence between block, synthesis table and `claims.json` before the changes below.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-01 | Sec. III B reports a pronounced difference for the E modes with E(1) the largest, Sec. III C says E(2) is not separated, and the calculation gives E(2) an asymmetry | yes; Fig. S2 adds that a fourfold E(2) contrast is unlikely on the back face | none; the abstract ignores the blend, and a narrowed headline claim is Major | — |
| E-02 | the sentence claims only resonant character; the paper claims quantitative agreement for T splittings alone; the resonant origin rests also on symmetry and the 633 nm null | only in part | severity lowered, Major to Minor; verdict kept | abstract (calculations: E asymmetry "in the resonant regime", magnitudes only for T), Sec. IV (Appendix tensors give χ+ = χ−; energy dependence "consistent with" resonance), Sec. V (no theory–experiment claim for E): every conclusion stands once the size mismatch is stated as a caveat |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-02 rated Major although no conclusion needs changing beyond a caveat | Minor; moved to Minor findings | group_E, synthesis, claims.json | E-02 | no (severity only) |
| 2 | front/back differences, fit-choice range and E(1) shift range misstated | values corrected | group_C, synthesis, claims.json | C-02, C-04 | no |
| 3 | Fig. S2 evidence on the E(2) share not used | added, hedged | group_B, synthesis | B-01 | no |
| 4 | Ref. 20 correction not in the citations table; its DOI read as the article's | added C-010; reworded | 01, synthesis, citations.json | none | no |
| 5 | wording of the 1.20 eV sentence unclear; S4's note on the computed range omitted | reworded | group_E | E-02 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Ref. 44 was reached only as an abstract, so the frequencies in its Table II column are unchecked; no finding rests on them.
