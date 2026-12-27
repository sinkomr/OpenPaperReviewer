# Group E: Spectral model, thermal terms and separation of contributions

### E-01: Separation of electronic, thermal and photonic contributions

**Claim (verbatim).** "we are able to separate the electronic, thermal, and photonic contributions to the transient optical response." (Conclusions, p.9; abstract; Sec. III D)

**Internal evidence.** The photonic part is computed explicitly: Δε_r(z, λ, t) enters a TMM calculation that yields ΔR/R, ΔT/T and ΔAbs (Fig. 5e,f; S2–S7), and the interference structure of the data is reproduced for the 233 nm film at 1, 10, 100, 1000 and 2000 ps. Electronic and thermal parts are separated by their assumed time envelopes: Drude–Smith ∝ N, band filling decaying with ΔT_p,norm, band-gap shift ∝ ΔT_p. Fig. 5a,b show the decomposition. What is not shown: (i) uniqueness. With E_F = 2.8 eV and T = 295 K, the Fermi factor in Eq. (7) is 1 across the probe range (the smallest ħω − E_F ≈ −0.4 eV gives exp(−15.7) ≈ 10⁻⁷), so Δε₂,BF = −C_BF ΔT_norm N ε₂ is a scaled copy of ε₂, and Δε₂,BG is a shift of ε₂ with similar blue-edge weighting and opposite sign; their amplitudes (C_BF, dE_g/dT) are tuned to the data together with C_S and N, with no covariance, no alternative decomposition and no fit statistic. (ii) Fit quality for the 355 nm film is lower (E-02). (iii) The thermal term includes only a rigid shift of E_g and E₀; changes of E_u or of lattice-expansion origin are not included.

**Literature.** Separation of electronic and thermal parts by probe choice and the role of localization were reported in 1988 (C-010).

**Alternatives.** Different splits of the same spectra between band-filling, band-gap shift, C_S and N; the paper does not test any.

**Standard practice.** Show that removing or freeing a term degrades the fit and report parameter covariance (P-6, P-8, P-11, P-21).

**Strongest reading.** The model partitions the response into three parts by construction, reproduces the main spectral and temporal features of the 233 nm film, and treats the photonic part exactly. The magnitude of each part, in particular the electronic–thermal split at early and intermediate times, has not been independently validated.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. (7), (8), Fig. 5a,b,e,f; SM III.A p.3, S6; C-010
- **Would settle it:** Fits with each term removed or freed, with residuals and parameter covariance, for both films and all fluences.
- **Summary:** A model-defined split that fits the 233 nm film; uniqueness, term amplitudes and the 355 nm fit are not tested.

### E-02: Model reproduces spectra "without additional adjustment"

**Claim (verbatim).** "our functional form for ∆εr reproduces the experimentally measured ∆R/R, ∆T /T , and ∆Abs as the dominant terms evolve from early (Fig. 5(e)) to late times (Fig. 5(f)) without additional adjustment." (Sec. III E, p.8)

**Internal evidence.** SM Figs. S3, S6 hold parameters fixed over delay times, so the statement is true as to no per-delay adjustment. The parameters themselves were tuned: C_BF at each film's fluence (p.8), dE_g/dT at late times (p.8), B and C. Agreement is good for the 233 nm film at 1 ps and moderate at 2000 ps (Fig. 5f: peak 0.44 vs 0.34×10⁻² at 610 nm, +29% ± 10%; model features sharper than data); for the 355 nm film (Fig. S6, 300 dpi crop) the model exceeds the data by ≈ 30% at 845 nm, ≈ 50–100% at 675 nm and ≈ 50% in the 825 nm dip, with slightly shifted peak positions. Allowing the N scale ±10% and dE_g/dT ±1×10⁻⁴ per delay (S4, S7) is a further sign of residual misfit. No residual map or fit statistic is given for any fit (P-21, P-23).

**Alternatives.** Parameter tuning at one fluence per film cannot show transferability across fluence.

**Strongest reading.** For the 233 nm film, one set of parameters reproduces the main spectral features from 1 to 2000 ps to about 30%; for the 355 nm film the agreement is poorer.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5e,f; SM Figs. S3, S6
- **Would settle it:** Residuals and a goodness-of-fit measure for both films at all delays.
- **Summary:** Good for 233 nm, 30–100% amplitude errors for 355 nm; some parameters were tuned and no fit statistics are given.

### E-03: Band-filling approximation "verified"

**Check.** The approximation (constant E_F and 295 K, amplitude scaled by ΔT_norm) is described on p.8 and SM III.A, but no comparison with a temperature-dependent evaluation is shown. With E_F = 2.8 eV the Fermi factor is already 1 at all probe energies (E-01), so the approximation changes nothing spectrally by construction; whether the neglected time dependence of the band-filling shape matters is not tested.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Would settle it:** One delay time evaluated with a temperature-dependent E_F and Fermi factor, compared with the approximate form.
- **Summary:** "We verified" is asserted; no comparison is shown.

### E-04: dE_g/dT = −(8 ± 1)×10⁻⁴ eV K⁻¹

**Claim (verbatim).** "We determine the bandgap temperature coefficient dEg /dT = −(8 ± 1) × 10−4 eV K−1 by adjusting the magnitude of ∆EBG such that the contributions from ∆εBG are appropriate to reproduce the transient optical spectra at late times for several values of Tp . Our result is consistent with previous findings on the temperature dependence of the optical absorption edge of a-Si [36]." (Sec. III D, p.8)

**Internal evidence.** The coefficient multiplies ΔT_p (Eq. 8); at late times T_p ≈ T_l (Fig. 6a), so it acts as dE_g/dT_l, but its value scales inversely with the temperature rise, which rests on C_l = 1.87×10⁶ J m⁻³ K⁻¹, on the absorbed energy (fluence scale, Q-1) and on the "isolated" substrate boundary (SM p.3). A late-time ΔT of 1 K is consistent with absorbed energy/C_l (2.96×10⁶ J m⁻³ at the surface / 1.87×10⁶ = 1.6 K before conduction). The "±1" has no stated derivation. The 355 nm film is fitted with the same coefficient. Only a rigid E_g, E₀ shift is used as the thermo-optic mechanism.

**Literature.** Park & Han report band-gap decreases of 4–8×10⁻⁴ eV K⁻¹ for a-Si:H (C-006); the paper's value is at the top of that range. Scholz et al. report heat transfer to the glass substrate for a 25 nm film beyond 10 ps (C-002).

**Alternatives.** If the film loses heat to the fused silica over 2 ns, the true ΔT is below the model's and |dE_g/dT| above −8×10⁻⁴ (sensitivity: if heat loss halves ΔT at 2 ns, the coefficient doubles; the interfacial conductance is not given and the size of the loss is an assumption).

**Strongest reading.** The model reproduces late-time spectra with a rigid band-edge shift of about −8×10⁻⁴ eV per kelvin of effective temperature rise, at the top of the 4–8×10⁻⁴ range reported earlier.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.8, Fig. 6a, SM p.3; C-006; C-002
- **Would settle it:** Fits with a substrate boundary conductance as a parameter and an uncertainty combining C_l, fluence and boundary choices.
- **Summary:** The value lies at the top of the reported 4–8×10⁻⁴ range; its ±1 is not derived and depends on the temperature scale.

### E-05: Thermal term concentrated near the surface

**Check.** α = k_l/C_l = 1.6/1.87×10⁶ = 8.6×10⁻⁷ m² s⁻¹, so √(4αt) = 83 nm at 2 ns (recomputed) and the film heated within the first ≈ 60–100 nm remains concentrated there; Fig. 5d shows the late-time Δε₂ elevated within the first ≈ 100 nm. Consistent within the model (isolated boundaries).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Heat diffusion over 2 ns (≈ 80 nm) is shorter than the film, so the thermal term stays near the surface.

### E-06: Lattice heating dominates after 100 ps

**Check.** Fig. 6a shows ΔT_l reaching ≈ 1 K at ≈ 100 ps where it merges with ΔT_p and ΔT_e; Fig. 5b shows the band-gap term exceeding the free-carrier term at 2000 ps. "Dominates" holds in the sense that the thermal term dominates the model's late-time Δε₂; T_p and T_l are equal there.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** In the model all temperatures equal ≈ 1 K from 100 ps and the thermal term dominates Fig. 5b.

## Group E summary

- Verdicts: 2 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01 (F-07, G-02), E-02 (E-01, D-08)
- Registry changes made in this phase: none
