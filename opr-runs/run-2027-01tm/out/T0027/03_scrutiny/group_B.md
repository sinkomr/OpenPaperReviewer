# Phase 3: Group B, Zero-field transport and Hall analysis

### B-01: Residual resistivity ratio

**Check.** From Fig. 2c: 150/0.019 ≈ 8×10³ (ST) and 33/0.0127 ≈ 2.6×10³ (RO). The ratios stand for the samples; whether they belong to the film is B-06, and Fig. 3b implies a smaller RO ratio (C-08).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c
- **Summary:** Fig. 2c gives ratios of about 8e3 and 2.6e3 for the samples as normalised.

### B-02: Quadratic resistivity

**Claim (verbatim).** "The low-temperature resistivity follows a power-law dependence ρ(T) = ρ0 + Α·Tn with n = 2.08 below 50 K" (Results p. 6; Fig. 2c inset)

**Internal evidence.** The inset shows one data set with a fit, n = 2.08, no uncertainty, film not named. At 45 K the inset reads ≈0.4 µΩ·cm, while the main panel reads ≈1.05 (ST) and ≈0.22 (RO) µΩ·cm (±15%).

**Literature.** A T² term is also the known behaviour of dilute doped SrTiO3 (recalled; not used for the verdict).

**Alternatives.** Electron-electron scattering is one reading of n ≈ 2; the exponent alone does not identify the conducting layer.

**Standard practice.** Name the film, give A, ρ0 and the fit window (P-2, P-7).

**Strongest reading.** One of the measured resistivity curves is close to quadratic below 50 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c
- **Would settle it:** The fit of each film's Fig. 2c data with stated range and parameters.
- **Summary:** The inset curve matches neither main-panel curve at 45 K and the film is not named.

### B-03: Nonlinear Hall effect

**Check.** The evidence is entirely in Fig. S2, which was not supplied.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 6
- **Would settle it:** Fig. S2.
- **Summary:** The Hall data are in a supplement that was not available.

### B-04: RO density and mobility

**Claim (verbatim).** "At 2 K, the RO-CaNbO3 film exhibits a carrier density n3D ≈ 4.2 × 1021 cm-3 with a mobility  ≈ 22,800 cm²·V⁻¹·s⁻¹" (Results p. 6; Fig. 2d)

**Internal evidence.** Fig. 2d shows two RO electron channels at 2 K: n ≈ 4.6×10²¹ with µ ≈ 2.3×10⁴ and n ≈ 3.0×10²¹ with µ ≈ 4.3×10⁴ cm²/Vs (±15%). The text quotes one channel. Eq. (2) with both gives ρ = 1/(e Σnµ) = 1/[1.6×10⁻¹⁹ C × (1.06×10²⁶ + 1.29×10²⁶) cm⁻¹V⁻¹s⁻¹] ≈ 0.027 µΩ·cm, against 0.0127 µΩ·cm in Fig. 2c: a factor of about 2.

**Literature.** Two-carrier fitting as in Ref. [33] [C-010].

**Alternatives.** Strong fit degeneracy between two channels of the same sign, or a different sample for the Hall and ρ(T) data.

**Standard practice.** Eq. (2) is stated as a condition of the fit, so the parameters should reproduce ρ(0) (P-13).

**Strongest reading.** The fit indicates mobilities of order 10⁴ cm²/Vs in the sample.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c-d
- **Would settle it:** Fig. S2 data with fitted curves, and the ρ(0) used for each temperature.
- **Summary:** The two plotted RO channels give a resistivity about twice the measured one, and the text omits the second channel.

### B-05: ST mobility

**Claim (verbatim).** "the ST-CaNbO3 film reaches an ultrahigh mobility of 138,000 cm² V⁻¹ s⁻¹ with a lower carrier density of n3D ≈ 2.6 × 1021 cm-3" (Abstract; Results p. 6-7; Fig. 2d)

**Internal evidence.** Fig. 2d shows an electron channel with µ ≈ 1.4×10⁵ cm²/Vs at 2 K. The plotted densities are ≈1.75×10²¹ (electrons) and ≈3.6×10²⁰ cm⁻³ (holes), not 2.6×10²¹. The 3D values assume all current is in 4 nm. The sheet resistance is then ρ/d = 1.9×10⁻¹⁰ Ω·m / 4×10⁻⁹ m ≈ 0.05 Ω per square. With n = 2.6×10²¹ cm⁻³, kF = (3π²n)^(1/3) = 4.3×10⁹ m⁻¹ and mean free path ħkFµ/e = (1.05×10⁻³⁴ × 4.3×10⁹ × 13.8)/1.6×10⁻¹⁹ ≈ 39 µm, about 10⁴ film thicknesses. (With the plotted electron density it is about 34 µm.) The text's density and mobility give ρ = 0.017 µΩ·cm, close to the measured 0.019; the plotted channels give 0.025.

**Literature.** Herranz et al. found three-dimensional, high-mobility conduction from oxygen vacancies in SrTiO3 after growth below 10⁻⁵ mbar; their sample grown at 10⁻⁶ mbar and 750 °C had µ ≈ 1.8×10⁴ cm²/Vs and sheet resistance ~10⁻² Ω at 4 K [C-001]. The present 4×10⁻⁶ Torr (5×10⁻⁶ mbar) is in that range, at a pressure five times higher and a lower temperature than that sample.

**Alternatives.** (a) Conduction in reduced SrTiO3: not excluded. (b) An interface gas: mentioned on p. 7 and not excluded. (c) Intrinsic film carriers: requires nearly specular surfaces over ~10⁴ thicknesses.

**Standard practice.** Substrate-only anneal under growth conditions, thickness dependence of the sheet conductance, re-oxidation or film removal (P-10). None is reported.

**Strongest reading.** The CaNbO3/SrTiO3 sample carries a high-mobility channel; the layer it lives in is not identified.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** B-06
- **Basis:** paper: Fig. 2c-d; paper: Methods p. 13; C-001
- **Would settle it:** A SrTiO3 substrate processed through the same growth cycle (with and without an insulating capping film), or post-growth re-oxidation or substrate-side measurements.
- **Summary:** The fit value is plotted, but it is a mobility of CaNbO3 only if the current flows in the 4 nm film, which is not shown; the quoted density does not match the figure.

### B-06: Carriers intrinsic to CaNbO3

**Claim (verbatim).** "This three-dimensional Fermi-surface character in both ST- and RO- CaNbO3 supports the interpretation that the observed high-mobility transport and quantum oscillations predominantly originate from the intrinsic electronic states of CaNbO3 rather than from a quasi two-dimensional electron gas in SrTiO3" (Results p. 7)

**Internal evidence.** The argument excludes only a quasi-2D gas. Bulk-like conduction in the substrate is not discussed. For the 4 nm film the argument also works against the film: the pocket for F = 4.41 T has kF = 0.0116 Å⁻¹ (spherical), while size quantization in d = 40 Å has spacing π/d = 0.079 Å⁻¹, and an in-plane-field orbit has diameter 2ħkF/(eB) ≈ 152 nm·T/B, i.e. 35 nm at 4.4 T. Such a 3D pocket cannot exist and orbit in a 4 nm layer. This assumes a roughly isotropic pocket.

**Literature.** SrTiO3 reduced during low-pressure oxide growth gives 3D SdH oscillations independent of field orientation, F ≈ 11 T, from a layer hundreds of µm thick [C-001]; dilute SrTiO3 has F = 18 T at n = 4.6×10¹⁷ cm⁻³ [C-002]. Ok et al. reported an insulating homoepitaxial SrTiO3 control at similar conditions for their SrNbO3 study and argued for intrinsic film transport [C-004]; that is counter-evidence from a related system, not a control for these samples.

**Alternatives.** Oxygen-vacancy conduction in SrTiO3 explains 3D character, high mobility, the low frequencies and the in-plane oscillations of the 4 nm sample. A rough estimate (speculation; substrate thickness 0.5 mm assumed) spreading the Hall sheet densities over the substrate gives about 1.5-2×10¹⁶ (ST) and 3-6×10¹⁷ cm⁻³ (RO), within a factor of about 4 of the SdH densities. Against it: the fitted ST mobility is several times that of the sample in [C-001]; a hole channel in the ST fit is not what a singly doped SrTiO3 conduction band would give (recalled); the reported m* ≈ 0.7-0.76 m0 is lighter than the 1.8 m0 of dilute SrTiO3 [C-002], but the ST value is unconstrained (C-03) and the RO temperature fits are not available.

**Standard practice.** P-3, P-4, P-10: no control.

**Strongest reading.** The carriers are not shown to be a strictly 2D gas.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Results p. 7; paper: Fig. 3a; C-001
- **Would settle it:** The substrate control of B-05; frequency against angle compared with both the CaNbO3 DFT surface and SrTiO3; effective mass of both films from temperature dependence.
- **Summary:** Three-dimensionality does not separate the film from oxygen-deficient bulk SrTiO3, which is three-dimensional.

### B-07: Dirac origin of the mobility

**Claim (verbatim).** "The substantially enhanced mobility in the strained phase suggests reduced carrier scattering arising from symmetry-derived Dirac electronic states near the Fermi level." (Results p. 7)

**Internal evidence.** ST differs from RO in thickness (4 vs 40 nm), strain, structure and carrier signs; its ρ0 is higher (0.019 vs 0.0127 µΩ·cm). Only one of its fitted channels is more mobile.

**Literature.** High mobility alone is not specific to Dirac states; SrTiO3 reaches it [C-001].

**Alternatives.** Different substrate reduction (deposition time differs about tenfold with thickness), interface charge transfer, or fit degeneracy.

**Standard practice.** A thickness series at fixed growth exposure (P-10).

**Strongest reading.** One fitted mobility is larger in the 4 nm sample.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-05, B-06
- **Basis:** paper: Fig. 2c-d
- **Would settle it:** A thickness series with constant substrate exposure, and a symmorphic reference film.
- **Summary:** Two films differing in thickness, strain and density cannot isolate a Dirac origin, and the strained film has the larger resistivity.

### B-08: Mobility comparison

**Check.** The comparison is in Fig. S3, not supplied.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 7
- **Would settle it:** Fig. S3.
- **Summary:** The comparison figure was not available.

## Group B summary

- Verdicts: 1 Supported, 2 Partially Supported, 3 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: B-05, B-06
- Registry changes made in this phase: none
