# Group E: Zero-field µSR

### E-01: No oscillations

**Check.** No oscillation is visible in Fig. 4a. What that implies is judged in E-02.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4a
- **Summary:** The 80 mK spectrum is monotonic.

### E-02: Oscillations and order

**Claim (verbatim).** "The absence of coherent oscillations implies a lack of static long–range magnetic order down to atleast 0.08 K" (p. 3)

**Internal evidence.** The fast rate is 14.4 µs^-1, a time constant of 70 ns, comparable to the muon pulse width.

**Literature.** ISIS pulse width about 80 ns FWHM, frequency limit about 6 MHz [C-005]. 6 MHz/(135.5 MHz/T) = 44 mT = 440 G.

**Alternatives.** Ordered or frozen moments producing fields above about 400 G would appear as lost initial asymmetry. The 80 mK first point (about 0.134) is far below the 250 K one (0.243).

**Standard practice.** State the resolution and account for missing asymmetry (P-8).

**Strongest reading.** No order producing resolvable precession; with C-03, no evidence of long-range order.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a; C-005
- **Would settle it:** ZF-µSR at a continuous source with ns resolution.
- **Summary:** At a pulsed source, internal fields above a few hundred gauss give no visible oscillation; other probes carry the no-order conclusion.

### E-03: One-third tail

**Claim (verbatim).** "we do not observe the characteristic one-third tail of the asymmetry at long times, which rules out the presence of conventional spin-freezing" (p. 3)

**Internal evidence.** A static random field leaves a non-relaxing fraction A0/3, since the powder average of cos²θ is 1/3. A0 is about 0.155 (0.25 − 0.095), so the tail would be about 0.05. In Fig. 4a the 80 mK curve flattens near 0.097, only 0.002 above the drawn Abg = 0.095. In Fig. 4d the zero-field curve reaches 0.065-0.07. If the background were about 0.045, the flat 0.097 in Fig. 4a would be a one-third tail; Fig. 4d does not show that, but the two panels disagree (E-04).

**Literature.** [53] is a textbook, not opened; the 1/3 value follows from geometry.

**Alternatives.** Static fields of part of the sample; wrong Abg.

**Standard practice.** Independent background calibration (P-9). The LF data (F-01) give separate evidence of dynamics.

**Strongest reading.** The zero-field signal in Fig. 4d keeps relaxing and shows no static one-third plateau.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a, 4d
- **Would settle it:** One background calibration (silver-holder fraction) applied to both spectra, and the decoupling behaviour of the long-time signal.
- **Summary:** No clear one-third tail appears if the background is right, but two 80 mK zero-field spectra imply backgrounds differing by 0.03, comparable to the tail itself.

### E-04: Background

**Claim (verbatim).** "A0 represents the initial asymmetry, and Abg accounts for muons stopping outside the magnetic sample" (p. 4; Fig. 4a, 4d)

**Internal evidence.** Both are labelled zero field, 0.08 K. Both start near 0.134. At 2 µs Fig. 4a reads about 0.104 and Fig. 4d about 0.08; at 6 µs about 0.098 and 0.067 (±0.005). Dashed lines: 0.095 (4a), about 0.065 (4d). The LF fits fix f = 0.8 but do not say how Abg was set.

**Literature.** Not needed.

**Alternatives.** A different run or cryostat mount; a different α calibration; a re-plotted offset. The paper states none.

**Standard practice.** One stated background per setup (P-9).

**Strongest reading.** A background term is included in the fit; its value is not reliable to better than about 0.03.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a, 4d
- **Would settle it:** The raw histograms, calibration α and background for both runs, and the reason they differ.
- **Summary:** Zero-field 80 mK spectra level near 0.097 in one panel and 0.066 in the other, so the background treatment is not consistent or not explained.

### E-05: Fast activation energy

**Claim (verbatim).** "Fit- ting the temperature-dependent λZF fast (T ) data above 20 K with Eq. (2) (blue solid line in Fig. 4(b)) yields an acti- vation energy EAfast ≈ 53 K" (p. 4; Fig. 4b)

**Internal evidence.** Blue curve matches Fig. 4b above 20 K. The text also reads the rise as crystal-field physics without a second probe.

**Literature.** [54-56] give the form; not opened and not relied on.

**Alternatives.** Motional narrowing crossover with exchange; a fit with three parameters over one decade constrains E weakly.

**Standard practice.** Uncertainty and parameters (P-2).

**Strongest reading.** An activated form with E near 50 K describes the data.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b
- **Would settle it:** Inelastic neutron scattering of the crystal-field levels.
- **Summary:** The fit follows the data above 20 K, but 53 K has no uncertainty and no independent evidence that it is a crystal-field gap.

### E-06: Slow activation energy

**Claim (verbatim).** "gives an activation gap EAslow ≈ 224 K, corresponding to another crystal field excitation gap above the low-energy manifold" (p. 4; Fig. 4c)

**Internal evidence.** Temperatures reach 250 K, about E; the high-temperature limit is not reached. No uncertainty.

**Literature.** [59, 60] not opened and not relied on.

**Alternatives.** Muon diffusion, which the paper itself does not exclude (p. 6); changing f anticorrelated with λ.

**Standard practice.** Independent level spectroscopy.

**Strongest reading.** λslow falls above about 60 K.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c
- **Would settle it:** Neutron or optical spectroscopy of the levels.
- **Summary:** The fit has few points above the gap scale's onset and nothing independent identifies a 224 K level.

### E-07: Power-law exponent

**Claim (verbatim).** "this weak temperature dependence follows a T −0.299(8) power-law (green solid line in Fig. 4(b))" (p. 4; Fig. 4b)

**Internal evidence.** Read from Fig. 4b: λfast ≈ 14.7 µs^-1 at 0.08 K and 13.8 at 10 K. (10/0.08)^0.299 = 4.24. The exponent of a pure power law through these is ln(14.7/13.8)/ln(125) = 0.013, at most about 0.03 within error bars. The λslow line, also labelled T^-0.299, goes from 0.87 to 0.82 µs^-1 (exponent 0.016 for 0.08-3 K). The green line's shape is matched by λ = λ0 + aT^-0.299 with λ0 ≈ 13.5 and a ≈ 0.62 µs^-1, a reviewer reconstruction. No offset is stated in the text, caption or Eq. 2. With such an offset only about 1 µs^-1 (8%) follows the power law, against error bars of about 0.5, so neither the exponent nor ±0.008 is determined.

**Literature.** Not needed.

**Alternatives.** A nearly temperature-independent plateau, as in many disordered magnets.

**Standard practice.** State the fit function and range (P-4).

**Strongest reading.** λfast is nearly constant below 10 K with a slight rise on cooling.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 4b
- **Would settle it:** The fit function, fit range, all parameters and covariance; a log-log plot of λ and of λ − λ0.
- **Summary:** λfast rises about 7% from 10 K to 80 mK; T^-0.299 would require a factor of 4.2.

### E-08: Dynamic exponent

**Claim (verbatim).** "a dynamic exponent z ≈2.85, indicating two dimensional random-singlet regime" (p. 4)

**Internal evidence.** z = 2/(1 − 0.299) = 2.85 is arithmetic; the input fails (E-07). Using α = 0.013 gives z = 2.03.

**Literature.** λ ∝ T^-(1-2/z) is as [57] derives it [C-001]; [58] finds z = 2 at the boundary and growing into the random-singlet phase [C-002]. Neither makes a constant offset part of the law, and both concern S = 1/2 square-lattice models or compounds, not diluted S = 3/2 kagome.

**Alternatives.** Ordinary persistent spin dynamics with T-independent rate.

**Standard practice.** Scaling of polarization with field and time, and of Cm and M (P-3).

**Strongest reading.** None for z: the data do not determine it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** E-07
- **Basis:** paper: Fig. 4b; C-001; C-002
- **Would settle it:** A temperature dependence of λ (after any justified offset) strong enough to fix the exponent over two decades, plus field-temperature scaling.
- **Summary:** z is computed from an exponent the plotted rates do not have; a pure power law through them gives z near 2.0.

## Group E summary

- Verdicts: 1 Supported, 4 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-03, E-07, E-08
- Registry changes made in this phase: none
