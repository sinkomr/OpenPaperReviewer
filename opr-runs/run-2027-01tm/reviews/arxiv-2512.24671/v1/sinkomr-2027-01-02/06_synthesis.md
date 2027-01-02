# Review of "Observing unconventional superconductivity via kinetic inductance in Weyl semimetal MoTe2"

| | |
|---|---|
| Paper | arXiv:2512.24671v1 |
| Notices on the paper | none found |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures the kinetic inductance of MoTe2 films in microwave resonators and reports two results: a change of penetration depth λ close to T², and a dependence on current that goes nearly as |I| at 9 mK and tends to I² on warming. It reads the pair as smoking-gun evidence for nodal superconductivity. The measured shifts and their absence in Al and NbSe2 controls stand. The nodal reading does not yet: self-heating is not tested and a one-parameter heating model roughly reproduces the current data, the Doppler energy appears smaller than kT where |I| behaviour is claimed, three devices give exponents 1.37-1.48, and the temperature data reject a single BCS gap without singling out a power law.

**In plain language.** The authors cooled thin crystals to about a hundredth of a degree above absolute zero and watched how their superconducting properties changed with temperature and probing current. The changes are real and measured finely. They could mean an unusual kind of superconductivity, but simpler causes, such as the measuring signal warming the sample, have not been ruled out.

## 2. What the paper establishes

- **Method (A-01, A-02, A-09, E-03):** resonators resolve the kinetic inductance of these films at about the part-per-million level, and the input-output energy relation holds for any coupling ratio.
- **Controls (A-07, C-01):** Al saturates at low T and neither Al nor NbSe2 shows the MoTe2 power dependence, so the effects are not from the measurement chain or the bare resonator.
- **Temperature (B-01, B-02, B-07):** in four devices the frequency still changes near 10 mK. A single isotropic gap of 1.76 kTc does not describe the KI23 data (reviewer fits, χ² 75–104 against about 6.5 for T²), if the whole shift is from MoTe2.
- **Current (C-02, C-05):** the plotted curves have exponents rising from 1.12 at 9 mK to about 2.
- **Theory (D-03):** an intrinsic fully gapped superconductor does not give a |I| response.

## 3. Main problems

### 3.1 Critical

#### I-1: The anomalous nonlinear Meissner effect, and so nodality, is not established (C-03, E-01, C-09)

Four points, the last three from reviewer calculations on values read from the figures. (a) Heating is not tested; the controls cannot test it because they have no temperature response there. With T_eff⁵ = T⁵ + cI² and the paper's own thermal curve, one constant c gives exponents of 1.11 to 1.92 against 1.12 to 2.10 in Fig. 3G, and magnitudes within 30 %. This shows the data do not discriminate, not that heating is the cause; the model borrows KI23's thermal curve and implies about 19 mK at 0.26 µA, which sits uneasily with the KI23 temperature sweep if that sweep carried this current (Fig. 7 suggests about 0.05 µA). (b) The |I| term needs v_F p_s above πkT [C-001]; the measured δλ² meets this only for λ(0) well below 50-230 nm, while µSR under pressure gave about 350-480 nm [C-009]. (c) Three other devices give 1.37-1.48 (I-3). (d) E-01 adds the temperature data, which do not discriminate either (I-2). Resolution: δf against δ(1/Q) under power and temperature, pulsed readout, and λ(0) for these devices.

### 3.2 Major

#### I-2: A T² law is not established (B-02, B-03, B-04, B-05, B-06)

The quoted exponent rests on a zero f(0) taken from a quadratic fit; fitting f(0) and n together gives 2.5 (2.23-2.78) below 40 mK [B-05]. The zero of Fig. 5 differs by 2.64 fH and gives about 1.25, though it may be an arbitrary reference. A BCS-size gap fails, as the paper says, but free or multiple gaps fit far better than a linear law, and a two-gap sum fits better than T² (χ² about 2 against 6.5) [C-009]. The two-level-system shift has a similar shape here [C-003]; the Al control argues against a large one but no reference resonator is used [C-005]. Resolution: joint fits with f(0) free for all devices over one window, and a reference resonator.

#### I-3: Fig. 7 does not show linear scaling, and its currents are inconsistent (C-04, C-11)

Fig. 7B's own exponents are 1.00, 1.13, 1.37, 1.43 and 1.48. At equal δf/f the ratio I²/P differs between devices by 5×10⁶, which Eq. 13 cannot produce with resonator-like Q. Resolution: Q(P), Q_c, attenuation and on-chip power for each device.

#### I-4: The point-node assignment does not follow (D-01, D-04, D-05)

3D linear point nodes give an I² response, not |I|, and T⁴ for current across the nodal axis [C-001, C-002]. k_z s_z also belongs to A2, so that representation does not force point nodes. Resolution: a stated order parameter with computed λ(T, I) for current along a and b.

#### I-5: The temperature sweep is not shown to be free of probe-power effects (A-05)

The low power mitigates nonlinearity but does not clearly remove it: read from Fig. 7A, the temperature-sweep device KI18 still shifts by about 3 kHz between 0.13 and 0.25 fW, around the 0.2 fW used (assuming the same power reference). For KI23 (Fig. 2) the effect is probably below one error bar. Resolution: temperature sweeps at several powers.

#### I-6: The 10 mK crossover estimate is unsupported (C-07)

No Hc1, Hc2 or Tc is given, and the cited theory places the crossover at an energy set by the applied current, not at Tc·Hc1/Hc2 [C-001].

## 4. Minor and cosmetic points

- A-03: Eq. 1 gives half the London result, so absolute δλ² are 2× high; exponents unaffected.
- Eq. 13's energy relation L0 I²/2 may put peak currents low by about 1.27; exponents unaffected.
- B-08: the f(0) robustness test is not shown; it holds for shifts of about the fit uncertainty (0.3 kHz).
- A-06, B-01: non-saturation is resolved to about 12 mK.
- A-08, C-06: the DC data and the second b-axis series are not shown.
- C-08: the cited work does not give the vortex temperature dependence used.
- C-10: no onset criterion or excluded-point count.
- D-02, D-06: the impurity arguments go further than the sources.
- E-02: the cited conflict is about pairing symmetry, not λ measurements.
- Cosmetic: Fig. 2A top-axis temperatures do not match the lower axis; "1520 minutes" presumably means 15-20; Tc is never stated; reference [21] has a misspelt name.

## 6. References

[19] and [20] support the line-node |I| theory, but [20] does not give the crossover expression used. [14], [18], [25], [38] and [40] support their use in part. [23] and [45] do not support the specific statements attached to them (D-02, C-08). [39] had no open copy [C-012] and no identifier was found for [11]; neither carries a finding. [40] has a published correction, not opened. McRae et al. [C-003] on two-level systems is relevant and not cited.

## 7. Methods

Sound: frequency resolution, Al and NbSe2 controls, agreement of Al with BCS. Gaps: half-value Eq. 1 and no per-device calibration table; no reference-resonator subtraction; exponent conditioned on f(0); heating untested; no Doppler-versus-kT estimate; no data or code statement.

## 8. What would settle the open questions

The first two are the smallest set that addresses the Critical findings.

1. δf against δ(1/Q) under power and under temperature on the same device, plus pulsed readout at several duty cycles.
2. λ(0), Q_l, Q_c, attenuation and power per device, giving v_F p_s/πkT at each point.
3. Temperature sweeps at several powers, with a reference resonator.
4. Joint f(0)-free fits of power-law and multi-gap forms for all devices.
5. A calculation for a stated order parameter and current direction.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-02: power-law λ(T) | established in part |
| B-05: n = 2.12 ± 0.15 | established in part |
| C-02: I^1.12 at 9 mK | established |
| C-03: anomalous nonlinear Meissner effect | not established |
| E-01: smoking-gun nodal superconductivity | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | ppm resonator technique | 1 | Supported | — | High |
| A-02 | L_K proportional to λ² | 1 | Supported | — | High |
| A-03 | Eq. 1 prefactor | 1 | Contradicted | Minor | High |
| A-04 | Five bulk-like samples | 1 | Supported | — | Medium |
| A-05 | Probe power avoids nonlinearity | 2 | Partially Supported | Major | Medium |
| A-06 | Thermalised to 9 mK | 2 | Partially Supported | Minor | Medium |
| A-07 | Al control saturates | 1 | Supported | — | High |
| A-08 | R_s matches DC | 1 | Cannot Evaluate | Minor | High |
| A-09 | Current formula for all couplings | 1 | Supported | — | Medium |
| B-01 | Shift changes down to 9 mK | 2 | Partially Supported | Minor | High |
| B-02 | Power-law λ(T) | 2 | Partially Supported | Major | Medium |
| B-03 | Quadratic describes best | 2 | Partially Supported | Major | Medium |
| B-04 | Exponential drifts more than linear | 2 | Partially Supported | Major | Medium |
| B-05 | n = 2.12 ± 0.15 | 2 | Partially Supported | Major | Medium |
| B-06 | Four samples give T² | 2 | Partially Supported | Major | Medium |
| B-07 | Non-saturating L_K, four devices | 2 | Supported | — | High |
| B-08 | Robust to f(0) | 2 | Partially Supported | Minor | Medium |
| C-01 | Power shift in MoTe2, not Al | 1 | Supported | — | High |
| C-02 | I^1.12 at 9 mK | 2 | Supported | — | Medium |
| C-03 | Anomalous nonlinear Meissner effect measured | 3 | Unsupported | Critical | Medium |
| C-04 | Linear scaling in five samples | 2 | Contradicted | Major | High |
| C-05 | n rises to about 2 at 60 mK | 2 | Supported | — | High |
| C-06 | Second sample 1.55 to 2.18 | 2 | Cannot Evaluate | Minor | High |
| C-07 | Crossover about 10 mK | 2 | Unsupported | Major | Medium |
| C-08 | Vortex flow ruled out | 2 | Unsupported | Minor | Medium |
| C-09 | Controls support intrinsic origin | 2 | Partially Supported | Major | High |
| C-10 | Fits below higher nonlinearity | 2 | Unsupported | Minor | High |
| C-11 | Currents from input-output theory | 2 | Contradicted | Major | Medium |
| D-01 | Impure line or clean point nodes | 2 | Partially Supported | Major | High |
| D-02 | Impurity states give no |I| | 2 | Partially Supported | Minor | Medium |
| D-03 | |I| excludes full gap | 2 | Supported | — | Medium |
| D-04 | Point nodes give T² and |I| | 2 | Contradicted | Major | High |
| D-05 | A2 triplet point nodes | 2 | Contradicted | Major | High |
| D-06 | Line nodes unlikely from disorder | 2 | Partially Supported | Minor | Medium |
| E-01 | Smoking-gun nodal superconductivity | 3 | Unsupported | Critical | Medium |
| E-02 | Earlier λ results conflict | 1 | Unsupported | Minor | Medium |
| E-03 | Technique as prototype | 1 | Supported | — | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Xu, doi:10.1103/PhysRevB.51.16233 | full text (arXiv copy) | confirmed |
| C-002 | Prozorov and Giannetta, doi:10.1088/0953-2048/19/8/R01 | full text (arXiv copy) | confirmed |
| C-003 | McRae et al., doi:10.1063/5.0017378 | full text (arXiv copy) | confirmed |
| C-004 | Giazotto et al., doi:10.1103/RevModPhys.78.217 | full text (arXiv copy) | confirmed |
| C-005 | Kreidel et al., doi:10.1103/PhysRevResearch.6.043245 | full text (arXiv copy) | confirmed |
| C-006 | Wilcox et al., doi:10.1038/s41467-022-28790-y | full text (arXiv copy) | confirmed |
| C-007 | Sauls, doi:10.1093/ptep/ptac034 | full text (arXiv copy) | confirmed |
| C-008 | Piva et al., doi:10.1103/PhysRevMaterials.7.L111801 | full text (arXiv copy) | confirmed |
| C-009 | Guguchia et al., doi:10.1038/s41467-017-01066-6 | full text (arXiv copy) | confirmed |
| C-010 | Yip and Sauls, doi:10.1103/PhysRevLett.69.2264 | full text (arXiv copy) | confirmed |
| C-011 | Vorontsov, doi:10.1103/PhysRevB.79.140507 | full text (arXiv copy) | confirmed |
| C-012 | Luo et al., doi:10.1103/PhysRevB.102.064502 (paper's [39]) | record only | unverified |

## Appendix C: Limits of this review

- Values were read from the PDF vector graphics; raw data were not available. Fits are reviewer calculations, not the authors' analysis.
- The heating and TLS models are tests of whether the data discriminate, not established causes.
- Outside sources were read as arXiv versions; published versions were not opened. [39] (C-012) was not opened, so what it measured is unchecked; [11] was not looked up.
- The correction to [40] was not read.
- The Phase 2 reading list was covered; background references were not opened.
- No person has checked this review.
