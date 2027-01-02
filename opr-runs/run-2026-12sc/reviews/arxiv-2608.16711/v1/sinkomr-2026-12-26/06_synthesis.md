# Review of "Proximity-induced superconductivity in a bilayer graphene quantum point contact"

| | |
|---|---|
| Paper | arXiv:2608.16711, v1 |
| Notices on the paper | none found (arXiv abstract page) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports a split-gate quantum point contact (QPC) in bilayer graphene next to one Al electrode. The main observations are clear in the figures: conductance plateaus raised above their normal values and restored by a field, gap peaks and above-gap dips, a switching current that rises in eight flat steps, and an excess current that grows as the channel opens. The quantitative analysis is weaker. The most important problem is that the constant critical power of 0.5 nW behind the heating interpretation does not follow from the stated parallel resistance of 5 kΩ: with it the power at the switching point falls from 1.0 to 0.58 nW, and the plotted model points correspond to about 2.6 kΩ. In addition, the integral of the plotted G(V) does not lose its excess current above the dip, and several derived numbers do not recompute.

**In plain language.** The experiment sends electricity through a very narrow, adjustable channel next to a superconductor. The current at which superconductivity breaks down goes up in clean steps as the channel widens. The explanation offered is heating, and it may well be right, but the numbers printed in the paper do not add up to it without another value for one resistance.

## 2. What the paper establishes

- A gate-defined QPC with resolved one-dimensional modes next to a single superconducting contact (A-01, A-03, A-04).
- Andreev enhancement of the plateaus, by a factor of roughly 1.2 on most steps, removed by magnetic field (B-01, B-02, B-04). The field and 1.7 K comparisons are good controls, and the gap peaks and dips vanish at 40 mT (C-04).
- A switching current that steps with the 10 mK conductance plateaus, seen densely in gate voltage (D-01). Calculation: its square is linear in mode number with a slope of 0.50 nW × 4e²/h, which is a real regularity.
- An excess current that rises from 0 to about 60 nA across seven modes (E-03).
- Reduced gaps in Ti/Al-contacted devices have precedent (C-02); the data support a mode-resolved platform (F-03).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The heating model does not follow from the stated resistances (A-02, D-03, D-04)

Calculation from the plateau values of Fig. 3 with G = N·4e²/h + 1/(5 kΩ): P = I_sw²/G = 1.04, 0.80, 0.69, 0.65, 0.63, 0.61, 0.60, 0.58 nW for N = 0–7 (about ±2 %). The plotted model triangles satisfy I² = P_c·G only with a gate-independent conductance of 384 µS (R = 2.6 kΩ), and the inset power at pinch-off (≈ 0.55 nW) implies the same. Comparing I_sw at 11 V in Fig. 3 (≈ 822 nA) with that in Fig. 4a (≈ 567 nA, QPC only) also points to about 2.1 kΩ, on the assumption of negligible series drop. The data themselves fit constant power with R ≈ 2.5 kΩ, so the abstract's "consistent with a heat dissipation-driven transition" survives only under that condition. R∥ = 5 kΩ is shown only in the unavailable supplement. A statement of the resistances used would settle it.

![Cropped Fig. 3: switching ridge, model triangles and power inset](figures/fig3_crop.png)

*What to look at: the triangle at N = 0 is near 440 nA, whereas √(0.5 nW / 5 kΩ) = 316 nA. From Fig. 3 of Galante-Agero et al., arXiv:2608.16711v1; cropped, nothing else changed.*

#### I-2: The excess current does not collapse in the integrated data (E-01, E-02, C-03)

Integrating the Fig. 4a trace and subtracting the conductance it shows above the dip (26.3 e²/h) gives I − V/R = 63 nA at 300 µV, 45 nA at 500 µV and 37 nA at 575 µV. The dip removes about 8 nA; losing the excess current would need it to remove 45 nA. The dashed lines in the figure have a slope of about 27.7 e²/h, not the measured normal conductance, and the reported offset (≈ 47 nA) depends on that choice. The dip does track the superconducting state (Figs. 2c,d), and heating-induced loss of excess current is established in other junctions [C-004, C-005]; what is missing is its demonstration here. A voltage correction not applied to the plotted axis, or an unresolved current jump, could explain the figure. The numerical I(V), R and the fit window would settle it. The standard approach compares with a normal-state I(V) [C-002].

![Cropped Fig. 4: G(V), integrated I–V with dashed lines, and extracted excess current](figures/fig4_crop.png)

*What to look at: in (a), G above the dip is about 26 e²/h while the dashed lines are steeper. From Fig. 4 of Galante-Agero et al., arXiv:2608.16711v1; cropped, nothing else changed.*

#### I-3: "Modes govern" both regimes is stronger than the data (F-01)

The currents follow the number of modes through the conductance. The gap and critical fields are not shown to depend on the modes, and in the heating picture the channel only sets the resistance while the contact sets the threshold. The supported statement is that the mode number sets the conductance and thereby the size of the Andreev current and the switching current.

## 4. Minor and cosmetic points

- B-03: BTK at zero bias gives τ = 0.84 for G_s/G_n = 1.25; τ = 0.9 would give 1.49 and 0.88 would give 1.40 (the review's own calculation; the 1982 paper was not opened [C-012]).
- E-05: 4Δ/(3eR) per mode at 120 µeV is 24.8 nA, not 28 nA.
- E-07: at τ = 0.84–0.88, BTK gives 17–19 nA per mode; the further drop to 9 nA is attributed to heating without an estimate.
- E-06, E-04: the 9 nA slope carries the baseline ambiguity; Fig. 4b shows no flat steps, and Fig. 1c plateaus sit about 1 V above those at 10 mK.
- C-01: the plotted conductance peaks are at about 105–112 µV, not 120; Δ should be in µeV.
- B-05: the field that removes the enhancement differs by about 5 between the two orientations in Figs. 2a,b, not 10.
- B-06: the QPC–contact cavity origin of the fluctuations is not tested.
- F-02: supercurrent through a gate-defined constriction in bilayer graphene was reported in the paper's Ref. [24] [C-001].
- Related work not cited: quantization doubling through a gate-defined QPC next to Al on a 2D electron gas [C-007].
- C-05, D-02, D-05: not evaluable without the supplement.
- Fig. 2c top trace dips (±478 µV) differ from the map at zero field (±523 µV); the field maps are centred about 5–10 mT from zero.
- Wording: "purple curve in Fig. 2(c)" is in 2(d); "B⊥ and B∥ respectively" is reversed; "Fig. 3(b)/(c)" refer to unlabelled parts; Fig. 4a axis reads V_sd (V); the inset power is the total device power, not that of the QPC alone.

## 5. Concerns raised at intake

None (standard review).

## 6. References

[24], [54], [41], [51] and [36] support their use; [37], [53] and [35] support it in part (different thickness, geometry or material). [26] could not be opened; its formulas were recomputed by the review. [39] was not read.

## 7. Methods

Sound: field and temperature controls; a dense gate-voltage map of the switching current. Gaps: series and parallel corrections are not reproducible from the main text; the excess-current baseline is undefined; no line-shape fit; no uncertainties, data statement or supplement.

## 8. What would settle the open questions

1. The series and parallel resistances, and G at each plateau used in Fig. 3 (settles I-1). Smallest set, with item 2.
2. Numerical I(V) through and well above the transition with a normal-state I(V) at B⊥ = 40 mT (settles I-2).
3. P_c against bath temperature, and up and down current sweeps.
4. A broadened BTK fit at several V_CG for Δ and τ against N (bears on I-3).
5. The supplementary material, including the second device and critical fields.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: QPC with one Al electrode | established |
| B-01: plateaus enhanced | established |
| C-03: dip signals loss of superconductivity and of excess current | established in part |
| D-01: stepped switching current | established |
| D-04: consistent with dissipation-driven transition | established in part |
| E-03: excess current grows with mode number | established |
| F-01: modes govern both regimes | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | QPC with one Al electrode | 1 | Supported | none | High |
| A-02 | R∥ ≈ 5 kΩ | 1 | Cannot Evaluate | Major | Medium |
| A-03 | Plateaus near 4Ne²/h | 1 | Supported | none | High |
| A-04 | Ballistic channel | 1 | Supported | none | High |
| B-01 | Plateaus enhanced | 2 | Supported | none | Medium |
| B-02 | Steps of 1.25 × 4e²/h | 2 | Supported | none | Medium |
| B-03 | τ ≈ 0.9 | 2 | Contradicted | Minor | Medium |
| B-04 | Enhancement lost with field | 1 | Supported | none | High |
| B-05 | Order-of-magnitude anisotropy | 1 | Partially Supported | Minor | Medium |
| B-06 | Fluctuations from QPC–contact reflections | 1 | Unsupported | Minor | Medium |
| C-01 | Δ ≈ 120 µeV | 1 | Partially Supported | Minor | Medium |
| C-02 | Reduced gap matches Ti/Al work | 1 | Supported | none | Medium |
| C-03 | Dip signals loss of SC and of I_exc | 2 | Partially Supported | Major | Medium |
| C-04 | Features vanish at 40 mT | 1 | Supported | none | High |
| C-05 | Critical fields | 1 | Cannot Evaluate | Minor | Medium |
| D-01 | Stepped I_sw | 2 | Supported | none | High |
| D-02 | Second device | 2 | Cannot Evaluate | Minor | High |
| D-03 | Constant 0.5 nW | 2 | Contradicted | Major | Medium |
| D-04 | Dissipation-driven transition | 2 | Partially Supported | Major | Medium |
| D-05 | 1/√R scaling | 1 | Cannot Evaluate | Minor | High |
| E-01 | I–V returns to V/R | 2 | Contradicted | Major | Medium |
| E-02 | Two-line extraction | 2 | Partially Supported | Major | Medium |
| E-03 | I_exc grows with N | 2 | Supported | none | Medium |
| E-04 | Steps at plateau positions | 2 | Partially Supported | Minor | Medium |
| E-05 | 28 nA per mode | 1 | Contradicted | Minor | High |
| E-06 | 9 nA per mode | 2 | Partially Supported | Minor | Medium |
| E-07 | Reduction expected | 2 | Unsupported | Minor | Medium |
| F-01 | Modes govern both regimes | 2 | Partially Supported | Major | Medium |
| F-02 | Gate-defined channels unexplored | 2 | Partially Supported | Minor | High |
| F-03 | Versatile platform | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Kraft et al. 2018 | full_text | confirmed |
| C-002 | Naidyuk and Gloos 2018 | full_text | confirmed |
| C-003 | Court et al. 2007 | full_text | confirmed |
| C-004 | Choi et al. 2010 | full_text | confirmed |
| C-005 | Tomi et al. 2021 | full_text | confirmed |
| C-006 | Shpagina et al. 2024 | full_text | confirmed |
| C-007 | Kjaergaard et al. 2016 | abstract | confirmed |
| C-008 | Gao et al. 2025 | full_text | confirmed |
| C-009 | Delfanazari et al. 2024 | full_text | confirmed |
| C-010 | Ibabe et al. 2023 | abstract | confirmed |
| C-011 | Overweg et al. 2018 | full_text | confirmed |
| C-012 | Blonder, Tinkham, Klapwijk 1982 | metadata | unverified |

## Appendix C: Limits of this review

- No supplementary material was available; the corrections, τ, critical fields, second device and bulk scaling could not be checked.
- Values from figures were read from 600 dpi renderings by eye or by pixel analysis; no numerical data were available.
- All sources read were arXiv versions; "full text" means the arXiv copy was opened and the relevant passages read. [26] and [39] were not read. Kjaergaard and Ibabe were read at abstract level.
- A later arXiv posting on a similar bilayer-graphene QPC appeared in a search and was not opened.
- Most references without a printed identifier were not record-checked.
