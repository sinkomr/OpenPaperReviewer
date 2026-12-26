# Review of "Ferroelectric switching of odd-parity magnon spin splitting"

| | |
|---|---|
| Paper | arXiv:2609.24182v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper argues that the spin cycloid of BiFeO3 gives magnons an odd-parity spin splitting that ferroelectric switching reverses, and reports room-temperature torque, loop-shift, switching and logic measurements as transport evidence. The data show a z-type spin torque in SrRuO3/BiFeO3/Ni80Fe20 that is absent without BiFeO3, and a current-induced Hall switching whose sense follows the gate state. They do not show that the splitting exists in the films or is switched. The main reason is that the measured transport runs along the film normal, perpendicular to the cycloid wavevector, where the odd, sign-carrying part of the splitting averages out, and the response used to predict the angular law depends on neither its parity nor its sign.

**In plain language.** The researchers built layered devices and saw that an electric pulse can change which way a small magnet on top flips. They explain this with a special property of spin waves in the middle layer. The measurements made cannot tell that property apart from simpler explanations, and several numbers in the paper do not agree with each other.

## 2. What the paper establishes

- A minimal spin-wave model of the cycloid gives a splitting odd in momentum along q whose sign follows the handedness (A-04, A-06), and D reverses with P at fixed q by definition (A-05).
- Films are epitaxial, with two ferroelectric variants and a cycloid imaged (B-02, B-03); SrRuO3 is paramagnetic at the measurement temperature (B-04).
- A z-type torque appears with BiFeO3 and is near zero in the SrRuO3/Ni80Fe20 control (B-05); the conventional efficiency varies little with angle (B-10).
- The current-odd loop shift has opposite sign in the two gate states (C-03), zero-field current pulses switch the Hall signal with a sense set by the gate state (D-01, D-03), and a 16-step XNOR sequence follows the truth table (D-04). The fraction of magnetization switched is not known: the switched levels (about ±26 Ω, Fig. 4c) exceed the saturated signal of the loops in Fig. 3d,e (about ±16 Ω), and at 2.8 mA Fig. 4c shows intermediate values.
- Raw angular ST-FMR data for every device are shown, and the gated-device design with separate contacts is well suited to the question.
- No experimental report of odd-parity magnon splitting was found in a limited search (A-01).

## 3. Main problems

### 3.1 Critical

#### I-1: The measurements do not probe the odd-parity splitting (B-12, E-01)

The splitting is Δω = 2χc δk·q with q in the film plane (p6, p20). The magnon current flows along z, so states with positive and negative k along q contribute equally and the odd part cancels; only an effect of its magnitude, blind to parity and sign and not modelled, could remain. The predicted response, a projector (σ_s·D)D, is even in D (p24); the handedness sign is an added factor χ. The two-variant film has a (010) mirror, so any linear mechanism gives a z component ∝ sin φE. A tilted quantization or Néel axis without splitting gives the same response [C-003 and the paper's Eqs. 17-21]. Ref. 42 treats unconventional torques in this stack type by mirror symmetry [C-001]. What would resolve it: transport along +q and −q in a single-variant film of each handedness, or momentum-resolved spectroscopy.

### 3.2 Major

#### I-2: Switching of the chirality and splitting is not measured (C-06)

No cycloid image, handedness measurement or magnon spectrum is shown after a gate pulse. The statement holds as a model prediction for a 180° reversal at fixed q (the paper's p10 words it as expected), not as an observation; electric switching can move q [C-009]. What would resolve it: NV imaging and a splitting-sensitive probe in both states.

#### I-3: The premise that degenerate antiferromagnets give no transverse spin (B-01)

A collinear antiferromagnet transmits spin anisotropically about its Néel vector [C-003]. With a tilted vector this produces a transverse component without any band splitting (derivation of this review). A control with a degenerate antiferromagnet, or an argument excluding the mechanism, is needed.

#### I-4: ξz does not follow sin φE (B-09)

This is the precise form of the abstract's angular statement (C-05).

Read from Fig. 2g (×10⁻²): 0.17 at 15° and 0.22 at 30° against 0.37 and 0.71 for a sine through the 90° point. A weighted fit gives χ² = 52 for 6 degrees of freedom. The raw V_DL^z amplitudes show the same step (ED Fig. 4). The error bars cover frequencies only; scatter between devices of about 0.2×10⁻² would remove the discrepancy, so replicate devices are needed (confidence Medium). The narrower statement that holds: ξz is near zero at 0° and rises to saturate at 60-90°.

#### I-5: Magnon transport as the origin of the z torque is not shown (B-06)

One BiFeO3 thickness is measured. The conventional efficiency with 80 nm BiFeO3 (0.046-0.051, ED Fig. 5) equals that with none (0.045-0.053, ED Fig. 6d), with no comment. Ref. 42 reports 0.010-0.023 at 40 nm and no σ_z [C-001]. Thickness series and a BiFeO3/Py control are needed. The related items: the fitted σ_x term is not reported (B-07, Minor) and the cited thickness trend is not in ref. 42 (B-11, Minor).

#### I-6: 180° ferroelectric reversal is not shown (C-01, C-05)

The diode signal changes by about 6 %; 180° switching is asserted, not imaged. The reversal of the z component is inferred on a different stack from the one where the angular law was measured. PFM and NV imaging on gated devices, and ξz in both states, would resolve it.

## 4. Minor and cosmetic points

- A-02, A-03 (Minor): the glide protects a node of the polarization, not a degeneracy of the two modes (this review's symmetry argument, confidence Medium); ref. 61 finds that the omitted single-ion anisotropy opens a gap [C-006].
- A-07 (Minor): the "independent" spin-wave check is fixed by the model's symmetry.
- B-07 (Minor): unreported σ_x coefficient, nonzero at 90° where the mirror forbids it.
- B-08 (Minor): I_rf of 2.26 and 6.27 mA disagree with SI Fig. S2c (about 2.8 mA); J_rf = 1.5×10¹⁰ A/m² does not follow from Eq. S3 (3.4×10⁹ A/m² with 2.26 mA).
- B-11 (Minor): thickness trend cited to ref. 42, which does not report it.
- C-02 (Minor): coercive field in the VCMA control is about ten times that in Fig. 3.
- C-04 (Minor): ΔBz is detectable from about 1.3 mA, not 1 mA; at 1.2 mA it is zero within error.
- D-02 (Minor): the Fig. 4c loop switches at 2.0-2.4 mA, not 2.8 mA (Fig. 4d switches at 2.4-2.8 mA).
- E-02 (Cosmetic): reference numbers in ED Table 2 are shifted.
- Also (methods Topic 4): an "observed 14° angle" (p25) matches no reported result.

## 6. References

Ref. 42 supports the method but not the thickness statement, and reports σ_x, not σ_z, at 40 nm. Ref. 41 supports its use and had already shown XNOR logic with voltage-controlled magnon torque in BiFeO3, which the paper does not say. Refs. 18 and 40 support their background use. Ref. 61 gives the model parameters as the paper states them, and ref. 31 (preprint) supports the handedness reversal as a simulation result.

## 7. Methods

ST-FMR angular analysis is shown in full and has a useful SrRuO3 control; calibration numbers are inconsistent; there is no test of magnon transport; theory is a transparent minimal model that is not a transport calculation; switching verification lacks imaging and repeats; the Zenodo record was not reachable.

## 8. What would settle the open questions

Smallest set for the Critical findings: (a) nonreciprocal magnon transport along ±q, or spectroscopy, in single-domain films; (b) the same after electric switching, with NV imaging of handedness (this also settles C-06).

Then: thickness series with BiFeO3/Py and degenerate-antiferromagnet controls; replicate ST-FMR devices over 0-360°; repeated gate cycles with loop statistics; same-device Hall loops for switching; a spin-wave calculation with all allowed terms.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-04: calculated odd splitting set by chirality | established |
| B-06: out-of-plane magnon spin generated in transit | established in part |
| B-12: transport fingerprint of the splitting | not established |
| C-03: loop shift reverses with gate state | established |
| C-05: component reverses on switching | established in part |
| C-06: switching reverses chirality and splitting | established in part (model prediction only) |
| D-01: deterministic field-free switching | established |
| D-03: switching polarity reverses with state | established |
| D-04: XNOR logic | established |
| E-01: transport evidence for switching the splitting | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Odd-parity magnon splitting not yet shown experimentally | 1 | Supported |  | Medium |
| A-02 | Glide protects degeneracy on the nodal plane | 2 | Unsupported | Minor | Medium |
| A-03 | BiFeO3 meets p-wave requirements | 2 | Partially Supported | Minor | Medium |
| A-04 | Calculated odd splitting set by chirality | 2 | Supported |  | Medium |
| A-05 | P reversal at fixed q reverses D | 1 | Supported |  | Medium |
| A-06 | Scalar spectrum unchanged by handedness | 1 | Supported |  | High |
| A-07 | Spin-wave code independently reproduces the node | 1 | Unsupported | Minor | High |
| B-01 | Degenerate AFM gives no transverse spin | 2 | Unsupported | Major | High |
| B-02 | Epitaxial quality | 1 | Supported |  | High |
| B-03 | Two variants and cycloid imaged | 1 | Supported |  | Medium |
| B-04 | SRO above Curie temperature | 1 | Supported |  | High |
| B-05 | SRO/Py control | 2 | Supported |  | High |
| B-06 | Out-of-plane magnon spin generated in transit | 2 | Partially Supported | Major | Medium |
| B-07 | Torques separated by field angle | 1 | Partially Supported | Minor | Medium |
| B-08 | rf current calibration values | 1 | Contradicted | Minor | High |
| B-09 | xi_z follows sin phi_E | 2 | Contradicted | Major | Medium |
| B-10 | xi_y nearly isotropic | 1 | Supported |  | Medium |
| B-11 | Weak signal for thinner BiFeO3 | 1 | Unsupported | Minor | Medium |
| B-12 | Fingerprint of odd-parity splitting | 3 | Unsupported | Critical | High |
| C-01 | 180 degree switching by gate pulses | 2 | Partially Supported | Major | High |
| C-02 | VCMA excluded | 1 | Partially Supported | Minor | Medium |
| C-03 | Loop shift reverses with gate state | 2 | Supported |  | Medium |
| C-04 | Detectable above about 1 mA | 1 | Partially Supported | Minor | High |
| C-05 | Out-of-plane component reverses on switching | 3 | Partially Supported | Major | Medium |
| C-06 | Switching reverses chirality and splitting | 3 | Partially Supported | Major | Medium |
| D-01 | Deterministic field-free switching | 2 | Supported |  | Medium |
| D-02 | Critical current 2.8 mA | 1 | Contradicted | Minor | Medium |
| D-03 | Switching polarity reverses with state | 2 | Supported |  | Medium |
| D-04 | XNOR truth table | 2 | Supported |  | Medium |
| E-01 | Transport evidence for switching the splitting | 3 | Unsupported | Critical | High |
| E-02 | Comparison table references | 1 | Partially Supported | Cosmetic | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Liang et al. 2026 (ref. 42) | full_text | confirmed |
| C-002 | Chai et al. 2024 (ref. 41) | full_text | confirmed |
| C-003 | Pu et al., arXiv:2601.05737 | full_text | confirmed |
| C-004 | Huang et al. (ref. 40, preprint) | full_text | confirmed |
| C-005 | Han et al. 2020 (ref. 18) | abstract | confirmed |
| C-006 | Jeong et al. 2014 (ref. 61) | full_text | confirmed |
| C-007 | Jeong et al. 2012 | abstract | confirmed |
| C-008 | Du et al., arXiv:2605.22294 (ref. 28) | abstract | confirmed |
| C-009 | Meisenheimer et al. 2024 (ref. 37) | abstract | confirmed |
| C-010 | Heron et al. 2014 (ref. 53) | abstract | corrected |
| C-011 | Xue et al. 2021 (ref. 31) | full_text | confirmed |

## Appendix C: Limits of this review

- The Zenodo data record was not reachable.
- Ref. 42's supplementary information was not read.
- The novelty search (A-01) was limited.
- The symmetry and geometry arguments (A-02, B-01, B-12) are this review's own reasoning and should be checked by an expert.
- Plot values were read by eye from high-resolution crops.
- Ref. 29's bibliographic record was not checked; no finding rests on it.
