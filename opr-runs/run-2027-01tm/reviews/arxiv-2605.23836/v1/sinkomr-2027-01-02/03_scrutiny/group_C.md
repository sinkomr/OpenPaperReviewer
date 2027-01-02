# Phase 3: Group C, Photon-energy dependence and van Hove singularity

### C-01: Weak k_z dependence of the FS

**Claim (verbatim).** "although the overall FS shape shows minimal variation with photon energy, consistent with the relatively small kz-dependence predicted by DFT calculations" (Sec. III.C, p. 4)

**Internal evidence.** Fig. 3a shows FS maps at three energies, one of them (21 eV) with the other polarization and a four-spot pattern; no radii are compared. Fig. 3b covers only k_z ≤ 0.15 Å⁻¹, 39% of Γ–A (π/c = 0.388 Å⁻¹ with c = 8.09 Å [C-001]). Fig. 1c shows closed pockets that shrink to nothing before A, which is a strong k_z dependence over the whole zone. The supplementary maps cited were not available.

**Literature.** No outside source bears on it beyond c.

**Alternatives.** Poor k_z resolution at low photon energy (short escape depth broadening) would also make maps at different energies look alike.

**Standard practice.** Give k_z per photon energy and radii with uncertainties (P-2, P-9).

**Strongest reading.** The calculated bands change little for |k_z| ≤ 0.15 Å⁻¹, and the measured contours keep a roughly similar size.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 1c, 3a,b
- **Would settle it:** A dense photon-energy scan with fitted k_F(k_z).
- **Summary:** Only part of the k_z range is shown; Fig. 1c pockets close along k_z.

### C-02: ARPES hints at the DFT vHS

**Claim (verbatim).** "ARPES measurements at different photon energies hint at the presence of a van Hove singularity predicted by DFT calculations." (Abstract)

**Internal evidence.** The support is Fig. 3a: three perspective blocks at 9 (p), 21 (s) and 32 eV (p), and an arrow drawn from the 32 eV block to the 9 eV block. No 2D cuts, EDCs, apex energies or k_z values are given. The 32 eV feature is broad, and the apex positions cannot be read reliably from the 3D rendering. A saddle point at Γ requires the band top to pass through a minimum in k_z at Γ; that needs several k_z points on both sides of an identified Γ.

**Literature.** The calculation (Fig. 3b,c) gives the saddle about 0.5 eV below E_F. The cited prediction [39] concerns ZrAs2 surface states, not EuAgAs [C-004].

**Alternatives.** (1) Different polarization at 21 eV selects different bands. (2) Matrix-element changes move the apparent maximum of broad overlapping bands. (3) Ordinary monotonic k_z dispersion without any saddle. Nothing in the paper excludes these.

**Standard practice.** Photon-energy scan, inner potential, k_z assignment (P-9). For scale: with work function 4.3 eV (assumed) and V0 = 10–20 eV (assumed), k_z = 0.512·√(hν − 4.3 + V0) Å⁻¹ folds (period 2π/c = 0.777 Å⁻¹, zone boundary ±0.388 Å⁻¹) as follows: 9 eV from −0.37 to +0.21 Å⁻¹; 21 eV from +0.32, through the zone boundary, to 0.00; 32 eV from +0.04, through the boundary, to −0.35. Each position moves by half to three quarters of a period over this V0 range, so without V0 the energies cannot be placed relative to Γ.

**Defence.** The abstract says only "hint", and Fig. 3a does show hole-like features that change with photon energy. That keeps a narrow statement alive (so the finding is not Critical) but does not test the saddle.

**Strongest reading.** DFT predicts a saddle point near Γ; the ARPES shows hole-like features that change with photon energy in a way not shown to contradict it. The data do not test the saddle.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a–c; C-004
- **Would settle it:** hν-dependent normal-emission scan (e.g. 9–40 eV, single polarization), V0 fit, and the apex energy versus k_z.
- **Summary:** The calculation has a saddle; three photon energies in mixed polarization without k_z values do not test it.

### C-03: Calculated saddle point at Γ

**Check.** Fig. 3b shows the Γ maximum rising from about −0.52 to −0.43 eV as k_z goes 0 → 0.15 Å⁻¹, and Fig. 3c the saddle shape. In three dimensions such a saddle leaves the density of states finite (it gives a square-root cusp), unlike the 2D logarithmic peak [C-010].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b,c; C-010
- **Summary:** The calculated surfaces have a saddle point at Γ about 0.5 eV below E_F.

### C-04: ARPES shows the same upward evolution

**Claim (verbatim).** "The ARPES spectra also exhibit a similar upward evolution of the hole like dispersion with changing photon energy" (Sec. III.C, p. 5; Fig. 3a)

**Internal evidence.** Fig. 3a does show photon-energy-dependent hole-like features, and the arrow suggests a rise from 32 to 9 eV. No apex values, uncertainties or EDCs are given, and 21 eV was taken with s light while 9 and 32 eV used p.

**Literature.** None applies.

**Alternatives.** Polarization and matrix-element effects; surface resonances.

**Standard practice.** Same polarization and a stated k_z for each energy (P-3, P-9).

**Strongest reading.** The apparent band edge differs between 32 and 9 eV. Whether it follows the calculated k_z dispersion is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a
- **Would settle it:** EDC or curvature plots at Γ for a series of photon energies in one polarization.
- **Summary:** A change with photon energy is visible, but no apex values or k_z mapping show that it matches the calculation.

### C-05: Consistency with a predicted vHS evolution

**Check.** Ref. [39] is a study of superconductivity and a surface van Hove singularity in the nodal-line semimetal ZrAs2 [C-004]. It contains no calculation or prediction for EuAgAs, so it cannot be the prediction the ARPES is said to agree with.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-004
- **Would settle it:** Cite the EuAgAs calculation of Fig. 3b,c instead.
- **Summary:** The cited paper is about ZrAs2, not EuAgAs.

### C-06: Three-dimensional bands

**Check.** Fig. 3a shows changes with photon energy and Fig. 3b,c calculated k_z dispersion, but no measured k_z dispersion is extracted, and C-01 reports minimal variation. The established narrower statement is that the calculated bands disperse along k_z and the spectra change with photon energy.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 3a–c
- **Would settle it:** A measured k_z map with fitted band positions.
- **Summary:** Three-dimensionality is shown by calculation, not by a measured k_z map.

### C-07: Higher-order vHS

**Claim (verbatim).** "reveal the presence of a higher order vHS arising from a saddle point like band topology near the Γ point." (Conclusion, p. 7; Sec. III.C)

**Internal evidence.** The conclusion says the photon-energy measurements reveal a higher-order vHS; Sec. III.C says 'the observed vHS'. The main text offers Fig. 3c, a rendered surface with a saddle. No curvature, Hessian, fit or density of states is given; the discussion is in supplementary material that was not supplied. The ARPES does not resolve the saddle at all (C-02).

**Literature.** A higher-order point is defined by a vanishing Hessian determinant and a power-law divergent DOS in 2D [C-008]; [40] identified one from a measured flat dispersion fitted by a quartic term [C-005]. In 3D, as here, an ordinary saddle gives no divergence [C-010].

**Alternatives.** An ordinary saddle with small but finite curvature looks the same in a rendered surface.

**Standard practice.** Quantify the three curvatures at Γ and show the DOS (P-11).

**Strongest reading.** The calculation shows a saddle-like band topology near Γ about 0.5 eV below E_F. Neither its higher-order character nor its observation is shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3c, Sec. III.C, IV; C-005; C-008; C-010
- **Would settle it:** Fit E(k) = E0 + Σ a_i k_i² + b_i k_i⁴ at Γ in DFT, show a_i → 0 along some direction and the DOS; then resolve it in ARPES.
- **Summary:** A saddle is calculated; no curvature or DOS shows it is higher order, and ARPES does not resolve it.

### C-08: vHS would enhance correlations

**Check.** The point is about 0.5 eV below the measured E_F (Fig. 3b,c), far outside the k_BT ≈ 1–3 meV window that governs instabilities at 12–30 K, and no DOS is shown. The supplementary discussion was not available.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b,c
- **Would settle it:** Compute the DOS at the saddle and say which low-energy instability it could affect.
- **Summary:** A saddle 0.5 eV below E_F is not shown to enhance any instability.

## Group C summary

- Verdicts: 1 Supported, 5 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
