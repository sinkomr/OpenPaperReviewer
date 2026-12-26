# Phase 3: Group C

### C-01: Oscillations damp above 50 K

**Check.** Figs. 4c: the periodic ringing seen at 7-30 K is gone above about 50 K, leaving one broad bipolar excursion. Its size is not suppressed: the trough is about −1.3×10⁻⁶ at 55-60 K against about −1.0×10⁻⁶ at 7 K. What is established is loss of periodicity, not loss of signal.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4(c)
- **Would settle it:** Damped-oscillator fits giving amplitude and damping time against temperature.
- **Summary:** Periodicity disappears; the residual amplitude at 55-70 K is as large as at 7 K.

### C-02: High-frequency component softens from 20 to 12 GHz

**Claim (verbatim).** "the high-frequency component (HFC) softens from approximately 20 to 12 GHz and is progressively suppressed" (Abstract)

**Internal evidence.** At 7 K the broad maximum is near 20 GHz. The paper's own 50 K spectrum (Figs. 4d and S8b) has its high-frequency maximum near 18 GHz (±2 GHz), with only a shoulder near 10-12 GHz on the flank of the 4 GHz peak. At 12 GHz the 50 K curve (about 0.90×10⁻⁵) is on the falling flank of the 4 GHz peak and is not a maximum. The intensity ratio 0.75 on p. 12 matches either that 12 GHz point (0.90/1.19) or the 18 GHz maximum (0.87/1.19); the paper does not say which it used. Intermediate spectra give about 16 GHz at 20 K and 14 GHz at 30 K. In the time traces (Fig. 4c) the oscillation period after the common first trough lengthens steadily, from about 53 ps at 7 K to about 80-90 ps at 30-35 K (reading ±5 ps), which is about 19 to 11-12 GHz.

**Literature.** Time-domain Brillouin analysis allows frequency to be read from either domain [C-010].

**Alternatives.** The high-frequency bump at 45-70 K may be the spectrum of the sharp feature in the first 40 ps, which barely changes with temperature, and not the same mode as the 7 K oscillation.

**Standard practice.** P-2: no uncertainty, window or fit is given. P-12: the FFT bins are about 2 GHz.

**Strongest reading.** The dominant low-temperature oscillation slows on warming, from about 19 GHz at 7 K to about 11 GHz near 35 K. So the abstract's "20 to 12 GHz" on warming towards T_N is matched at 30-35 K. Above that a single frequency is no longer defined, and the 12 GHz that p. 12 assigns to 50 K is not a maximum of the 50 K spectrum.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 4(c), 4(d), S8(a,b); C-010
- **Would settle it:** Fit each residual with damped, chirped sinusoids over a stated window and report f(T) with uncertainties.
- **Summary:** Softening to about 12 GHz is visible by 30-35 K; the 50 K spectrum has no maximum at the 12 GHz assigned to it.

### C-03: Low-frequency component hardens 2 to 4 GHz and grows

**Claim (verbatim).** "the low-frequency component (LFC) hardens from approximately 2 to 4 GHz and gains spectral intensity." (Abstract)

**Internal evidence.** The FFT points are about 2 GHz apart, consistent with the 500 ps record. The 7 K peak is the first non-zero bin and the 50 K peak the second: the whole 'hardening' is one bin. At 2 GHz the record holds one period. Low-frequency weight does increase on warming (about 0.6 to 2.7×10⁻⁵), but it is largest at 65-70 K (about 3.9×10⁻⁵), not at T_N.

**Literature.** No outside source bears on it.

**Alternatives.** (1) Background residue: the CAS trace is data minus a two-exponential fit below 80 K, and any slow decay the fit misses appears in the lowest bins. (2) The same oscillation softening into the low-frequency region (C-02): by 45-50 K the period after the first trough exceeds 100 ps. (3) A change in the shape of a single strain pulse. None is excluded.

**Standard practice.** P-6 and P-12 are not met: no fit-window, model-order or FFT-window test is shown.

**Strongest reading.** Low-frequency spectral weight in the residual rises on warming from 7 K to about 70 K. A separate acoustic mode that hardens from 2 to 4 GHz is not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 4(c), 4(d), S8
- **Would settle it:** Longer delay range (at least 1-2 ns), a three-exponential background test below 80 K, and damped-sinusoid fits in the time domain.
- **Summary:** The shift equals the FFT bin spacing and may come from background subtraction or from the softening main oscillation.

### C-04: Spectral intensity ratios

**Check.** From Figs. 4d and S8b: 2.74/0.61 = 4.5 and 0.87/1.2 = 0.73 (reading ±0.05). The second compares the maxima near 18 and 20 GHz; the 50 K value at 12 GHz (about 0.90) gives 0.76. The numbers are as stated; what they measure is discussed under C-02 and C-03.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Both ratios are reproduced from the plotted spectra.

### C-05: HFC weak above 80 K, LFC persists

**Claim (verbatim).** "The HFC becomes barely discernible above approximately 80 K, while the LFC persists into the higher-temperature FM regime." (Abstract)

**Internal evidence.** In Fig. 4d the high-frequency maximum is about 0.7×10⁻⁵ at 80 K, 0.55 at 100 K and buried in a noisy floor at 150-310 K. A peak near 4 GHz remains at 100, 150 and 310 K and vanishes at 350 K.

**Literature.** No outside source bears on it.

**Alternatives.** The persisting 4 GHz feature may be the transform of a slow residual and not a coherent mode (C-03); the claim as worded concerns the spectra.

**Standard practice.** P-2: no noise floor is quoted.

**Strongest reading.** As a description of the FFT spectra, the statement holds.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(d)
- **Summary:** The spectra show what is described.

### C-06: Frequency ratio shows mode-dependent acoustic response

**Claim (verbatim).** "The contrasting frequency evolution therefore indicates a mode-dependent change in the acoustic response." (p. 14)

**Internal evidence.** The ratio f_LFC/f_HFC is taken as v_LFC/v_HFC since both use the same probe. With the paper's own n, θ and λ, 2 GHz corresponds to v = 0.39 km/s and 4 GHz to 0.78 km/s, against the 3.65 km/s estimate on p. 13. The ratio also uses 12 GHz at 50 K (C-02); with 18 GHz it would be 0.22, not 0.33.

**Literature.** The relation f = 2nv cos θ/λ (with θ the internal angle) is standard for time-domain Brillouin scattering [C-010]; using the external 15° changes v by under 3 %.

**Alternatives.** The low-frequency feature may not be a Brillouin oscillation at all (C-03). A quasi-transverse branch in a layered crystal would be slower than longitudinal, but the paper identifies no second polarization or justifies a tenfold ratio.

**Standard practice.** P-13 is not met for the LFC.

**Strongest reading.** The two spectral regions behave differently with temperature.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-03
- **Basis:** paper: pp. 12-14; C-010
- **Would settle it:** A measured acoustic dispersion or pulse-echo velocity showing a branch near 0.4-0.8 km/s, or a probe-wavelength dependence showing the LFC follows the Brillouin relation.
- **Summary:** Reading 2-4 GHz as a sound velocity gives values far below the paper's own estimate.

### C-07: Pulse extrema minimum near T_N

**Check.** Fig. S9b: A(P1+P2) falls to about −0.8×10⁻⁶ at 55 K and is within about ±0.2×10⁻⁶ from 80 to 350 K. The observation holds. The 294 K point conflicts with the fluence series (A-05, D-03).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The minimum near 55 K is clear.

### C-08: Exchange-striction model explains the contrasting modes and weight transfer

**Claim (verbatim).** "FM-like and AFM-like correlations contribute with opposite signs to the magnetoelastic modification of the elastic response … We argue that this reveals the origin of the observed transfer of spectral weight from the LFC to the HFC" (p. 15)

**Internal evidence.** Eqs. S3-S9 give ω² = ω0² − (N/M)(∂²J/∂ε²)⟨S·S⟩ with ∂²J/∂ε² > 0 assumed. They contain no mode amplitudes, so they cannot give 'transfer of spectral weight'. The LFC is assigned to FM and the HFC to AFM correlations without derivation; no parameter is estimated. Reading the frequencies as acoustic modes, ω² changes by (20/12)² = 2.8 for HFC and 4 for LFC, so magnetism would have to supply most of the elastic stiffness. If FM correlations set the LFC that strongly, it should move when they vanish between 50 and 350 K; the LFC peak stays at 4 GHz from 45 to 310 K. Expanding J about a minimum (Eq. S4) also removes the linear term ∂J/∂ε, although p. 15 invokes a magnetic contribution to the lattice stress.

**Literature.** Ref. 53 [C-004] computes J11 = J22 = +5 meV and a mixed-sign J12 for Cr1+δTe2 with δ = 0 and 1; it gives no strain derivatives. Ref. 37 [C-008] attributes opposite-sign magnetostriction in Cr2.9Te4 to two spatially separate FM and AFM phases.

**Alternatives.** Background residue (C-03), a single softening oscillation (C-02), transient heating through a steep low-temperature region, and phase coexistence are not excluded.

**Standard practice.** P-4 and P-11: no quantitative comparison and no estimate of magnitude.

**Strongest reading.** Spin correlations can renormalize elastic constants with a sign set by ∂²J/∂ε²; the paper does not show that this accounts for its data.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eqs. S3-S9, Fig. 4(d); C-004; C-008
- **Would settle it:** Estimate N ∂²J/∂ε² (DFT under strain) and compare the predicted ΔC/C with f(T), or measure elastic constants against temperature.
- **Summary:** The model has no amplitudes, needs implausibly large stiffness changes and predicts an LFC shift toward T_C that is not seen.

## Group C summary

- Verdicts: 3 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-03
- Registry changes made in this phase: none
