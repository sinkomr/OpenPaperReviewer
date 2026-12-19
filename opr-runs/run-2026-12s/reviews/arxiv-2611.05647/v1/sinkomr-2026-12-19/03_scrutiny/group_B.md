# Group B: FDTR measurement and uncertainty analysis

### B-01: Sensitivity to C, r_spot and k_sapphire

**Check.** Fig. 2(b) (159 nm film) shows |S_φ| for r_spot of 0.33–0.8 over 10^5–10^7 Hz, for k_sapphire up to 0.73 at 10^5 Hz falling to about 0 at 10^7 Hz, and for C_Ga2O3 of 0.17–0.3 at 10^5–10^6 Hz. The statement is accurate for those three. The same panel shows that the fitted k_Ga2O3 has a smaller sensitivity (+0.21 at 10^5 Hz, zero near 3×10^5 Hz, minimum −0.27 near 3×10^6 Hz) than r_spot and k_sapphire; that is the reason its interval depends on the priors of r_spot and C. The sensitivity curves for the other films are in the SI (Figs. S13, S14).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 2(b) shows large sensitivity to r_spot, k_sapphire and C for the 159 nm film.

### B-02: Fixed parameters are insensitive and well known

**Claim (verbatim).** "Other control parameters were fixed in the BPE analysis because the phase lag is insensitive to their values and their values are well known." (p. 3)

**Internal evidence.** The text lists only C_Ga2O3 and r_spot as Gaussian-prior parameters and says k_sapphire (38 ± 2 W/m·K) "was fixed". But k_sapphire is one of the three parameters the text says FDTR is sensitive to (p. 2), with S up to −0.73 (Fig. 2b). L_Au-Cr (S ≈ +0.12 to +0.17) and k_Au-Cr (S down to −0.19) are also fixed, and their |S| is comparable to that of the fitted k_Ga2O3 (≤ 0.27). G12 (≈ +0.06) and G23 (≈ −0.02 to −0.07) are small. So the sentence is correct for the interface conductances and not for k_sapphire, L_Au-Cr and k_Au-Cr.

**Estimate (calculation).** Near 10^6 Hz S_sapphire ≈ S_k ≈ −0.17 (read), so a 5% error (2/38) in k_sapphire gives a phase change equal to a 5% error in k_Ga2O3 at that frequency; a combined fit partly absorbs it. Adding ±5% (1σ) to a quoted 90% half-width of about 10% (σ ≈ 6%) in quadrature gives about 8% σ, or a 90% half-width near 13%: up to about 30% wider than quoted if the sapphire uncertainty is absent. The L_Au-Cr contribution is smaller (S ≈ 0.15; thickness uncertainty not given). The size of the omission depends on the unstated uncertainties and on how the fit weights frequencies.

**Literature.** [35] [C-005] describes BPE as a way to carry prior knowledge into the posterior; it does not say that sensitive parameters may be fixed.

**Alternatives.** The authors may have included the sapphire uncertainty elsewhere (SI Table S2 lists "parameters used in the BPE"); the main text says otherwise.

**Standard practice.** In FDTR analysis every parameter with a sensitivity comparable to the fitted one is either fitted or carried with its uncertainty (P-22); [C-014] (abstract) gives an uncertainty formula that includes the uncertainty of the controlled model parameters.

**Strongest reading.** The conductances G12 and G23 are insensitive. k_sapphire, L_Au-Cr and k_Au-Cr are fixed although their sensitivities are not small, so the quoted intervals may be narrower than the data allow by roughly a few percent to about 30% in width.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 2 (statement of sensitivity to k_sapphire), p. 3 (k_sapphire fixed), Fig. 2(b); C-005; C-014
- **Would settle it:** a BPE run with k_sapphire, L_Au-Cr and k_Au-Cr as Gaussian priors, and the posterior widths compared with the reported ones.
- **Summary:** Fig. 2(b) shows k_sapphire, L_Au-Cr and k_Au-Cr are not insensitive, yet they are fixed without priors.

### B-03: Volumetric heat capacity 3090 ± 150

**Claim (verbatim).** "CGa2 O3 (3090 ± 150 J/cm3 ·K) was determined from the reference values for the specific heat at T = 293 K (∼506 J/kg·K) and density (∼6.1 g/cm3 )." (p. 2)

**Internal evidence.** Recomputed: 506 J/(kg·K) × 6.1 g/cm3 = 506 × 6.1×10^−3 kg/cm3 = 3.09 J/(cm3·K) = 3090 kJ/(m3·K). The printed unit "J/cm3·K" is therefore 1000 times too large; the number 3090 is correct in kJ/m3·K. The uncertainty ±150 (4.9%) is not derived: the specific heat comes from a first-principles calculation, not a measurement, and the density from structural papers on ε-Ga2O3.

**Literature.** [33] [C-004] (abstract only) is a DFT study of heat capacity vs temperature; the number 506 J/kg·K was not checked. Density: a cell of a = 5.05, b = 8.69, c = 9.3 Å (my recollection of κ lattice parameters, not checked in this run) with 8 formula units gives about 6.1 g/cm3, in agreement.

**Alternatives.** A different C by ±10% would change k by 7–10% given S_C ≈ 0.3 against S_k ≈ 0.2 (Fig. 2b). C of the effective layer also includes the transition layer.

**Standard practice.** An uncertainty from a calculated c_p and a structure-derived density should be explained (P-3).

**Strongest reading.** C_Ga2O3 = 3.09 J/(cm3·K) (not 3090 J/cm3·K), taken from a DFT c_p and a crystallographic density, with a ±5% uncertainty whose basis is not stated.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 2 (recomputation); C-004
- **Would settle it:** a measured c_p of κ-Ga2O3 film material, or a statement of how ±150 was obtained; correction of the unit.
- **Summary:** The value is right in kJ/m3·K, the printed unit is 1000 times off, and the ±5% has no stated basis.

### B-04: k is the effective k of a layered region

**Check.** The sentence is the paper's own scoping of what is extracted: one effective layer for κ plus transition region, not the intrinsic κ conductivity. It follows from a single-layer model with no independent TEM thickness for each film (A-06). The abstract and the title do not carry this qualification; they speak of "the thermal conductivity" of "κ-Ga2O3 thin films".

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The paper states plainly that the extracted k is an effective value for the layered region.

### B-05: G23 from the two thinnest films

**Claim (verbatim).** "The interfacial conductance G23 was estimated by extrapolating the effective thermal resistance of the two thinnest films to zero thickness." (p. 3)

**Internal evidence.** The details are in SI Sec. IV, Fig. S9 and Tables S6, S7, which were not supplied; the value of G23 is not in the main text. The main-text data allow a check of conditioning. The two thinnest films (159 and 198 nm) have read k of 1.83 and 1.82 W/m·K, each with a 90% half-width of about 10%. Their areal resistances R = L/k are 86.9 and 108.8 ×10^−9 m²K/W; the line through them has slope 0.56 and intercept −2.4 ×10^−9 m²K/W. Drawing each k from a normal distribution with σ = 0.115 W/m·K (half-width/1.645), thickness exact, 2×10^5 Monte Carlo draws give an intercept with median −2.5 and a 90% range of −67 to +62 ×10^−9 m²K/W; 53% of draws are ≤ 0. For scale, an oxide/sapphire boundary conductance of 100–300 MW/m²K is 3–10 ×10^−9 m²K/W (my assumption, not from the paper), more than ten times narrower than that range. By this method the Fig. 3 data cannot constrain G23.

**Literature.** [C-010] (abstract) says FDTR can measure the boundary conductance between layers; it does not describe a thickness-series extrapolation.

**Alternatives.** The authors may have used correlated errors, thickness uncertainties or posterior samples directly; the SI step cannot be seen.

**Standard practice.** A thickness-series separation of interface resistance uses films spanning a wide range of thickness, with intercept uncertainty (P-25).

**Strongest reading.** The procedure is stated; its result and uncertainty cannot be judged without the SI. From the main-text values alone, a two-film extrapolation over a 39 nm span is poorly conditioned.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3, SI not supplied; Fig. 3 values (read) for the conditioning estimate
- **Would settle it:** SI Sec. IV and Fig. S9 with the fitted G23 and its interval.
- **Summary:** The evidence is in the unsupplied SI; the Fig. 3 values alone make a two-point extrapolation ill-conditioned.

### B-06: Prior-bound robustness

**Check.** The sentence asserts a robustness test (varied prior ranges, final bounds containing the posteriors) and says it confirms that the k values are not driven by the prior limits. No figure or table of the test is named; the SI contents list gives BPE parameters (Table S2) and posteriors (Figs. S3–S8, Tables S3–S5), not a prior-range test. The claim is plausible, and for a uniform prior that contains the whole posterior it is a standard statement, but it was not shown to me.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3; SI not supplied
- **Would settle it:** the posteriors for at least two different prior ranges for one film.
- **Summary:** The test is asserted; no figure or table of it is named, and the SI was not supplied.

## Group B summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: B-04 (C-01, C-02), B-02 (C-01), B-05 (C-02)
- Registry changes made in this phase: none
