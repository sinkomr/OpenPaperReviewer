# Verification log

Done in a fresh context: yes
Web access: yes

The checker had the phase files, the paper, the opened source texts and the extraction scripts, not the reasoning behind them.

## 1. Sources

No source was found to be in error, and none was left unopened. All 11 are in `citations.json`.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| — | — | — | — | — | — |

Valid: C-001 to C-011 (11 sources). Records of all 11 match (`verify_citations.py`). Quotations of the eight sources with saved text (C-001, C-002, C-004, C-005, C-007, C-008, C-010, C-011) were matched mechanically. C-003 (abstract, OpenAlex), C-006 (abstract, OpenAlex) and C-009 (abstract, Europe PMC) were read in this phase. C-006 and C-009 had been recorded as unverified.

Two characterizations of sources were adjusted (see section 6): [31] on a non-monotonic current dependence, and [48] on the perpendicular critical field.

## 2. Numbers

The figure calibrations were checked against the tick positions in the vector files and the axis labels on the rendered pages (Figs. 1(b)–(d), 2(a)–(c), 3(a),(c), 4(a),(c)). Curve colours match the legends. Fig. 2(a), Fig. 2(c) and Fig. 4(c) at 0 V, calibrated on separate axes, agree with one another. Fig. 2(a) divided by I³ and Fig. 2(c) differ by up to 0.1 ×10¹⁸ at 2.25 µA, which is interpolation between vertices.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-01, I-1: local exponent, Fig. 2(a), 0.25 K | 4.5, 3.1, 2.8, 2.4, 1.7 | 4.55, 3.11, 2.78, 2.38, 1.74 | ln(V₂/V₁)/ln(I₂/I₁), 0.5 µA steps from 1.5 to 4 µA | yes |
| C-01: V/I³, Figs. 1(d), 3(c) | 12–14, 8.3, 3.6, 1.4 | 11.9/13.8, 8.5/8.3, 3.64/3.59, 1.44/1.37 | V/I³ at 1, 2, 3.5, 5 µA | yes |
| I-1: Fig. 2(a) against Figs. 1(d), 3(c) | up to a factor of about 3 | 2.8 at 2 µA; 6.5 at 1.5 µA; 3.6–4.1 at 1 µA | 67.7/23.8; 41.8/6.4 | no, corrected |
| F-02, methods topic 1: V3ω predicted from Fig. 1(c) | within about 15% from 1 to 10 µA | 7–15% from 1.5 to 10 µA; at 1 µA 10.9 against 11.9 and 13.8 µV | script rerun, and an independent least-squares inversion with 41 and 101 knots and midpoint quadrature (values agree with the script within 1 µV) | range corrected to 1.5–10 µA |
| F-02: sign, phase and amplitude convention | magnitude compared; rms/peak cancels | holds | for v = ai + ci³ the sin 3θ coefficient is −cI₀³/4, so the prediction is −b₃; replacing v(i) by v(√2 i)/√2 turns the peak relations into rms ones. Fig. 3(c) carries the opposite sign to Figs. 1 and 2, as stated | yes |
| B-02: V⊥/V∥, Fig. 1(c) | 1.08, 0.74, 0.31, 0.17, 0.097, 0.057 | same | ratio at 0.5, 1, 2, 3, 5, 10 µA | yes |
| E-01: midpoint of each curve's own 4 K value | 1.254–1.461 K; +0.29 K at 90% | same | vector data of Fig. 4(a) | yes |
| E-01: onset region | — | every level from 0.5 to 0.99, and a tangent-intersection onset (1.67 to 1.89 K), moves up with VBG | same data | supports the verdict |
| D-05: zero crossings and 2 T value | ±0.88 T, 1.12 T at 0.5 µA, +9.6 µV | same | first positive value in Fig. 3(c) | yes |
| D-07: α* = 3.75 predictions | 30 µV at 2 µA, 3.75 µV at 1 µA | same | 3.75 × 8; 3.75 × 1 | yes |
| B-03: per cubed current (added) | — | 1.4×10¹² and 1.7×10⁵ V/A³ | 180 µV/(5 µA)³; 0.92 mV/(1.74 mA)³ | — |
| D-01, D-02 | 0.83 T gives about 20 nm; ξ₀ 26.2 nm; dirty limit about 70 nm | 19.9 nm; 26.19; 69.6 | √(Φ₀/2πB); 1.35 × 19.4; (19.4/0.855)²/7.4 | yes |
| Methods topic 3: V3ω/V1ω | about 0.2 at 1–5 µA | 0.22, 0.26, 0.20, 0.12 (Fig. 1) | ratio at 1, 2, 3, 5 µA | range restated as 0.1–0.26 |

## 3. Quotations

All 43 claim texts were compared with the plain text of the paper: 35 exact, 5 matching as words only (B-01, B-03, C-01, E-06, F-04), 3 not found by the script (A-02, C-03, D-01). A second letter-only match found A-02 and D-01 contiguous and every part of C-03 present, interrupted by a page break. No claim text was altered. Locations of the Critical and Major claims were checked against the text.

## 4. Consistency

`claims.json` was built from the registry and blocks with `build_claims.py` after all changes, and the synthesis table was edited to match. The validator reports no disagreement.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-01 | α is within 4% of constant from 2 to 3 µA in Fig. 2(c); the text says the law does not reach zero current | yes: that window is the top of a broad maximum (exponent 4.5 at 1.5–2 µA, above the stated ≲1 µA limit), and Figs. 1(d), 3(c) show no plateau at a stated 250 mK. Fig. 3(a) and Fig. 4(a) at 0 V give the same R(T), so a change of device state is an unlikely explanation | none; Critical kept | — |
| F-02 | TDGL reproduces the size of the signal without fine tuning (SM Fig. S23), claimed only for T ≳ Tc | yes: the comparison is unavailable (F-03), most data lie below Tc, and the first-harmonic check shows V3ω adds no discrimination | none; Critical kept | — |
| B-02 | 6% is the geometric factor read in the resistive state | partly | verdict lowered to Partially Supported, severity to Minor | p.2, Fig. 1(c): the ratio is 0.057–0.097 at 5–10 µA, where V⊥3ω peaks; the headline claims concern V∥ |
| B-03 | per unit current the signal is far larger | partly (the review's own strongest reading) | Partially Supported, Minor | Fig. 1(d), p.2: 180 µV at 5 µA against 0.92 mV at 1.74 mA in [31] |
| B-04 | magnitudes are obviously large | yes: no value or normalization is given | none | — |
| B-05, F-05, F-07, F-08, D-08 | the mechanism is argued from field and temperature trends | yes | none | — |
| B-07 | Fig. 2(a) shows only 3 µV at 1 µA; the limit is stated as a caveat | partly | severity lowered to Minor | p.2: the paper states the cubic law does not reach zero current; the failure that matters (above 1.5 µA) is carried by C-01 |
| C-03, C-04, D-07, E-04 | the trends with T, B and VBG survive | yes: trends kept, coefficient not defined. E-04's variation up to I* is only 7–14% in Fig. 4(c), but its 0 V sweep is that of Fig. 2(a) | E-04 wording narrowed; verdict kept | — |
| D-05 | the signal does collapse at about 0.9 T; the rest is background | partly | severity lowered to Minor | Fig. 3(c), p.4: the 5 µA signal falls from 171 µV to under 10 µV; the correlation in F-01 and D-08 does not need an exact zero |
| E-01 | T* is an onset defined in SM Fig. S8; on the plotted curves a high fixed level moves down | partly | answered with evidence: verdict kept | — |
| E-05 | Fig. 2 shows a maximum for the 0 V sweep | no | verdict Contradicted → Unsupported | Figs. 2(a),(c), p.3 |
| E-06 | the trend is monotonic in VBG at every current below I* | no | severity lowered to Minor; the sign-reversal argument removed | p.5 and Fig. 4(c): the paper restricts the regime to I ≤ I* ≈ 3.2–3.3 µA, where the ordering never changes |
| F-03, F-06 | the supplement has the analysis | yes: Cannot Evaluate | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Disagreement of Fig. 2(a) with Figs. 1(d), 3 understated | about 3 at 2 µA, about 6 at 1.5 µA | 06 | C-01 | no |
| 2 | Prediction accuracy quoted from 1 µA | from 1.5 µA; 1 µA values given | 05, 06 | B-01, F-02 | no |
| 3 | B-02 judged Contradicted although its narrower form holds | Partially Supported, Minor | group_B, 06, claims | B-02 | yes |
| 4 | B-03 judged Unsupported although the review's own narrower form holds | Partially Supported, Minor, Medium; B-05 now blocked by B-04 only | group_B, ref_31, 06, claims | B-03, B-05 | yes |
| 5 | B-07 severity | Minor | group_B, 06, claims | B-07 | severity |
| 6 | D-05 severity | Minor | group_D, 06, claims | D-05 | severity |
| 7 | E-05 called Contradicted although the paper's Fig. 2 shows the 0 V maximum | Unsupported, Medium | group_E, 06, claims | E-05 | yes |
| 8 | E-06 said the sign of the gate effect depends on current; it does not below I* | restated; Minor | group_E, 06, claims | E-06 | severity |
| 9 | C-03 summary "factor of about 4" did not correspond to the plateau range | 8.5 to 3.6 from 2 to 3.5 µA | group_C, claims | C-03 | no |
| 10 | E-01, E-04 did not address the strongest replies | caveats added | group_E | E-01, E-04 | no |
| 11 | [48] described as not supporting; it reports a perpendicular critical field of about 2 T | Supports in part | ref_48, 06 | D-03 | no |
| 12 | [31] said to support a non-monotonic current dependence; its text reports two plateaus | restated as not confirmed from the text | ref_31, 06 | — | no |
| 13 | C-006, C-009 unverified | abstracts opened; confirmed | ref_33, group_B, group_F, 05, 06, citations, run.json | B-04, F-06 | no |

Final sweep: no source was marked as an error, so none needed removal. The phase files were searched for the superseded values and "unverified" labels on C-006 and C-009.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none of the 11. C-003, C-006 and C-009 were read at abstract level only. The paper's own background references, including [43] and [44], were not read, and no statement of the review rests on them.
