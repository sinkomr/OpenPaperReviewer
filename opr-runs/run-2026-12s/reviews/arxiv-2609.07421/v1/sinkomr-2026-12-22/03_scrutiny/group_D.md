# Group D

### D-01: small driven signal at -20 dBm

**Check.** Fig. 1c,d: driven amplitude about 17 and thermal about 15 A²/m².

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Read directly from Fig. 1.

### D-02: decomposition into thermal and driven parts

**Check.** Subtracting the Pdr = 0 trace leaves a single-frequency cosine at the drive frequency (Fig. 1d), which supports additivity at this power.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Residual after subtraction is a pure cosine.

### D-03: thermal background unaffected in the linear regime

**Claim (verbatim).** "In the linear response regime, we find that the incoherent magnon background remains unaffected by the coherent drive" (Conclusion, p5)

**Internal evidence.** Fig. 1e: the fitted thermal amplitude is flat with small errors up to about 0.3 mW. The error bars then grow; from about 5 mW they reach zero and by 10 mW extend to several times the value. The text calls 10 mW the end of the linear regime and says 'within the degree of detectability'. The fit also holds the thermal waveform fixed, so only its amplitude is tested.

**Literature.** No outside source needed.

**Alternatives.** A change in the background by a factor of two near 10 mW would not be seen.

**Standard practice.** State the bound achieved as a function of power (P-15).

**Strongest reading.** No change is detected, tightly below about 0.3 mW and only loosely up to 10 mW.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1e, p3
- **Would settle it:** Quote an upper bound on the change versus Pdr, or detune the drive to measure the background.
- **Summary:** Constraint is tight only at low power; the conclusion drops the detectability caveat.

### D-04: linear scaling with power

**Check.** Fig. 1e: the driven amplitude follows the slope-one line over more than three decades up to about 10 mW, within error bars.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Shown over several decades.

### D-05: sublinear scaling above threshold

**Check.** Above about 10 mW the points follow a shallower slope; from the plot, about 0.6 decades in C over 1.5 decades in power, exponent about 0.4. No fit uncertainty is given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Exponent read from Fig. 1e agrees.

### D-06: four-magnon scattering as saturation mechanism

**Claim (verbatim).** "four-magnon scattering is the likely process at work." (p3)

**Internal evidence.** The only argument is that three-magnon splitting is impossible, and that is not shown at the drive field (D-11). No threshold, linewidth or spectral evidence for four-magnon processes is given. At onset C ≈ 1.4e4 A²/m², so θ = sqrt(2C)/Msat ≈ 1.2e-3 rad (calculation).

**Literature.** The second-order Suhl threshold is reached when the nonlinear coupling, of order γμ0Msat times θ², becomes comparable to the spin-wave relaxation rate [C-003]; Suhl's paper [C-006] was not opened. Estimate (assumed Δν): θc ≈ sqrt(2Δν/νM), νM = γμ0Msat/2π ≈ 5.1 GHz; Δν = 1.5-10 MHz gives 0.02-0.06 rad, 20-50 times the observed angle; 1.2e-3 rad would need Δν of about 4 kHz. Even the very low relaxation rate of a YIG disk (ηz/γ = 0.15 G [C-003]) corresponds, on the reviewer's conversion, to order 0.01 rad. A 100 nm YIG film study reports degree-scale angles at a parametric threshold [C-005].

**Alternatives.** Three-magnon splitting (D-11); heating shifting the resonance from the fixed drive; drive-chain or detection compression; two-magnon scattering. None is excluded.

**Standard practice.** Compare with the threshold from a measured linewidth; follow resonance and spectrum versus power (P-7, P-18).

**Strongest reading.** The paper says only "likely". The driven amplitude grows sublinearly above about 10 mW; the cause is not identified.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-11
- **Basis:** paper: p3, Fig. 1e; C-003
- **Would settle it:** Measure linewidth, resonance position and the signal at half the drive frequency versus power; check chain linearity.
- **Summary:** No test of the mechanism, and the angle is far below an estimated four-magnon threshold.

### D-07: conversion of C(0) to magnon number

**Claim (verbatim).** "the corresponding magnon number per sample volume n (right axis)." (Fig. 1 caption)

**Internal evidence.** The n axis does not follow Eq. 4. With Msat = 145 kA/m, γ = 1.76e11, ψp = 0.5, Ψ = 0.86, Eq. 4 gives n = 8.6e17 × C; the plotted axis gives n = 5.9-6.0e17 × C (tick positions, ±3 %), a factor of about 1.45. Leaving out Ψ, which p4 calls optional, gives 7.4e17; leaving out ψp gives 4.3e17; neither matches. Eq. 4 has no ψf, so for thermal data it is low by 1/ψf ≈ 8: C_th ≈ 14 (154 mT) gives 1.2e19 m⁻³ by Eq. 4, 8.4e18 on the plotted axis and 9.5e19 with ψf restored. For the uniform driven mode the thickness factor is 1 and Ψ is irrelevant, but ellipticity enters: n = C/(Msat ħγ ε) ≈ 4.5e17 × C with ε = 0.82 at 154 mT.

**Literature.** No outside source needed.

**Alternatives.** An unstated convention could explain the factor; none is given. The angle axis is correct (D-10).

**Standard practice.** The conversion used for each curve should be stated (P-12, P-16).

**Strongest reading.** The axis gives the order of magnitude of the driven density; for thermal points it is low by about ten.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. 4, Table I, Fig. 1e, Eq. 13
- **Would settle it:** State and apply separate conversions for thermal and driven signals.
- **Summary:** Plotted n axis disagrees with Eq. 4, and one conversion is applied to thermal and driven data.

### D-08: nonlinear onset at n ≈ 1e22

**Claim (verbatim).** "we quantify the onset of non-linear scattering at higher microwave powers when a magnon population of n ≈ 1022 m−3 is reached." (Conclusion, p5)

**Internal evidence.** The slope change near 10 mW is visible (D-05). Calling it non-linear scattering rests on D-06. The number at onset is 8e21 on the plotted axis, 1.2e22 by Eq. 4 and about 6e21 by the uniform-mode expression (C = 1.4e4).

**Literature.** See D-06 [C-003].

**Alternatives.** As in D-06.

**Standard practice.** An onset value needs an uncertainty (P-3).

**Strongest reading.** Sublinear response sets in near 10 mW, at a driven magnon density of order 1e22 m⁻³ (roughly 0.6-1.2e22).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-06
- **Basis:** paper: Fig. 1e, Eq. 4
- **Would settle it:** As for D-06 and D-07.
- **Summary:** Onset observed; its nonlinear-scattering origin is not shown and the density is uncertain by up to two.

### D-09: absolute driven magnon density

**Claim (verbatim).** "to extract the absolute magnon number density generated by the microwave excitation." (Conclusion, p5)

**Internal evidence.** A number can be read from Fig. 1e, without uncertainty. Plot, Eq. 4 and the uniform-mode expression give 6.0e17, 8.6e17 and 4.5e17 m⁻¹A⁻² times C (D-07). The scale also rests on the calibration of [23] (A-02), about 22 % before any conversion question.

**Literature.** Calibration chain in [23] [C-001].

**Alternatives.** Calibration and conversion errors.

**Standard practice.** A stated value with an uncertainty for at least one drive condition (P-3).

**Strongest reading.** The driven density is obtained to within about a factor of two.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-07
- **Basis:** paper: Fig. 1e, Eq. 4, Table I
- **Would settle it:** A corrected conversion with uncertainty, cross-checked against absorbed microwave power and linewidth.
- **Summary:** Order of magnitude obtained; conversion inconsistent and no uncertainty given.

### D-10: conversion of C(0) to cone angle

**Check.** θ = arctan(sqrt(2C)/Msat) gives 9.8e-4 rad at C = 1e4 A²/m², where Fig. 1e puts its 1e-3 tick. It assumes circular precession and rests on the calibration (A-02).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p3, Fig. 1e
- **Summary:** Angle axis agrees with the stated formula, within the circular-precession approximation.

### D-11: three-magnon scattering excluded

**Claim (verbatim).** "three-magnon scattering from the Kittel mode is prevented by absence of compatible modes" (p3)

**Internal evidence.** Splitting needs modes at fdr/2 = 2.65 GHz at 154 mT. No dispersion is shown at that field. The minimum in Fig. 2b (238 mT, 4.9 GHz) lies well below γB/2π = 6.7 GHz because of the perpendicular anisotropy (Meff < Msat). Scaling it to 154 mT (reviewer estimate, f² = γ²B(B − Bk), Bk fixed from 4.9 GHz) gives about 2.3 GHz; a lowest-mode Kalinikos-Slavin estimate gives 2.6-2.7 GHz. The measured thermal spectrum (Fig. 3c, columns either side of 154 mT; read by eye) also has weight near 2.5-3 GHz.

**Literature.** No outside source needed for the kinematics.

**Alternatives.** The coupling to the pairs could be weak, or the true minimum could lie above 2.65 GHz; either has to be shown. If splitting is allowed, its threshold (roughly Δν/νM times a geometry factor; recollection of Suhl theory, not checked) could be near the observed 1e-3 rad.

**Standard practice.** Show the band at the drive field (P-18).

**Strongest reading.** Not established: the paper's own data suggest that modes at half the drive frequency exist.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p3, Figs. 2b, 3c
- **Would settle it:** Compute the dispersion at 154 mT and look for a signal at fdr/2 above 10 mW.
- **Summary:** No dispersion at the drive field; estimates put modes at half the drive frequency.

## Group D summary

- Verdicts: 5 Supported, 3 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-06, D-07, D-09
- Registry changes made: in Phase 7, D-07 was split (angle part is now D-10) and the three-magnon premise was added as D-11
