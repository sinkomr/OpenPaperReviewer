# Review of "Quantitative measurement of microwave power at millikelvin temperatures: Comparison between dispersively and directly coupled superconducting qubits"

| | |
|---|---|
| Paper | arXiv:2611.21397v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures the attenuation of a cryostat input line with two kinds of transmon on one chip: three coupled directly to the feedline, read by wave scattering, and three coupled through resonators, read by the AC Stark shift. It establishes that the three directly coupled qubits agree with each other to within about 0.5 dB and that the three dispersive ones, as analysed here, disagree by up to 14 dB. It does not establish the absolute accuracy of the directly coupled value to ±0.2 dB, and the agreement between the two methods at 6 GHz has little weight as a validation. The most important reason: the quoted qubit rates, which set the absolute power scale, do not match the linewidths in the paper's own figures, and the dispersive set mean has an uncertainty so large that almost any value would agree with it.

**In plain language.** The authors use tiny superconducting circuits as power meters inside a very cold refrigerator. One design gives consistent readings from copy to copy, but the figures suggest its absolute reading could be off by more than the stated margin. The other design gives readings that differ from each other by a large factor. So the two have not yet been shown to confirm one another in a useful way.

## 2. What the paper establishes

- A chip with both coupling types on one feedline and one room-temperature reference (A-02), and wave-scattering saturation as expected (B-01, B-02).
- Three directly coupled qubits give consistent attenuations at two frequency sets (B-07, D-03), with a plausible response range (B-08) and tunability (B-09).
- The photon-rate to resonator-voltage derivation is consistent (C-02), the simulated Stark curves follow the data (C-05), and off-resonant sensing works (C-08).
- For this device and analysis the directly coupled method has by far the smaller spread (E-01, E-02).
- Power referred to the feedline with the dispersive method needs an accurate transfer function (F-05). The description of the Y-factor method matches its source (F-04). A-01 is textbook.

Done well: a one-parameter power fit for the directly coupled qubits, an analytic model checked against QuTiP, all six qubits shown, supplementary data and derivations given, and the dispersive problems at 8 GHz stated openly.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The absolute scale of the directly coupled method is less certain than ±0.2 dB (B-03, B-04, B-06)

The feedline power follows from the fitted rates, so these set the attenuation.

- At 6 GHz the drawn fit curves of Figs. 2(b) and B3(c,d) all have FWHM 0.57 to 0.59 MHz (Γ2 = 1.80 to 1.85 ×10^6 s^-1), and fits to the plotted data points give 1.64 to 1.87, against quoted values of 1.14 to 1.36: 1.3 to 1.5 times larger. The colour map of Fig. 2(a) gives about 1.4 to 1.5.
- The five supplementary curves (B3(c,d), B4(d–f)) all reach the same depth, although the quoted rates imply different ones, and the three B4 curves have the same width on the page. On the printed frequency labels the B4 data give 1.3 to 1.6 times the quoted Γ2; the labels of two B4 panels are rounded, so their scale is less certain. Power broadening large enough to explain this would raise the dip minimum well above what is seen. Values were read from the vector graphics of the PDF.
- If Γ2 at 6 GHz is larger by 1.3 to 1.5 at the same Γ1/(2Γ2), the attenuation is lower by 1.1 to 1.8 dB. This is a conditional calculation: the raw traces may show that the figures, not the fits, are wrong.
- The paper says systematic terms are not included (p. 11), yet quotes and compares (74.7 ± 0.2) dB without that caveat in the abstract.

Resolution: release the traces and fit script, state whether the rates are Γ or Γ/2π, redraw the fits and fit each full frequency-power map jointly.

![Data, drawn curves and quoted-rate model for three qubits](figures/lp_linewidths.png)

*At 6 GHz the data points of all three qubits are wider than Eq. 6 with the quoted rates (dashed), and the solid curve drawn in the paper has nearly the same width in all three panels. Redrawn from vector coordinates of Figs. 2(b) and B3(c,d) of Georgiev et al., arXiv:2611.21397v1; legend symbols were removed, the frequency axis is shown as detuning, and the model curve was added.*

#### I-2: The dispersive values and their mean are not reliable estimates (C-03, D-04, C-07)

At 6 GHz the three qubits give 84.2 ± 1.4, 73.3 ± 3.1 and 70.4 ± 2.0 dB for one line (χ² = 35.7 on 2 degrees of freedom). The set value 75.4 dB is reproduced only by a second-order Taylor conversion of the linear mean at a relative standard deviation of 1.45, where the expansion is not valid; the linear mean is 79.9 dB and the mean of the dB values 76.0 dB. The transfer functions from two simulation methods differ by up to 11 dB. The quoted power range of −95 to −55 dBm inherits an uncertainty of several dB.

Resolution: report the three values or a geometric mean with the range, and anchor the transfer function to measured resonator data.

#### I-3: The agreement between methods is not a validation (E-04, E-05)

A bar of ±6.8 dB around 75.4 dB spans 68.6 to 82.2 dB, a factor of 23 in power, so the overlap could hardly have failed. Individually, HP1 is 6.7 standard uncertainties from the LP mean and HP3 2.1. The statement that the set means agree is true at the several-dB level only. No independent standard is used; the paper lists one as future work.

#### I-4: Prior quantitative AC Stark sensing is described as qualitative (F-02, F-03)

The introduction says the two cited works did qualitative but not quantitative sensing. Both report on-chip drive amplitude from the AC Stark shift with uncertainties [C-004, C-005], and the first says the system can calibrate power at the qubit and characterise transmission from room temperature. What appears new here is the referral to feedline power through a simulated transfer function, and the same-chip comparison (my search for an earlier comparison was limited).

## 4. Minor and cosmetic points

- Non-radiative relaxation is set to zero without a measurement on the LP qubits (A-04). The formal bound would lower A_L by about 1.2 dB for LP2 (up to 1.5 dB for LP1), but the HP3 T1 of 28 µs on the same chip (SM C.5) suggests under 0.1 dB.
- The abstract says the uncertainty estimate rests on repeated measurements; the only repeats of A_L are the three different qubits, and no per-qubit repeats are reported (D-01).
- Upper power axes of Figs. 2(c) and 4(a) are mis-scaled (offset runs 76.3 to 73.5 dB and 86 to 82 dB) (B-05, C-06).
- Table 1 dispersive uncertainties are about half of what "the difference" as u(H_r) gives; half the difference reproduces most of them (C-04).
- "Only Type A" conflicts with the assumed 2 % terms and the simulation difference (D-02).
- One comparison of C_Σ is not an upper bound on the coupling capacitances; SM writes e²/(2C_Σ²) for e²/(2C_Σ) (E-08).
- The reference-plane check is asserted without data (A-03).
- The 1.1 dB rise with frequency is plausible but model terms of similar size are not excluded (B-10).
- "Without approximation" should be limited to the Stark-shift solution (C-01).
- The cause of the dispersive problems is plausible but not isolated; the 8 GHz value is unrealistic, and the source also sits at the 8 GHz low-pass cutoff (E-03, E-06). The capacitive-coupling proposal is untested (E-07).
- The −140 to −100 dBm window for directly coupled qubits was not found in the cited texts, and 1 fW is −120 dBm (F-01). "Highly applicable" holds for relative sensing (F-06).
- Fig. 2(c) y ticks at 0.25 and 0.75 are labelled 0.2 and 0.8; "MHz" is used for angular rates.

## 6. References

[18] supports the directly coupled method and ±0.2 dB agreement among four flux qubits. [19] and [20] support the dispersive method but not the description of them as non-quantitative. [21] supports the calibration method, not an agreement among several qubits. [16] uses the calibrated noise-source method described. [17] shows weak-power scattering but states no −140 to −100 dBm limit in the text searched. All six were read as arXiv versions.

## 7. Methods

The wave-scattering analysis is simple and largely sound in form; its inputs and plotted fits need to be made consistent. The dispersive chain has an unanchored transfer function near three resonators. The averaging recipe breaks down for the dispersive set. A shared chip and reference plane is a good design; an independent standard is missing. Data are available on request only and no code is offered.

## 8. What would settle the open questions

1. Release the frequency and power traces and fit scripts; redraw Figs. 2, B3, B4 and state the rate convention (the smallest step for I-1; with item 2 it resolves I-1).
2. Joint fit with radiative and non-radiative rates and asymmetry; measure non-radiative relaxation on a like qubit.
3. Compare with a calibrated cryogenic noise source or power detector at the chip plane (I-1, I-3).
4. Measure the resonators and vary the STS frequency for the dispersive qubits (I-2).
5. Repeat sweeps, after re-tuning and ideally another cooldown (D-01).
6. Reword the prior-work and novelty statements (I-4).

No finding is Critical.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-06: LP attenuation (74.7 ± 0.2) dB | established in part |
| B-08: LP range −155 to −130 dBm | established |
| C-07: HP range −95 to −55 dBm | established in part |
| D-04: HP attenuation (75.4 ± 6.8) dB | established in part |
| E-02: HP less reliable than LP | established |
| E-05: agreement as first validation | established in part |
| F-03: novelty | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Field amplitude sets Rabi frequency | 1 | Supported | none | High |
| A-02 | Six transmons on one chip | 1 | Supported | none | High |
| A-03 | Common power reference plane | 1 | Cannot Evaluate | Minor | Medium |
| A-04 | Non-radiative relaxation neglected | 2 | Unsupported | Minor | High |
| B-01 | Transparency at high power | 1 | Supported | none | High |
| B-02 | Extinction on resonance | 1 | Supported | none | High |
| B-03 | LP2 rates | 1 | Contradicted | Major | Medium |
| B-04 | Supplementary fit curves and rates | 1 | Contradicted | Major | High |
| B-05 | Fig. 2(c) axes | 1 | Contradicted | Minor | High |
| B-06 | LP attenuation at 6 GHz | 2 | Partially Supported | Major | Medium |
| B-07 | LP qubits agree | 1 | Supported | none | High |
| B-08 | LP power range | 2 | Supported | none | Medium |
| B-09 | Tunability | 1 | Supported | none | High |
| B-10 | Frequency dependence of line loss | 2 | Partially Supported | Minor | Medium |
| C-01 | Full numerical simulation | 1 | Partially Supported | Minor | Medium |
| C-02 | Photon rate to resonator voltage | 1 | Supported | none | Medium |
| C-03 | HP attenuation values | 2 | Unsupported | Major | High |
| C-04 | Transfer-function uncertainty recipe | 1 | Contradicted | Minor | Medium |
| C-05 | HP fit procedure | 1 | Supported | none | Medium |
| C-06 | Fig. 4(a) axes | 1 | Contradicted | Minor | High |
| C-07 | HP power range | 2 | Partially Supported | Major | Medium |
| C-08 | Off-resonant sensing | 1 | Supported | none | High |
| D-01 | Uncertainty from repeated measurements | 1 | Partially Supported | Minor | High |
| D-02 | Type A only | 1 | Contradicted | Minor | High |
| D-03 | LP set means | 1 | Supported | none | High |
| D-04 | HP set means | 2 | Partially Supported | Major | High |
| E-01 | LP has the smaller uncertainty | 2 | Supported | none | High |
| E-02 | HP less reliable | 2 | Supported | none | High |
| E-03 | Cause: resonator transfer function | 2 | Partially Supported | Minor | Medium |
| E-04 | Mean overlap supports modelling | 2 | Unsupported | Major | High |
| E-05 | Agreement as first validation | 2 | Partially Supported | Major | High |
| E-06 | 8 GHz value unrealistic | 2 | Partially Supported | Minor | Medium |
| E-07 | Capacitive coupling would help | 2 | Cannot Evaluate | Minor | Medium |
| E-08 | Capacitance uncertainty bound | 2 | Unsupported | Minor | High |
| F-01 | LP power window in prior work | 1 | Partially Supported | Minor | Medium |
| F-02 | Prior dispersive sensing only qualitative | 2 | Contradicted | Major | High |
| F-03 | Novelty of quantitative dispersive formalism | 2 | Partially Supported | Major | Medium |
| F-04 | Y-factor statement | 1 | Supported | none | High |
| F-05 | Method needs the equivalent circuit | 2 | Supported | none | Medium |
| F-06 | Broad applicability | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | arXiv:2611.21397 listing page | full_text | confirmed |
| C-002 | Astafiev et al. 2010 | full_text | confirmed |
| C-003 | Hönigl-Decrinis et al. 2020 | full_text | confirmed |
| C-004 | Schneider et al. 2018 | full_text | confirmed |
| C-005 | Kristen et al. 2020 | full_text | confirmed |
| C-006 | Kannan et al. 2023 | full_text | confirmed |
| C-007 | Gaydamachenko et al. 2025 | full_text | confirmed |

## Appendix C: Limits of this review

- The frequency labels of Figs. B4(e,f) are rounded, so the frequency scale of those two panels, and the Γ2 read from them, is less certain than for the 6 GHz panels.
- Raw data and code were not available. Linewidths, axis positions and data points were read from the PDF's graphics; Fig. C3 values were read from the image (about ±0.5 dB at 6 GHz).
- The published versions of the references were not opened; all were read as preprints.
- Journal notice pages were not opened. Background references were not checked.
- The search for earlier work comparing the two methods was limited.
- The Sonnet, uSimmics and QuTiP calculations were not re-run.
- The checklist benchmarks on the core cards were not opened and no finding rests on them.
