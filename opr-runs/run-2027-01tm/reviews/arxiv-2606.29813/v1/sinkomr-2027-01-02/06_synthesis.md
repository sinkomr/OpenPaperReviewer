# Review of "Field-induced topological Hall effect and butterfly-shaped magnetoresistance in the centrosymmetric antiferromagnet EuAuAs"

| | |
|---|---|
| Paper | arXiv:2606.29813v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports magnetization, resistivity, Hall effect and magnetoresistance of EuAuAs crystals and concludes that field-induced noncoplanar spin textures produce a topological Hall effect and butterfly-shaped magnetoresistance. The basic measurements largely stand: a transition near 5.7 K, easy-plane behaviour, a low-field change of magnetic state for in-plane field, a very large negative magnetoresistance, butterfly-shaped hysteresis and a clear angle dependence. The topological Hall effect is not established. It is what remains after subtracting an anomalous Hall term with a constant coefficient, while the same paper shows the longitudinal resistivity changing about eightfold over the fitted field range. Other ordinary forms of that term shrink or reverse the remainder, though they do not rule a topological part out.

**In plain language.** The authors see a bump in one electrical signal and read it as a sign of twisted magnetic patterns inside the crystal. The bump is real, but the way it was separated from more ordinary effects leaves out something large that their own data show. No measurement of the magnetic pattern itself is given. So the twisted-pattern explanation remains a possibility, not a finding.

## 2. What the paper establishes
- Hexagonal P63/mmc crystals with oriented faces (A-01, A-03), metallic resistivity with a low-temperature upturn (A-04) and larger c-axis resistivity (A-05).
- An antiferromagnetic transition near 5.7 K (B-01), positive Weiss temperatures (B-03, B-04), an in-plane easy direction (B-08), a low-field metamagnetic-type change and small hysteresis for H∥ab (B-06, B-09). These agree with earlier and parallel work.
- A Hall resistivity for H∥ab, I∥c that is not R0H plus a constant times M (C-01, C-03), seen in two crystals (C-12, in part).
- A large negative magnetoresistance (E-02, E-07), an MR maximum near the metamagnetic field (E-03), butterfly-shaped hysteresis, large for H∥ab and small for H∥c (E-04), and a strong angle dependence (E-06). Coverage in temperature and angle is a strength.
- The symmetry argument against a uniform bulk DMI (D-01).

## 3. Main problems

### 3.1 Critical

#### I-1: The topological Hall effect is not separated from the anomalous Hall effect (C-05, D-04, C-04, C-06)

Eq. (1) takes RS from 4-7 T and uses it at all fields. Fig. 4a, for the same field and current directions, shows ρ(H)/ρ(0) = 1.55 at 0.6 T and 0.19 at 7 T. The anomalous Hall resistivity depends on the longitudinal resistivity, a(M)ρ + b(M)ρ² [C-001].

Calculation by this review on data points extracted from the paper's vector figures (2 K):

| Anomalous Hall form | fit window | largest remainder (µΩ cm) | RMS (µΩ cm) |
|---|---|---|---|
| S·M (paper) | 4-7 T | 0.32 | 0.108 |
| S·M | 0-7 T | 0.28 | 0.104 |
| a·r·M | 0-7 T | 0.16 | 0.053 |
| b·r²·M | 0-7 T | 0.09 | 0.043 |
| a·r·M | 4-7 T | 0.38 in size, negative | 0.19 |

Here r = ρ(H)/ρ(0), and "largest" means largest in size. All have two free coefficients. The 4-7 T window is fitted equally well (within 0.005 µΩ cm) by S·M, a·r·M and b·r²·M, because r is nearly constant there; yet at 1.1 T the first gives +0.32 and the second −0.34. The b·r²·M form calibrated the same way gives about −4.4, more than the measured ρxz, which shows either that ρzz is a poor stand-in for that term or that the window cannot fix it. With full-range fits the ρ-dependent forms still leave 0.09-0.16, so a topological part is not excluded. Assumptions: the MR of Fig. 4 applies to the Hall crystal, ρzz stands in for the resistivity that enters (ρxx for H∥ab was not measured), and the full-range fits assume no topological term. The conclusion that the paper's remainder is model-dependent does not need the last assumption (fourth row). It does depend on the first two. It would be overturned if ρ measured on the Hall crystal, in both directions, were nearly field-independent, or if the remainder survived a conductivity-tensor analysis.

The resistivity curve used is that of Fig. 4c; repeating the refits with either sweep branch of Fig. 4a changes the largest full-range remainders by 0.01 µΩ cm or less, and the 1.1 T value of the 4-7 T a·r·M fit stays between −0.30 and −0.33 µΩ cm.

![Resistivity ratio and Hall remainders](figures/hall_ahe_models.png)

*Top: the resistivity changes strongly with field. Bottom: the remainder depends on the assumed anomalous Hall term. Data from Figs. 3 and 4 of Zhang et al., arXiv:2606.29813v1, CC BY 4.0; points extracted, refitted and replotted by this review.*

No independent evidence for a noncoplanar state is given, so the attribution to scalar spin chirality (D-04) has no support beyond the remainder. Kimbell et al. describe why such Hall shapes are ambiguous [C-002]. A preprint posted a week earlier reports a topological Hall effect in EuAuAs about ten times larger, about 3.5 µΩ cm, also from a scaled subtraction [C-006]; this does not confirm the present value.

**Would resolve it:** ρxx, ρzz and ρxz on one crystal, antisymmetrized, analysed with ρ-dependent terms; and diffraction in field.

### 3.2 Major

#### I-2: The signal does not vanish above TN (C-11, D-02)

At 6 K, above the quoted TN of 5.7 K, the remainder is 0.20 µΩ cm, 64 % of its 2 K value (Fig. 3d). It is nearly gone at 8 K. The text says it disappears above the transition and uses that to exclude fluctuation-induced chirality. That exclusion does not follow. Confidence is medium: the margin is 0.3 K and TN was not measured on the Hall crystal.

#### I-3: The domain and pinning mechanism is not tested (E-05)

The butterfly hysteresis is real (E-04), and for H∥ab it accompanies hysteresis in M(H), which supports a link to spin-dependent scattering. No sweep-rate, cooling-history, minor-loop or imaging data test domain evolution or wall pinning, and the H∥c loop (about 2 % MR) has no counterpart in M(H).

**Would resolve it:** sweep-rate and field-cooling dependence; then a domain-sensitive probe.

#### I-4: The overall conclusion on spin textures goes beyond the evidence (F-01)

The magnetic state strongly controls transport. That noncoplanar textures do so is not shown.

## 4. Minor and cosmetic points
- A-06: Fig. 1e inset labels and caption assign TN to opposite current directions.
- B-02: both χ(T) curves peak at the same data point; 6.3 K for H∥c should be about 5.7 K.
- B-07: M(H∥c) reaches about 7.2 µB, above 7 µB, and differs by 10 % from H∥ab.
- E-01: the H∥ab low-field MR is described as weak and negative. The butterfly loop and a slight negative MR (about −1.7 %) are there, but the main feature is a positive MR up to +55 % (Fig. 4a), also seen by others [C-003], [C-006].
- E-08: the hysteresis narrows on rotation but does not almost disappear; about 5 % MR splitting remains at 90° (Fig. 4d).
- The introduction calls the butterfly MR more pronounced for H∥c; the H∥ab loop is the larger. The 2 K, H∥c curves of Figs. 4b and 4d differ (low-field maximum 2.1 % against 6.3 %).
- A-02: EDS values are not given. B-05: curvature at 30 K is expected for a free ion (Brillouin 2.99 µB against linear 3.29 µB at 7 T). B-10: the zero-field structure is a proposal.
- C-07: 0.35 should read 0.32 µΩ cm. C-08: MnSi is about 70 times smaller (4.5 nΩ cm) [C-004].
- C-10: M derivatives match only the positive peak. C-12: crystal S2 is a third smaller and nonzero at H = 0. C-13: of the cited precedents only Gd2PdSi3 fits. D-03: untested.
- Hs is given as 2.5, 3.0, 3.35 and 3.55 T; Fig. 4c labels dM/dH, caption dM/dT; colour bar ρT_yx; no data statement.
- The printed authors of [35] omit the first two names [C-012]; [23] prints names in inverted form [C-011].

## 6. References
[21] contradicts the comparison made with it; [51] supports it. [48], [49], [50] do not support the statement that their signals were attributed to noncoplanar textures ([48] and [49] read as abstracts); [23] does. [29] supports its use. arXiv:2606.23140 is not cited and is a useful comparison.

## 7. Methods
Structure checks and the temperature and angle coverage are sound. Gaps: contact geometry, field-parity processing, sweep rate and crystal identities are missing; the Hall subtraction ignores ρ(H); magnetization normalization shows a 10 % direction dependence that an S-state ion should not have; no probe of the magnetic structure.

## 8. What would settle the open questions
Smallest set for the Critical findings: (1) one-crystal ρxx, ρzz, ρxz with antisymmetrization and ρ-dependent AHE analysis.
Then: (2) sweep-rate dependence of the loops; (3) neutron or resonant x-ray diffraction in field; (4) Hall data between 6 and 8 K with TN measured on that crystal; (5) weighed-crystal magnetization.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: AFM transition at 5.7 K | established |
| B-06: small hysteresis for H∥ab | established |
| B-09: metamagnetic transition for H∥ab | established |
| C-05: pronounced topological Hall effect | not established |
| D-04: attributed to scalar spin chirality | not established |
| E-04: butterfly-shaped MR hysteresis | established |
| E-05: spin scattering, domains and domain-wall pinning | established in part (spin scattering only) |
| E-06: strong angular dependence | established |
| E-07: spin-disorder negative MR | established |
| F-01: field-induced textures important | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Structure and lattice parameters | 1 | Supported |  | High |
| A-02 | Composition by EDS | 1 | Unsupported | Minor | High |
| A-03 | Single-crystal orientation | 1 | Supported |  | High |
| A-04 | Temperature dependence of resistivity | 1 | Supported |  | High |
| A-05 | Resistive anisotropy | 1 | Supported |  | Medium |
| A-06 | Transition temperatures from resistivity | 1 | Contradicted | Minor | High |
| B-01 | AFM transition at 5.7 K | 1 | Supported |  | High |
| B-02 | Second transition temperature for H∥c | 1 | Contradicted | Minor | High |
| B-03 | Curie-Weiss parameters | 1 | Supported |  | Medium |
| B-04 | Ferromagnetic interactions | 1 | Supported |  | High |
| B-05 | Short-range order above TN | 1 | Unsupported | Minor | High |
| B-06 | Small hysteresis for H∥ab only | 1 | Supported |  | Medium |
| B-07 | Saturation magnetization | 1 | Partially Supported | Minor | High |
| B-08 | Easy plane | 1 | Supported |  | Medium |
| B-09 | Metamagnetic transition for H∥ab | 1 | Supported |  | Medium |
| B-10 | Proposed zero-field structure | 2 | Unsupported | Minor | Medium |
| C-01 | Hall hump below TN | 1 | Supported |  | High |
| C-02 | Normal Hall coefficient and carrier sign | 1 | Supported |  | Medium |
| C-03 | Constant-RS model cannot fit the hump | 1 | Supported |  | High |
| C-04 | Three-term decomposition with constant RS | 2 | Unsupported | Major | High |
| C-05 | Pronounced topological Hall effect | 2 | Unsupported | Critical | High |
| C-06 | Size and sign change of the extracted signal | 2 | Partially Supported | Major | High |
| C-07 | Maximum quoted in the introduction | 1 | Contradicted | Cosmetic | High |
| C-08 | Comparable to MnSi | 1 | Contradicted | Minor | High |
| C-09 | Comparable to FeGe films | 1 | Supported |  | High |
| C-10 | Agreement of Hall signal with magnetization derivatives | 2 | Partially Supported | Minor | High |
| C-11 | Signal confined to the ordered state | 2 | Contradicted | Major | Medium |
| C-12 | Reproduced in a second crystal | 1 | Partially Supported | Minor | High |
| C-13 | Precedents attributed to spin textures | 1 | Partially Supported | Minor | High |
| D-01 | Conventional skyrmions unlikely | 1 | Supported |  | High |
| D-02 | Thermal fluctuations excluded | 2 | Unsupported | Major | Medium |
| D-03 | Origin of the sign reversal | 2 | Unsupported | Minor | Medium |
| D-04 | Attribution to scalar spin chirality | 2 | Unsupported | Critical | Medium |
| E-01 | Negative low-field MR for H∥ab | 1 | Partially Supported | Minor | High |
| E-02 | Large negative MR at 6 K | 1 | Supported |  | High |
| E-03 | MR peak tied to the metamagnetic field | 1 | Supported |  | Medium |
| E-04 | Butterfly-shaped hysteresis | 2 | Supported |  | High |
| E-05 | Domain and pinning mechanism | 2 | Partially Supported | Major | Medium |
| E-06 | MR peak shifts with angle | 1 | Supported |  | High |
| E-07 | Negative MR from spin-disorder suppression | 1 | Supported |  | Medium |
| E-08 | Hysteresis almost gone at 90° | 1 | Partially Supported | Minor | High |
| F-01 | Role of field-induced spin textures | 2 | Partially Supported | Major | Medium |
| F-02 | Topological nodal-line candidate | 1 | Supported |  | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Nagaosa et al., RMP 2010 | full_text | confirmed |
| C-002 | Kimbell et al., 2022 | full_text | confirmed |
| C-003 | Malick et al., 2022 | full_text | confirmed |
| C-004 | Neubauer et al., 2009 | full_text | confirmed |
| C-005 | Gallagher et al., 2017 | full_text | confirmed |
| C-006 | Saraswati et al., arXiv:2606.23140 | full_text | confirmed |
| C-007 | Suzuki et al., 2016 | abstract | confirmed |
| C-008 | Roychowdhury et al., 2023 | abstract | confirmed |
| C-009 | Xu et al., 2021 | full_text | confirmed |
| C-011 | Kurumaji et al., 2019 | full_text | confirmed |
| C-012 | Lipika et al., arXiv:2604.25365 | abstract | confirmed |

## Appendix C: Limits of this review
- No supplementary material or data exist for the paper; values come from figures (vector points where stated).
- The Hall refits rest on the assumptions listed under I-1.
- [48] and [49] were read as abstracts; [1], [21], [23], [29], [50], [51] as arXiv versions.
- References [18], [19], [56]-[59] and most background references were not opened; no statement rests on their content.
- The mechanism analysis is not a determination of what causes the Hall signal.
