# Phase 0: Extraction

## 1. Bibliographic header

- Title: Implementation of a flux-based superconducting sigma neuron for perceptron-type neural networks
- Authors: Evgeny Zhardetsky, Liubov Karelina, Nikita Shuravin, Fedor Razorenov, Nikolay Sokolov, Vitaly Bol'ginov
- Server: arXiv, cond-mat.supr-con; identifier arXiv:2612.09609; version v1 (submitted 6 Dec 2026; the PDF is dated 8 December 2026). Public.
- Notices: the abstract page (https://arxiv.org/abs/2612.09609v1) shows no withdrawal or comment other than "6 pages, 4 figures". No ancillary files are listed. No published version was found on the page.

## 2. Abstract (verbatim)

"We report the successful implementation of a superconducting sigma neuron in which the input and output signals are represented by magnetic flux. The experimental sample was a single-junction Josephson interferometer fabricated as a multilayer thin-film structure above a superconducting screen. The dimensions and shapes of the superconducting electrodes were designed to satisfy theoretical constraints, taking into account our previous work in this area. As expected, the transfer function of the sample was quasiperiodic and could be approximated by a logistic function with a deviation of roughly 0.3% within a single quasiperiod. The main design challenge was related to the interaction between the input and readout elements which bypasses the nonlinear flux transformation provided by the neuron. Several methods for suppressing this interaction were validated experimentally and numerically. These approaches can be used to reduce neuron dimensions and/or to arrange an array of flux-based neurons on a common superconducting screen when designing superconducting neural networks."

The listing abstract is the same text.

## 3. Figures, tables and equations

- Fig. 1 (p. 2): micrograph of sample 1 with arms L, La, Lout, junction JJn (read off a 400 dpi crop: diameter about 3.9 ± 0.5 µm), read-out SQUID (JJ1, JJ2, Lsq), control line CL, reverse branch CL*, feedback line FB; 20 µm bar.
- Fig. 2 (p. 3): IFB/TFB against ICL/TCL for sample 1 (dots) with fit to Eq. (1); upper inset: one period for samples 1 and 2 (sample 2 offset by 0.5) with logistic fits; lower inset: micrograph of sample 2 (Ω-shaped CL, CL*, screen about 146 × 186 µm plus a narrow tongue; turning points about 43 ± 3 µm apart, read with the 20 µm bar).
- Fig. 3 (p. 4): IFB (µA) against ICL (mA) for a previous-design neuron (Z-shaped SQUID), CL only (black) and CL with CL* opposed (red). f′(0) = 0.33 and 0.19 (text, p. 4).
- Fig. 4 (p. 5): (a, b) simulated geometries (straight CL; Ω CL with CL*); (c) |Msq| against Δw/w0: straight, 0.08 fH at Δw = 0 rising to about 12 fH; Ω, 0.004 fH at 0 rising to 0.40 ± 0.05 fH; Ω with CL*, below 0.05 fH (values ± about 10 % reading error on the log axis).
- Eq. (1) (p. 2): parametric TF. Eq. (2): σ = −1. Eq. (3): logistic g(x) = 1/[1 + exp(−(x − 0.5)/γ)]. Eq. (4): α = 0.377. Eqs. (5), (6): La = L + LJ; La = (Ma/MJ)(L + LJ).
- Text values (pp. 3–5): LJ = 16.5 pH for Ic = 20 µA; measured Ic 5 % lower; simulation accuracy 8 %; expected accuracy of targets about 10 %; flux stabilisation about 3·10⁻⁴ Φ0; sample 1 σ = −1.04, α = 0.36, f′(0) = −0.03, rms 3.4·10⁻³ (theory minimum 3.1·10⁻³); Tfb = 54.1 µA, Tcl = 0.87 mA; earlier prototypes f′(0) = 0.47 and 0.29; sample 2 σ = −1.06 ± 0.01, α = 0.375 ± 0.007, f′(0) = −0.04, Tcl = 0.86 mA, Tfb = 53.9 µA, rms 5.3·10⁻³; screen 0.1 × 0.25 → 0.4 × 1 mm; sample 2 screen 140 × 180 µm.

## 4. Methods

- Sample: three Nb layers (200, 250, 350 nm) with SiO2 insulation; Al–AlOx junctions, about 150 A/cm², Mo shunts of 0.8–1.2 Ω (pp. 1–2). Facility "Cryointegral".
- Design: segmented striplines; inductance per length with wxLL; verification with 3D-MLSI (p. 3).
- Measurement: ⁴He cryostat, 4.2 K, feedback loop holding the SQUID flux constant; cascaded RC filters (p. 3).
- Analysis: fit to Eq. (1); fit of one period to a logistic function; rms deviation.
- Samples: the abstract says "The experimental sample was a single-junction Josephson interferometer"; the results give sample 1 (Fig. 1) and sample 2 (Fig. 2 lower inset), plus a previous-design sample "similar to the one described in Ref. 31" (Fig. 3); the conclusion says "a superconducting sigma neuron". Figures show data for all three.
- Not stated: values of L, La, Lout, Ma, MJ, Mout, Msq or Lsq for any measured device; how Msq was (or was not) measured here; fit procedure, free parameters and uncertainties for sample 1 and for the logistic fits; how f′(0) was obtained for Fig. 3; whether CL* was driven when sample 2 was measured; sweep rate, number of sweeps, averaging; number of fabricated or measured chips; 3D-MLSI mesh, screen truncation and London depth used for Fig. 4.

## 5. Supplementary material

None supplied and none referred to.

## 6. Data and code availability

No statement.

## 7. Headline claims

| Id | Claim | Location | Tier |
|---|---|---|---|
| B-01 | A sigma neuron with flux input and output was implemented | Abstract; Conclusion | 2 |
| B-02 | Its TF follows Eq. (1) with σ and α near the targets | p. 3, Fig. 2 | 2 |
| B-04 | Logistic approximation to about 0.3 % over one period | Abstract; p. 3 | 2 |
| C-05 | Readout–control crosstalk is suppressed by orthogonal arrangement | p. 4; Conclusion | 2 |
| C-06 | The Ω-shaped control line allows miniaturisation without altering the neuron | p. 5 | 2 |
| C-11 | Placement off the screen axis is not limiting for neuron arrays | p. 5; Abstract | 2 |

## 8. Open questions

- Q-1 (p. 3): Can the rms of 3.4·10⁻³ be obtained with Eq. (3) as written, which has one free parameter?
- Q-2 (p. 3, Fig. 2 inset): Why are the midpoints of the two inset curves not at x = 0.5?
- Q-3 (p. 4): What measurement isolates the effect of orthogonalisation in sample 1?
- Q-4 (p. 5, Fig. 4c): Does a straight line on sample 2's screen at Δw = 0 already give negligible Msq?
- Q-5 (p. 5): Is 3D-MLSI accurate at the sub-fH level of Fig. 4c?
- Q-6 (p. 3): Does the reduction of the linear component follow from the larger input coupling alone?
- Q-7 (p. 4): Where are sample 1's curves with and without CL*?
- Q-8 (p. 3): How was the 10 % expected accuracy propagated to σ and α?
- Q-9 (p. 5): Is the Ω-shaped line new, given that Ref. 39 proposes reshaping the control line?
