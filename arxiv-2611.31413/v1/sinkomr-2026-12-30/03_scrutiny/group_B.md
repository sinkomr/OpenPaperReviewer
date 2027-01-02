# Phase 3: Group B, Pump and SHG dynamics

### B-01: Resonant pump: 17.4 THz from DFG of two OPA signals

**Claim (verbatim).** "In order to generate the required 17.4 THz pump pulse for resonant excitation of the Eu lattice distortion modes, we used two signal outputs of the optical parametric amplifier, centered at 1.42 um and 1.53 um respectively, for a difference frequency generation (DFG) process in the inorganic crystal GaSe." (Methods, p. 15)

**Internal evidence.** c/1.42 µm - c/1.53 µm = 211.1 - 195.9 = 15.2 THz. The paper reports electro-optic sampling of the THz field, but shows no spectrum.

**Literature.** Not needed.

**Alternatives.** Chirped pulses with a relative delay shift the difference frequency, and the wavelengths may be nominal; neither is stated. The field "up to 11 MV/cm" with 400 fs corresponds to about 68 mJ/cm2 (Gaussian intensity FWHM, F = 1.064 τ ε0 c E²/2), above the 38 mJ/cm2 maximum plotted in Fig. 5a, where the field would be about 8 MV/cm.

**Standard practice.** Measured pump spectra and fluence for each data set (P-5).

**Strongest reading.** A narrowband mid-infrared pump near the phonon was used; its exact frequency and field per data set are not documented.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: pp. 5, 15; Fig. 5a
- **Would settle it:** Measured pump spectra and the field and fluence for every figure.
- **Summary:** Quoted OPA wavelengths differ by 15.2 THz, not 17.4 THz.

### B-02: Strained film SHG jumps then keeps a slow component

**Check.** Pout jumps to about 0.20 and settles near 0.085 out to 7 ps (Figs. 3a, 4a). This holds for Pout; Sout behaves differently (B-05). Fluence is not stated, and the number of scans is not given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 3a shows a prompt rise and a persistent Pout component.

### B-03: Unstrained film shows no SHG change

**Claim (verbatim).** "In the unstrained case, no change in the SHG signal is observed upon pumping" (Results, p. 5; Fig. 3a)

**Internal evidence.** Grey trace in Fig. 3a is flat within about ±0.02. The paper states the unstrained sample is centrosymmetric D6h (p. 16), so I0 is ideally zero and ΔI/I0 is then ill-defined. Its static SHG is not shown.

**Literature.** Ref. 37 [C-001] states the unstrained parent gives no SHG, from a crystal.

**Alternatives.** A small surface signal as I0 would give a noisy ratio, yet the grey scatter is smaller than the Sout scatter.

**Standard practice.** Report absolute ΔI at matched probe and pump conditions (P-6).

**Strongest reading.** No pump-induced SHG change is resolved in the unstrained film.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a; p. 16
- **Would settle it:** Absolute static and pump-induced SHG counts for both films.
- **Summary:** Unstrained trace is flat, but its static SHG should be nearly zero, so the normalization is unexplained.

### B-04: Bulk crystals also show no change

**Check.** No bulk pump-probe data appear in the main text; no supplement or ancillary file is available.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 5
- **Would settle it:** Supply the bulk-crystal SHG and MOKE traces.
- **Summary:** The bulk-crystal data are only in supplementary material that was not supplied.

### B-05: Long-lived SHG keeps C6v; Pout up, Sout down

**Claim (verbatim).** "In the long-lived state, the pump-induced SHG signal (upper panel) maintains the C6v symmetry of the equilibrium state, but with different dynamics for Pout and Sout channels—while at long times Pout signal is enhanced, the Sout signal is reduced." (Results, p. 6; Fig. 3a-b)

**Internal evidence.** In Fig. 3b the change pattern keeps the two-fold Pout and four-fold Sout shapes, Sout negative. In Fig. 3a the Sout fit at 5.6 ps is about -0.01 ± 0.01, consistent with zero, with data scatter of ±0.03.

**Literature.** Not needed.

**Alternatives.** Fluence or averaging may differ between the panels; neither is stated.

**Standard practice.** Fitted amplitudes with uncertainties (P-21).

**Strongest reading.** Pout is enhanced with unchanged symmetry; any long-time Sout reduction is at the noise level of the time trace.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a-b
- **Would settle it:** Sout tensor amplitude at 5.6 ps with its uncertainty.
- **Summary:** Pout is enhanced; Sout has nearly recovered in the time trace at 5.6 ps.

### B-06: Pump-induced signal lasts more than 1 ns

**Check.** The longest delay shown is 7 ps for traces and 11 ps for the loop. With a 1 kHz laser a >1 ns signal is also what slow cooling of a heated film would give (C-05). The conclusion 'long-lived' rests on this.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 6
- **Would settle it:** Delay scans to beyond 1 ns, with a negative-delay check for pulse-to-pulse accumulation.
- **Summary:** No data beyond 11 ps are in the supplied material.

### B-07: d33/d31 ratios indicate A2u soft-mode distortion

**Check.** No d values or ratios are reported. The printed fit formula (B-08) does not contain d31 correctly, so which formula was used matters.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: pp. 6, 17
- **Would settle it:** Report d15, d31, d33 versus delay with the model and fits.
- **Summary:** Ratios and the bond model are only in the supplement.

### B-08: Printed RA-SHG fit expressions

**Claim (verbatim).** "The horizontal and vertical SHG components were fit independently using the expressions:" (Methods, pp. 16-17)

**Internal evidence (derivation).** With θ = 45° and the paper's E(ω), Ex = Ez = E0 sinφ/√2, Ey = E0 cosφ. For 6mm: Px = 2 d15 Ex Ez = d15 E0² sin²φ; Py = 2 d15 Ey Ez = √2 d15 E0² sinφ cosφ; Pz = d31(Ex² + Ey²) + d33 Ez² = E0²[(d31 + d33) sin²φ/2 + d31 cos²φ]. The in-plane-of-incidence output is (Px ± Pz)/√2 (sign by geometry), so I_H ∝ [(d31 + d33 ± 2 d15) sin²φ/2 + d31 cos²φ]². The paper prints [½(d15 + d31 + d33) sin²φ + d33 cos²φ]²: the cos²φ term should be d31, and d15 should carry 2. I_V ∝ 2 d15² sin²φ cos²φ agrees. At φ = 0 the field lies in the basal plane and cannot drive d33 whatever the sign or factor convention.

**Literature.** Standard 6mm tensor, as written in the paper itself.

**Alternatives.** A typesetting error with correct code; the paper does not allow this to be checked. Refraction into the film and Fresnel factors, also omitted, change the weights further.

**Standard practice.** Fit expressions that follow from the geometry, with Fresnel corrections (P-25).

**Strongest reading.** The data can be fitted by a 6mm form; the stated tensor-element changes (d31, d33 increase) are not established by the printed expressions.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: pp. 16-17
- **Would settle it:** Corrected expressions and refitted tensor elements with uncertainties.
- **Summary:** Printed horizontal-channel formula does not follow from the stated field and tensor.

### B-09: Pump couples to the soft mode, toward long-lived multiferroic

**Claim (verbatim).** "results establish that the pump excitation couples to the ferroelectric soft-mode, pushing the system towards a long-lived multiferroic state." (Results, p. 6)

**Internal evidence.** Pout rises 8.5% late in Fig. 3a; the tensor analysis behind the A2u assignment is absent (B-07) and its printed input is wrong (B-08).

**Literature.** Nova et al. [C-004] supported a comparable claim in SrTiO3 with lifetime, fluence threshold and wavelength data.

**Alternatives.** Heating, strain or carrier-induced changes of χ(2) or of the refractive index at 800/400 nm all change SHG intensity.

**Standard practice.** SHG phase or time-resolved diffraction to measure the displacement, which the paper itself says is needed for quantification.

**Strongest reading.** The pump changes the nonlinear optical response of the strained film.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 6
- **Would settle it:** Time-resolved x-ray diffraction of the trigonal-bipyramid Fe displacement, or interferometric SHG.
- **Summary:** An SHG intensity rise does not by itself identify soft-mode displacement or long-lived multiferroicity.

### B-10: Off-resonant 21 THz pumping gives no response

**Claim (verbatim).** "On the other hand, off-resonant excitation at 21 THz yields no detectable response (Fig. 4a, bottom)." (Results, p. 6; Fig. 4a)

**Internal evidence.** Fig. 4a bottom: flat within scatter of about ±0.05; fit drifts to -0.02. No data between about 1.1 and 1.9 ps.

**Literature.** Nova et al. [C-004] use pump-wavelength dependence for the same purpose.

**Alternatives.** A weaker 21 THz pulse would also give a null. There is no MOKE trace at 21 THz.

**Standard practice.** Equal incident and absorbed fluence (P-28).

**Strongest reading.** No SHG change is resolved at 21 THz under the conditions used.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a; C-004
- **Would settle it:** Fluence and field at 21 THz, and the MOKE response there.
- **Summary:** Null at 21 THz is shown for SHG, but its fluence is not stated.

### B-11: Pump-frequency dependence follows phonon absorption

**Claim (verbatim).** "Furthermore, the frequency dependence of the pump-induced second harmonic signal closely follows the imaginary part of the dielectric function associated with the E1u phonon response" (Results, p. 6; Fig. 4a inset)

**Internal evidence.** Fig. 4a inset: ε2 peaks near 16.1 and 16.9 THz. The point at 15.4 THz has about 85% of the largest Δχ(2) where ε2 is about a quarter of its peak. Six points; axis without units; fluence normalization not stated. 17.4 THz is on the shoulder, not the peak.

**Literature.** ε2 is computed from parameters of Ref. 22 and a private communication (p. 20).

**Alternatives.** Convolution with the 1.5-1.8 THz pump bandwidth would broaden the response and may account for part of the excess.

**Standard practice.** Compare with ε2 convolved with the measured pump spectra, at equal absorbed fluence (P-28).

**Strongest reading.** The SHG response is concentrated at the E1u phonon band and vanishes well above it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a
- **Would settle it:** Convolved absorption curve against fluence-normalized points with more frequencies below 16 THz.
- **Summary:** Trend follows ε2 above 16 THz, but the 15.4 THz point is large where ε2 is small.

### B-12: SHG has a fast and a slow component

**Check.** The trace falls from 0.20 to about 0.05 by 2 ps and recovers to 0.085; a two-component fit follows it. Fit functions and time constants are not given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 4a shows a decaying and a slowly rising component.

### B-13: Fast component is a Q²P coupling following IR lifetime

**Claim (verbatim).** "The fast response follows the lifetime of the pumped IR mode, corresponding to a coupling between" (Results, p. 6)

**Internal evidence.** The fast component decays in about 1 ps; no E1u linewidth or lifetime is stated.

**Literature.** Not checked.

**Alternatives.** Carrier or electronic-temperature relaxation, and homodyne interference of χ(3)-type contributions, have similar time scales.

**Standard practice.** Show the lifetime from the linewidth and the fluence law (P-8).

**Strongest reading.** A prompt component consistent with a Q² coupling.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6
- **Would settle it:** Measured phonon linewidth and fit time constant with uncertainty.
- **Summary:** Symmetry allows Q²P in the polar film, but no phonon lifetime is given to compare.

### B-14: Slow component is acoustic strain generation

**Claim (verbatim).** "The slow response, on the other hand, shows a rise time consistent with acoustic propagation through the 25 nm film" (Results, p. 6)

**Internal evidence.** The slow rise completes by about 4 ps; 25 nm in 4 ps is about 6 km/s (calculation).

**Literature.** Nova et al. [C-004] couple a driven phonon to a transient strain response.

**Alternatives.** Phonon-lattice thermalization and thermoelastic expansion launch strain on the same acoustic time, without any Q²ε term.

**Standard practice.** Thickness dependence of the rise time (P-27).

**Strongest reading.** The rise is compatible with an acoustic time scale.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a
- **Would settle it:** Rise time versus film thickness, or time-resolved diffraction of the c lattice constant.
- **Summary:** Time scale is plausible for a 25 nm film but no sound velocity or thermal alternative is given.

### B-15: 1.5 THz oscillations are the polar soft mode

**Claim (verbatim).** "oscillations centered at 1.5 THz corresponding to the polar soft mode22,29" (Results, p. 6; Fig. 4a inset)

**Internal evidence.** The inset FFT has a peak at 1.5 THz and a smaller one near 0.5 THz. The oscillation is not marked in the time trace; window and background subtraction are not given.

**Literature.** Rowley et al. [C-003] give 42 cm-1 (1.26 THz) as the low-temperature limit of the A2u mode, which hardens on warming, so 1.5 THz is reasonable.

**Alternatives.** Residual from subtracting the two-component fit.

**Standard practice.** Show the residual and its FFT for several windows (P-11).

**Strongest reading.** A candidate oscillation near the soft-mode frequency.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a; C-003
- **Would settle it:** Residual trace with fluence and repeat scans.
- **Summary:** 1.5 THz matches the soft-mode range, but rests on an FFT of unstated processing.

### B-16: Unstrained null rules out electrostriction

**Claim (verbatim).** "As no SHG response is observed in the unstrained sample, the electrostrictive-type coupling 𝑃2 𝜀 cannot be responsible for the long-timescale polarization." (Results, p. 6)

**Internal evidence (derivation).** Write P = P0 + δP. The term P²ε contains 2 P0 δP ε, linear in δP and ε, present if P0 ≠ 0 (strained film) and absent if P0 = 0 (unstrained). So the unstrained null does not exclude it.

**Literature.** Not needed.

**Alternatives.** The two descriptions are the same coupling here.

**Standard practice.** Not applicable.

**Strongest reading.** A polarization-strain coupling linear in δP requires a pre-existing polar state.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 6
- **Would settle it:** State the free-energy terms with P0 and show which data tell them apart.
- **Summary:** Electrostriction about a static polarization is itself piezoelectric-like and vanishes when P0 = 0.

## Group B summary

- Verdicts: 2 Supported, 8 Partially Supported, 2 Unsupported, 1 Contradicted, 3 Cannot Evaluate
- Claims that other groups depend on: B-01, B-02, B-03, B-04, B-07, B-08, B-10, B-12
- Registry changes made in this phase: none
