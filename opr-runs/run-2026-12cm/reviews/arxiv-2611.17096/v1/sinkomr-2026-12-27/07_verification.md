# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source's result is error or could not open. Every record matched in the script lookup (13 of 13). Supporting quotations were compared with the saved copies (C-001, C-002, C-005, C-009, C-010, C-011) or the saved OpenAlex abstracts (C-003, C-004, C-006, C-007, C-008, C-012, C-013).

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|

Valid: C-001 to C-013 (13 sources). C-013 (Monaco et al. 1999) was used in the A-02 check without a table entry and was added. The summary of C-011 in `04_references/ref_27.md` overstated the range where the source establishes transverse-acoustic character; see section 6.

## 2. Numbers

Values from Fig. S10 were recomputed from the pixel positions of the plotted points in the embedded image (about ±0.1 meV in position).

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-06, frequency ratio 7/1 kbar at Q = 4.00, 5.54, 7.17, 8.74 | 1.37, 1.15, 1.19, 1.16 | 1.38, 1.15, 1.15, 1.17 | 7.26/5.26, 8.84/7.72, 8.71/7.56, 9.26/7.92 | approximately; corrected |
| B-06, ratio at Q ≥ 10 | 1.3–1.7 | 1.28–1.69 | 11.54/9.04, 9.83/7.72, 12.17/7.26, 11.54/6.83 | yes |
| B-06, average from Q ≥ 7 | about +38 % | about +40 % (+33 % over all Q) | means of six points 10.51/7.72 = 1.36; weighted by plotted bars 1.40 (all Q: 1.33) | approximately; corrected |
| B-06, 55 ± 12 % | 1.55 ± 0.13 | same | 11.5/7.4; quadrature of 0.7/11.5 and 0.4/7.4 | yes |
| B-05, Γ/Ω | 0.65–1.05 at Q = 4; 1.2–2.0 at 5.54; 1.4–2.7 for Q ≥ 7 | 0.65–1.04; 1.15–1.96; 1.42–2.67 | read from the right-hand panels | yes |
| C-01, C-02 | 1.007 | 1.007 | sqrt((1.88/1316)/(1.62/1150)) | yes |
| C-02 | v_T = 1190 m/s; 3.1 meV at Q = 4 | 1187 m/s; 3.13 meV | sqrt(1.62e9/1150); 6.58e-16 eV s × 1187 × 4e9 | yes |
| C-03, C-04 | 0.948; 0.5σ; 1.3σ | 0.949; 0.47σ; 1.33σ | sqrt(18.02/20.03); (0.948−0.92)/0.06; 0.08/0.06 | yes |
| C-05 | 3.5σ | 3.5σ | (0.92−0.71)/0.06 | yes |
| D-02 | about 4030 m/s | 4026 m/s | (10.6 meV/ħ)/4e9 m^-1 | yes |
| B-03 | about 7 % and 2 % higher | 6.9 %, 2.1 % | 3330/3115, 3410/3340 (Krisch values not re-read from the replot) | yes |

## 3. Quotations

All 33 claim texts were matched with the paper by script: 22 exact, 6 as words only (A-01, A-05, B-01, B-04, D-01, E-03), 5 not found (A-03, C-01, C-03, C-06, C-07). The five not found were checked by hand in the layout text and are verbatim; symbols, subscripts and a column break defeat the plain match. None of the six word-only matches belongs to a finding that turns on a number. The supplement quotations in A-01, B-05 and C-06 were checked and are verbatim.

## 4. Consistency

`claims.json` was built from the registry and blocks after the changes below; the synthesis appendix was updated to match. No other difference found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-05 | "Close to critical" is the high-Q plateau across pressure, and the supplement discloses the model dependence | partly | verdict lowered to Supported; caveats kept in section 4 | p.2 "(plateau value for Q ≥ 10 nm−1)"; S2-B.1 (Q ≥ 7); S2-B.3 states the model dependence. The pressure independence and heavy damping, which the conclusions use, do not depend on either limit |
| B-06 | The value is the stated Q ≥ 10 average, with its uncertainty; the rise exceeds the modulus expectation in any window | partly | verdict lowered to Supported; window sensitivity kept in section 4 | Fig. 3 caption, "Q average with Q ≥ 10 nm−1", cited by the claim. From Q ≥ 7 (about +40 %) or all Q (about +33 %) the conclusion that hardening far exceeds the G∞/ρ expectation still holds |
| C-02 | No TA mode can harden by 55 % when G∞/ρ is constant | yes: long-wavelength modulus against a plateau above Q_MAX | none | — |
| C-04 | The conclusion only claims to rule out proton-dominated optic motion | no | answered with evidence (block and I-3); kept Major, because E-03 still rejects a purely optic mode and nothing else argues against a whole-molecule one | — |
| C-06 | The sentence is hedged, its limits are stated, and no conclusion uses it | no | severity lowered Major → Minor | p.3 "Despite the limited intensity … and the limited dynamical range"; S3 (no strong conclusion at 2 nm^-1); the conclusions on p.4–5 do not use the result. The block's remark about the IXS range was misdirected (the sentence concerns INS) and was removed |
| D-06 | The assignment is offered as "It appears that", and the argument needs only several branches near 10 meV | no | severity lowered Major → Minor | p.4 "It appears that …"; Fig. 3e shows the branches on which D-05 and the third observation rest, whatever their sub-network origin |
| E-01 | Each observation excludes a different single branch | yes: a molecular TO branch passes all three | none | — |
| E-02 | The abstract says only "suggesting" | yes: the conclusion drops the hedge, and the liquid data resolve no superposition | none | — |
| E-03 | Ice VI branches map onto the liquid feature | yes: no polarization or branch information for the liquid | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-05 rated a Major finding for limits the paper states | Supported; caveats moved to minor points | group_B, synthesis, claims.json | B-05 | yes: Partially Supported/Major → Supported (confidence High → Medium) |
| 2 | B-06 rated a Major finding although the claim cites a figure with a stated window and conclusions stand | Supported; window sensitivity moved to minor points; I-4 removed | group_B, synthesis, claims.json | B-06 | yes: Partially Supported/Major → Supported |
| 3 | C-06 severity; remark about the IXS Q range | Minor; block reworded; I-6 moved to minor points | group_C, synthesis, claims.json | C-06 | severity only |
| 4 | D-06 severity | Minor; I-7 moved to minor points | group_D, synthesis, claims.json | D-06 | severity only |
| 5 | C-011 said to find TA character "established below about 8–9 nm^-1" (ref_27); elsewhere only "at low Q" | Established up to about Q_MAX/2; not decidable above Q_MAX | ref_27, group_C, synthesis, citations.json | C-02 | no (strengthens the finding) |
| 6 | C-001 moduli described without their IXS velocity input | Added | group_C, synthesis, citations.json | C-02 | no |
| 7 | Several Fig. S10 readings off by up to 0.45 meV | Values updated | group_B, 00_extraction | B-06 | see row 2 |
| 8 | Monaco et al. not in the citations table | Added as C-013 | citations.json, group_A, synthesis | A-02 | no |
| 9 | C-04 block did not address the conclusion's narrower wording | Added | group_C, synthesis | C-04 | no |
| 10 | Verification marked partial although every source the review relies on is confirmed | Set to all; abstract-only reading stated in the limits | synthesis, run.json | — | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Seven sources (C-003, C-004, C-006, C-007, C-008, C-012, C-013) were read only as abstracts and are used only for what the abstract states. Claims whose judgement would need their full text stay Cannot Evaluate (A-02, D-02, D-08).
