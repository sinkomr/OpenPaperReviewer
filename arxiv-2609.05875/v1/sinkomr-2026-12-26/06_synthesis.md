# Review of "Extended strange metal regime in a pure nematic quantum critical superconductor"

| | |
|---|---|
| Paper | arXiv:2609.05875v1 |
| Notices on the paper | none found (https://arxiv.org/abs/2609.05875v1) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. The Supplementary Information the paper refers to was not available.

## 1. Summary

The paper reports high-pulsed-field resistivity of FeSe1−xTex and argues that, beyond the nematic quantum critical point (x ≈ 0.5), linear-in-temperature ("strange metal") resistivity fills a wide composition range, driven by nematic fluctuations and broadened by disorder. The plotted data do show that x = 0.52, 0.70 and 0.80 are not Fermi-liquid-like (T²) down to about 0.7-2 K at 52-55 T, and are compatible with linear behaviour over narrow windows. The mechanism and part of the attribution are less secure. The main reason is that every composition on the linear side comes from a different crystal-growth method than every composition on the nematic T² side. In addition, several cited studies used to exclude other explanations or to support disorder do not say what they are cited for.

**In plain language.** The authors suppressed superconductivity with very strong magnetic fields and looked at how resistance changes with temperature. On one side of a special composition it behaves unusually, rising in a straight line. That observation is reasonably shown for a few samples. Why it happens is not yet settled by this work.

## 2. What the paper establishes

- Below xc, the plotted crystals show T² resistivity at the lowest temperatures (B-01, B-02, B-08), a T-linear window at higher temperature for small x that disappears by x = 0.25 (B-03), and a large rise of the T² coefficient approaching x ≈ 0.5 (B-05).
- On the Te-rich side the resistivity does not return to T² for x = 0.70 and 0.80, and x = 0.52 is linear-compatible below about 8 K (C-01, C-03).
- Phonons cannot plausibly produce the low-temperature linear term (D-01).
- The coefficient near x = 0.6 is about ten times that of FeSe (F-02).
- The field sweeps for x = 0.05 and the derivative curves below xc are shown in a way a reader can check; the plotted coefficients are consistent with the plotted resistivity.
- Supporting background is sound where cited for FeSe1−xSx (E-01), the Weiss temperature (E-02) and the dxy mass (F-05).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The strange-metal side is also the Bridgman side (A-03, C-05, C-06)

All crystals with x ≤ 0.48 were grown by vapor transport and all with x ≥ 0.52 by the Bridgman method with Te annealing (p. 14). The loss of T², the largest residual resistivity and the growth method change in the same interval. The paper argues from the residual resistivity, but its Fig. 4b peaks on the Bridgman side. The fields used (52-55 T) sit a few tesla above the reported Hc2 of 46-48 T [C-007, measured with H along c], and normal-state magnetoresistance at 20 K is -5 to -8 % at x = 0.70 and 0.80 (Fig. 3). The claim that survives: annealed Bridgman crystals with x = 0.52-0.80 show ρ(T) compatible with linear at 52-55 T, in windows narrowing from about 8 to 3 K. The paper answers with lower A0 at x = 0.60-0.90 than at 0.48 and with T² in antiferromagnetic Te-rich crystals; neither compares the two methods at equal x. The range is on the Te-rich side, as the paper reports, and x = 0.90 is not shown (C-04). *Resolution:* vapor-grown and Bridgman crystals at equal x, and ρ(T) at two fields.

#### I-2: Spin fluctuations are not excluded (D-02, D-03, D-06)

The paper dismisses spin fluctuations using one NMR study [C-002], said to be within the T-linear regime. That study covers one composition (x = 0.58), finds antiferromagnetic fluctuations "not strongly enhanced" (not absent), and its normal-state data lie above Tc ≈ 11 K, while the T-linear window there is below about 6 K. So "within the T-linear resistivity regime" holds for the composition, not for the temperature. Neutron scattering finds low-energy spin fluctuations in the normal state at x = 0.6 [C-003] and dominant (π,π) fluctuations for x < 0.71 [C-004]. The paper's own source for nematic fluctuations states that the susceptibility closely follows the (π,π) spin fluctuations [C-005]. Nematic fluctuations remain a candidate; the evidence is coincidence in composition. *Resolution:* spin and nematic probes below 8 K, or a tuning experiment that separates them.

#### I-3: Field-insensitivity rests on a study of another compound (D-05)

Reference [23] is an ultrasound study of Ba(Fe0.9Co0.1)2As2 [C-001]; its abstract says nothing about magnetic field or FeSe1−xTex. The step from 52-55 T data to zero-field nematic criticality therefore has no direct support here. *Resolution:* a high-field susceptibility measurement on FeSe1−xTex, or the intended reference.

#### I-4: The disorder mechanism (E-04, E-05)

The only experimental evidence offered that substitution disorders the nematic order parameter is that imaging "directly show[s]" smaller nematic domains with isovalent substitution. One cited study images FeSe and a BaFe2(As,P)2 compound [C-008]. The other reports a domain-wall coherence length of 310 nm in FeSe0.9S0.1 against 550 nm in FeSe, calls the two similar, and reports no domain size [C-009]. Neither images Te substitution. Without this, the case that disorder enlarges the critical point is a contrast between two materials that differ in several ways, plus model calculations, one of them antiferromagnetic [C-012, C-013]. It is a reasonable hypothesis. *Resolution:* irradiation or another way to vary disorder at fixed composition.

#### I-5: Coefficient scaling and the Planckian comparison (F-01, F-04)

The coefficient is a slope, not a scattering rate. Its "scaling" with the Tc dome is rough on the Te-rich side (160-305 Ω/K at Tc ≈ 12-13 K) and runs opposite to Tc for x ≤ 0.19 (19 to 35 Ω/K while Tc falls), a regime whose origin the paper leaves open. The super-Planckian ratio (about 4-7 from the plotted estimates) cannot be checked without the Fermi temperatures in the missing supplement. The paper names a reduced plasma frequency as an alternative (p. 10) but goes on to treat α ≫ 1 as established, and the Te-rich crystals are resistive enough that a quasiparticle estimate is marginal. *Resolution:* A1 against measured Tc; the TF table or an optical plasma frequency.

#### I-6: Promotion of superconductivity is not shown (G-03)

No measurement connects disorder or strange-metal transport to the pairing strength; coexistence and a rough correlation are shown.

## 4. Minor and cosmetic points

- x = 0.16 is said to be T-linear to the lowest temperature, but Fig. 4 gives it a T² region below about 2 K and its lowest-temperature derivative (about 1.0 µΩ cm/K) falls below the plateau (1.75); the linear regime reaches about 3-4 K (B-04).
- x = 0.48 low-temperature values are field extrapolations, so superconductivity was not fully suppressed there (A-01).
- Longitudinal MR is not negligible at x = 0.80 (A-02).
- No nematic-transition anomaly is visible at x = 0.48; the "Ts" arrow (5 K) coincides with T2 and differs from the boundary in Fig. 4a (about 12 K) (B-07).
- The dxy-band argument about A2 lacks data at x = 0.44-0.48 (B-06).
- No Mott-Ioffe-Regel saturation or value is shown (C-02); x = 0.90 data are only in the supplement (C-04).
- The nematic/T1 correspondence is not quantified (D-04); the pairing origin is an inference from earlier work (D-07).
- The abstract cites Monte Carlo support without saying the models are not of this material (E-06).
- A0's "sharp peak" is broad within errors (E-07); its single-particle model is unavailable (E-08); Ref. [41] also finds a term that raises low-temperature resistivity (E-09).
- Fig. 4b has no FeSe1−xSx residual resistivity (E-03) and no low-x Planckian estimate (F-03), although the text points to both.
- The α bound remark is speculative (F-06).

## 6. References

[11], [16] and [30] support their use. [12], [17], [18] (abstract only), [21], [22] and [41] support part of it. [23] does not support it. For the domain-size statement, [39] does not support it and [40] supports it only in part (a shorter wall coherence length, not smaller domains). All preprint readings are listed in the citations table.

## 7. Methods

Sound: clean field sweeps and derivative analysis where shown; coefficients consistent with the curves. Gaps: growth method confounded with composition; sweeps, most compositions and TF values only in the unavailable supplement; no stated fit criteria or exponent uncertainties; data only on request.

## 8. What would settle the open questions

Smallest set for the main issues: items 1-3.

1. Vapor-grown and Bridgman crystals at the same x on both sides of xc, measured identically.
2. ρ(T) with fitted exponents at two fields well above Hc2, with all sweeps released.
3. Disorder varied at fixed composition (electron irradiation) near x = 0.55.
4. Spin-fluctuation measurements (NMR or neutrons) below 8 K for x = 0.52-0.80.
5. Nematic susceptibility of FeSe1−xTex in high field.
6. The TF table, or optical spectral weight.
7. Denser data below 3 K at x = 0.16.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-05: strange-metal ground state uncovered below the dome | established in part |
| C-06: wide compositional range, not a fan | established in part |
| D-06: regime driven by nematic fluctuations | established in part (candidate cause only) |
| E-01: FeSe1−xSx is cleaner and shows a fan | established |
| E-05: disorder likely enlarges the QCP | established in part (hypothesis) |
| F-01: scattering rate scales with the Tc dome | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | fields suppress superconductivity | 2 | Partially Supported | Minor | Medium |
| A-02 | longitudinal MR is small | 1 | Partially Supported | Minor | Medium |
| A-03 | growth method does not matter | 2 | Unsupported | Major | Medium |
| B-01 | x = 0.05 Fermi liquid and T-linear window | 1 | Supported |  | High |
| B-02 | T² at low T for x < xc | 1 | Supported |  | Medium |
| B-03 | T-linear crossover disappears at x ≥ 0.25 | 1 | Supported |  | High |
| B-04 | x = 0.16 T-linear to lowest T | 2 | Contradicted | Minor | High |
| B-05 | A2 rises five-fold toward xc | 2 | Supported |  | Medium |
| B-06 | A2 rise not from dxy correlation alone | 2 | Unsupported | Minor | Medium |
| B-07 | nematic transition seen at x = 0.48 | 2 | Unsupported | Minor | Medium |
| B-08 | x = 0.48 is a Fermi liquid | 2 | Supported |  | Medium |
| C-01 | x = 0.52 T-linear below 8 K | 2 | Supported |  | Medium |
| C-02 | saturation at the MIR limit | 2 | Unsupported | Minor | Medium |
| C-03 | no return to T² away from xc | 3 | Supported |  | Medium |
| C-04 | T-linear persists to x = 0.90 | 3 | Cannot Evaluate | Minor | High |
| C-05 | strange-metal ground state uncovered | 3 | Partially Supported | Major | Medium |
| C-06 | extended range, not a fan | 3 | Partially Supported | Major | Medium |
| D-01 | not phononic | 1 | Supported |  | High |
| D-02 | no sizable spin fluctuations | 3 | Partially Supported | Major | High |
| D-03 | the NMR was in the T-linear regime | 2 | Partially Supported | Major | Medium |
| D-04 | nematic fluctuations track T1 | 2 | Partially Supported | Minor | High |
| D-05 | field-insensitive nematic softening | 3 | Unsupported | Major | Medium |
| D-06 | regime driven by nematic fluctuations | 3 | Partially Supported | Major | Medium |
| D-07 | pairing strengthened by nematic fluctuations | 2 | Partially Supported | Minor | Medium |
| E-01 | FeSeS is cleaner and has a fan | 1 | Supported |  | Medium |
| E-02 | Weiss temperature contrast | 2 | Supported |  | High |
| E-03 | residual resistivity ten times lower in FeSeS | 1 | Unsupported | Minor | High |
| E-04 | substitution shrinks nematic domains | 3 | Unsupported | Major | Medium |
| E-05 | disorder enlarges the QCP | 3 | Partially Supported | Major | Medium |
| E-06 | supported by hybrid Monte Carlo | 2 | Partially Supported | Minor | High |
| E-07 | A0 peaks sharply at the QCP | 2 | Partially Supported | Minor | Medium |
| E-08 | single-particle disorder explains the peak | 2 | Cannot Evaluate | Minor | High |
| E-09 | nematic corrections lower A0 | 2 | Partially Supported | Minor | Medium |
| F-01 | scattering rate scales with the Tc dome | 2 | Partially Supported | Major | High |
| F-02 | order of magnitude larger than FeSe | 1 | Supported |  | Medium |
| F-03 | Planckian estimate matches at low x | 2 | Unsupported | Minor | High |
| F-04 | super-Planckian beyond xc | 3 | Cannot Evaluate | Major | Medium |
| F-05 | dxy mass twice FeSe | 1 | Supported |  | Medium |
| F-06 | bound set by instabilities | 3 | Unsupported | Minor | Medium |
| G-01 | strange metals and high Tc | 1 | Supported |  | Medium |
| G-02 | prevailing belief is magnetic | 1 | Supported |  | Medium |
| G-03 | superconductivity promoted by the interplay | 3 | Unsupported | Major | Medium |
| G-04 | similarity to cuprates | 1 | Supported |  | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | T. Goto et al., Quadrupole Effects of Layered Iron Pnictide Superconductor Ba(Fe0.9Co0.1)2As2, J. Phys. Soc. Jpn. 80, 073702 (2011) | abstract | confirmed |
| C-002 | D. Arčon et al., Coexistence of localized and itinerant electronic states in FeSe0.42Te0.58, Phys. Rev. B 82, 140508(R) (2010) | full_text | confirmed |
| C-003 | Y. Qiu et al., Spin gap and resonance at the nesting wave vector in superconducting FeSe0.4Te0.6, Phys. Rev. Lett. 103, 067008 (2009) | full_text | confirmed |
| C-004 | T. J. Liu et al., From (π,0) magnetic order to superconductivity with (π,π) magnetic resonance in Fe1.02Te1−xSex, Nat. Mater. 9, 718 (2010) | full_text | confirmed |
| C-005 | Q. Jiang et al., Nematic fluctuations in an orbital selective superconductor Fe1+yTe1−xSex, Commun. Phys. 6, 39 (2023) | full_text | confirmed |
| C-006 | K. Ishida et al., Pure nematic quantum critical point accompanied by a superconducting dome, PNAS 119, e2110501119 (2022) | full_text | confirmed |
| C-007 | K. Mukasa et al., Enhanced superconducting pairing strength near a nonmagnetic nematic quantum critical point, Phys. Rev. X 13, 011032 (2023) | full_text | confirmed |
| C-008 | T. Shimojima et al., Discovery of mesoscopic nematicity wave in iron-based superconductors, Science 373, 1122 (2021) | full_text | confirmed |
| C-009 | Y. Kageyama et al., Coherence length of electronic nematicity in iron-based superconductors, J. Phys. Soc. Jpn. 93, 103702 (2024) | full_text | corrected |
| C-010 | S. Licciardello et al., Electrical resistivity across a nematic quantum critical point, Nature 567, 213 (2019) | abstract | confirmed |
| C-011 | S. A. Hartnoll et al., Transport near the Ising-nematic quantum critical point of metals in two dimensions, Phys. Rev. B 89, 155130 (2014) | full_text | confirmed |
| C-012 | A. A. Patel, P. Lunts, M. S. Albergo, Strange metals and Planckian transport in a gapless phase from spatially random interactions, Phys. Rev. X 15, 031064 (2025) | full_text | confirmed |
| C-013 | A. A. Patel, P. Lunts, S. Sachdev, Localization of overdamped bosonic modes and transport in strange metals, PNAS 121, e2402052121 (2024) | full_text | confirmed |
| C-014 | J. Huang et al., Correlation-driven electronic reconstruction in FeTe1−xSex, Commun. Phys. 5, 29 (2022) | full_text | confirmed |
| C-015 | A. B. Morfoot et al., Resurgence of superconductivity and the role of dxy hole band in FeSe1−xTex, Commun. Phys. 6, 362 (2023) | abstract | confirmed |
| C-016 | R. A. Cooper et al., Anomalous criticality in the electrical resistivity of La2−xSrxCuO4, Science 323, 603 (2009) | abstract | confirmed |
| C-017 | A. Legros et al., Universal T-linear resistivity and Planckian dissipation in overdoped cuprates, Nat. Phys. 15, 142 (2019) | full_text | confirmed |
| C-018 | S. Huang et al., One-step synthesis of FeSe0.45Te0.55 single crystals without excess Fe content, AIP Advances 12, 045227 (2022) | abstract | confirmed |
| C-019 | K. Jin et al., Link between spin fluctuations and electron pairing in copper oxide superconductors, Nature 476, 73 (2011) | abstract | confirmed |
| C-020 | M. J. Rice, Phys. Rev. Lett. 20, 1439 (1968) | metadata | removed |

## Appendix C: Limits of this review

- The Supplementary Information was not available (no arXiv ancillary files; no published version found), so most compositions, all field sweeps except x = 0.05, the TF values and both models were not checked.
- [23], [3], [4], [36] and [48] were read as abstracts only; [18] likewise, so its FeSe statements (T², α ≈ 1) are unverified and no verdict rests on them.
- Several sources were read as arXiv preprints, not the published versions.
- [2], [5]-[10] and other background references were checked as records only; [26] and [47] were not checked; [24], [25], [31]-[35] were not opened.
- Values read from plots carry about ±0.3 K and ±0.002 mΩ cm; the exponent refits are this review's, from the vector points of Fig. 3, with unweighted residuals.
