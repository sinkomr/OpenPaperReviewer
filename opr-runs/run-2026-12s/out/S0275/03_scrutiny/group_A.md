# Group A: Sample and superconducting state

### A-01: infinite-layer phase formed

**Check.** Fig. 1c shows film reflections moving from about 23.7° and 48.3° to about 26.6° and 55° after reduction, as expected for a shortened c axis (P-7). Rocking curves are in Fig. S1, not supplied, and are not needed for this claim.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1c
- **Summary:** The XRD peak shifts show the reduced phase.

### A-02: onset temperature 12.1 K

**Check.** The two extrapolations drawn in Fig. 1d cross near 12 K. No uncertainty is given (P-2), and nothing depends on the last digit. Zero resistance is reached only near 5 K, so the transition is broad.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1d
- **Summary:** The stated construction gives the value shown.

### A-03: critical fields in Fig. 1e, 50 % criterion at 5 K

**Claim (verbatim).** "The data were measured at 5 K, and the BC2 was defined as the magnetic field at which the resistance reached 50% of the normal-state resistance." (Fig. 1e caption)

**Internal evidence.** Fig. 1e gives an in-plane B_C2 of 8.5 ± 0.05 T at 5 K. Fig. 2d, at 5 K, shows R^ω = 103 ± 3 Ω at 9 T in-plane, which is 31 % of R_N ≈ 330 Ω; 50 % is about 165 Ω. At 5 K the 50 % field is therefore above 9 T. Fig. 2b agrees: its 9 T curve reaches 165 Ω only near 6.7 K. A lower choice of R_N (about 310 Ω at onset) would not close the gap. Fig. 1f also places the 50 % in-plane field near 9 T at T/T_C ≈ 0.68, well above 5 K. Fig. 3e shows that at 9 T, at its unstated temperature, rotating the field in the plane moves R only between 103 and 123 Ω, so the choice of in-plane direction does not explain a factor of 1.6.

**Literature.** Not needed.

**Alternatives.** The Fig. 1e data were taken nearer 6.8 K (Fig. 2d gives R(9 T) ≈ 157–178 Ω at 6.5–7 K), or with a larger excitation current, or on a different device or cooldown. The paper states none of these.

**Standard practice.** Temperature, criterion, current and device should agree across panels (P-7, P-8).

**Strongest reading.** The angular dependence of a 50 % critical field at some fixed temperature was measured; the values are not those of 5 K on the sample of Figs. 2b and 2d.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1e against Figs. 2b, 2d and 1f
- **Would settle it:** the R(B, α) raw sweeps with their temperature, current and device identifier.
- **Summary:** Figs. 2d and 1f put the 5 K in-plane 50 % field above 9 T, not at 8.5 T.

### A-04: two-dimensional superconductivity from the angular fit

**Claim (verbatim).** "The sharp peak around 90° fits well with the Tinkham model, indicating the two-dimensional nature of superconductivity." (§2.1)

**Internal evidence.** The data show a cusp at 90° that the 3D mass-anisotropy curve misses, which favours a Tinkham-like form. Away from the peak the data lie 0.2–0.4 T above the 2D curve (α ≈ 40–70° and 110°). The anisotropy is only 8.5/5.45 = 1.56. Using the paper's values in the 2D orbital expressions (calculation): ξ = [Φ0/(2π B⊥)]^(1/2) = [2.07e-15 Wb/(2π × 5.45 T)]^(1/2) = 7.8 nm; d = √12 Φ0/(2π ξ B∥) = 17 nm. The film is about 10 nm thick.

**Literature.** Wang et al. found nearly isotropic, Pauli-limited H_c2 in a Nd infinite-layer nickelate and, for the same kind of analysis, deduced a thickness 2.3–3 times the physical one, which they called unphysical [C-004]. That is a different doping (0.225) and set of films.

**Alternatives.** Paramagnetic limiting or spin-orbit scattering setting the in-plane field instead of orbital confinement; a mixture of both. The paper tests neither (P-14). A higher in-plane field, as Fig. 2d implies (A-03), would lower the deduced d toward the film thickness.

**Standard practice.** Report ξ and d from the fit and compare with the film thickness; consider paramagnetic limiting.

**Strongest reading.** B_C2(α) has a cusp near in-plane orientation and is compatible with a quasi-2D film over part of the angle range.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1e; C-004
- **Would settle it:** B_C2(α) and B_C2(T) at consistent conditions with fitted ξ and d reported.
- **Summary:** A cusp is seen, but the implied 2D thickness exceeds the film and Pauli limiting is not considered.

### A-05: agreement with the 2D Ginzburg-Landau form

**Claim (verbatim).** "The temperature-dependent in-plane BC2 agrees with the 2D Ginzburg-Landau (G-L) formula" (§2.1)

**Internal evidence.** Fig. 1f shows (1 − T/T_C)^(1/2) curves through the data. The 50 % and 90 % points cover only T/T_C ≳ 0.68 and 0.83, so their extrapolations are untested; only the 10 % set reaches 0.3, where the last points rise above the curve. No ξ(0), d_SC or T_C is given (P-2).

**Literature.** Paramagnetically limited H_c2 also follows a square-root law near T_C, so the form alone does not separate the two [C-004].

**Alternatives.** Pauli-limited behaviour; not tested.

**Strongest reading.** Near T_C the data follow a square-root temperature dependence.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1f; C-004
- **Would settle it:** fitted parameters and data below T/T_C ≈ 0.5 for the 50 % criterion.
- **Summary:** A square-root law near T_C is shown but does not by itself establish 2D orbital behaviour.

## Group A summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
