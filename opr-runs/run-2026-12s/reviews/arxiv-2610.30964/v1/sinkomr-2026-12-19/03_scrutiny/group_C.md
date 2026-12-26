# Group C: Closed-aperture Z-scan and nonlinear refraction

### C-01: Symmetric closed-aperture traces

**Check.** Fig. 3a shows antisymmetric peak–valley profiles at 18, 36, 54 GW/cm², valley–peak at 100 and 125, and a nearly flat trace at 90. The fits (black lines) follow the shapes, with visible deviation in the tails for 18 and 36 GW/cm², and the separations of extremum to extremum are about 5 mm throughout (Z0 ≈ 3 mm, 1.7 Z0 = 5.1 mm).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** the closed-aperture traces in Fig. 3a are close to antisymmetric; tails of the low-intensity fits deviate a little.

### C-02: "Rules out any significant thermal contribution"

**Claim (verbatim).** "The absence of such asymmetry in our measurements, therefore, rules out any significant thermal contribution." (p. 9)

**Internal evidence.** The argument has two parts: the traces are symmetric (Fig. 3a), and "the peak-to-valley difference (ΔZp−v) was 4.9, which is well below the thermal lensing regime of 5.1 (= 1.7 × Z0)" (p. 9). Units are not given, 4.9 mm against 5.1 mm is a 4% difference, and 1.7 Z0 is the separation expected for a local Kerr-type response; so the numbers show agreement with a fast local response, not a margin against a thermal one.

**Alternatives.** The experiment uses a 100 kHz train of 370 fs pulses (10 µs apart) focused to w0 ≈ 31 µm. My estimates, with assumptions: pulse energy about 0.1 to 0.7 µJ for I0 = 18 to 125 GW/cm² (from I0 = 2E/(π w0² τ) with w0 = 31 µm and a Gaussian beam; the paper gives no energy), that is an average power of about 10 to 70 mW; the thermal relaxation time w0²/4D is 0.3 to 2.4 ms for D = (1 to 8) × 10⁻³ cm²/s (assumed typical values for a perovskite film and fused silica; not taken from a source). That is 30 to 240 times the pulse spacing, so heat accumulates. A cumulative thermal lens builds over many pulses, and in a scan at one stage speed it need not produce an asymmetric trace. In addition, free carriers with the lifetimes reported in D-02 (tens to hundreds of ps) give a non-instantaneous but still symmetric response. Finally, C-05 below shows that n2 is not constant with intensity, which a pure local Kerr effect would give. The paper reports no repetition-rate, chopper or single-shot test.

**Literature.** [40] and [41] are the cited sources for the criterion; neither was opened (C-010 unverified). The paper's own SI describes the CA model as valid for small phase shifts only.

**Standard practice.** Repeat the closed-aperture scan at the highest intensities with a reduced repetition rate (P-26).

**Strongest reading.** The closed-aperture traces show no strongly asymmetric distortion, and their peak–valley separation matches that of a local third-order response. A cumulative thermal contribution is not excluded.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a; p. 9; SI Methods (100 kHz); C-010 (unverified)
- **Would settle it:** closed-aperture scans of the same spot at the highest intensities at a reduced repetition rate (for example 1 kHz) and with a bare substrate, showing the same n2.
- **Summary:** symmetry and ΔZp−v ≈ 1.7 Z0 show a fast local response, but a 100 kHz cumulative thermal contribution is not excluded.

### C-03: Sign change of n2

**Claim (verbatim).** "our (BA)2 PbI4 films show negative n2 or self-defocusing type of nonlinear refraction for intensities I0 < IP . For I0 > IP , we observe a transition of n2 to positive values" (p. 9–10)

**Internal evidence.** In Fig. 3a the 18 to 54 GW/cm² traces are peak-then-valley (as Z increases), the 100 and 125 GW/cm² traces valley-then-peak, and the 90 GW/cm² trace is flat on the scale shown. Fig. 3b (300 dpi crop) gives n2 values of about −6.0 ± 0.5, −4.4, −3.3, −1.5, −0.5 (in the axis's units) for 18, 36, 54, 72, 81 GW/cm², +0.05 at 90, and +0.4, +1.1, +1.9, +2.6 for 95, 100, 108, 125 GW/cm² (each ±0.1, apart from the first). The sign of a Z-scan trace is decided by its shape, which does not depend on the units problem noted in C-08.

**Alternatives.** The closed-aperture trace is divided by the open-aperture trace (SI S6), which is strictly valid for weak absorption; here the open-aperture signal swings between a maximum and a minimum. Thermal and free-carrier lensing give negative signs, so a negative sign at low intensity is not diagnostic; a positive one at high intensity needs a positive contribution (C-07).

**Standard practice.** A bare-substrate and reference scan, a repeated scan, and a stated aperture transmittance S (P-24; none shown).

**Strongest reading.** The sign of the closed-aperture response is negative below about 90 GW/cm² and positive above, in single scans.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** the sign of the closed-aperture trace reverses at about 90 GW/cm² in Fig. 3a–b; single scans, no controls.

### C-04: n2 varies linearly with intensity

**Check.** The red line in Fig. 3b passes through the data from −6.0 at 18 GW/cm² to about +3 at 125 GW/cm²; the points lie within about 0.3 axis units of the line except 125 GW/cm² (about 0.4 below) and 108 GW/cm² (about 0.3 above). The fit is not described and has no stated parameters. The statement describes the plot.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** the extracted n2 lies close to a straight line in I0 in Fig. 3b.

### C-05: Linear n2 "confirms the electronic origin"

**Claim (verbatim).** "The observed linear scaling of n2 , therefore, further confirms the electronic origin of the measured nonlinearity." (p. 11)

**Internal evidence.** The paper's own definition (SI Eq. 16): Δφ0 = 2π n2 I0 L_eff/λ, with n2 a coefficient and Δn = n2 I. For a third-order (Kerr-type) response n2 is independent of I. Fig. 3b shows n2 proportional to (I0 − 90 GW/cm²) from 18 to 125 GW/cm², so Δn = n2 I0 varies as I0 × (I0 − 90): a first- and second-order combination in I0, which is by the paper's definition not a pure third-order process. The text says that the linear dependence is "a characteristic signature of a third-order electronic nonlinear process" while a thermal response would be "quadratic or higher" (p. 11). Δn here is itself quadratic in I0. The statement also cites "a linear dependence ... in the transient absorption signal" (D-03), which concerns a different quantity.

**Alternatives.** A sum of a negative third-order and a positive fifth-order term (or a carrier-density-dependent term, N ∝ I0² from 2PA) gives exactly this behaviour, and so does a thermal term; none is excluded.

**Strongest reading.** n2 extracted at fixed I0 depends linearly on I0; the dependence points to contributions of higher order in I, not to a pure χ(3) process.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b; SI Eq. 16, S6
- **Would settle it:** a Z-scan at several I0 on one spot, fitted to Δn = n2 I + n4 I², showing which terms are needed and whether n2 is constant at fixed pulse parameters.
- **Summary:** by the paper's own definition a constant n2 is the Kerr signature; a linearly varying n2 shows a higher-order contribution.

### C-06: Exciton bleaching and negative n2

**Claim (verbatim).** "the excitonic bleaching produces the observed negative nonlinear refractive index (self-defocusing) in the low-intensity regime" (p. 10)

**Internal evidence.** The argument is a Kramers–Kronig statement: bleaching of the exciton resonance changes the refractive index at photon energies below it. The sign is consistent with a negative Δn at 1.2 eV, which is well below the 2.4 eV resonance. No measurement tests this (a probe at several wavelengths, or the transient reflectivity).

**Literature.** [14] and Boyd [42] are cited. [14] abstract-only (C-001). Price et al. [C-009] show that carrier-induced index changes matter near the gap of a 3D perovskite; not 2D, not at 1030 nm.

**Alternatives.** A thermal lens and a free-carrier (Drude) term give negative signs too, so the sign does not distinguish them.

**Strongest reading.** The negative sign is consistent with exciton bleaching, but is also consistent with thermal and free-carrier contributions.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 10; C-009
- **Would settle it:** a pump-probe measurement of the transient index change at a sub-gap probe wavelength.
- **Summary:** the sign agrees with exciton bleaching, as it would with thermal or free-carrier effects.

### C-07: Many-body effects reverse the sign of n2

**Claim (verbatim).** "The combined effects of exciton bleaching, Coulomb screening, bandgap renormalization, and free-carrier refraction alter the dispersive response sufficiently to reverse the sign" (p. 10–11)

**Internal evidence.** Asserted. There is no calculation of the dielectric function, no density, no spectrum of the exciton line at the intensities where the sign changes (the only spectra are in SI Fig. S4a, for the TA experiment), and no estimate of the size of each term. Fig. 3b is a single straight line through zero with no feature at 90 GW/cm². The terms listed have different signs at 1.2 eV (bleaching and free-carrier refraction negative; a red-shifting gap positive); the argument needs the positive term to win, which is not shown.

**Literature.** [43] (Haug and Schmitt-Rink, record matches, not opened) and [44] (Price et al., read; ref_44): the latter shows that refractive index changes accompany absorption changes near the gap of MAPbI3, not a sign reversal of n2 at 1030 nm.

**Alternatives.** A sign change at a given intensity of any effective n2 that is the sum of a negative lower-order and a positive higher-order term (C-05) needs no phase transition. Heating, damage and a changed film are not excluded.

**Strongest reading.** A sum of effects of both signs could produce the observed zero crossing; the data show the crossing but not which effects produce it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b; p. 10–11; C-009
- **Would settle it:** the transient index change at the sign-change intensity, from a time-resolved interferometric or transient-reflectivity measurement, together with the carrier density.
- **Summary:** the many-body mechanism for the sign reversal is asserted; nothing quantifies the terms or excludes a higher-order or thermal term.

### C-08: Values of n2

**Claim (verbatim).** "Variation of the nonlinear optical refractive index (n2 ) at 1030 nm with the on-axis pump intensity (I0 )." (Fig. 3 caption, p. 16)

**Internal evidence.** The vertical axis of Fig. 3b is labelled "n2 × 10⁻¹ (cm²/GW)" with ticks from −6 to +4. Read as n2 = (axis value) × 10⁻¹ cm²/GW this is −0.6 cm²/GW at 18 GW/cm² and +0.26 at 125 GW/cm². With L = 0.18 µm and λ = 1.03 µm (SI Eq. 16: Δφ0 = 2π n2 I0 L/λ) that is Δφ0 = −12 rad at 18 GW/cm², −20 rad at 54 and +36 rad at 125, with Δn = n2 I0 = −11, −18 and +33. Both are physically impossible for a refractive index change, and far outside the small-phase condition that SI Eq. 16 itself requires. The traces in Fig. 3a (no y scale) are simple peak–valley curves, not the multiring shapes a 12 rad phase shift would give. Either the axis unit is not as labelled or the values were extracted outside the model's validity. The text never states n2 in numbers.

**Strongest reading.** The sign and relative variation of n2 are shown; the absolute values cannot be used as printed.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Fig. 3b; SI Eq. 16, S6
- **Would settle it:** give n2 and the measured peak–valley transmittance difference ΔTp−v with the aperture transmittance, from which Δφ0 can be recomputed.
- **Summary:** n2 values, read as labelled, imply a phase shift of 12–36 rad, outside the validity of the formula used; the unit labelling is ambiguous.

## Group C summary

- Verdicts: 3 Supported, 3 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03 (E-03, E-05), C-07 (E-05)
- Registry changes made in this phase: none
