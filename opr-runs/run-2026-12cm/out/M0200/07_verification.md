# Verification log

Done in a fresh context: yes
Web access: yes (the record lookup was run live; sources were checked against the copies downloaded in this run)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| none | | | no source in error or unopened | | |

Valid: C-001 to C-010 (10 sources). The record lookup matched all ten (the C-001 title differs only by markup in the registry record). Each recorded quotation was found mechanically in the downloaded copy. C-001 (5 Å height, sign change under π/2 rotation), C-002, C-003, C-004 (normalization by I_c R_N; earlier atomic-resolution maps on Pb) were also read in context.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-06 | ratio 3.5; \|I_c\| about 1.9 | 3.5; 1.87 | 0.42 / 0.12; √3.5 | yes |
| E-06 | calculated change 2 % | 2 % | 1 / 0.98 − 1; colour bar of Fig. 5(j) re-read | yes |
| D-01 | \|I_c\| min/max 0.53 (earlier F-05 text) | 0.53 | √(0.12 / 0.42) | yes |
| F-05 (new) | midpoints about 200 and 180 fA | 199, 182 | colour-bar inversion of Fig. 4(b), 8 midpoints per orientation | yes (approximate) |
| D-01 | Fe rows 220 and 170 fA | about 190 and 160 | second colour-scale reading | same sign; readings differ, both approximate |
| A-03 | about 11 nA; about 1.6×10⁻¹⁰ A | 10.6 nA; 1.6×10⁻¹⁰ A | π·1.35 mV / (2·200 kΩ); I_c²·377 Ω / (4·70 µV) | yes |
| C-01 | 58 nS | 58 nS | 2·1.3 pA / 45 µV | yes |
| B-04 | about 1.4 | 1.42 | 1.78 / 1.25 | yes |
| E-04 | about 15 Å | 15.2 Å | 4 × 3.8 Å | yes |
| F-03 | I_c(Cu)/I_c(O) below about 0.2 | 0.16 to 0.25 | √(0.02 / 0.74), √(0.02 / 0.31) | yes |

## 3. Quotations

All 31 claim texts were matched mechanically against the paper's text: 26 exact. The other five (E-05, F-02, F-03, F-05, F-06) were found by hand in the layout text at their stated locations; symbols and line breaks defeat the plain match. The Fig. 3 caption's "magenta" and the cyan labels in panel (e) were confirmed on the page image.

## 4. Consistency

`claims.json` was built from the registry and blocks with `build_claims.py --write`; no mismatch with the synthesis table after the edits.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| F-05 (Major) | The states "considered" are pure states, and they are excluded. A d-like part of I_c vanishes on Fe and Se sites by the paper's own criterion and peaks at bond midpoints, but the measured maximum is on the upper Se, so the response is not d-dominated. The paper already says it cannot identify the specific state. | no | verdict lowered (Partially Supported to Supported); severity lowered (Major to none); confidence High to Medium | Fig. 4(b), (d) (Sec. III.D); criterion and protected lines, Sec. IV; "cannot uniquely establish", Sec. V. The sentence stands once nematic mixing is mentioned as a caveat; the paper itself does not mention nematicity. |
| E-06 (Major) | "Consistent" is qualitative; the paper says the quantitative distribution is model-sensitive, and the FeSe conclusion rests on symmetry, not on contrast. | partly (ordering and nodes credited) | severity lowered (Major to Minor); verdict unchanged | Sec. V: "their quantitative spatial distribution depends sensitively on microscopic details of the theoretical model"; Sec. IV: no protected nodes for A1g. No conclusion uses the size of the calculated contrast. |

The Contradicted verdicts (E-02, E-07) were re-checked against Sec. IV and the site labels of Fig. 5(j) and stand, at Minor. For E-02, a strictly two-dimensional reading would let the in-plane C2 axes act as vertical mirrors, but C4 and S4 still fix no line.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | F-05 said a large d part was not excluded; the site dependence of the paper's data disfavours a d-dominated response | block rewritten; main issue I-1 replaced by a caveat | group_F, 06, 05, ref_4, ref_x_fernandes | F-05 | yes: Supported |
| 2 | Row asymmetry of Fig. 4(b) was offered as support for the nematicity objection; by symmetry an Fe–Fe distortion cannot produce it | removed as support; noted as a possible artefact | 06, group_D | D-01, F-05 | no |
| 3 | E-06 rated Major although the paper states the model sensitivity and no conclusion uses the contrast | Minor | group_E, 06 | E-06 | no (severity) |
| 4 | Citation verification marked partial although all ten sources relied on are confirmed; the unopened paper references carry no statement of the review | set to all | 06, run.json | none | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Published versions of the sources read as arXiv copies were not opened, as recorded in `citations.json`.
