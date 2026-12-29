# Review of "Implementation of a flux-based superconducting sigma neuron for perceptron-type neural networks"

| | |
|---|---|
| Paper | arXiv:2612.09609v1 |
| Notices on the paper | none found on the arXiv abstract page (2026-12-26) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.4 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports a single-junction Josephson "sigma neuron" whose input and output are magnetic flux, with a transfer function close to a logistic curve, and several ways to suppress the parasitic coupling from the control line to the readout SQUID. The device result holds: two samples show the expected staircase, and a refit of the plotted points by this review gives shape coefficients close to the quoted ones. The statements about why the coupling is suppressed, and about arrays, are stronger than the evidence. The main reason: the Ω-shaped line is demonstrated only on a symmetric screen, where the paper's own simulation (Fig. 4c) predicts negligible coupling with a straight line too.

**In plain language.** The authors built a small superconducting circuit that turns an input magnetic signal into an S-shaped output, which is what an artificial neuron needs, and it works. They also propose ways to stop the input from leaking straight into the detector. The experiments do not yet show which of those ways did the job, and the claim that many neurons could share one chip surface rests on a simulation of one neuron.

## 2. What the paper establishes

- A flux-in, flux-out sigmoidal element at 4.2 K, in two samples (B-01). The flux-compensation readout removes the SQUID's own nonlinearity.
- Its transfer function follows Eq. (1) with σ near −1 and α near 0.37 (B-02, B-03, B-11). Digitised refit by this review: sample 1 α = 0.354, σ = −1.010; sample 2 α = 0.370, σ = −1.075.
- One period is matched by a shifted, rescaled logistic to about 0.35 % rms for sample 1 and 0.5–0.6 % for sample 2 (B-04, B-12).
- The design algebra (A-02) and the optimum α = 0.377 (A-03, recomputed: rms 3.08·10⁻³).
- On a previous-design sample, a reverse control line lowers f′(0) from 0.33 to 0.19, with the sigmoidal part unchanged (C-03; refit 0.34 to 0.195). This same-sample comparison is a good control.
- The return-current mechanism and the earlier benefit of a larger screen (C-01, C-02).
- In simulation, one neuron with an Ω line has much less coupling off-axis than with a straight line (C-08, C-09, C-10).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The improvement is not tied to orthogonalisation (C-05)

Sample 1 differs from the earlier prototypes in SQUID orientation, arm lengths, control-line layer, input coupling and junction critical current together. No device isolates the orientation, and the coupling Msq is not reported for samples 1 or 2.

An ordinary alternative follows from the paper's numbers (estimate by this review). The relative linear term is about κ = Msq·Tcl/ΔΦ, with ΔΦ the output flux step. Tcl is four times smaller than in the second prototype. If ΔΦ is not smaller (assumption), κ drops at least fourfold at unchanged Msq: f′(0) = 0.29 means κ = 0.41, and κ/4 = 0.10 gives f′(0) ≈ 0.09. A larger ΔΦ would lower it further; the paper's Tfb (in current units) does not fix by how much. So stronger coupling may account for much of the change, possibly most of it. It cannot by itself be shown to account for all of it. The sensitivity is linear in the assumed ΔΦ ratio. The earlier design also already had the output arm on the screen axis (Ref. 31 [C-001]).

The paper has a good reply in part. By symmetry an on-axis orthogonal SQUID should pick up little return-current flux (p. 4), and Fig. 4(c) gives only 0.08 fH at the symmetric point against about 12 fH once the symmetry is broken, so a real drop in Msq is likely. But that simulation varies the position, not the orientation, its Msq values are good only to an order of magnitude [C-001], and no measurement separates orientation from the other changes.

The established narrower statement: the redesigned device, orthogonal among other changes, shows no measurable linear component, and simulation indicates that the on-axis layout keeps Msq small. To resolve: measure Msq on sample 1 with the neuron arms opened, or measure a sister device in which only the parallel SQUID sections are restored.

#### I-2: The Ω-line experiment cannot test the Ω line (C-06)

Sample 2 keeps σ and α near target on a screen of about 140 × 180 µm. Fig. 4(c) gives, for sample 2's design with a straight line at Δw = 0 (the fabricated, symmetric case), |Msq| ≈ 0.08 fH. Scaled with the paper's own 12 fH ↔ f′(0) ≈ 0.15, that is f′(0) ≈ 0.001, far below anything the measurement resolves (even a tenfold error in the simulated value would leave about 0.01). The two line shapes differ strongly only when the symmetry is broken, and no measured device is off-axis. The paper also does not say whether CL* (present on sample 2) was driven. Sample 2 does show that the whole small layout works; it does not show that the Ω shape was needed for it.

![Simulated geometries and |Msq| against screen asymmetry](figures/fig4_crosstalk.png)

*What to look at: at Δw/w0 = 0 the red (straight line) point is already below 0.1 fH. From Fig. 4 of Zhardetsky et al., arXiv:2612.09609v1; resized only, reproduced for comment.*

The established narrower statement: a neuron on a small symmetric screen with an Ω line reaches the target shape; the benefit of the Ω shape is a simulation result. To resolve: measure straight and Ω lines on off-axis screens (Δw/w0 ≳ 1), where the simulation predicts f′(0) ≈ 0.15 against 0.005.

#### I-3: The array conclusion rests on one neuron, one displacement and one coupling (C-11)

Fig. 4 moves one screen boundary for a single neuron and computes only Msq. An array adds neighbouring control, feedback and bias lines on the same screen, displacements along the other axis, and other matrix elements. No off-axis device was measured. The paper's remark that Msq has the greatest effect on the transfer function (p. 4) is limited there to "at least, for the first prototype". The absolute sub-fH values are below the level at which the extractor has been compared with experiment (Ref. 31 [C-001]: order-of-magnitude agreement for Msq, 2–5 fH measurement limit). The established statement: for one simulated neuron displaced along one direction, an Ω line keeps Msq below 0.5 fH. To resolve: a multi-neuron simulation with all couplings, then a small off-axis array.

## 4. Minor and cosmetic points

- B-05: the "theoretical minimum" 3.1·10⁻³ is for Eq. (3) with one free parameter. On the plotted sample 1 points that form gives 3.7·10⁻², because the curve's midpoint is at x = 0.524 (sample 2: 0.470). The quoted 3.4·10⁻³ is reproduced only with centre, amplitude and offset free. State the fit form, or renormalise the period.
- A-04: the Ma/MJ ≈ 0.6 test reports no inductances or couplings.
- A-06: 10 % is an inductance tolerance; σ depends on a difference of inductances. With an illustrative L = LJ, La = 2LJ and independent 8 % errors, δσ ≈ 0.18.
- B-08: the gain from shortening inductor sections is not quantified.
- B-06, B-07, B-09: values taken from earlier prototypes could not be checked (Cannot Evaluate).
- B-10: the 3·10⁻⁴ Φ0 stabilisation figure has no data.
- C-04: sample 1's curves with and without CL* are described as differing slightly but not shown.
- C-09: sub-fH values need mesh and truncation convergence.
- C-12: Ref. 39's abstract already proposes reshaping the control line against this coupling; say how the Ω line differs.
- "Tenfold" reduction of the turning-point distance holds against the 0.4 mm screen; against sample 2's own screen width it is about threefold (C-07).
- No data or code statement, and no table of inductances.

## 6. References

Refs. 3, 22, 38, 41 and 35 support their use at the level read. Ref. 31 supports the screen-size and arm-inductance statements; its accuracy figure does not extend to sub-fH screen couplings. Refs. 33, 34 and 39 were read as abstracts only, so the equations and earlier-prototype numbers taken from them were not checked against them (α = 0.377 and the 3.1·10⁻³ minimum were recomputed independently). No correction or retraction was found on the records looked up.

## 7. Methods

Flux-compensated readout and the same-sample CL/CL* comparison are sound. The Eq. (1) fits reproduce from the plotted points. Gaps: the logistic fit's free parameters are not stated; no noise or repeatability figure; no per-device inductances; no control isolating orthogonalisation or line shape; no settings or convergence for the screen simulation.

## 8. What would settle the open questions

1. Straight and Ω lines on off-axis screens (decides I-2 and most of I-3).
2. Msq measured on samples 1 and 2, or a sister device differing only in SQUID orientation (decides I-1).
3. A multi-neuron simulation with all couplings and a convergence study, then an array measurement (I-3).
4. A table of inductances, the raw sweeps and the exact fit functions.

No finding is Critical.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: sigma neuron with flux input and output | established |
| B-02: transfer function follows Eq. (1) near target values | established |
| B-04: logistic approximation to about 0.3 % | established |
| C-05: crosstalk suppressed by orthogonal arrangement | established in part |
| C-06: Ω line allows miniaturisation without altering the neuron | established in part |
| C-11: off-axis placement not limiting for arrays | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Three Nb layers with SiO2 | 1 | Supported | none | High |
| A-02 | σ = −1 criterion | 1 | Supported | none | High |
| A-03 | Optimum α = 0.377 | 1 | Supported | none | High |
| A-04 | Ma/MJ ≈ 0.6 tested | 1 | Unsupported | Minor | Medium |
| A-05 | Simulation accuracy 8 % | 2 | Supported | none | Medium |
| A-06 | Expected accuracy 10 % | 2 | Unsupported | Minor | Medium |
| B-01 | Flux-in, flux-out neuron | 2 | Supported | none | High |
| B-02 | Fit to Eq. (1) | 2 | Supported | none | High |
| B-03 | f′(0) = −0.03 | 2 | Supported | none | Medium |
| B-04 | Logistic to 0.3 % | 2 | Supported | none | High |
| B-05 | Close to theoretical rms minimum | 2 | Partially Supported | Minor | Medium |
| B-06 | Tfb gain factors | 2 | Cannot Evaluate | Minor | Medium |
| B-07 | Tcl gain factors | 2 | Cannot Evaluate | Minor | Medium |
| B-08 | Gain from shorter sections | 2 | Unsupported | Minor | Medium |
| B-09 | Earlier f′(0) values | 1 | Cannot Evaluate | Minor | Medium |
| B-10 | Filters and flux stability | 1 | Unsupported | Minor | Medium |
| B-11 | Sample 2 coefficients | 2 | Supported | none | High |
| B-12 | Sample 2 logistic rms | 2 | Supported | none | Medium |
| C-01 | Return-current mechanism | 2 | Supported | none | High |
| C-02 | Larger screen reduced Msq | 2 | Supported | none | Medium |
| C-03 | CL* halves slope | 2 | Supported | none | High |
| C-04 | CL* makes little difference on sample 1 | 2 | Unsupported | Minor | High |
| C-05 | Orthogonalisation suppresses crosstalk | 2 | Partially Supported | Major | Medium |
| C-06 | Ω line allows miniaturisation | 2 | Partially Supported | Major | Medium |
| C-07 | Turning points tenfold closer | 1 | Supported | none | Medium |
| C-08 | Straight line plateau 12 fH | 2 | Supported | none | Medium |
| C-09 | Ω plateau 0.40 fH | 2 | Partially Supported | Minor | Medium |
| C-10 | Ω with CL* below 0.05 fH | 2 | Supported | none | Medium |
| C-11 | Placement not limiting for arrays | 2 | Partially Supported | Major | Medium |
| C-12 | Bent line is novel | 2 | Cannot Evaluate | Minor | Low |
| D-01 | Low dissipation in principle | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | I. E. Tarasova et al., Capabilities of the 3D-MLSI software tool in superconducting neuron design, Beilstein J. Nanotechnol. 17, 122 (2026) | full_text | confirmed |
| C-002 | N. S. Shuravin et al., Generalized Model of the Superconducting Sigma Neuron, JETP Letters 120, 829 (2024) | abstract | confirmed |
| C-003 | A. S. Ionin et al., Experimental Study of a Prototype of a Superconducting Sigma Neuron for Adiabatic Neural Networks, JETP 137, 888 (2023) | abstract | confirmed |
| C-004 | A. S. Ionin et al., Numerical simulation of the superconducting sigma neuron design, Physics of the Solid State 66, 987 (2024) | abstract | confirmed |
| C-005 | I. I. Soloviev et al., Adiabatic superconducting artificial neural network: Basic cells, J. Appl. Phys. 124, 152113 (2018) | full_text | confirmed |
| C-006 | F. A. Razorenov et al., Transfer function of an asymmetric superconducting Gauss neuron, Beilstein J. Nanotechnol. 16, 1160 (2025) | full_text | confirmed |
| C-007 | A. E. Schegolev et al., Adiabatic superconducting cells for ultra-low-power artificial neural networks, Beilstein J. Nanotechnol. 7, 1397 (2016) | full_text | confirmed |
| C-008 | L. Karelina et al., Assessment of Capabilities of wxLL Software Package as a Tool for Designing Superconducting Electronic Devices, J. Surf. Investig. 20, 1038 (2026) | abstract | confirmed |
| C-009 | A. E. Schegolev et al., Digital-analog concept for superconducting perceptron-like neural networks, Phys. Rev. E 114, 035306 (2026) | full_text | confirmed |

## Appendix C: Limits of this review

- Refs. 33, 34, 39 and 35 were read as abstracts only (publisher hosts not reachable). Ref. 31's figures were not reachable. Background references were not checked.
- Numbers from figures come from digitising the arXiv PDF's embedded images; the refits carry digitisation and windowing errors of a few per cent in α and σ.
- No raw data, inductance values or simulation files were available.
- The κ estimate in I-1 and the δσ estimate in A-06 are this review's order-of-magnitude calculations with stated assumptions.
