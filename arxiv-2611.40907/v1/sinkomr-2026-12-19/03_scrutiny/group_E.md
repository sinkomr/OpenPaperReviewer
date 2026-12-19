# Group E: Temperature dependence of the dispersive response (50 mK to 2 K)

### E-01: an identifiable dispersive signature up to 2 K

**Claim (verbatim).** "Power-dependent resonator spectroscopy reveals an identifiable dispersive signature up to 2 K, albeit with substantial deterioration near the highest temperature." (Abstract; Sec. 5, p. 12)

**Internal evidence.** Fig. 5 (300 dpi crop) shows four punchout maps. At 2000 mK the low-power dip is a faint, blocky feature near 5.7712-5.7715 GHz at −65 to −45 dBm, and the resonance moves in a diagonal between about −40 and −30 dBm to the high-power resonance at 5.7735 GHz, which keeps its 50 mK frequency. The low-to-high-power separation is therefore ≈ 2 MHz at 2 K, the size of the 1.8 MHz pull at 50 mK. The claim is worded with the deterioration included. No resonance position or uncertainty is extracted at 1.6 K or 2 K; the circle-fit points of Fig. 6b end at ≈ 1.2 K. The colour scales differ between panels (±6 dB at 50 mK, ±2 dB at 1.6 and 2 K), so the visibility cannot be compared by eye.

**Literature.** The earlier work of Refs. [5], [23] reports coherent operation to 0.87 K, not resonator spectroscopy to 2 K [C-001, C-005].

**Alternatives.** A power-dependent resonance shift without a qubit (kinetic-inductance nonlinearity of the resonator, heating by the readout) is not excluded by a measurement: no resonator-only or detuned-qubit run is shown, though Qubit 1 is tunable (Q-16). Against that, the size of the shift matches the calculated qubit pull (C-01), which a resonator-only mechanism would not be expected to reproduce. At 2 K the qubit is about 45% excited (H-04), so the feature shows the presence of a coupled qubit, not a usable state-dependent readout: the state-dependent shift of a transmon here is ≈ 0.08 MHz (C-01), below the linewidth.

**Standard practice.** A quantitative fit of the dressed resonance at each temperature with uncertainties, on a common colour scale (P-10, P-18, P-22).

**Strongest reading.** A power-dependent change of the readout resonance, with the size and the power dependence of the 50 mK punchout, is visible in the data up to 2 K, with the low-power resonance poorly defined at the top of the range.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5; C-006
- **Summary:** the 2 K map shows the power-dependent shift of the right size, with the paper's own caveat; there is no quantitative fit above 1.2 K and no qubit-free control

### E-02: separation resolvable at 50 mK, 1 K and 1.6 K

**Check.** In Fig. 5 the low-power dip is at 5.7717 GHz (≈ −6 dB) at 50 mK, 5.7717 GHz (≈ −4 dB) at 1000 mK and ≈ 5.7715 GHz (≈ −1.5 dB) at 1600 mK, each well separated from the 5.7735 GHz high-power resonance. A visual reading.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** visible in the maps at the three temperatures

### E-03: decoupled changes about ten times smaller

**Check.** From Fig. 6 (300 dpi crop): at ≈ 600 mK the decoupled Δf/f0 is +0.065 × 10^-5 against −0.58 × 10^-5 for the dressed resonance (ratio ≈ 9); at 1.2 K, −0.037 × 10^-5 against −1.37 × 10^-5 (≈ 37); Δ(1/Q_L) is ≈ 0.04 × 10^-5 against −1.2 × 10^-5 at 600 mK and −0.15 × 10^-5 against −2.9 × 10^-5 at 1.2 K (≈ 20 or more). "About an order of magnitude" holds or is conservative. The two series are taken 60 dB apart in power (E-04).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** ratios of 9 to 40 in frequency and 20 or more in inverse Q from Fig. 6

### E-04: the resonator-qubit interaction dominates the dressed response

**Claim (verbatim).** "We therefore identify the temperature dependence of the resonator-qubit interaction as the dominant contribution to the observed response in the dressed resonance." (Sec. 5, p. 13)

**Internal evidence.** The inference rests on E-03. The reference is measured at 0 dBm and the dressed resonance at −60 dBm, so TLS saturation and quasiparticle or kinetic-inductance nonlinearity differ between them; the paper concedes that TLS and quasiparticle terms "are likely still present" in the dressed data (p. 13). Independent support: a transmon with the Table 3 parameters has a state-dependent dressed resonator frequency of 5.77170, 5.77154 and 5.77135 GHz for levels 0, 1, 2 (my diagonalisation), so thermal qubit population gives a shift of ≈ −0.16 MHz × P1; with P1 = 0.41 at 1.2 K this is ≈ −66 kHz, against −79 ± 2 kHz measured; my replication of the paper's thermal master equation gives −95 kHz (F-03). A qubit-related mechanism thus accounts for the full size of the dressed shift, leaving little room for a resonator-intrinsic contribution of the same size.

**Alternatives.** Resonator-intrinsic TLS or quasiparticle terms at low power: not measured, but bounded as above.

**Standard practice.** Measure the bare resonator at the same low power, or detune the qubit (P-6).

**Strongest reading.** The dressed resonance's temperature dependence is dominated by the coupled qubit (thermal qubit population), with the 0 dBm reference supporting but not isolating the statement.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6a,b, p. 13; C-006
- **Summary:** the reference is at a different power, but the calculated thermal-qubit shift matches the measured size

### E-05: the Q drop near 1.2 K is likely due to Al bondwires

**Check.** Fig. 6a shows Δ(1/Q_L) of the decoupled resonance changing from ≈ +0.04 × 10^-5 at 1 K to ≈ −0.15 × 10^-5 at 1.2 K, near the 1.2 K T_c of Al (p. 2; 1.21 K in [C-008]). The explanation is hedged ("likely") and untested; no bondwire material control exists.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** the drop coincides with the T_c of Al, as the hedged wording says

### E-06: Bose-Einstein fit of the detuning, R² = 0.991, f_fit = 9.3 GHz

**Check.** I digitised 21 points of Fig. 6b (readings ± 0.03 × 10^-5) and fitted y = A/(exp(hf/k_BT) − 1): free f gives f = 7.0 GHz, R² = 0.995; f = 9.3 GHz gives R² = 0.992; f = 5.77 GHz gives 0.994; f = 12 GHz gives 0.983. The paper's values (0.991 at 9.3 GHz, 0.985 at 5.77 GHz) are in line with my reading within its uncertainty. The fit covers 50 mK to ≈ 1.2 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** R² is reproduced to within reading error over 50 mK-1.2 K

### E-07: the dependence follows the thermal occupation of a bosonic mode

**Claim (verbatim).** "The close agreement between the measured points and the best-fit curve indicates that the temperature dependence of the extracted dressed detuning follows the thermal occupation of a bosonic mode." (Sec. 5, p. 15)

**Internal evidence.** The fit has two parameters and a smooth monotonic curve; E-06 shows that f_fit between 5.8 and 9.3 GHz fits equally within reading error (R² 0.994 against 0.992; the paper's 0.985 against 0.991). A qubit population is not bosonic: for a two-level system P1 = 1/(exp(hf/k_BT) + 1), which differs from the Bose-Einstein occupation by factors of 1.3-2 at hf/k_BT = 0.35-1; the paper's own simulation has the transmon thermally excited. The text ties f_fit to the qubit frequency (8.755 GHz) while the fit cannot distinguish it from f_r.

**Alternatives.** A fermionic (qubit) population, generic Arrhenius activation. None is fitted.

**Strongest reading.** The detuning follows a thermally activated form with a characteristic frequency between about 5.8 and 9.3 GHz; the identity of the thermal mode is not set by the fit.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6b, p. 15
- **Would settle it:** a fit with the Fermi-Dirac form and with f_fit fixed at f_q and at f_r, with parameter uncertainties
- **Summary:** the functional form fits, but f_fit is not determined to better than 5.8-9.3 GHz and the mode is not identified

### E-08: Bose-Einstein-like temperature dependences of detuning and inverse Q

**Claim (verbatim).** "The dressed-resonance frequency shift and inverse quality-factor change exhibit Bose-Einstein-like temperature dependences" (Abstract; Sec. 5, p. 15)

**Internal evidence.** Fig. 6b shows both series following one thermally activated curve over 50 mK-1.2 K, with R² = 0.991 (detuning) and 0.976 (inverse Q, using f_fit from the detuning). The paper reports no fit at higher temperature. "Bose-Einstein-like" is a description of the form; E-06 and E-07 show what it does and does not fix.

**Strongest reading.** Over 50 mK to ≈ 1.2 K the two quantities follow a common thermally activated form well described by a Bose-Einstein function.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6b
- **Summary:** the data follow the stated form over 50 mK-1.2 K

### E-09: detuning and inverse Q as parts of a common response (Kramers-Kronig)

**Check.** Fig. 6b shows the two series on separately scaled axes; the ratio Δ(1/Q_L)/(Δf/f0) is ≈ 2.1 in the data (−2.9/−1.37 at 1.2 K). Any process that changes the complex resonator frequency (thermal qubit population, quasiparticles, TLS) gives correlated Δf and Δ(1/Q), so correlation does not single out the claimed response. The model's ratio is ≈ 4.4 (F-04), which a Kramers-Kronig argument alone would not predict.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6b,c
- **Would settle it:** the measured and modelled ratio Δ(1/Q_L)/(Δf/f0) compared at each temperature
- **Summary:** the two quantities are correlated, but this does not identify the cause

## Group E summary

- Verdicts: 7 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01, E-06, E-08 (C-05, F-01, F-03, G-02, H-01-H-05)
- Registry changes made in this phase: none
