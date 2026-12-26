# Group B: model, fits and dependences

### B-01: ring pattern reproduced

**Claim (verbatim).** "fully reproduce the concentric ring pattern, both in terms of ring spacing and lineshapes (Fig. 1d)." (p. 3, Fig. 1d)

**Internal evidence.** Theory panels show concentric rings that evolve with Vtip. Measured rings are distorted ellipses, and radii and ring count differ by eye, for example at -1.44 V where simulation shows several small inner rings not resolved in the data.

**Literature.** Not a literature claim.

**Alternatives.** Any periodic function of a radially symmetric tip-island capacitance gives concentric rings, so the pattern supports periodic charging more than the particular lineshape.

**Standard practice.** A radial cut with data and model overlaid, with the temperature used, would be expected (P-2).

**Strongest reading.** The model reproduces the appearance and trend of the rings.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1d
- **Would settle it:** Overlaid radial cuts at the three voltages.
- **Summary:** The match is qualitative; no spacing or lineshape comparison is plotted.

### B-02: joint fit of kappa and df

**Claim (verbatim).** "Both defect regimes shown in Figs. 2d and 2f (with or without a frequency shift of the resonator) are in agreement with our physical model (red lines) that jointly fits both measured quantities κ and δf accurately." (p. 4, Figs. 2d, 2f)

**Internal evidence.** Fig. 2d: the red loss peaks sit on the data and df is flat. Fig. 2f: df shape is followed roughly; loss peaks agree near -2.3 and 0.7 V, miss near 4 V by about 0.6 V (a fifth of a period), and a model peak at -5 V has no clear counterpart. Temperature, impedance, fit method and uncertainties are not given. With the printed Cr the Eq. S37 loss is below 3 mHz (B-03). Orthodox theory is stated to require Rt much larger than RK = 25.8 kOhm (p. 13), but Fig. 2f uses 15 kOhm.

**Literature.** The lineshape and its linear-response form agree with Persson et al. [C-001].

**Alternatives.** A free amplitude, offset and width would let many peaked functions follow Fig. 2d; the fit is not shown to constrain Rt, Cj and Cr separately.

**Standard practice.** A fit needs stated free parameters, temperature and errors (P-2, P-7).

**Strongest reading.** Periodic loss peaks with negligible frequency shift for one defect and both for another are consistent with a single-electron box at different Γ/ω0. Absolute agreement is not established.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 2d, 2f; Eq. S37; p. 13
- **Would settle it:** The fit script with free parameters, T, Z and covariance, and a recomputed δκ in Hz.
- **Summary:** Period and the small-versus-visible frequency shift are reproduced; magnitudes are not reproducible from the stated parameters.

### B-03: stated coupling capacitance

**Claim (verbatim).** "Simulation parameters were fres = 5.3 GHz, Rt = 600 kΩ, Cj = 0.1 fF, Cr = 5 × 10−6 fF, Ctip = 3.25 × 10−5 fF." (Fig. 2 caption (also Cr in panel f))

**Internal evidence.** Eq. S37 at the degeneracy point, Z = 50 Ohm, gives δκ/2π = 0.55 mHz (Fig. 2d parameters, any T from 0.1 to 1 K) and 0.6 to 2.2 mHz (Fig. 2f). The figures show about 1.8 and 3.7 kHz. A separate capacitance estimate, δf/f = C_eff/(2C_res) with C_eff about (Cr/CΣ)^2 e^2/4kT, agrees. δκ scales as Cr^2. With Cr = 5 aF (a factor 1000, perhaps a unit slip: speculation) the values are 0.55 kHz and 0.6 to 2.2 kHz, still short by about 2 to 6. Ctip, printed in the same units, matches the plotted voltage periods, so the discrepancy is in Cr or in an unstated factor.

**Literature.** The formula has the structure of the Sisyphus result [C-001].

**Alternatives.** A much larger resonator impedance would raise δκ only linearly; about 1e8 Ohm would be needed, which is not possible for these resonators.

**Standard practice.** Parameters of a plotted model curve must regenerate it (P-7).

**Strongest reading.** A misprint: Cr near 9 aF would reproduce the Fig. 2d height, so the curves were probably computed with a different Cr or prefactor than printed. Which value was used is not stated.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2 caption; Eqs. S36, S37
- **Would settle it:** Publish the Cr, Z and T actually used and check that Eq. S37 returns the plotted curves.
- **Summary:** With Cr = 5e-6 fF the paper's own formula gives mHz loss, about a million times below the plotted kHz peaks.

### B-04: ratio at degeneracy

**Check.** Dividing S36 by S37 gives -Γ/(2ω0); at ΔE0 = 0, Γ = 2kBT RK/(h Rt), matching the printed second form. A circuit calculation reproduces S36. S36 and S37 agree with that circuit value. Eq. S5 with the stated p̂ normalisation gives a zero-point voltage √2 below it, so Eqs. S21-S22 and S32-S33 differ by a compensating factor of 2; this does not affect B-03.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The ratio follows from the linear-response expressions.

### B-05: photon-number independence

**Check.** Persson et al. state the same amplitude independence for δng below about kBT/Ec [C-001]. The paper says broadening sets in at strong drive (p. 16).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Standard linear response, valid while the drive-induced energy swing is small against kBT.

### B-06: coupling scaling formula

**Claim (verbatim).** "the strength of this effect scales quadratically with single photon voltage amplitude V2rf = ℏω0/2Cr" (p. 5)

**Internal evidence.** p. 2 defines Cr as the island-resonator coupling capacitance, 5e-21 F in Fig. 2. Using it, sqrt(ħω0/2Cr) at 6.7 GHz is 21 mV, while p. 11 estimates 2.7 uV.

**Literature.** Not a literature claim.

**Alternatives.** The symbol was probably meant to be the resonator capacitance.

**Standard practice.** Symbols should be defined once (P-7).

**Strongest reading.** The quadratic dependence on the resonator's voltage amplitude is right; the expression is mislabelled.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: pp. 2, 5, 11
- **Would settle it:** Replace Cr by the resonator capacitance.
- **Summary:** Cr is defined as the island coupling capacitance; the zero-point voltage depends on the resonator capacitance.

### B-07: position in Fig. 3

**Claim (verbatim).** "The cross indicates the location in the parameter space for defect 3 detected and fitted to theory in Fig. 2e–f." (Fig. 3 caption)

**Internal evidence.** The cross is at (15 kOhm, 0.35 fF) as in the caption of Fig. 2. Its colour corresponds to δκ about 6 to 8 kHz, while the Fig. 2f model peaks about 3.7 kHz above baseline. The dark region and the inset imply T of order 0.3 to 0.4 K (from Γ = ω0).

**Literature.** Not a literature claim.

**Alternatives.** Different T or Cr between the two calculations would explain the difference; neither is printed for Fig. 3.

**Standard practice.** Computed maps need their fixed parameters (P-7).

**Strongest reading.** The cross marks the fitted Rt and Cj.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a, Fig. 2f
- **Would settle it:** State T, Cr and Z for Fig. 3 and the value at the cross.
- **Summary:** The map value at the cross is roughly twice the loss fitted in Fig. 2f, and T is not stated.

### B-08: thermal width agrees

**Claim (verbatim).** "For the defect in the main text Fig. 2f with Cj = 0.35 fF at T = 200 mK, this gives δng,FWHM ≈ 0.25," (p. 16)

**Internal evidence.** Ec/kB = e^2/(2 x 0.35 fF x kB) = 2.66 K. 3.53 kBT/(2Ec) at 0.2 K = 3.53 x 0.2/5.31 = 0.133. The companion value for 0.1 fF at 0.1 K is 0.019, printed as 0.04. Both are low by a factor of two against the print, so the stated 'about 3 times smaller than' observed width for defect A becomes about 6.

**Literature.** Not needed.

**Alternatives.** A formula with Ec in place of 2Ec would give the printed numbers.

**Standard practice.** Recomputable numbers (P-7).

**Strongest reading.** Thermal broadening at 200 mK is about half the printed width.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 16
- **Would settle it:** Correct the numbers and give the measured widths.
- **Summary:** The quoted formula gives 0.13, not 0.25.

### B-09: both responses power independent

**Claim (verbatim).** "The observed power independence of both δω and δκ indicates that the system operates in the linear-response regime." (p. 4)

**Internal evidence.** Fig. S7b shows no discernible periodic δκ at low <N>; the SI attributes this to TLS loss washing it out. Above about 1e4 the resonator is nonlinear.

**Literature.** Linear response predicts independence [C-001].

**Alternatives.** A loss contribution that depends on power below the detection floor is not excluded.

**Standard practice.** Qubit-relevant claims would be tested near single photons (P-11).

**Strongest reading.** Frequency shift independent of power from 1 to about 1e4 photons; loss modulation resolved only at the upper part of that range.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S7b; p. 11
- **Would settle it:** Averaged δκ(Vtip) at <N> about 1.
- **Summary:** Loss modulation is visible only above roughly 1e2 to 1e3 photons; only the frequency shift is followed down to one photon.

### B-10: lifetime broadening explains T independence

**Claim (verbatim).** "For strongly coupled defects this also implies that the width does not vanish as T → 0 as temperature-independent mechanisms determine the broadening, consistent with our observed lack of temperature dependence below T = 1 K." (p. 4; Fig. S8)

**Internal evidence.** Fig. S8 is defect A (Fig. 1), which shows no clear broadening from about 0.25 to 1.1 K. Fig. 2d fits it with Rt = 600 kOhm = 23 RK and Cj = 0.1 fF, for which Γ(0) is about 2e8 s^-1 and ħΓ/kB about 1.4 mK: lifetime broadening cannot set the width. Independently of the fit, the absent δf in Fig. 2d bounds Γ to about ω0 or less (ħω0/kB = 0.25 K). Orthodox theory with the fitted parameters predicts δκ FWHM rising from 0.047 of a period at 0.2 K to 0.23 at 1 K.

**Literature.** Chouvaev et al. concern transistors whose conductance is near or above the quantum value [C-005]; they do not cover this defect.

**Alternatives.** External high-frequency charge noise (SI V.A) or environment hotter than the stage could fix the width, but neither is measured, and the second would not give T independence up to 1 K unless the local temperature were above 1 K.

**Standard practice.** Width versus T extracted and compared with Eq. S41 (P-10).

**Strongest reading.** The width of defect A does not follow the thermal model; its cause is not identified. p. 6 and p. 16 name external charge noise or another mechanism as alternatives.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S8; Fig. 2 caption; p. 16
- **Would settle it:** Fitted FWHM versus temperature for one defect with Rt taken from the same fit.
- **Summary:** The defect showing no temperature dependence was fitted with Rt = 600 kOhm, far from the strong-tunnelling regime; the paper elsewhere names other causes.

### B-11: cooling will not help

**Claim (verbatim).** "This has important consequences for quantum circuits where these defects are present, as further cooling will not mitigate this decoherence mechanism." (p. 4)

**Internal evidence.** Fig. S8 shows no clear narrowing of defect A's peaks between about 1.1 K and 0.25 K. A width that does not track temperature there will not fall on further cooling, whatever sets it. No other defect has temperature data, and p. 16 calls the 200 mK thermal width of defect 3 (Fig. 2f) comparable to the observed one, which would make that width reducible by cooling.

**Literature.** Chouvaev et al. support persistence of Coulomb effects under strong tunnelling [C-005], not the width of these defects.

**Alternatives.** External charge noise (p. 6, SI V.A) would also give a temperature-independent width.

**Standard practice.** Fitted width versus temperature for each defect discussed (P-10).

**Strongest reading.** For defect A, cooling below about 1 K did not narrow the response down to the lowest temperature in Fig. S8.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S8; p. 6; p. 16
- **Would settle it:** Width and peak loss versus temperature, to base temperature, for more than one defect.
- **Summary:** Shown down to about 0.25 K for one defect; not shown for these defects in general.

## Group B summary

- Verdicts: 2 Supported, 4 Partially Supported, 1 Unsupported, 4 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02, B-03, B-05
- Registry changes made in this phase: none
