# Review of "Ultrasonic Observation of Slowing Down of Multipole Fluctuations in Sr2RuO4"

| | |
|---|---|
| Paper | arXiv:2607.01720v1 (journal reference J. Phys. Soc. Jpn. 95, 084701) |
| Notices on the paper | none on the arXiv page; publisher page not reachable |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that the attenuation of the (C11−C12)/2 ultrasonic mode in Sr2RuO4 grows on cooling towards Tc and keeps growing to 0.3 K when a 10 T field removes superconductivity. Those observations stand. The interpretation does not: a relaxation time of 10^-10 s, mean-field Ising critical slowing down, and an electric-hexadecapole fluctuation coupled to lattice rotation are not established. The most direct reason is in the paper's own Fig. 1(a): a rotation coupling would also attenuate the C66 mode, which is flat. The pattern across modes is that of the B1g strain, and earlier work already describes this attenuation as anisotropic electronic viscosity.

**In plain language.** The authors sent sound waves through a crystal and saw one kind of wave damped more and more as it got colder. That measurement looks right. The explanation they give, a new kind of slowly fluctuating electron arrangement, is not needed: ordinary friction from the flowing electrons, which others had reported for this wave, can produce it.

## 2. What the paper establishes

- A-01: the temperature-dependent part of the (C11−C12)/2 attenuation rises on cooling, roughly as frequency squared, at four frequencies.
- B-01, B-02, B-03: a field series to 10 T shows that the rise is a normal-state effect; the drop below Tc follows superconductivity. This is a clean control.
- A-04, D-02: CT hardens from 15 K to Tc and softens below it, with no softening accompanying the attenuation rise.
- C-03, E-04, A-06, D-04, D-11: consistency statements that hold.
- Measuring four modes with the same crystals' growth method and a field series gives data that can discriminate between mechanisms, and in this review they do.

## 3. Main problems

### 3.1 Critical

#### I-1: The proposed rotation and hexadecapole coupling is contradicted by the C66 mode (D-05, D-09)

The C66 wave (q//[100], ξ//[010]) rotates the lattice by the same ω_xy = qξ0/2 as the CT wave. A coupling of an A2g multipole to that rotation must attenuate it too, scaled by (vT/v66)^3 = 0.71 [C-001], that is several thousand dB/m. Fig. 1(a) shows about 50 dB/m. The C11 wave has no rotation and does show an anomaly, of about the size a B1g strain coupling predicts (see I-5). Resolution would need a selection rule that removes the rotation coupling for [100] propagation only; none is given.

#### I-2: Electronic viscosity is set aside without a valid reason (D-01, D-07, D-08, E-05)

Lupien et al. measured this mode's normal-state attenuation, found it about 1000 times that of the C66 mode, and analysed it as electronic viscosity [C-001]; Walker et al. account for the anisotropy [C-002]. So "strong symmetry selectivity" does not exclude a conductivity-related mechanism. Viscosity also gives f^2 scaling, growth on cooling, weak field dependence above Hc2 and the observed mode pattern. The size also fits: the paper's 13,800 dB/m at 150 MHz corresponds to about 0.27 Pa s, against about 0.34 Pa s near Tc in Lupien et al. When a constant background is left free, the plotted attenuation is described better by 1/(a + T^2), a = 12 to 17 K^2 (150, 121, 72 MHz), than by a linear-in-T rate, as expected if it follows 1/ρ(T) = 1/(ρres + A T^2) [C-006]. With the backgrounds implied by Fig. 3 held fixed, the linear form fits as well or better. These refits are this review's, on digitized figure data, without the crystals' resistivity; they show the alternative is open and do not prove it. The paper itself calls for more work on conductivity, but its abstract and conclusion do not carry that reservation. Calling viscosity a slowing multipole fluctuation (it is the relaxation of a B1g Fermi-surface distortion) would rename quasiparticle scattering, not show the collective critical fluctuation the paper means. Consequently the claims of multipole slowing down and of a new probe and new constraint are not established.

#### I-3: The relaxation time is not measured (C-06)

With ωτ ≪ 1, α gives only the product (C∞ − C0)τ. The value 10^-10 s follows from taking C∞ as CT at 270 K (I-6) and from constants added to the data (I-7).

#### I-4: The Ising mean-field exponent is not established (C-08)

The fit range is at reduced temperatures of about 2 to 10; a free refit gives zν from 0.6 to 1.4 over 1.5–15 K depending on frequency, and no bounded value when restricted to 1.5–6 K; mean-field exponents would not single out the Ising class in any case.

### 3.2 Major

#### I-5: C11 does show an anomaly (A-03)

α11 rises by about 600 dB/m with a drop at Tc. The B1g prediction is about 490 dB/m at 108 MHz (270 with the paper's own CT).

#### I-6: The unrelaxed modulus is assumed (C-05)

The high-frequency modulus is set to CT at 270 K, without support. It fixes the relaxation strength and therefore the absolute τ.

#### I-7: Fig. 3 needs unstated constants (C-02, C-04, C-01)

At 14.5 K, Fig. 2(a) with Eq. (1) gives τ(150 MHz)/τ(121 MHz) = 4.3; Fig. 3 shows 1.65. Fig. 3 is reproduced if about 0–120, 1,100–1,170, 330–380 and −30 to −60 dB/m are added at 150, 121, 72 and 40 MHz. The supplement, which was not available, may describe a background; if the constants were set by making the curves coincide, the coincidence is not evidence. The f^2 scaling of temperature differences does hold, within about 15 % between 1.7 and 14 K, but does not separate relaxation from viscosity.

![Constant needed at each frequency, and two fit forms](figures/offsets_and_fit.png)

*Left: what must be added to each Fig. 2(a) trace to obtain Fig. 3. Right: the 121 MHz trace with the two fit forms. The fits on the right leave the constant free. Redrawn from data in Figs. 2 and 3 of Kurihara et al., arXiv:2607.01720v1.*

#### I-8: The fit, and what follows from it (C-07, C-10, C-11)

Eq. (2) misses the 150, 72 and 40 MHz τ by 30–45 % at 14.5 K, and whether a T or T^2 rate fits better depends on the unstated background; the 29 µeV energy scale and the Ising-type low-energy degrees of freedom inherit I-3 and I-4.

#### I-9: The softening argument does not discriminate (D-06, D-03)

An attenuation that rises through a growing τ needs no softening, for any mechanism. Symmetry permits a coupling; it does not show one.

#### I-10: Order-parameter constraint (E-01)

A normal-state attenuation puts no stated constraint on superconducting representations, and the premise of an A2g fluctuation fails (I-1).

## 4. Minor and cosmetic points

- A-02: the rise is about 9,200 dB/m; quoted end values carry a plotting offset.
- A-05: CT is 34.5 GPa here against 52–53 GPa at low temperature in resonant-ultrasound and pulse-echo work [C-001], [C-003], [C-004]; it agrees with one earlier series that [C-003] lists as about a factor of 2 low. Correcting it would not change the order of magnitude of τ.
- E-02: the listed order-parameter pairs omit A1g with B2g, which also meets the paper's criteria.
- A-07: the sentence on velocity "sensitivity" is not testable.
- B-04: "no magnetic contribution" should read "no visible field effect up to 10 T".
- B-05: susceptibility data are in the unavailable supplement.
- B-06: no ordering appears even at 10 T, so superconductivity is not what prevents it.
- C-09: Tc0 is not constrained.
- C-12: Table II's Ba(Fe,Co)2As2 τ0 values are 8.7 times smaller than in the preprint of ref. 45; check against the published version.
- D-10, D-12: conjectures without data.
- E-03: normal-state attenuation had been measured up to 4 K.
- Presentation: arrows mentioned for Fig. 2(b) are a dashed line; the ΔCT axis label carries an absolute value; ε has two meanings; hτ^-1 rather than ħτ^-1; "theris" in ref. 31; the 150 MHz trace appears in Figs. 1(a) and 2(a) without saying so.

## 6. References

Lupien et al. (ref. 30) supports the statements on f^2 scaling and behaviour below Tc, and does not support setting viscosity aside. Ref. 45 supports the formalism but its rotation coupling rests on a C66 anomaly that Sr2RuO4 does not show; its preprint τ0 differs from Table II. Refs. 14 and 15 support the elastic anomalies. Ref. 15 carries a correction whose content was not read. Ref. 32 and the supplement could not be read.

## 7. Methods

The field series and the four-mode comparison are sound and informative. Gaps: the zero of attenuation and any background are not stated; the absolute elastic constant disagrees with most independent work; no sample table, resistivity, uncertainties or data statement.

## 8. What would settle the open questions

1. **Resistivity and attenuation on the same crystal**, 0.3–20 K at 10 T: if α follows 1/ρ(T), and tracks disorder across crystals, the multipole reading is unnecessary. (Smallest set, with 2.)
2. **A one-coupling fit of all four modes**, showing what, if anything, A2g rotation adds to B1g strain. (Smallest set.)
3. Publish echo data, sample lengths and per-frequency backgrounds.
4. Measure toward ωτ ~ 1 (GHz frequencies) to separate the relaxation strength from τ.
5. Reconcile CT with 52–53 GPa.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: αT rises towards Tc | established |
| B-02: rise persists at 10 T | established |
| B-03: rise is not caused by superconductivity | established |
| C-01: Landau-Khalatnikov frequency dependence | established in part |
| C-06: τ about 10^-10 s | not established |
| C-08: Ising mean-field zν = 1 | not established |
| D-01: slowing down of multipole fluctuations | not established |
| D-05: electric hexadecapole | contradicted |
| D-09: rotation ω_xy essential | contradicted |
| E-05: new probe and new constraint | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | αT rises towards Tc | 1 | Supported | — | High |
| A-02 | 4000 to 16000 dB/m | 1 | Partially Supported | Minor | High |
| A-03 | no increase in other modes | 1 | Partially Supported | Major | High |
| A-04 | CT hardens then softens | 1 | Supported | — | Medium |
| A-05 | CT values | 1 | Contradicted | Minor | Medium |
| A-06 | non-BCS decrease agrees | 1 | Supported | — | Medium |
| A-07 | velocity sensitivity | 1 | Unsupported | Minor | Medium |
| B-01 | field suppresses drop | 1 | Supported | — | High |
| B-02 | rise at 10 T | 1 | Supported | — | High |
| B-03 | not caused by superconductivity | 2 | Supported | — | High |
| B-04 | no magnetic contribution | 1 | Partially Supported | Minor | Medium |
| B-05 | susceptibility support | 1 | Cannot Evaluate | Minor | High |
| B-06 | superconductivity pre-empts order | 2 | Unsupported | Minor | High |
| C-01 | LK frequency dependence | 2 | Partially Supported | Major | High |
| C-02 | τ from Eq. (1) | 1 | Partially Supported | Major | High |
| C-03 | ωτ ≪ 1 | 1 | Supported | — | High |
| C-04 | τ frequency independent | 2 | Unsupported | Major | High |
| C-05 | C∞ = CT(270 K) | 2 | Unsupported | Major | High |
| C-06 | τ ~ 10^-10 s | 2 | Unsupported | Critical | High |
| C-07 | Eq. (2) fits well | 1 | Partially Supported | Major | Medium |
| C-08 | Ising, zν = 1 | 2 | Unsupported | Critical | High |
| C-09 | no ferro order from Tc0 | 2 | Unsupported | Minor | High |
| C-10 | 7.1 GHz, 29 µeV | 2 | Unsupported | Major | High |
| C-11 | Ising degrees of freedom | 3 | Unsupported | Major | High |
| C-12 | Ba122 parameters | 1 | Cannot Evaluate | Minor | Medium |
| D-01 | multipole slowing down | 3 | Unsupported | Critical | High |
| D-02 | no softening | 1 | Supported | — | High |
| D-03 | Hz and O contribute | 2 | Partially Supported | Major | Medium |
| D-04 | rotation has no restoring force | 1 | Supported | — | Medium |
| D-05 | hexadecapole responsible | 3 | Contradicted | Critical | High |
| D-06 | KK softening absent | 2 | Unsupported | Major | High |
| D-07 | conductivity excluded by selectivity | 2 | Contradicted | Critical | High |
| D-08 | not solely viscosity | 3 | Unsupported | Critical | High |
| D-09 | rotation essential | 3 | Contradicted | Critical | High |
| D-10 | two-electron states below 15 K | 3 | Unsupported | Minor | High |
| D-11 | yz/zx can soften CT | 1 | Supported | — | High |
| D-12 | γ sheet crucial | 2 | Unsupported | Minor | Medium |
| E-01 | A2g products unlikely | 3 | Unsupported | Major | High |
| E-02 | Eg or B1g+A2g | 2 | Partially Supported | Minor | High |
| E-03 | normal state not studied | 1 | Partially Supported | Minor | Medium |
| E-04 | ω^2 agrees with earlier work | 1 | Supported | — | High |
| E-05 | probe and constraint | 2 | Unsupported | Critical | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Lupien et al., PRL 86, 5986 | full text (arXiv v2) | confirmed |
| C-002 | Walker et al., PRB 65, 014517 | full text (arXiv v2) | confirmed |
| C-003 | Paglione et al., PRB 65, 220506 | full text (arXiv v1) | confirmed |
| C-004 | Ghosh et al., Nat. Phys. 17, 199 | full text (arXiv v2) | confirmed |
| C-005 | Kurihara et al., JPSJ 86, 064706 | full text (arXiv v1) | confirmed |
| C-006 | Barber et al., PRL 120, 076602 | full text (arXiv v1) | corrected |
| C-007 | Benhabib et al., Nat. Phys. 17, 194 | full text (arXiv v2) | confirmed |
| C-008 | Matsui et al., PRB 63, 060505 | metadata | unverified |

## Appendix C: Limits of this review

- The Supplemental Material was not available (no arXiv ancillary files; publisher page HTTP 403). It may describe the backgrounds behind Fig. 3.
- The published version was not read; findings are for arXiv v1.
- Figure values were digitized from the PDF's vector graphics. The refits are this review's own, without raw data or the crystals' resistivity.
- All outside sources were read as arXiv versions. Ref. 32 and refs. 31, 33–36, 49 were not read.
- Statements about mean-field universality are textbook knowledge not checked against a source in this run.
