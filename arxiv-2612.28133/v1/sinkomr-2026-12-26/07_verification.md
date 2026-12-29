# Verification log

Done in a fresh context: yes
Web access: yes

Scope: sources, the numbers behind Critical, Major and Contradicted findings, quotations, consistency and the defence pass. Fig. 3a values were re-read from the enlarged crop and agree. The dipole-sum scripts were re-run and their setup checked (site distance 4.37 Å matches the paper's 4.364 Å).

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | [24] Foronda et al. 2015 | full_text (preprint) | error | other: the recorded quotation is not in the text | replaced with a verbatim quotation; the finding stands |
| C-009 | [16] Hillier et al. 2022 | metadata | could not open | | stays unverified |
| C-010 | [26] Moriya 1956 | metadata | record only | | added in Phase 7; unverified |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007 (7 sources). Records C-001 to C-009 matched by identifier lookup, as did C-010. C-001, C-002, C-004 to C-007 quotations were matched against the copies; C-003 against the abstract fetched again.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-01 | M III constant, χ² = 3.5 (4 dof) | mean 13.57, χ² = 3.48 | weights 1/σ² with σ = 0.4, 0.45, 0.45, 0.45, 1.05 | yes |
| E-02 | Cm/T falls by 2.6 from 0.155 to 0.3 K | 2.59 | 12.45/4.8 | yes |
| C-04 | factor 4.6 ± 0.3; 3σ gap; 9.9 at 0.233 K | 4.61 ± 0.28; 3.0σ; 9.91 | 11.45/(13.65/5.5); 2.2/0.74; 11.85×4.6/5.5 | yes |
| C-02 | λ1 differs by 9–10 times between M I and M III | 7.8 to 10 | 11.45/1.47 near 0.1 K; about 14/1.37 near 0.06 K | no: changed to about 8–10 |
| D-04 | transverse F(Q) about 50 mT per µB | 29 (x), 21 (y) | 50 mT included the pattern amplitude √3 | no: corrected |
| D-02 | ratio 23, 17, 13, 9, 20 | same | scripts re-run | yes |
| D-06 | < 1 and about 10 mT per µB | 0.8, 10.5 | scripts re-run | yes |
| B-05 | Δ = 9.0e7, 3.7e7 s^-1; 26-fold; 18 mT | same; 26; 18.3 mT | sqrt(λν/2); 2.7e10/(2Δ²/1.56e7); λ1/γµ | yes |
| D-05 | λ1/λ2 = 61, 10, 6 | 61, 10, 5.9 | Fig. 3a unscaled over Fig. 3b | yes |
| Table 1 against Figs. 2, 3 (new) | not checked before | early share 0.14–0.39 (and 0.71), table 0.55–1.15 | Eq. (1) with unscaled rates, windows 0.01–0.30 and 0.30–6 µs | review had missed it |

## 3. Quotations

All 32 claim texts were matched with `build_claims.py`: 29 exact, 1 as words only (E-04), 2 not found (C-03, D-02). The last three differ only through hyphenation and mathematical symbols and were checked by hand: verbatim.

## 4. Consistency

`claims.json` was rebuilt from the blocks and the synthesis appendix updated to match. No unintended differences.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-01 | λ1 rises steeply from 0.9 to 0.3 K within M II and M III; scaled points sit above the trend | partly | answered with evidence: the rise ends above TN and M III is level | — |
| E-02 | "synchronization" means both are high in the same window | partly | answered: the text says "closely tracks" (p. 6); M III shows no peak | — |
| E-03 | a rise on cooling is consistent with slowing down | partly | answered: not specific to TN or BKT | — |
| D-03 | the split concerns the ordered state, where it could give two components | partly | answered; kept Critical, confidence High → Medium (a judgement experts could weigh as Major) | — |
| D-04 | anti-aligned moments do cancel at one translate once sublattices are fixed | no | answered: true for every in-plane angle below ordering, but the |F(Q)|² statement is false and λ2 is flat far above TN; kept | — |
| B-05 | the estimate is correct where it is made | partly | verdict Unsupported → Partially Supported; severity stays Major | p. 4: the calculation is at 1.75 K, where it holds; the base-temperature extension does not survive |
| C-01 | SRIM overestimates; "might"; a rear face is a surface | partly | verdict Contradicted → Unsupported; Major | Appendix A, SRIM paragraph: ranges are stated to be too large, so the table does not disprove the claim |
| C-02 | two foils broaden the M III profile | no | answered: M I had two foils too | — |
| C-03 | [34], [35] motivate pinning in general | yes | none | — |
| C-04, C-05 | the scaled curve is only illustrative (p. 4) | no | answered: abstract and summary still draw the enhancement from it | — |
| D-05 | the wording claims only a large disparity, not agreement | no | verdict Unsupported → Partially Supported; severity Major → Minor | p. 6, "capturing the disparity of the magnitude…": no conclusion uses 22.2 further, so nothing else changes |
| D-06 | Bz is indeed invisible | yes | none | — |
| E-04 | [12] describes a BKT phase | yes | none | — |
| E-06 | M III is level from 0.053 to 0.3 K | no | added; stays Major, since M I rises where M III is level | — |
| E-07 | [17] used longitudinal fields; in-plane moments fluctuate in [12] | partly | added [12]; stays Major, neither reaches 20 mK with this sample | — |
| E-08 | the paper itself says on p. 7 the origin cannot be distinguished | no | severity Major → Minor | p. 7, last sentences, and the Summary: the conclusions do not repeat the zero-point claim |
| B-02 (new finding) | windows or normalization differ from Fig. 2 | — | the early share is independent of normalization; windows as stated cannot give it | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Table 1 was called consistent and B-02 Supported; its early/late values contradict Figs. 2 and 3 | B-02 rewritten; new issue I-3 | group_B, synthesis, methods, extraction | B-02, B-03 (note) | B-02: Supported → Contradicted, Major |
| 2 | B-05 verdict ignored the part that holds | narrowed verdict | group_B, synthesis | B-05 | Unsupported → Partially Supported |
| 3 | C-01 called Contradicted despite the paper's SRIM caveat | verdict lowered, rear-face reply answered | group_C, synthesis | C-01 | Contradicted → Unsupported |
| 4 | D-05 rated more strongly than its wording warrants | lowered | group_D, synthesis | D-05 | Unsupported Major → Partially Supported Minor |
| 5 | E-08 stated limitation not credited | severity lowered | group_E, synthesis | E-08 | severity only |
| 6 | "Same λ2 at 1.75 K": λ2 is 0.11 there, not 0.25 | corrected | group_D, synthesis | D-03 | no |
| 7 | F(Q) magnitude 50 mT per µB | 29 and 21 mT | group_D | D-04 | no |
| 8 | "9–10 times" | "about 8–10 times" | group_C | C-02 | no |
| 9 | C-008 quotation not in the source | replaced | citations, ref_24, synthesis | methods | no |
| 10 | Replies from the paper not addressed (ordered-state cancellation, within-run rise, M III plateau, two foils, p. 4 caveat) | added | groups C, D, E, synthesis | several | D-03 confidence only |

Final sweep: the incorrect C-008 quotation and the "internally consistent" statement were searched for in all phase files; none remain outside this log.

## 7. Outcome

Citation verification: partial.

Sources still unverified and the statements that rest on them: C-009 ([16], cited by the paper for muon sensitivity to transverse fields; no verdict rests on it); C-010 ([26], only the publication year, from the record). C-001, C-002, C-005 and C-008 were read as preprints and C-003 and C-004 as abstracts.

Not checked: published versions and raw data. Fig. 2 was read by eye and through Eq. (1), not digitized point by point.
