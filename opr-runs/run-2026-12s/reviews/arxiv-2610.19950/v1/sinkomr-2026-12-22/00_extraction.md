# Phase 0: Extraction

## 1. Bibliographic header
- Title: Observation of correlations beyond the single-particle picture in fermionic counting statistics
- Authors as printed: Johann Zöllner, Hendrik Mannel, Daniel Oppers, Martin Geller, Axel Lorke, Jürgen König
- Server: arXiv:2610.19950v1 [cond-mat.mes-hall], submitted 14 Oct 2026; PDF dated 15 Oct 2026; 11 pages. Public.
- Landing page https://arxiv.org/abs/2610.19950v1 opened: no correction, withdrawal or retraction notice; no ancillary files.

## 2. Abstract (verbatim)
"The analysis of charge fluctuations in a mesoscopic device can shed light on the fundamental question of whether or not a single-particle picture of electron transport is appropriate, even in the presence of Coulomb interaction. It has been shown on general grounds that mapping the interacting system onto a fermionic single-particle description is subject to strict constraints on the charge-transfer statistics. These constraints can be formulated in terms of a sign rule for the factorial cumulants of the full counting statistics. We report here on the experimental observation of a sign-rule violation in a most elementary model system, i.e. a single-level quantum dot, and provide theoretical modeling that can quantitatively reproduce the experimental data. This reveals the presence of correlations introduced by electron-electron interaction."
The listing abstract is the same text.

## 3. Figures, tables, equations
- Fig. 1 (p. 3): device sketch; telegraph trace, t_bin = 60 µs.
- Fig. 2 (p. 4): five-state, three-state and two-state level schemes.
- Eqs. 1-6 (pp. 1-2): generalized binomial form, factorial cumulants, sign rule. Eqs. 7-11 (pp. 3-4): master equation.
- Fig. 3 (p. 5): (-1)^(m-1) C_F,m / t, m = 2, 3, 4, t = 0-10 ms, six fields; dots data, lines model, bands "expected standard deviation from the model". Read from 300 dpi crops (reading uncertainty about 3% of each panel's full scale or better):
  - 3a (0 T): at 10 ms m=2 ≈ 0.098, m=3 ≈ 0.085, m=4 ≈ 0.12 ms^-1.
  - 3b (0.5 T): at 10 ms m=2 data ≈ -0.051, model -0.054; m=3 data ≈ 0.042, model 0.050 (band ±0.003); m=4 data ≈ -0.015 (scatter ±0.01), model -0.033.
  - 3c (2 T): m=2 ≈ -0.047; m=3 data ≈ 0.031, model 0.025 (band ±0.002); m=4 data ≈ -0.01 to -0.045 over t = 4-10 ms, model +0.001, band ±0.008 at 10 ms.
  - 3d (3.25 T): m=2 data ≈ -0.053, model -0.050 (band ≈ ±0.0006); m=2 positive (≈ +0.003) at short t; m=3 ≈ -0.007; m=4 ≈ +0.044.
  - 3e (6 T): m=4 data rises to ≈ 0.4 at 3 ms, crosses zero near 7 ms, ≈ -0.6 at 10 ms; model ≈ +0.73. m=3 data ≈ 0.13, model 0.32.
  - 3f (10 T): m=2 data ≈ 0.0038, model 0.0045 (band ±0.0002); m=4 data scatter about zero with some negative points.
- Fig. 4 (p. 7): waiting-time distributions, semi-log, axes "τ (ms)" and "ms^-1", six fields. Read values: 0 T blue 0.11 at τ=0, red 0.026 at 0 and 5e-4 at 150; 10 T red 0.06 at 0 falling within τ ≈ 120, blue 3.3e-3 at 0 and 1e-4 at 1040.
- Table I (p. 8), B; Γin, ΓA, Γ↑↓, Γ↓↑, ΓR (kHz); ∆ (kB T); IT (I0):
  0 T: 0.95, 0.43, -, -, -, 0, 0.1. 0.5 T: 0.69, 5.14, 0.049, 0.046, 0.63, 0.064, 0.5. 2 T: 0.67, 9.38, 0.074, 0.057, 1.96, 0.256, 0.5. 3.25 T: 0.84, 1.09, 0.115, 0.076, 0.176, 0.416, 1. 6 T: 0.48, 5.69, 2.09, 0.97, 1.22, 0.768, 1. 10 T: 0.52, 0.055, -, -, -, -, 1.
- Fig. 5 (p. 9): 3.25 T, ideal-detector model (dashed) against 60 µs time-resolution model (solid).
- Appendices: A waiting times; B two-state sign-rule proof (Eqs. B1-B7); C representations; D finite time resolution (Eqs. D1-D3); E factorial vs ordinary cumulants.

## 4. Methods
- Sample (p. 2): one self-assembled InAs quantum dot in a p-i-n diode, tunnel-coupled to a 3D electron reservoir; details by reference to [19, 20].
- Sample lists: abstract "a single-level quantum dot"; methods "an InAs quantum dot"; conclusion "a single spinful orbital in a quantum dot". All figures show data for one dot.
- Readout: resonance fluorescence on the exciton transition, avalanche photodiode, photons binned at 60 µs, thresholded; trion laser drives Auger-Meitner ejection.
- Conditions: T = 4.2 K; B = 0, 0.5, 2, 3.25, 6, 10 T; record about 900 s per field, "10^5 - 10^6 events".
- Analysis: factorial cumulants from the telegraph stream; rates from fits of Eqs. A3, A4 to waiting-time distributions; model by Eq. D1; statistical bands following [20, 23].
- Not stated: gate voltage, laser powers in physical units, detuning, count rate, threshold, count histograms, false- or missed-event rates, fit method and ranges, rate uncertainties, how the time trace is cut into intervals t, stability of rates over the record, g factor, whether other dots or cool-downs were measured.

## 5. Supplementary material
None supplied and none referred to.

## 6. Data and code availability
"The data that support the findings of this article are openly available [51]" (DOI 10.71955/DUEDATA-2026-MSG162VI; the repository host was not reachable from this session). No code statement.

## 7. Headline claims
| Claim | Location | Tier |
|---|---|---|
| Observation of a sign-rule violation in a single-level dot (D-01, C-01) | abstract, p. 5 | 2 |
| Modelling quantitatively reproduces the data (C-04) | abstract | 2 |
| Violation reveals/proves electron-electron interaction (D-02) | abstract, p. 6 | 2 |
| Statistics not generalized binomial (D-03) | conclusions | 2 |
| Violation for an intermediate range of fields (D-05) | conclusions | 2 |
| Factorial cumulants as a tool to unambiguously prove interaction (D-08) | conclusions | 2 |

## 8. Open questions
- Q-1 (p. 7): Do the Fig. 4 axis units agree with the rates in Table I?
- Q-2 (p. 7): Are the two colours in Fig. 4f assigned as in the other panels?
- Q-3 (p. 5): Does theory agree with data for m=4 at 2 T, and elsewhere within the plotted bands?
- Q-4 (p. 9): Are finite-time-resolution effects small at all fields?
- Q-5 (p. 5-6): What shows the bistability at 6 T, and is it absent at other fields?
- Q-6 (p. 2): Had a sign-rule violation really never been observed?
- Q-7 (p. 6): Can factorial cumulants carry information absent from the waiting times in this model?
- Q-8 (p. 6): Is electron-electron interaction the only route to a violation here?
- Q-9 (p. 5): What fixes the effect of laser intensity and rates when B is varied?
- Q-10 (p. 9): How was detector noise shown to be negligible?
- Q-11 (p. 11): The data-record title in Ref. [51] differs from the paper title.
No text addressed to a reviewer or an AI system was found.
