# Group D: X-ray absorption spectroscopy

Passages re-read: Sec. II (XAS methods), Sec. III.C (p. 6–7), Fig. 3 (all panels), Table III.

### D-01: Nd3+ in both compounds

**Claim (verbatim).** "The absorption edge positions, determined from the maxima of the first derivatives, are nearly identical for both systems at ∼ 6.211 keV (Nd-L3 edge), confirming the Nd3+ valence state and ruling out any significant oxidation or valence fluctuation between the two compounds [63, 64]." (Sec. III.C, p. 6)

**Internal evidence.** Fig. 3a and inset show coincident edges and white lines. No energy calibration (reference foil) or Nd3+ reference compound is described (P-31). Identical edges establish the same valence in both compounds; the absolute Nd3+ assignment rests on the edge value matching literature values [63, 64] (not opened) and on the general expectation for Nd intermetallics.

**Alternatives.** A common offset in energy calibration would leave the comparison unchanged; mixed valence of Nd is uncommon and no satellite feature is visible.

**Standard practice.** A reference spectrum (e.g. Nd2O3) measured in the same session would make the absolute assignment direct; optional here, as Nd3+ is the expected state.

**Strongest reading.** Both compounds have the same Nd valence, consistent with Nd3+.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a

### D-02: Weaker EXAFS in NdGaSi

**Check.** Fig. 3b shows larger k²χ(k) oscillations for NdAlSi, and Fig. 3c a larger first-shell |χ(R)| peak (≈ 1.0 vs ≈ 0.3 Å⁻³). The observation is plain. Pellet thickness and edge steps are not given (P-30), which a reader would need to rule out thickness effects, but the difference is large.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-03: Weaker EXAFS caused by static Ga/Si disorder

**Claim (verbatim).** "This key difference is a direct consequence of the local structural order. ... the random Ga/Si site mixing in NdGaSi introduces static disorder, which attenuates the photoelectron wave and reduces the oscillation amplitude [65–68]." (Sec. III.C, p. 6)

**Internal evidence.** The amplitude difference (D-02) is consistent with disorder. The fits (Table III) give larger σ² for NdGaSi, which is the quantitative form of the same statement.

**Alternatives.** (1) Interference between Ga and Si backscattering, which have very different amplitudes and phase shifts, partially cancels the signal from a mixed shell even with no bond-length disorder. (2) Differences in sample thickness or homogeneity of the pellets. (3) Room-temperature thermal motion differing between compounds. The paper does not separate static from thermal disorder (only 300 K data) and does not discuss scatterer interference.

**Standard practice.** Temperature-dependent EXAFS to separate static and thermal σ², and fits with separate Nd–Ga and Nd–Si paths weighted 50/50 (P-32).

**Strongest reading.** The reduced EXAFS amplitude is consistent with Ga/Si mixing plus local disorder; that it is a "direct consequence" of static disorder is not isolated from scatterer interference and thermal effects.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b,c; Sec. III.C
- **Would settle it:** low-temperature EXAFS of both compounds with separate Ga and Si paths.

### D-04: NdAlSi bond-length spread 0.22 Å

**Claim (verbatim).** "For NdAlSi, the fit yields four distinct Nd-to-ligand bond lengths. The total spread between the shortest and longest bonds is approximately 0.22 Å." (Sec. III.C, p. 6–7)

**Internal evidence.** Table III: 3.085 to 3.305 Å, spread 0.220 Å (recomputed). Uncertainties of 0.004–0.011 Å are given. Not reported: R range, k weight, S0², ΔE0, R-factor, number of variables against independent points (P-32). With Δk = 8 Å⁻¹ and an R window of roughly 2–4.5 Å (Fig. 3d), N_idp ≈ 2ΔkΔR/π ≈ 13; the five-path fit has 10 path parameters plus global ones, so it is close to the limit. Distances were started from the crystallographic structure of [20].

**Alternatives.** Correlation between R and σ² of overlapping Al and Si shells at 3.1–3.3 Å could make individual distances less certain than quoted.

**Standard practice.** Fit statistics and parameter correlations (P-32, P-37).

**Strongest reading.** The fit to NdAlSi with the ordered model yields distinct distances spanning ≈ 0.22 Å; how well determined they are is not fully documented.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table III

### D-05: Narrow 0.045 Å spread reflects D2d and restored inversion

**Claim (verbatim).** "the random Ga/Si mixing in NdGaSi collapses the bond lengths to a narrow distribution (0.045 Å), directly reflecting the restoration of the inversion center and the D2d environment." (Sec. III.C, p. 7)

**Internal evidence.** Table III: 3.163–3.208 Å (spread 0.045 Å). The NdGaSi model keeps four independently refined Ga/Si distances with N = 4, 4, 2, 2, the same split as the ordered NdAlSi model; the paper does not say whether D2d constraints were imposed. Ga/Si1 (3.208 ± 0.005) and Ga/Si2 (3.163 ± 0.007 Å) differ by ≈ 5 standard uncertainties, so the fit does not return a single distance. Each path mixes Ga and Si scatterers, which would locally sit at different distances (different radii); EXAFS, a local probe, would see that split as broadening (larger σ²), not as a narrow distribution. Also, the Nd site in I41/amd has no inversion centre (D2d), so "restoration of the inversion center" refers to the crystal, not to the Nd site.

**Alternatives.** A narrow mean-distance spread can arise because the mixed-path model averages Ga and Si contributions, not because the local environment is D2d.

**Standard practice.** Report fit statistics, test D2d-constrained vs unconstrained models, and use separate Nd–Ga and Nd–Si paths (P-32, P-36).

**Strongest reading.** The mixed-site model gives average Nd–(Ga/Si) distances spread over 0.045 Å with larger σ², consistent with a disordered average structure; it does not by itself demonstrate a D2d local environment.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table III; Sec. III.C
- **Would settle it:** a D2d-constrained fit compared with the free fit, and a fit with separate Ga and Si paths, with R-factors and N_idp.

### D-06: Larger Debye–Waller factors reflect static disorder

**Claim (verbatim).** "The Debye-Waller factors for NdGaSi are substantially larger (σ2 = 0.010–0.018 Å2) compared to NdAlSi. This significant increase reflects the static disorder introduced by the random distribution of Ga and Si atoms" (Sec. III.C, p. 7)

**Internal evidence.** Table III confirms the larger σ² (0.011–0.018 vs 0.0014–0.0076 Å²). The Nd–Nd σ² is also larger in NdGaSi (0.022 vs 0.014 Å²), a shell not directly affected by ligand mixing. Data are at room temperature only.

**Alternatives.** Different thermal (dynamic) σ² between the compounds; the use of a single path for two scatterer types inflates σ²; correlation of σ² with S0² and N fixed.

**Standard practice.** Temperature-dependent σ² to separate static and dynamic parts (P-32).

**Strongest reading.** NdGaSi has larger fitted σ² than NdAlSi, consistent with additional static disorder; the static origin is not isolated.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table III
- **Would settle it:** σ²(T) from EXAFS at several temperatures.

## Group D summary

- Verdicts: 3 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-04, D-05 (used by F-10)
- Registry changes made in this phase: none
