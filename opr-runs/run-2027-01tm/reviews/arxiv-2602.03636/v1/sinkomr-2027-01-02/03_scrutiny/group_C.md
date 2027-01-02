# Phase 3: Group C, Controls and attribution

### C-01: Graphene excludes current heating

**Claim (verbatim).** "to exclude currentinduced heating effect, a graphene control device of similar thickness was measured under the same current range, but no SMOKE signal was observed" (p. 3; SM SVI)

**Internal evidence.** A null in graphene under the same current. The data are in the SM.

**Literature.** Current modulation heats a metal wire and changes its reflectivity at twice the drive frequency, scaling as j²; C-006 measures this in Pt and W and estimates 0.2–14 K temperature rises.

**Alternatives.** Heating also oscillates at 2ω and scales as I². In orthorhombic WTe2 the two in-plane reflection amplitudes differ, so a temperature-dependent anisotropy rotates the polarization at 2ω unless the light is polarized exactly along a or b. Graphene is optically isotropic in plane, conducts heat differently and has a different resistance, so it has no such channel and a different temperature rise.

Order of magnitude (this review; assumptions not from the paper): P ≈ I²R ≈ (1 mA)²×82 Ω ≈ 80 µW (factor ~2 for rms convention) over ~15×15 µm² gives q ≈ 4×10⁵ W/m²; across an assumed 300 nm SiO2 (k ≈ 1.4 W/mK), ΔT ≈ qd/k ≈ 0.1 K. An anisotropy-induced rotation with an assumed dθ/dT of 10⁻⁶–10⁻⁵ rad/K gives 0.1–1 µrad, the size of the 0.39 µrad signal. The estimate shows the channel cannot be dismissed, not that it is the cause.

**Standard practice.** Measure the thermal signal in the sample itself and vary the probe polarization (P-20, P-21) [C-004, C-005].

**Strongest reading.** The apparatus does not produce a 2ω rotation with a graphene device carrying current.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 3; C-006
- **Would settle it:** In the WTe2 device: 2ω reflectivity ΔR/R and the 2ω rotation against incident polarization angle.
- **Summary:** Graphene lacks WTe2's optical anisotropy and thermal response, so its null does not transfer.

### C-02: Graphene null rules out electro-optic effect

**Claim (verbatim).** "making the absence of a SMOKE signal decisive in ruling out a second-order electro-optic effect origin" (p. 3)

**Internal evidence.** Rests on graphene having one of the largest third-order susceptibilities.

**Literature.** [62] is a review of optical nonlinearities; only its abstract-level content could be checked [C-012]. A large optical-frequency χ(3) of one material does not bound the quasi-static field-induced birefringence of another.

**Alternatives.** A quadratic electro-optic (DC Kerr) change of WTe2's anisotropy gives a rotation ∝ E² at 2ω with no magnetization. It depends on the angle between polarization and axes; a polar magneto-optic rotation at normal incidence in an isotropic approximation does not in the same way. That test is not reported.

**Standard practice.** Polarization-angle dependence, as used to exclude birefringence in current-induced Kerr work [C-004, C-005] (P-20).

**Strongest reading.** Graphene, in this setup, shows no detectable rotation of this kind.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 3; C-012
- **Would settle it:** 2ω rotation versus incident polarization angle, and ellipticity, on the WTe2 device.
- **Summary:** An optical-frequency susceptibility of graphene says nothing about the DC-field response of WTe2.

### C-03: Laser power independence

**Claim (verbatim).** "power-dependent SMOKE measurements showed no variation with laser intensity, eliminating laser-induced heating effect" (p. 3; SM SVII)

**Internal evidence.** Only a pointer to SVII.

**Literature.** None.

**Alternatives.** Independence from laser power, if shown, addresses laser heating, not current-induced heating (C-01).

**Standard practice.** Report the power range and uncertainty.

**Strongest reading.** Cannot be judged.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 3
- **Would settle it:** Section SVII with the power range used.
- **Summary:** Data are only in the supplement; the check would not address current heating.

### C-04: Signal is electric-field-induced nonlinear magnetization

**Claim (verbatim).** "we report the observation of electric-field-induced nonlinear magnetization in the nonmagnetic semimetal WTe2" (Abstract; p. 3 and p. 5)

**Internal evidence.** A quadratic 2ω rotation (B-03), absent at ω (B-02) and in graphene (C-01). No measurement identifies it as magnetization: no polarization-angle dependence, ellipticity, spatial map or sign test is reported.

**Literature.** Current-induced Kerr studies exclude birefringence by varying the probe polarization [C-004, C-005] and separate reflectivity changes from Joule heating, which appear at 2ω [C-006]. With only mirror Ma, a linear out-of-plane magnetization for a-axis current is allowed and has been reported for few-layer WTe2 through a ferromagnetic probe [C-003] and inferred from transport [C-001]; Fig. 3c shows none. The magnitudes in those devices need not match, but the paper does not discuss why the linear term is below 10 nrad while a quadratic one, needing Ma broken (A-08), is 0.39 µrad.

**Alternatives.** Joule heating modulating WTe2's anisotropic reflectivity (C-01); quadratic electro-optic anisotropy (C-02). Neither is excluded. Both give I² at 2ω and nothing at ω, matching the data.

**Reply from the paper.** The signal follows σaa (Fig. 4c) and the nonlinear Hall signal (Fig. 4d). This does not separate heating: at fixed field the Joule power density is σaa E², so a thermal θ/E² would also grow with σaa, modulated by temperature-dependent thermal and optical coefficients.

**Standard practice.** Headline attribution of a new effect needs a signature that only magnetization has (P-10, P-11).

**Strongest reading.** A current-induced second-harmonic polarization rotation, quadratic in current and seen to 200 K. It may be magnetization; this has not been shown. The narrower statement is an observation of rotation, not of magnetization, so the headline claim does not stand in a narrower form of itself.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: p. 3; C-004; C-005; C-006; C-001; C-003
- **Would settle it:** 2ω rotation and ellipticity against incident polarization angle, with 2ω ΔR/R measured simultaneously on the same spot; a magnetization signal is nearly independent of the angle.
- **Summary:** A 2ω rotation is shown; thermal and electro-optic anisotropy channels are not excluded.

## Group C summary

- Verdicts: 0 Supported, 0 Partially Supported, 3 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-04
- Registry changes made in this phase: none
