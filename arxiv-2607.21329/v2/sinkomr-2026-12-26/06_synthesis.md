# Review of "Quasiparticle-induced transitions in a fluxonium qubit"

| | |
|---|---|
| Paper | arXiv:2607.21329v2 |
| Notices on the paper | none found (arXiv listing, 2026-12-26) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper injects quasiparticles (QPs) near a fluxonium qubit and measures how much faster it relaxes and excites as the flux is varied. The measurement is well controlled: the added de-excitation rate has two peaks of similar height, at zero and half flux quantum, and a model with the gap difference expected from the two aluminium film thicknesses gives that shape with equal QP densities in the small junction and the junction array. The recomputation made for this review reproduces the paper's main numbers. The main limit is that the flux data do not by themselves show that gap asymmetry is needed: a model with no asymmetry and unequal densities fits the de-excitation data more closely, so the choice, and the quoted density ratio of 1.2, rest on separately determined inputs that carry no uncertainties. The measured excitation rate is less well explained, as the paper partly says: the model misses its shape near zero flux, and simulated leakage accounts for the excitation-over-de-excitation inversion on the flanks but not near half flux.

**In plain language.** Stray "broken pairs" of electrons in a superconductor can disturb a qubit. The authors deliberately created some and watched the effect. They show that a small difference between two metal layers can explain how the effect changes with magnetic field, though the data alone do not rule out another explanation. One part of what they saw, the qubit being pushed up in energy more often than down, is only partly explained.

## 2. What the paper establishes

- A working way to isolate injection-induced relaxation in fluxonium, with interleaved background runs, a threshold at twice the aluminium gap and a flat background against injector bias (A-02, A-03, A-04, A-05, B-01, B-03, B-05).
- Two de-excitation peaks of comparable height, about 18 and 19 ms⁻¹, and an apparent excitation rate that exceeds de-excitation around half flux (B-06, B-07, B-02).
- With the gap difference from the film thicknesses (about 1.8 GHz) and QPs that are not cold (about 1.2 GHz, from a transmon on the same chip), equal densities give two similar peaks, and the fitted density agrees with the transmon (C-01 to C-03, C-05, D-02, D-03, E-02).
- A three-level analysis leaves the 0↔1 rates essentially unchanged (F-03, F-04), and the equal-gap analysis of the same data would have reported a several-fold lower array density (G-03). The other supported claims are A-01, A-07, A-08, B-04, F-07, G-01 and G-05.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The flux data do not require gap asymmetry, and the density ratio depends on unstated uncertainties (E-01, D-04)

The abstract says modelling the flux dependence accurately makes it necessary to account for the gap asymmetry. The paper itself notes that unequal densities could explain the de-excitation data with equal gaps, and its Appendix H shows such fits. Refitting the points taken from Fig. 4(c): with asymmetry and one density, reduced χ² 4.7; with asymmetry and two densities, 4.4; with no asymmetry and two densities (array/small = 0.16), 2.1 (bars taken as one standard deviation). The paper's Figs. 9 and 10 show the same by eye.

The reason to prefer the asymmetric model is real: the films are 40 and 80 nm thick, a weak feature in the 0→2 rate is compatible with the implied difference, and the transmon indicates warm QPs. That supports "a consistent model of this device should include the asymmetry", not "the flux data show it is necessary". The ratio 1.2 then depends on those inputs: it becomes 2.2 to 0.85 for a QP temperature of 0.9 to 1.5 GHz, and 1.7 to 1.0 for a gap difference of 1.5 to 1.9 GHz. "No appreciable imbalance" holds to within roughly a factor of two, conditional on the inputs.

![Refits of the digitised data](figures/refit_and_leakage.png)

*Left: the asymmetric model with equal densities (black) and the symmetric model with two densities (red). Right: the model excitation rate, alone and with leakage into states read as |1⟩. Redrawn for this review from data points of Fig. 4(c) of Litskevich et al., arXiv:2607.21329v2; the curves are this review's own calculation.*

#### I-2: The link to earlier published bounds is shown only for this dataset (E-03)

On this injected dataset, the equal-gap analysis gives an array density five to ten times below the small-junction one, and the asymmetric model does not. That shows model choice can matter. The earlier bounds concern background QPs, whose energies and distribution between the two elements are unknown, and no earlier dataset is re-analysed; their ratios span about 8 to 400. The conclusions word this as a conjecture and leave the background question open; the abstract's "helps explain" is stronger than that.

## 4. Minor and cosmetic points

- F-01: the excitation curve is said to reproduce a two-peak structure, but the measured rate has no peak at zero flux (about 11 ms⁻¹ at 0, 0.1 and 0.25, and 24 at half flux). The rise toward half flux is reproduced, and the paper states the quantitative disagreement.
- F-02: simulated leakage into states read as |1⟩ gives an inversion below about 0.44 and above 0.56 Φ0, but not near half flux (about 18 against 20 ms⁻¹ de-excitation; measured excitation 24). The paper names readout of these states as its main limitation.
- A-06: the plotted background rates give a qubit temperature of about 23-26 mK at zero flux, not 35 mK; at half flux they give anything from 70 mK to several hundred, not a defined 80 mK.
- G-02: the array bound of 4×10⁻⁸ quoted for this work is marked as coming from a model with competing losses, which is not described; attributing all relaxation to QPs gives about 1×10⁻⁷.
- D-01: the one-parameter curve overshoots the zero-flux peak by about 35 percent (24 against 18 ms⁻¹).
- C-04: the 0→2 feature used to give 1.72 GHz is weak and broad, with no uncertainty.
- F-05: dropping Γ20 and Γ21 over a window of 2.3 level-2 lifetimes biases Γ02 about twofold; 0↔1 rates are hardly affected.
- F-06: the simulated 0→2 rate at half flux (about 12 ms⁻¹) is over ten times the measured one; misreading of a well-resolved state is not demonstrated.
- G-04: the multi-qubit model accounts for excitation only qualitatively.
- E-04: suppression by gap engineering is inferred from a model; no devices with different gap differences are compared.
- No data or code statement; error bars and repetitions are not defined.

## 5. Concerns raised at intake

None (standard review).

## 6. References

The theory sources ([15], [32]) support the formulas and the thickness relation. The concurrent calculation [34] agrees that asymmetry can restore suppression without removing sensitivity. [28], [29] and [24] support the reported disparity. [33] supports the form of the distribution in a different regime (no injection, lower temperature). Pop et al. [23] could not be read; no finding rests on it.

## 7. Methods

Sound: interleaved background subtraction, threshold and sub-threshold injector tests, three-level cross-check. Gaps: no uncertainty or sensitivity on fixed model inputs, no goodness of fit, no leakage budget, the array bound and qubit temperature not traceable to the data, no data or code statement. The review's reproduction returns the qubit frequencies, the 3.9 peak ratio, x_qp ≈ 3.5×10⁻⁶, the ratio 1.20 and the simplified-model values of Table III for Q1.

## 8. What would settle the open questions

1. Devices with deliberately different lead-gap differences (including near zero) under the same injection. With the next item, this settles I-1.
2. An uncertainty budget for Tqp and δΔ, the two-density fit with residuals, and for comparison the zero-asymmetry fit.
3. Readout that resolves |3⟩ and |4⟩, or a different readout flux, at half flux under injection, plus a measured assignment matrix.
4. Re-analysis of a published background T1 dataset with its own film gaps.
5. The inputs behind Table I and the qubit temperatures.

No finding is Critical.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: injection plus subtraction isolates QP-induced rates | established |
| E-01: gap asymmetry is necessary to model the flux dependence | established in part |
| E-02: finite asymmetry reconciles the two peaks without unequal densities | established |
| D-04: densities show no appreciable imbalance (ratio 1.2) | established in part |
| E-03: helps explain the literature discrepancy | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Charge insensitivity | 1 | Supported | none | High |
| A-02 | Isolation by subtraction | 2 | Supported | none | Medium |
| A-03 | Onset at 2Δ | 1 | Supported | none | High |
| A-04 | Phonons dominate over photons | 1 | Supported | none | Medium |
| A-05 | Recovery wait | 1 | Supported | none | Medium |
| A-06 | Effective qubit temperature | 1 | Contradicted | Minor | High |
| A-07 | Cosine term is small | 1 | Supported | none | High |
| A-08 | Which element dominates where | 2 | Supported | none | High |
| B-01 | Injection raises rates | 1 | Supported | none | High |
| B-02 | Apparent ordering | 2 | Supported | none | High |
| B-03 | Enhancement over the full flux range | 1 | Supported | none | High |
| B-04 | Jumps from two-level systems | 1 | Supported | none | Medium |
| B-05 | Subtracted rates are smooth | 1 | Supported | none | High |
| B-06 | Two comparable peaks | 2 | Supported | none | High |
| B-07 | Excitation exceeds de-excitation | 2 | Supported | none | High |
| C-01 | QP energy width is not small | 2 | Supported | none | Medium |
| C-02 | Effective QP temperature | 2 | Supported | none | Medium |
| C-03 | Gap difference from thickness | 1 | Supported | none | High |
| C-04 | Resonance at 1.72 GHz | 2 | Partially Supported | Minor | Medium |
| C-05 | Equal-gap prediction | 2 | Supported | none | High |
| D-01 | One-parameter fit | 2 | Partially Supported | Minor | High |
| D-02 | Density agrees with transmon | 2 | Supported | none | Medium |
| D-03 | Mechanism of equal peaks | 2 | Supported | none | Medium |
| D-04 | Density ratio | 2 | Partially Supported | Major | High |
| E-01 | Gap asymmetry is necessary | 2 | Partially Supported | Major | High |
| E-02 | Asymmetry reconciles the peaks | 2 | Supported | none | Medium |
| E-03 | Helps explain the literature disparity | 2 | Partially Supported | Major | Medium |
| E-04 | Suppression can be strong | 2 | Partially Supported | Minor | Medium |
| F-01 | Excitation curve agreement | 2 | Contradicted | Minor | High |
| F-02 | Leakage explains the inversion | 2 | Partially Supported | Minor | Medium |
| F-03 | De-excitation insensitive to leakage | 2 | Supported | none | Medium |
| F-04 | Third level changes little | 2 | Supported | none | High |
| F-05 | Dropping decay of level 2 | 2 | Partially Supported | Minor | High |
| F-06 | Misread level 2 | 2 | Unsupported | Minor | Medium |
| F-07 | Athermal alternative | 2 | Supported | none | Medium |
| G-01 | Literature disparity | 2 | Supported | none | Medium |
| G-02 | Bounds for this work | 1 | Cannot Evaluate | Minor | Medium |
| G-03 | Simplified model disparity | 2 | Supported | none | High |
| G-04 | General model across qubits | 2 | Partially Supported | Minor | Medium |
| G-05 | Recovery mechanism | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | L. Glazman and G. Catelani, Bogoliubov quasiparticles in superconducting qubits, SciPost Physics Lecture Notes 31 (2021) | full_text | confirmed |
| C-002 | G. Marchegiani, L. Amico, G. Catelani, Quasiparticles in superconducting qubits with asymmetric junctions, PRX Quantum 3, 040338 (2022) | full_text | confirmed |
| C-003 | K. Azar, M. Hays, K. Serniak, Numerical modeling of quasiparticle-induced dissipation in fluxonium qubits, arXiv:2607.24946 (2026) | full_text | confirmed |
| C-004 | T. Connolly et al., Coexistence of nonequilibrium density and equilibrium energy distribution of quasiparticles in a superconducting qubit, Phys. Rev. Lett. 132, 217001 (2024) | full_text | confirmed |
| C-005 | S. Diamond et al., Distinguishing parity-switching mechanisms in a superconducting qubit, PRX Quantum 3, 040304 (2022) | full_text | confirmed |
| C-006 | L. Ateshian et al., Temperature and magnetic-field dependence of energy relaxation in a fluxonium qubit, arXiv:2507.01175 | full_text | confirmed |
| C-007 | K. Azar et al., Characterization and comparison of energy relaxation in fluxonium qubits, arXiv:2603.23636 | full_text | confirmed |
| C-008 | U. Vool et al., Non-Poissonian quantum jumps of a fluxonium qubit due to quasiparticle excitations, Phys. Rev. Lett. 113, 247001 (2014) | full_text | confirmed |
| C-009 | I. M. Pop et al., Coherent suppression of electromagnetic dissipation due to superconducting quasiparticles, Nature 508, 369 (2014) | metadata | unverified |

## Appendix C: Limits of this review

- Pop et al. [23] was not read (no open copy found); the values taken from it are unverified.
- Published versions of [15], [24], [32], [33], [43] were not opened; arXiv versions were read.
- Most other references in the paper were checked for their records only.
- Data were taken from the vector graphics of the figures, not from the authors; weights assume the plotted bars are one standard deviation.
- The recomputation uses a low gap of 45.3 GHz and does not include readout or injection-pulse dynamics.
- Readout data, raw populations and the joint fits themselves could not be re-examined.
