# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Kong et al., Advanced Photonics 6, 016004 (2024) | metadata | could not open | — | stays unverified; the Phase 4 search log stands; no verdict rests on it |

Valid: C-001, C-002, C-003, C-004, C-005 (5 sources). All 6 records match the record lookup. The recorded quotations of the five were found in the source texts. Passages behind Major findings were re-read: the 1/√n law and independent domains (C-001), the 23 nm length and long-range coupling across the wire (C-002), and Kong's ten photons with a microstrip and rising-edge time (C-003). All were read as arXiv versions.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-03, I-1 ⟨n⟩/P (µW⁻¹) | A 4.71, 1.58, 1.78; B 3.84, 4.43, 5.21 | same (B middle 4.425) | 0.99/0.21, 2.68/1.70, 9.08/5.11; 3.07/0.80, 7.08/1.60, 8.96/1.72 | yes |
| B-03 areas at 2.68 | 0, 0.57, 0.23, 0.19, 0.02 | same | re-run of the trace; areas n2 to n5: 47604, 18724, 15594, 1366 | yes |
| B-03 Poisson at 2.68 | 0.21, 0.28, 0.25, 0.17, 0.09 | same | 2.68^n/n!, normalised over n=1-5 | yes |
| B-03 n5/n4 at 9.08 | 0.94; 1.8; about 30 | 0.94; 1.82; 29.6 | 14156/15007; 9.08/5; P(≥5)/P(4) | yes |
| B-03 n1/n2 at 0.99 | 1.08; 2.0 | 1.08; 2.02 | 50938/47010; 2/0.99 | yes |
| B-03 common scale of fills (new check) | — | median ratio 1.018-1.022; rms 2-3 px on peaks of 145-180 px | sum of fitted fills against the red total-fit curve on a 450 dpi render | fills share a scale |
| B-02 P(n≥8) at 8.96 | 0.67 | 0.671 | 1 − Σ₀⁷ | yes |
| E-01 β at 25 nm; legend length | 0.0078, 0.0039; 384 nm | same | 25/3200, 25/6400; 0.12×3200, 0.06×6400 | yes |
| E-01 µn − µc at top n | 37 / 250 ps (A); 496 ps / 1.25 ns (B) | same | T0 exp[−γn/(1−nβ)] with both β | yes |
| E-01 refit at 25 nm | rms 5.5, 31 ps | 5.5, 30.9 ps | three-parameter least squares on read µn | yes |
| E-04 barrier | negative from n=2 (A), n=4 (B), to about −2.6 | sign change at nβ > 0.2; −2.71 from Eq. (9) with α=0.8, about −2.55 read on Fig. 4c | U = (γ/αβ)(1 − α/(1−nβ)) | yes |
| D-01 spacings | A 262 to 96 ps; B 660 to 260 ps | same | differences of Fig. 4a readings | yes |
| D-04 step ratios | 12; about 2.5 | 12.0; 2.5 (A 2.7) | 0.293/0.0244; 660/260; 262/96 | yes |
| E-02 model τn | A 490, 163, 75, 42, 27 ps | same | quadrature of Eq. (6) | numbers yes; agreement with data overstated (see §6) |
| D-05 Gaussian cross-check | 99.4 % | 99.43 % | Φ(2.15 × 2.355/2) | yes |
| B-05 photons per pulse | 5.4×10⁶ | 5.44×10⁶ | P/(f hc/λ) | yes |

Figures looked at again: Fig. 2a (fills and full panel), Fig. 3a, Fig. 4.

## 3. Quotations

All 32 claim texts were matched by the claim check against the paper's text: 22 exact, 5 as words only (A-01, B-04, E-01, E-04, E-08), 5 not found (A-03, B-03, D-03, E-09, F-01). All ten were compared by hand with the layout text; they differ only by line or column breaks, hyphenation, symbols or an omitted equation. E-06 and E-07 had dropped the paper's opening qualifier "In the phenomenological model", now restored. F-01's location gave Sec. VI, where the wording is "as a route toward"; the location is now the Abstract only.

## 4. Consistency

No difference in verdict, severity or confidence between scrutiny blocks and the synthesis table before correction. `claims.json` was rebuilt after the corrections.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-02 | The paper says "assigned", from ordering and power dependence | yes, the power-dependence support is B-03 | none | — |
| B-03 | The Poisson fits are in the supplement; the drawing may not be to scale; detection efficiency reweights n | partly | answered with evidence: fills match the total fit; middle-power ratios fit no Poisson mean | — |
| D-01 | The abstract, Sec. V and Sec. VI say "relative to their widths" | yes | none: the title is a headline claim and needs the narrower form | — |
| D-04 | Sec. IV itself says Device A spacing compresses, and the contrast is about distinguishability | partly | confidence lowered to Medium (reading of the sentence); Major kept, since the Abstract wording still needs narrowing | — |
| E-01 | A wrong sentence only; 25 nm also fits the data | no | answered with evidence: at 25 nm the redistribution term is at most a 4 % effect, so neither repair keeps the model's physical reading | — |
| E-04 | Utrav is only a "proxy" in a phenomenological model | yes: sign follows from Eq. (9) and is plotted in Fig. 4c | none | — |
| E-05 | The model is offered as non-unique and phenomenological | yes | none: the β conflict and negative barrier are not stated limitations | — |
| E-06 | Framed "In the phenomenological model", with "idealized" uniform positions; Sec. V treats beam width | partly | none: Sec. V treats only longitudinal spread; the transverse conflict with a 0.3 µm spot is not stated | — |
| E-07 | The paper says the microscopic origin is not identified | partly | severity lowered Major to Minor | Sec. V, last paragraph ("rather than identify the microscopic origin of each fitted parameter"); Sec. VI ("remain to be established"). The conclusions say the model "interprets" the shifts and do not go beyond this; defects of the model itself stay in E-01, E-04, E-05 |
| F-01 | Sec. V and Sec. VI call it "promising" and a "route toward" | yes, strongest reading in F-01 | none: the Abstract claim still rests on unanchored labels | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-02 was Supported although Fig. 3a points lie off the curve (A n=2; B n=6-8) | Partially Supported, Minor | group_E, 05_methods, 06_synthesis, claims.json | E-02 | yes: Supported to Partially Supported |
| 2 | E-06, E-07 quoted without the paper's qualifier | qualifier restored | 02, group_E, claims.json | E-06, E-07 | no |
| 3 | E-07 rated Major despite the paper's stated limitation | Minor; moved to §4 of the synthesis | group_E, 06_synthesis, claims.json | E-07 | severity only |
| 4 | D-04 confidence High for a judgement on how a sentence reads | Medium | group_D, 06_synthesis, claims.json | D-04 | no |
| 5 | B-03 left open that the fills might be rescaled | total-fit comparison and ratio test added | group_B, 06_synthesis | B-03 | no |
| 6 | E-01 did not say what survives a 25 nm refit | added | group_E, 06_synthesis | E-01 | no |
| 7 | F-01 location included Sec. VI, which words it differently | Abstract only | 02, group_F, claims.json | F-01 | no |
| 8 | Garbled sentence in E-08; figure caption lacked a colour key | reworded; key added | group_E, 06_synthesis | E-08 | no |

Final sweep: no source is marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-006 (Kong et al. 2024). The statement that a microstrip detector resolved up to ten photons earlier (F-01, synthesis §6) rests on C-003's account of it.
