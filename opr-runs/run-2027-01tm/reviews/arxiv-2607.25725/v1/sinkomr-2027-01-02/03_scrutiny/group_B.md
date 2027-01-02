# 03 Scrutiny, group B

### B-01: grain structure and (111) texture

**Check.** Peak heights in Fig. 2(d) give I(003)/I(012) ≈ 2.6/7.7 = 0.34, against 6% for the powder database entry tabulated in Makushko et al. [C-001]. 012 is still the strongest peak, so the texture is partial; the grain-size range rests on SEM/EBSD not fully shown (EBSD indexation 21%).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(d); C-001
- **Summary:** The 003/012 peak ratio is well above the powder value reported in ref [15], so some texture is present.

### B-02: conductivity increases with temperature

**Check.** Fig. 2(e): σ rises from ≈718 S/cm (270 K) to 825 S/cm (325 K), about 1.95 S/cm per K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2(e)
- **Summary:** Fig. 2(e) shows a linear rise from about 718 to 825 S/cm.

### B-03: electron and hole densities from two-band fit

**Claim (verbatim).** "At room temperature the electron density is one order of magnitude larger than the holes, reaching values of n = 10 20 cm −3" (p. 4)

**Internal evidence.** At B = 0 the paper's own two-band ρ_xx (p. 7) reduces to σ = q(nμ + pν). At 300 K, n = 9.8×10¹⁹ cm⁻³, μ = 217, p = n/13.1 = 7.5×10¹⁸ cm⁻³, ν = 600 cm²/Vs give σ = 1.602×10⁻¹⁹ × (9.8×10¹⁹×217 + 7.5×10¹⁸×600) = 4.1×10³ S/cm. Fig. 2(e) shows 776 S/cm. The ratio is 6.3 at 270 K and 4.9 at 325 K. Reading errors of a few per cent cannot close this.

The 12 T data were taken on a film on Si/SiO2 (p. 7); if Fig. 2(e) is the polyimide film, then n and μ describe a different film from the device and would have to differ five-fold in σ.

**Literature.** The same group's 100 nm film on Si/SiO2, same sputtering recipe, has R_sheet ≈ 140 Ω per square at 300 K, that is about 710 S/cm, with a single-carrier n = 2×10²⁰ cm⁻³ [C-001]. [48] was not opened.

**Alternatives.** A misplotted axis or unit, a fit not constrained to the zero-field resistivity, or different films. A Si/SiO2 film at 4100 S/cm would be unlike every other film reported (device about 850, sapphire series 830-950, [C-001] about 710).

**Standard practice.** Two-carrier fits are constrained by, or checked against, the measured ρ_xx(0) (P-14); with μB ≤ 0.72 at 12 T the parameters are also strongly correlated.

**Strongest reading.** Electrons dominate the Hall signal; the numerical densities and mobilities are not established.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2(e-g), p. 7 two-band formulae; C-001
- **Would settle it:** Raw ρ_xx(B), ρ_xy(B) with the fit and the zero-field σ of the same film.
- **Summary:** The fitted n, p, μ, ν give 4100 S/cm at 300 K, 5.3 times the 776 S/cm of Fig. 2(e).

### B-04: two consistent relaxation times near 11-12 fs

**Claim (verbatim).** "we can estimate a short electronic relaxation time τn ≃ 11 fs. A consistent electronic relaxation time of τ = 11.8 ± 1.4 fs was independently extracted" (p. 4)

**Internal evidence.** τ = μm*/e with μ = 200 cm²/Vs and m* = 0.1 me gives 11 fs (recomputed: 0.02×9.11×10⁻³²/1.60×10⁻¹⁹ = 1.1×10⁻¹⁴ s). For conductivity the masses average harmonically: with the paper's 0.2 me and two masses a hundred times smaller, m_c = 3/(5+500+500) ≈ 0.003 me and τ ≈ 0.3 fs. The mobility used also comes from the fit in B-03. The Drude fit (Fig. 2h) matches σ0 ≈ 945 S/cm, which fits a thick film (Fig. 2j, 160 nm: 947 S/cm), not the 100 nm device.

**Literature.** [49], [50] not opened.

**Alternatives.** The agreement can be a consequence of the chosen mass.

**Standard practice.** State the mass averaging (P-9).

**Strongest reading.** The THz fit gives τ ≈ 12 fs for the film measured.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4, Fig. 2(h)
- **Would settle it:** A justified conductivity mass, and THz data on the 100 nm device film.
- **Summary:** The transport estimate depends on an assumed 0.1 me mass; the optical value stands on its own.

### B-05: τ independent of thickness

**Claim (verbatim).** "demonstrate that the relaxation time is essentially independent of the film thickness [Fig. 2(i)]." (pp. 4-5)

**Internal evidence.** Fig. 2(i): 15.6±4.7, 26.8±3.5, 11.4±2.2, 11.8±1.4 fs. The 40 nm to 160 nm difference is 15.0 ± 3.8 fs (quadrature), about 4 standard errors. p. 7 itself quotes 12...27 fs.

**Literature.** None needed.

**Alternatives.** Underestimated error bars or film-to-film variation.

**Standard practice.** P-2.

**Strongest reading.** τ is of order 10-30 fs with no monotonic thickness trend.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2(i)
- **Would settle it:** Replicate films per thickness.
- **Summary:** The 40 nm value, 26.8 ± 3.5 fs, is more than three combined error bars from the 80 and 160 nm values.

### B-06: surface conductance 1.81 per kilohm

**Claim (verbatim).** "we identify a substantial surface conductance Gsurf ≃ 1.81 kΩ−1 ." (p. 5)

**Internal evidence.** Read from Fig. 2(j): (20, 3.0), (40, 4.5), (80, 6.95), (160, 15.15 kΩ⁻¹). Least squares on the first three gives intercept 1.78 and slope 0.065 kΩ⁻¹/nm, reproducing the paper; on all four, intercept 0.88 and slope 0.087. The 160 nm point lies 27% above the plotted line and no exclusion reason is given. The four films also differ in τ (B-05).

**Literature.** None.

**Alternatives.** Thickness-dependent grain size, roughness, oxidation or film density produce a non-zero or negative intercept without surface states.

**Standard practice.** Fit range justified, uncertainty on the intercept, replicates (P-2, P-6, P-10).

**Strongest reading.** The three thinnest films are consistent with a parallel thickness-independent channel.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2(j)
- **Would settle it:** Several thicknesses below and above 80 nm with replicates, all included.
- **Summary:** The intercept depends on leaving out the 160 nm point; with all four points it halves.

### B-07: cooperative bulk and surface roles

**Claim (verbatim).** "This direct evidence highlights the crucial, cooperative role played by both bulk and surface electronic states in these thin films." (p. 5)

**Internal evidence.** Only Fig. 2(j), see B-06.

**Literature.** Surface states on Bi(111) are discussed in [C-001]; this claim does not depend on that.

**Alternatives.** As in B-06.

**Standard practice.** P-5.

**Strongest reading.** A thickness-independent conductance may be present.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** B-06
- **Basis:** paper: Fig. 2(j)
- **Would settle it:** As B-06, plus surface modification (capping, gating).
- **Summary:** The thickness extrapolation does not show a surface channel firmly, and says nothing about electronic surface states or cooperation.

## Group B summary

- Verdicts: 2 Supported, 1 Partially Supported, 2 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03, B-06
- Registry changes made in this phase: none
