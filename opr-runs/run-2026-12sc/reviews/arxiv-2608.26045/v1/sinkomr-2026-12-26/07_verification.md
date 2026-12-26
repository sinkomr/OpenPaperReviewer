# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | Veal et al. 1990 | abstract | error | unsupported | patched: C-06 and I-3 now say Tc and structure, over days; resistance is not in the abstract |
| C-009 | Liang, Bonn and Hardy 2006 | full_text | error | other (p = 0.132 placed at x = 0.67; source gives x = 0.75) | F-03 comparison redone; verdict changed |
| C-012 | Collienne et al. 2022 | abstract | error | unsupported (statement on relaxation in Nb) | patched: attributed to the reviewed paper, Sec. 3.2 |
| C-010 | Presland et al. 1991 | metadata | could not open | — | no finding rests on it; stays unverified |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-008, C-011, C-014, C-015, C-018, C-020 (12 sources). Records: `verify_citations.py` reported 16 matches. Quotations were compared with saved copies (C-001, C-002, C-004 to C-009, C-018) or with abstracts fetched again from OpenAlex in this phase (C-003, C-011, C-012, C-014, C-015, C-020).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-01 loss of R1 | 10.5 of 17.0 Ω | 62 % | 517.1 − 506.6 over 517.1 − 500.1 (Fig. 2a) | yes |
| B-01 loss of R2 | 8.6 of 16.5 Ω | 52 % | 569.4 − 560.8 over 569.4 − 552.9 | yes; the range "50–60 %" corrected to 52–62 % |
| B-02 later steps | 1–4 Ω | 1.2–2.8 (runs 7–10), 1.0–4.4 (12–15) | differences of Fig. 2b,c | no; corrected |
| B-04 pairwise rise, run 1 | 0.7 % | 7.5/1054 = 0.71 % | (508.4 − 500.1) − 0.8 | yes |
| A-05 D(300 K) | 7·10⁻²⁵, 5.6·10⁻¹⁷, ratio 8·10⁷ | 7.1·10⁻²⁵, 5.6·10⁻¹⁷, 7.9·10⁷ | 1.4·10⁻⁸ exp(−Ea/0.025852 eV) | yes |
| F-03 colour bar against Ref. [47] | about 0.02 in p, 0.1 in content | 0.017 (x = 0.50), about 0.008 (0.67), 0.002 (0.75), 0.014 (1) | 0.08 + 0.2(x − 6.5) against 0.097, about 0.12, 0.132, 0.194 | only as an upper bound; corrected |
| F-04 XRD check | p 0.17 to 0.14; Δ content 0.08; p = 0.08 at c ≈ 11.76 Å | 0.166 to 0.145; 0.081; 11.763 Å | p = 11.491y + 5.17·10⁹y⁶, y = 1 − c/11.8447; Δc/0.16 | yes |
| C-04 refit | 0.530 ± 0.007 eV | 0.530 ± 0.007 eV | unweighted fit of ln τ against 1/kT | yes |
| A-02 powers | 7 µW, 6 mW | 7 µW, 6.3 mW | I²R with 700 Ω | yes |
| A-04 extrapolation | 19.5 min at 295 K | 19.5 min | 13.75 exp[(0.53 eV/k)(1/295 − 1/300)] | yes |

Figure values read again for Major findings: Figs. 2, 5, 6, S1 and S3.

## 3. Quotations

All 39 claim texts were matched mechanically and are exact. Quoted phrases from the paper in the Major findings ("without significantly affecting other regions", "significantly smoothed", "roughly 6.5 to 6.85", the Sec. 3.5 parameter caveat) were checked against the text.

## 4. Consistency

No claim differed between its block, Appendix A and `claims.json` before the corrections. After them `claims.json` was rebuilt from the blocks and Appendix A was updated to match.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-01 | The loss on written arms is spontaneous relaxation, which the paper states; the drive itself hardly touches other arms | partly | reply added; verdict and severity kept (the abstract's "preserving" and Sec. 4 do not carry the loss); confidence High to Medium | — |
| B-02 | "Modifications" are those made by the drive, and they appear only in the driven arm; Sec. 3.1 names relaxation | partly | reply added; kept, because Sec. 3.5 says the earlier profile is "significantly smoothed" while Sec. 4 says other regions are not significantly affected; confidence High to Medium | — |
| C-05 | Published energies do span the value | partly (strongest reading) | verdict lowered Contradicted to Partially Supported; severity kept (Sec. 4 builds on "established values"); confidence High to Medium | narrower statement shown by C-003 and C-008, not by the paper's cited sources |
| C-06 | Recovery without current in a device with imaged gradients, reproduced by the model | yes | kept; ordering alternative reworded | — |
| F-03 | Ref. [47] does give doping for ordered compositions, which a line can approximate; the text says "roughly" | no | verdict lowered Contradicted to Partially Supported; severity kept; confidence High to Medium | Sec. 3.4, p. 8 and Ref. [47]: an approximate conversion survives, a unique one does not |
| F-04 | Sec. 3.4 hedges the values and names convolution | partly | reply added; kept, because the abstract and Sec. 4 say quantitative | — |
| G-02 | Direction and location follow the electrical configuration; polarity reversal is measured | yes | kept | — |
| H-02 | The paper says retention is limited by relaxation (Sec. 1); part of each change stays (Fig. S1d) | partly | persistent part added; kept, because the abstract's tuning claim omits the limit and no device function is measured | — |
| A-05 | Only qualitative agreement is claimed, and parameters may deviate | no | severity lowered Major to Minor; verdict kept | Sec. 3.5, p. 10 ("exact quantitative agreement is not expected") and abstract ("qualitatively"): the model conclusions G-01, G-05 and G-06 stand as written; the heating test is carried by G-02 |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-05 marked Contradicted although its own strongest reading states a narrower statement that holds | Partially Supported, Medium | group_C, synthesis, ref_43, ref_44, claims | C-05 | yes |
| 2 | Ref. [47] ordered-phase value placed at the wrong composition; "gives no relation" overstated | comparison redone; Partially Supported, Medium | group_F, ref_47, synthesis, 05_methods, citations | F-03, F-04 | yes (F-03) |
| 3 | A-05 rated Major though no model conclusion needs narrowing | Minor; moved from I-4 to Section 4 | group_A, synthesis, claims | A-05 | severity only |
| 4 | Statement on Nb relaxation attributed to Ref. [21] | attributed to the reviewed paper | group_B, citations | B-02 | no |
| 5 | Ref. [44] said to show resistance changes on room-temperature timescales | Tc and structure, over days | group_C, synthesis, citations | C-06 | no |
| 6 | Range of later steps and of fractional losses misstated | corrected | group_B, synthesis | B-01, B-02 | no |
| 7 | Fig. 2e's 4.5 % described as "below its starting value"; fraction lost in Fig. S1d overstated | relative to the value just after the run; 60–75 %, with a part that stays | group_H, synthesis | H-02, B-01 | no |
| 8 | An unnamed outside source mentioned in F-02 | mention removed | group_F | F-02 | no |
| 9 | B-01 and B-02 confidence High on a judgement experts may weigh differently | Medium | group_B, synthesis | B-01, B-02 | confidence only |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.

Sources still unverified and the statements that rest on them: C-010 (Ref. [46], Presland et al.). No finding rests on it; the review only records that the paper uses it and that the record was confirmed. No text addressed to a reviewer or an AI system was found in the paper.
