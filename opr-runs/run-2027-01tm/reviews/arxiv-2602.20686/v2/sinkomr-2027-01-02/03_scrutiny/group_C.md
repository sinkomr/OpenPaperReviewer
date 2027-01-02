# Group C: Coherent-phonon model

### C-01: Sound velocity

**Claim (verbatim).** "Using the density 𝜌=7440 kg/m3, Young's modulus 𝐸~ 139 GPa, and Poisson's ratio 𝜈𝑝 =0.129 for Mn3Sn44, we estimated 𝑣" (p. 6)

**Internal evidence.** sqrt(139e9 × 0.871 / (7440 × 0.8377)) = 4408 m/s, matching 4.4 nm/ps.

**Literature.** The arXiv copy of [44] [C-007] has no supplement. Its main text quotes about 63 GPa for Young's modulus along [0001]; [C-001] quotes 121 GPa in plane. The source of 139 GPa and 0.129 could not be checked.

**Strongest reading.** The velocity follows from the stated inputs.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6; C-007; C-001
- **Would settle it:** State where E and ν come from and what polycrystalline average they are.
- **Summary:** Arithmetic gives 4.41 nm/ps; E and ν were not found in the accessible copy of [44].

### C-02: Standing-wave agreement

**Claim (verbatim).** "The solid curve in Fig. 2(d) shows the calculated 𝑓sw for the fundamental (𝑁 = 1 ) mode, which is in good quantitative agreement with the experiment." (p. 6; Fig. 2d)

**Internal evidence.** With v = 4.408 nm/ps, v/2d gives 147, 110, 88, 73, 55 GHz at 15–40 nm. Experiment (Fig. 2d) is 116, 92, 70, 58, 51 GHz, lower by 21, 16, 20, 21, 8%. The plotted curve (the green dashed line) reads 123, 95, 78, 67, 51 GHz, which is v/[2(d+3 nm)] = 122, 96, 79, 67, 51 GHz. The interface in Fig. 3c,d is also near 28 nm for the '25 nm' film, and the Fig. 3b period of 12.7 ps equals 2×28/4.41. The text nowhere says that 3 nm was added; 3 nm is the AlOx cap thickness of S1. The text also calls the curve solid; it is dashed.

**Alternatives.** A lower sound velocity (about 3.6 nm/ps) with the nominal thickness would also fit the 15–30 nm points. S1 does give a 3 nm AlOx cap, which the authors could say belongs to the vibrating stack. The text does not say it was included, and a stiffer cap would add less than 3 nm of Mn3Sn-equivalent path (about 1.5 nm at an assumed 9 nm/ps), leaving the curve about 12–21% high at 15–30 nm.

**Standard practice.** P-8: the inputs of a calculated curve should be stated. P-3: film thickness calibration is not described.

**Strongest reading.** The oscillation is a fundamental thickness mode with v/2d_eff, where d_eff or v is uncertain at the 10–20% level.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2d; Fig. 3b–d; p. 6; S1
- **Would settle it:** State the thickness and layer properties used, with measured film thicknesses.
- **Summary:** Plotted curve equals v/[2(d+3 nm)]; with the stated v/2d it misses by up to 21%.

### C-03: Quasi-free-free standing wave

**Check.** Taking fused silica values (recalled: ρ 2200 kg/m³, v 5.9 km/s; Z = 13 MRayl) against Z = 7440 × 4408 = 33 MRayl gives an amplitude reflection of 0.43 and no sign change of the free-like condition.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A softer substrate gives a partly reflecting, free-like boundary.

### C-04: Expansion coefficient used

**Claim (verbatim).** "where 𝜂 =10−3 Pa⋅ s (see details in Supplementary Material S4), 𝛽 =3.8×10−5 K−1 45, 𝐾=62×109 Pa44, and 𝑢(𝑧, 𝑡) denote the effective viscosity coefficient, linear expansion coefficient, bulk modulus" (p. 7; Eq. (3))

**Internal evidence.** Eq. (3) has source −(βK/ρ)∂ΔT/∂z. Thermoelastic stress is K·α_V·ΔT = 3Kα_L·ΔT, so β must be volumetric. The text calls it linear.

**Literature.** Thermal expansion of single crystals in [C-002], which replots the data of Song et al. (ref [45], not accessible), rises by about 1500 ppm from 200 to 300 K (α_L ≈ 1.5e-5 K⁻¹); the source's own crystal gives about 1.3e-5 in plane and 1.6e-5 along c (read from Fig. 1c, ±0.2e-5). So α_V ≈ 4.2–4.7e-5 K⁻¹.

**Alternatives.** (a) 3.8e-5 is meant as a volumetric value and is about 10–25% low: strain is low and the coefficient high by about 1.1–1.25. (b) It really is linear and was entered without the factor 3: strain is low by 3α_L/β ≈ 1.1–1.25 with the measured α_L. (c) Had α_L = 3.8e-5 been correct, the factor would be 3. Readings (a) and (b) give the same number with measured α.

**Standard practice.** P-12.

**Strongest reading.** The number used is within a factor of about 1.1–1.25 of the volumetric coefficient that the equation requires, but it is not the linear expansion coefficient of Mn3Sn.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 7, Eq. (3); C-002
- **Would settle it:** State which coefficient is used, quote it from the source, and refit with α_V from measurement.
- **Summary:** Measured linear coefficient is about 1.3–1.6e-5 K⁻¹, not 3.8e-5; Eq. (3) as written needs the volumetric value.

### C-05: Insensitivity to viscosity

**Check.** Fig. S3 traces 0.1, 1 and 10 mPa s, a wider range than the text states; the first peak changes by under 10%.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. S3 shows small changes even up to 1e-2 Pa s.

### C-06: Odd higher modes

**Check.** Fig. 3b is a damped triangle wave; for two free-like faces the thickness change couples only to odd modes.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** A triangular thickness waveform contains odd harmonics.

### C-07: Cause of the sinusoidal shape

**Claim (verbatim).** "This behavior deviates from the case of perfect adhesion between film and substrate, where all modes decay at the same rate, and instead suggests the presence of frequency-dependent damping channels in the real scenario" (p. 8)

**Internal evidence.** The comparison is between calculated Δd/d (zigzag) and measured ΔT/T. ΔT/T weights the strain by position (Eq. (4)). The Fig. 4a curves, computed from the same strain with the stated boundary conditions, are already much rounder than Fig. 3b.

**Alternatives.** Optical weighting of the strain; thickness non-uniformity or roughness; finite pump absorption depth.

**Strongest reading.** The measured waveform is more sinusoidal than the calculated thickness change.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b; Fig. 4a; Eq. (4)
- **Would settle it:** Compare the harmonic content of measured and Eq. (4) waveforms for each film.
- **Summary:** ΔT/T is not Δd/d; the paper's own Eq. (4) fits are already rounded.

### C-08: Damping mainly into substrate

**Claim (verbatim).** "the relation 𝜏𝑑 ∝ 𝑑 indicates that energy transmission to the substrate is the dominant contribution to the damping" (p. 8)

**Internal evidence.** Boundary loss gives rate ∝ v/d; Voigt bulk damping of the fundamental gives rate ∝ f² ∝ 1/d². With reflection 0.43 the boundary rate at d_eff = 28 nm is about 0.066 THz, against 0.088 measured.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Rate ∝ 1/d fits boundary loss, not bulk viscosity (∝ 1/d²).

### C-09: Model reproduces data

**Claim (verbatim).** "Overall, the model quantitatively reproduces both the oscillation frequency and the damping rate of Δ𝑇osc /𝑇, providing a consistent description of CAP generation and dissipation in Mn3Sn thin films under sub-picosecond perturbations." (p. 8; summary)

**Internal evidence.** Fig. 2d: calculated frequency exceeds measured by up to about 15% (0.067 against 0.058 THz at 30 nm). The paper calls the damping agreement 'reasonable' and the overall one quantitative; the curves do follow both trends. Calculated damping is below measured by 4, 21, 15, 11 and 15% at 15–40 nm (0.093 against 0.118 THz at 20 nm is 27% if referred to the calculation). The calculation behaves as for d+3 nm (see C-02).

**Literature.** The generation model is standard [C-009].

**Alternatives.** With the nominal d the calculated frequencies would be 8–27% above the data.

**Standard practice.** P-5, P-8: the thickness entering the model must be stated.

**Strongest reading.** A thermoelastic standing-wave model reproduces the thickness trend of frequency and damping, and their values to within about 20% once an effective thickness d+3 nm is used.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2d; Fig. 3c
- **Would settle it:** Recompute with measured thicknesses and an explicit AlOx layer.
- **Summary:** Trends reproduced; values differ by up to about 16% in frequency and 21% in damping, even with an unstated 3 nm added.

### C-10: Peak strain 0.3%

**Claim (verbatim).** "The maximum strain, corresponding to the peak indicated by the arrow in Fig. 3(b), reaches up to 0.3% at the highest fluence." (p. 8)

**Internal evidence.** Δd/d peaks at 3.1e-3 and Fig. 3d shows about 0.35%. This includes the static thermal expansion (≈0.18%).

**Strongest reading.** Total strain of a few times 0.1%, scaling with the unstated absorptance and with β.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b, 3d; C-002
- **Would settle it:** State absorptance and heat-source profile and use the measured expansion coefficient.
- **Summary:** Order of magnitude holds; value depends on β and unstated absorption.

### C-11: Peak temperature above T_N

**Claim (verbatim).** "the sample temperature is calculated to be elevated from 300 to 468 K, exceeding 𝑇𝑁" (p. 8)

**Internal evidence.** Fig. S2 ends near 500 K from 295 K at 3 mJ/cm² (ΔT ≈ 205 K), against 468 K here (ΔT = 168 K). The absorptance behind either is not given.

**Strongest reading.** At the highest fluence the film is heated by roughly 150–200 K, to near or above T_N.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 8; Fig. S2; Fig. 3c
- **Would settle it:** State absorptance and reconcile the two calculations.
- **Summary:** Crossing T_N is plausible; S3 gives about 500 K and the heat source is not specified.

## Group C summary

- Verdicts: 4 Supported, 4 Partially Supported, 1 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-01, C-02, C-04, C-09, C-10
- Registry changes made in this phase: none
