# Review of "Domain Formation across a Para-Ferromagnetic Quantum Phase Transition"

| | |
|---|---|
| Paper | arXiv:2612.07724v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | claude-sonnet-5-6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper ramps the coupling of a two-state sodium condensate through a para- to ferromagnetic transition and counts the domain walls left behind. The main results hold: fewer walls for slower ramps, a plateau for fast ramps, a power-law decay for slow ramps with an exponent compatible with the mean-field 1/3, and the same shape in 1D Gross-Pitaevskii simulations. The one substantial gap is the energy-balance explanation of the final wall number, which is asserted and not shown. Smaller points concern unstated fit and counting choices, a density offset between experiment and simulation, and the magnetization scale.

**In plain language.** When a magnet-like quantum gas is pushed quickly into its magnetic state, it breaks into many small patches; pushed slowly, into fewer large ones. The experiment shows this clearly. The explanation offered for why the number of patches settles where it does still needs to be shown.

## 2. What the paper establishes

- Wall density was measured over three decades of ramp time, about 100 realizations per point (B-01, B-05).
- Fast ramps give a density nearly independent of ramp time (C-01), as theory expects (D-01, D-06).
- Slow ramps follow a power law compatible with the Kibble-Zurek mean-field exponent; the quoted 0.37(3) is reproduced from the plotted points (C-02, C-03, C-05).
- Experiment and simulation agree in shape and scaling (C-06, C-07).
- The mean-field framework, the scattering lengths, the critical-coupling calibration and the adiabatic-frozen picture are sound (A-01 to A-05).
- Domain patterns are well resolved, and bias control by field feedback and potential flattening is described (p.7).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The energy-balance account is not shown (D-04, D-05)

The paper says the condition Nf = Eexc/σ was verified numerically and concludes that energy balance mainly sets the final number of domains. No excess energy, wall energy or comparison is given. A variational estimate by this review (uniform 1D density, Ω=0) gives a maximum of 1/(4ξs) = 0.46 µm⁻¹ if all excess energy went into walls, against a simulated plateau of 0.25 µm⁻¹. The estimate is rough and the simulation density is not stated, so it does not disprove the claim; it shows that the numbers are needed.

## 4. Minor and cosmetic points

- Fit window and weighting are not stated (C-02, C-03). From the plotted points, fits keeping all points up to 97 ms and starting at 2.4-4.9 ms give α = 0.33-0.38; truncated or late windows give 0.27-0.44.
- The simulated exponent 0.34(2) matches the drawn line (slope 0.322), but a log-log fit over 1.87-120 ms gives 0.30(2) (C-04).
- Densities differ between experiment and simulation: 0.13 against 0.25 µm⁻¹ on the plateau, and about 2.5 times at slow ramps. The text should say so and use a common scale (C-07).

![Fig. 4 of the paper](figures/fig4_fits.png)

*Compare the two vertical scales and the drawn lines. From Fig. 4 of Guarda et al., arXiv:2612.07724v1; CC BY 4.0; cropped.*

- Experimental |Z| reaches about 1.35 and Z_rms 1.16, although Z is bounded by 1: the scale or normalization of Z needs correcting (B-02).
- n_d is not shown to be steady at 10 ms for fast ramps (B-03); fast-ramp Z_rms is still rising (B-07).
- The wall-counting threshold is not given or tested (B-04); the δeff post-selection cut and rejected fraction are not given.
- The k* share of fast-ramp fluctuations is large but not shown to dominate, and its window is undefined (B-08).
- The initial length 1/k* is not measured (D-02); the merger mechanism is not shown (D-03).
- Fig. 1(c) gives no Ω; its peak position corresponds to Ω=0, not the 0.5 Ωc of panel (b) (A-05).
- Priority is not judged (E-01); related Kibble-Zurek experiments [C-007, C-008] are not cited.
- "Full picture" is broader than what is shown (E-02).
- Reference [4] is dated 2020 in the paper and 2021 in the DOI record.

## 6. References

The six references read in depth support their use, two of them in part: [32] treats a different model and [22] a sudden quench. All 41 paper references resolve by record except for the year of [4]; the rest were not read.

## 7. Methods

Sound: the quench protocol and Ωc calibration, field feedback and DMD flattening, and a stated limitation of the 1D model. Gaps: post-selection cut, magnetization scale, counting threshold and time dependence, fit window, simulation inputs, and no data or code statement.

## 8. What would settle the open questions

1. Report Eexc, σ, N_f and the energy in other modes (I-1).
2. State fit windows and weighting and show α against them.
3. Threshold and tw scans of n_d; the same pipeline on blurred simulation output; one overlaid plot.
4. Calibrate Z and give the post-selection cut.

No finding is Critical.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: Density measured against ramp speed | established |
| B-05: Slower ramps give larger domains | established |
| C-01: Fast-quench plateau | established |
| C-02: KZ scaling for slow quenches | established |
| C-03: Experimental exponent | established |
| C-06: Same behaviour in experiment and simulation | established |
| C-07: Agreement supports observations | established |
| D-01: Instabilities cause saturation | established |
| E-03: Platform value | established |

Verdict counts over 30 claims: 18 Supported, 7 Partially Supported, 4 Unsupported, 0 Contradicted, 1 Cannot Evaluate.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Mean-field functional and critical coupling | 1 | Supported | none | High |
| A-02 | Scattering lengths and immiscibility | 1 | Supported | none | High |
| A-03 | Calibrated critical coupling | 1 | Supported | none | Medium |
| A-04 | Regimes during a slow ramp | 1 | Supported | none | High |
| A-05 | Instability modes trigger domains in fast ramps | 1 | Supported | none | Medium |
| B-01 | Density measured against ramp speed | 1 | Supported | none | High |
| B-02 | Magnetization profile from imaging | 1 | Partially Supported | Minor | High |
| B-03 | Steady pattern at 10 ms | 1 | Partially Supported | Minor | Medium |
| B-04 | Threshold rejects noise | 1 | Unsupported | Minor | Medium |
| B-05 | Slower ramps give larger domains | 1 | Supported | none | High |
| B-06 | Fluctuations grow after the critical point | 1 | Supported | none | Medium |
| B-07 | Saturation times of fluctuations | 1 | Partially Supported | Minor | Medium |
| B-08 | Role of the instability mode | 2 | Partially Supported | Minor | Medium |
| C-01 | Fast-quench plateau | 2 | Supported | none | High |
| C-02 | KZ scaling for slow quenches | 2 | Supported | none | Medium |
| C-03 | Experimental exponent | 2 | Supported | none | Medium |
| C-04 | Simulated exponent | 2 | Partially Supported | Minor | Medium |
| C-05 | Mean-field prediction | 1 | Supported | none | High |
| C-06 | Same behaviour in experiment and simulation | 2 | Supported | none | High |
| C-07 | Agreement supports observations | 2 | Supported | none | Medium |
| D-01 | Instabilities cause saturation | 2 | Supported | none | Medium |
| D-02 | Initial length 1/k* then coarsening | 2 | Partially Supported | Minor | Medium |
| D-03 | Coarsening mechanism | 1 | Unsupported | Minor | Medium |
| D-04 | Energy balance verified | 2 | Unsupported | Major | Medium |
| D-05 | Final number set by energy balance | 2 | Unsupported | Major | Medium |
| D-06 | Crossover timescale | 2 | Supported | none | Medium |
| E-01 | Open question claimed | 2 | Cannot Evaluate | Minor | Low |
| E-02 | Full picture obtained | 2 | Partially Supported | Minor | Medium |
| E-03 | Platform value | 1 | Supported | none | Medium |
| E-04 | Analogy with quantum Ising systems | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | J. Sabbatini, W. H. Zurek, M. J. Davis, Causality and defect formation in the dynamics of an engineered quantum phase transition in a coupled binary Bose-Einstein condensate, New J. Phys. 14, 095030 (2012) | full text (arXiv:1208.5295v2) | confirmed |
| C-002 | H.-C. Kou, P. Li, Varying quench dynamics in the transverse Ising chain: the Kibble-Zurek, saturated, and presaturated regimes, Phys. Rev. B 108, 214307 (2023) | full text (arXiv:2307.08599v3) | confirmed |
| C-003 | R. Cominotti et al., Ferromagnetism in an extended coherently coupled atomic superfluid, Phys. Rev. X 13, 021037 (2023) | full text (arXiv:2209.13235v3) | confirmed |
| C-004 | H.-B. Zeng, C.-Y. Xia, A. del Campo, Universal breakdown of Kibble-Zurek scaling in fast quenches across a phase transition, Phys. Rev. Lett. 130, 060402 (2023) | full text (arXiv:2204.13529v2) | confirmed |
| C-005 | S. De et al., Quenched binary Bose-Einstein condensates: spin-domain formation and coarsening, Phys. Rev. A 89, 033631 (2014) | full text (arXiv:1211.3127v2) | confirmed |
| C-007 | L. W. Clark, L. Feng, C. Chin, Universal space-time scaling symmetry in the dynamics of bosons across a quantum phase transition, Science 354, 606 (2016) | full text (arXiv:1605.01023v1) | confirmed |
| C-008 | M. Anquez et al., Quantum Kibble-Zurek mechanism in a spin-1 Bose-Einstein condensate, Phys. Rev. Lett. 116, 155301 (2016) | full text (arXiv:1512.06914v1) | confirmed |
| C-010 | A. Farolfi et al., Quantum-torque-induced breaking of magnetic interfaces in ultracold gases, Nat. Phys. 17, 1359 (2021) | full text (arXiv:2011.04271v2) | confirmed |

## Appendix C: Limits of this review

No data or code were available; Fig. 4 values come from marker positions in the PDF, and the refits are unweighted (log-log and linear-space), so a weighted fit by the authors could differ. Sources were read as arXiv versions, in targeted passages. The arXiv listing abstract was compared only through a paraphrase. References outside the reading list were checked by record only. No systematic literature search was made for priority. No person has checked this review.
