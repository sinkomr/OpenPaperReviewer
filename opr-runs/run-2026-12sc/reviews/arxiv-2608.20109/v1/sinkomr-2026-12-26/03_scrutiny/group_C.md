# Phase 3: Group C, SNS-model analysis

### C-01: n = 2 fits better than n = 1

**Check.** Fig. 5 at 300 dpi: n = 1 residuals are curved in all three devices; n = 2 residuals are much smaller.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The residual insets clearly favour n = 2 over n = 1 in the plotted range.

### C-02: Dirty-limit SNS rather than SIS

**Claim (verbatim).** "the fabricated weak links exhibit behavior characteristic of dirty-limit SNS junctions rather than that of SIS junctions." (Sec. IV A, p. 5)

**Internal evidence.** The fit uses 36 to 73 K (to 63 K for two devices), T/Tc = 0.43 to 0.87 with Tc = 84.3 K, not an asymptotic neighbourhood of Tc. Refit of the vector data: the n = 2 lines reach zero at 83.6 K (268 ions/nm, close to the film Tc), 75.4 K and 74.4 K; the paper does not state these intercepts. The same data above 45 K are later discarded from the Eq. 2 fit because the gap is said not to be developed (C-05).

**Literature.** [27] was not opened; the n = 1 and n = 2 laws are used as the paper states them.

**Alternatives.** An exponential T dependence also gives upward curvature. Thermal noise suppresses the apparent Ic when E_J is near kT: E_J/kT = hbar Ic/(2 e kB T) is 0.9 (421 ions/nm) and 3.0 (382) at 63 K (Topic 2). Neither is addressed.

**Standard practice.** Fit the exponent with Tc fixed or stated, over a range near Tc (P-7, P-14).

**Strongest reading.** Between 36 K and the highest temperature, sqrt(Ic) is close to linear in T, which a tunnel-barrier law linear in T does not describe.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5; Sec. IV A; C-007
- **Would settle it:** A free-exponent fit with noise-corrected Ic and a stated Tc of the junction.
- **Summary:** The curvature argues against a simple SIS law, but the range is not near Tc, the intercept is free and small Ic values are noise-affected.

### C-03: Prior reports of the same behaviour

**Check.** The abstract of [17] [C-008] reports SNS-like behaviour at 100 to 300 ions/nm; that of [20] [C-009] reports dose and temperature dependence of junction formation. Full texts were not available, so the specific near-Tc behaviour is not checked.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-008; C-009
- **Would settle it:** The figures in [17] and [20] that show Ic(T) near Tc.
- **Summary:** Only abstracts of [17] and [20] could be read; neither mentions the near-Tc power law.

### C-04: Lower cut of the fit window

**Claim (verbatim).** "data points below 10 K were excluded from the fitting procedure because in this temperature range, the system to fall outside the regime in which Eq.(2) is valid." (Sec. IV A, p. 6)

**Internal evidence.** For ET = 0.63 meV, 5 ET/kB = 36.6 K; for 0.50 meV, 29 K. The fitted points are 11 to 41 K (seven per device in Fig. 6), so only one to three lie in the regime. The paper states kT/ET = 1.28 at 10 K and a 22% second-term correction.

**Literature.** [37] [C-003]: the first Matsubara term is within 3% only for kT > 5 ET; lower temperatures need a numerical solution of the Usadel equation.

**Alternatives.** Raising the cut to 30-40 K leaves too few points below the 45 K upper cut.

**Standard practice.** Fit the full numerical Ic(T) curve (P-12).

**Strongest reading.** Excluding data below 10 K removes the worst part of the invalid region, not all of it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** C-003; paper: Sec. IV A, Fig. 6
- **Would settle it:** A fit of the numerically computed long-junction Ic(T), valid at all kT/ET, to all data.
- **Summary:** Eq. 2 is accurate only for kT above about 5 ET (roughly 29-39 K), so most fitted points also lie outside its regime.

### C-05: Upper cut justified by ref. [10]

**Claim (verbatim).** "data above 45 K were also omitted because the superconducting energy gap in YBCO is not considered developed in this temperature range [10]." (Sec. IV A, p. 6)

**Internal evidence.** Fig. 3 shows finite Ic to 73 K, and Fig. 5 analyses 36 to 73 K with a proximity-effect law.

**Literature.** [10] [C-002] reports conductance peaks of a He-FIB junction, spectra from 6 to 70 K, and a BCS gap fit with 2 Delta(0) = 33 meV and Tc = 77.8 K. In the BCS fit of its Fig. 2(i) the gap at 45 K is still about 90% of its low-temperature value (read off the figure).

**Alternatives.** The authors may mean that the simple assumption Delta >> ET, kT fails or that the electrode gap is depressed near the interface. Neither is what the sentence or [10] says.

**Standard practice.** Justify a fit window by the model regime and show its effect (P-7).

**Strongest reading.** "Not developed" means not yet at full size: in [10] the gap falls appreciably above 45 K, and Eq. 1 is stated for kT much less than Delta (Sec. IV A), which weakens as T rises. That would justify some upper limit, but [10] neither marks 45 K nor shows an undeveloped gap there.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-002; paper: Fig. 3, Fig. 5
- **Would settle it:** A statement of what in [10] supports 45 K, or a fit with a temperature-dependent gap over all data.
- **Summary:** Ref. [10] reports a BCS-like gap fitted with Tc = 77.8 K, with data up to 70 K, and this paper measures supercurrents to 73 K.

### C-06: Neglected terms absorbed by prefactor

**Check.** The second term is 22% of the first at 10 K (recomputed 21.6%) and a few per cent at 5 ET, so it is not a constant factor. Refitting 10-45 K with the sum of linearized terms instead of the first gives ET = 0.82, 0.51, 0.51 meV instead of 0.68, 0.47, 0.47 (Topic 3). The sum is itself a high-temperature form, so the shift is indicative.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV A; C-003
- **Would settle it:** Fits with the numerical Usadel curve.
- **Summary:** The neglected Matsubara terms depend on temperature, and including them shifts the fitted ET by up to about 20%.

### C-07: Ic(T) and IcRn(T) well described

**Claim (verbatim).** "We demonstrate that the temperature dependence of the critical current Ic and the IcRn product are well described by diffusive SNS junction models over a wide temperature range." (Abstract; Sec. V)

**Internal evidence.** Refit of the vector data over 11-41 K with Eq. 2 gives largest deviations of 2%, 8% and 8%. Extrapolating the same fits, data/model is 1.7, 1.25, 1.24 at 3.2 K and 0.50, 0.34, 0.28 at 63 K. Fig. 6 shows the open points leaving the lines. The low-temperature misfit comes largely from truncating to one term: the sum of linearized Matsubara terms fitted over 3-41 K follows the data there within about 7% (16% over the whole window). It does not remove the high-temperature misfit (data/model 0.2 to 0.4 at 63 K). Ic is not fitted to Eq. 2; it is compared with (Tc-T)^2 over 36-73 K (C-02). The two descriptions are not joined into one Ic(T) curve.

**Literature.** The regime of Eq. 2 is kT > 5 ET [C-003] (C-04).

**Alternatives.** A two-parameter form ln(IcRn) = a - (T/T0)^2 fits the same 11-41 K data better (rms in ln 0.005, 0.008, 0.008 against 0.015, 0.049, 0.050). A good fit over this window therefore does not single out diffusive SNS transport.

**Standard practice.** One model, valid over the whole range, fitted to all data with residuals (P-7, P-12).

**Strongest reading.** From 11 to 41 K, IcRn can be parametrized by T^(3/2) exp(-sqrt(2 pi kT/ET)); from 36 K upward sqrt(Ic) is roughly linear in T.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5, Fig. 6; C-003
- **Would settle it:** A numerical Usadel calculation with temperature-dependent gap and interface parameter, fitted from 3 to 73 K.
- **Summary:** IcRn follows the Eq. 2 shape within 2-8% from 11 to 41 K; above 45 K it departs by factors, and Ic is tested only through a different law above 36 K.

### C-08: Thouless energy values

**Claim (verbatim).** "Analysis of the experimental data yielded an effective Thouless energy ET of approximately 0.5 meV–0.67 meV with only a weak dependence on helium-ion dose." (Sec. V, p. 9; Sec. IV A, Fig. 7(a))

**Internal evidence.** Text: 0.67, 0.50, 0.50 meV. Fig. 7(a): 0.63, 0.49, 0.49; Fig. 7(b),(c) use 0.63 (1.72/0.63 = 2.7). Refit over 11-41 K: 0.68, 0.47, 0.47. Other windows (268 ions/nm): 0.55 (3-41 K), 0.43 (11-73 K), 0.29 (30-73 K).

**Literature.** [37] [C-003] gives the regime (kT > 5 ET) in which the first-term formula identifies ET; [39] [C-005] shows that with resistive interfaces the minigap, not hbar D/L^2, sets Ic(T).

**Alternatives.** The parameter may reflect the temperature dependence of the gap, interfaces or d-wave effects instead of hbar D/L^2.

**Standard practice.** Uncertainties and window dependence (P-3, P-7).

**Strongest reading.** A shape parameter of order 0.3 to 0.8 meV, lower for the two higher doses, by a few per cent to about 40% depending on the window.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 6, Fig. 7; C-003; C-005
- **Would settle it:** Fit uncertainties and ET from a model valid in the fitted range.
- **Summary:** The values are window-dependent effective fit parameters with no uncertainty; the weak relative dose dependence survives.

### C-09: Governed by diffusive proximity coupling

**Claim (verbatim).** "suggesting that Josephson transport in the irradiated weak-link region is governed predominantly by diffusive proximity coupling." (Sec. V, p. 9)

**Internal evidence.** Finite Rn, small excess current and non-hysteretic I-V (A-01, A-04, B-03) support a conducting barrier. The specific diffusive-proximity identification rests on the Ic(T) fits (C-02, C-07).

**Literature.** [10] [C-002] describes He-FIB junctions passing from SNS-like to SIS-like with dose, so an SNS assignment at these doses is plausible.

**Alternatives.** Short resistive weak link, inhomogeneous barrier with localized channels, resistive interfaces (D-02). None is tested by a measurement (P-6). Ic(B), which would show uniformity, is absent (P-15).

**Standard practice.** Ic against length or dose series, Ic(B), and a model comparison.

**Strongest reading.** The data are compatible with diffusive proximity coupling through a non-insulating region.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. V; C-002
- **Would settle it:** Model comparison over the full temperature range together with Ic(B) on each device.
- **Summary:** A conducting weak link is supported; the temperature fits do not single out diffusive coupling, and no length or mean-free-path test is made.

### C-10: Size of second Matsubara term

**Check.** With u_n = sqrt(2 (2n+1) pi kT/ET) and kT/ET = 1.286: u0 = 2.84, u1 = 4.92; (u1/u0) exp(u0-u1) = 0.216.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputing from the paper's formula gives 21.6%.

### C-11: eIcRn/ET far below 10.82

**Check.** 1.72/0.67 = 2.57; 1.72/0.63 = 2.73. 10.82/2.7 = 4.0, 10.82/1.2 = 9.0, 10.82/0.57 = 19. Refit values give 2.55, 1.28, 0.62. The large suppression and its growth with dose hold for any of these.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. IV A, Fig. 7(a),(b)
- **Would settle it:** One consistent ET per device with uncertainty.
- **Summary:** The ratios are far below 10.82, but 2.7 uses ET = 0.63 meV although the text gives 0.67, and the 268 value is 4 times, not 10 times, smaller.

### C-12: Universal ratio for transparent SNS

**Check.** [37] [C-003] Eq. 2: eRnIc(T=0) = 10.82 times the Thouless energy, for Delta >> ET, full transparency and s-wave leads.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Ref. [37] gives 10.82 for long junctions with transparent interfaces.

### C-13: Diffusion coefficient

**Check.** D = ET L^2/hbar = (0.67e-3 eV/6.58e-16 eV s) x (1.5e-6 cm)^2 = 2.3 cm2/s. With L = 12.9 nm: 1.7 cm2/s; D also inherits the uncertainty of ET (C-08).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III B, IV A
- **Would settle it:** Propagate ranges on L and ET.
- **Summary:** The arithmetic holds for L = 15 nm and ET = 0.67 meV, but the paper's own Rn and resistivity give L = 13 nm.

### C-14: D compared with ref. [38]

**Check.** [38] [C-006] reports D = 20 cm2/s for non-equilibrium quasiparticles and says it is much smaller than the equilibrium value in the same material. The number is correctly quoted; it does not benchmark the normal-state D of an irradiated link.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-006
- **Would settle it:** Compare with a normal-state D of disordered oxygen-depleted YBCO from resistivity and density of states.
- **Summary:** The 20 cm2/s is a diffusion coefficient of photoexcited non-equilibrium quasiparticles in a superconducting crystal, not a normal-state D.

## Group C summary

- Verdicts: 3 Supported, 8 Partially Supported, 1 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-07, C-08
- Registry changes made in this phase: none
