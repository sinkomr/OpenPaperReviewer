# Scrutiny, group C: Gap structure and symmetry

### C-01: specific-heat s-wave gap

**Claim (verbatim).** "Electronic specific heat data best fit with the s-wave model (Fig. 1(f)), yielding a superconducting energy gap of 2.03(1)." (p. 3, Fig. 1f)

**Internal evidence.** The low-temperature data are flat to T/Tc ≈ 0.2 and then rise as a gapped model does. The drawn curve peaks near 2.9 while the data reach about 2.6. The α-model jump is 1.426(α/1.764)² = 1.89 [C-006]; a jump of 1.64 corresponds to α ≈ 1.89.

**Literature.** α-model relation: Johnston [C-006].

**Alternatives.** A broadened transition, a modest gap spread or two gaps on the many Fermi sheets would give the same mismatch.

**Standard practice.** Show alternative fits and entropy balance; quote a systematic range. (P-16, P-22)

**Strongest reading.** A nodeless gap with Δ/kBTc about 1.9–2.0.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1f, SM pp. 11–12; C-006
- **Would settle it:** Refit with entropy-conserving construction; show two-gap and anisotropic fits.
- **Summary:** The single-gap α-model with α = 2.03 predicts a jump of 1.89, not the 1.64 reported, and no competing model is shown.

### C-02: moderate coupling

**Check.** McMillan with θD = 128 K, µ* = 0.13 and Tc = 3.01 K reproduces 0.716; µ* is assumed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: SM p. 11, Eq. 8
- **Summary:** McMillan with θD = 128 K, µ* = 0.13 and Tc = 3.01 K reproduces 0.716; µ* is assumed.

### C-03: Brandt fits of σ(H)

**Claim (verbatim).** "This relation was used to fit the isothermal datasets in Figure 4(b) and extract the corresponding values of temperature-dependent λ−2" (SM p. 12, Fig. 4b, Eq. 11)

**Internal evidence.** "This relation" is Eq. 11 with h = H/HC2(T). With h = H/HC2(T) and HC2(1.2 K) = 1.43(1−t²)/(1+t²) = 1.04 T, Eq. 11 gives σ(30)/σ(12.5) = 0.897. Plotted: 0.037/0.058 = 0.63 (0.6 K: 0.63; 2.0 K: 0.63). A free least-squares fit of Eq. 11 to the three points gives HC2 ≈ 0.09 T and λ ≈ 940 nm (λ⁻² ≈ 1.13 µm⁻²), which is the value plotted in Fig. 4c. With HC2 fixed at 1.43 T the same σ values give λ⁻² = 0.65, 0.65 and 0.45 µm⁻² at the three fields (0.6 K): no single λ fits. The lowest curve drawn in Fig. 4b (3.0 K) also falls and then rises, with a minimum near 24 mT; Eq. 11 with one λ and one HC2 is monotonic in H, so that curve is not Eq. 11.

**Literature.** Eq. 11 matches Brandt's form [C-002].

**Alternatives.** A fast-suppressed second gap, field-dependent vortex disorder or pinning, or an error in σN subtraction could steepen σ(H). Any of these would undermine the single-gap isotropic analysis.

**Standard practice.** State which parameters were fixed and use the measured HC2, or justify otherwise. (P-4, P-21)

**Reply open to the authors.** HC2 may have been left free in the fit, which is a common choice. The text does not say so, and the HC2 needed (about 0.09 T) is below the irreversibility field of 0.50 T at 1.8 K (Fig. 1c inset) and far below Fig. 1e, so it would not be an upper critical field.

**Strongest reading.** σ falls with field faster than a single-gap vortex lattice with the measured HC2 predicts.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b, Eq. 11, SM p. 12; C-002
- **Would settle it:** Give the HC2(T) and λ of each fit; refit with HC2 fixed; add fields.
- **Summary:** Eq. 11 with HC2 = 1.43 T predicts σ(30 mT)/σ(12.5 mT) ≈ 0.90; data and drawn fits give about 0.63, which needs HC2 near 0.09 T.

### C-04: µSR gap value

**Claim (verbatim).** "The fitting of the data yields an energy gap ∆(0) = 0.59(1) meV. BCS parameter ∆(0)/kB TC of 2.27(4) obtained from TF µSR measurement" (p. 4, Fig. 4c)

**Internal evidence.** Refits of Eq. 1 to points and error bars digitized from Fig. 4c (Eq. 1 prints the gap function with T/Tc − 1; the SM form, Tc/T − 1, is used). An unweighted fit with Tc = 2.87 K and a 0.05 µm⁻² offset gives Δ0 = 0.58 meV, close to the paper's 0.59, and 0.58 meV over kB × 3.01 K is 2.24: the central value reproduces when Tc = 2.87 K is used in the curve and 3.01 K in the ratio. Its uncertainty does not: ±0.04 meV unweighted; with weights ±0.06–0.10 meV if the errors are rescaled to the scatter (reduced χ² ≈ 0.15), ±0.15–0.23 meV if taken as plotted. Fixing Tc = 3.01 K gives Δ0 = 0.40–0.48 meV (ratio 1.5–1.9). The drawn curve reaches a flat nonzero baseline near 2.87 K, neither of which is in Eq. 1 or explained. The points come from the C-03 fits.

**Literature.** Dirty-limit expression as used widely; ref. [26] not opened [C-011].

**Alternatives.** The paper attributes the difference from 2.03 to few points below 1.2 K; there is one point below 1.2 K, and the choice of Tc and baseline matters as much.

**Standard practice.** Propagate point errors; state fixed parameters. (P-16, P-18, P-20)

**Strongest reading.** λ⁻²(T) is consistent with a nodeless gap of roughly 0.4–0.6 meV; the ratio lies anywhere from about 1.5 to 2.4 depending on Tc and baseline.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c, Eq. 1
- **Would settle it:** Refit with propagated errors, stated Tc and no unexplained offset; more points below 1.2 K.
- **Summary:** A gap near 0.6 meV reproduces only with Tc = 2.87 K and an unexplained baseline; the ±0.01 meV uncertainty does not reproduce.

### C-05: fully gapped isotropic s-wave

**Claim (verbatim).** "Heat capacity and transverse-field muon spin rotation/relaxation (µSR) measurements demonstrate a fully gapped isotropic s-wave state" (Abstract)

**Internal evidence.** Cel is negligible up to about 0.2 Tc and measured down to about 0.1 K, which excludes a sizeable nodal contribution. The single-gap fit misses the jump (C-01). The µSR field dependence contradicts Eq. 11 with the measured HC2 (C-03), and the gap from λ⁻²(T) is weakly constrained (C-04). The SM says other models fail but shows none.

**Literature.** Relations: [C-006], [C-002].

**Alternatives.** Anisotropic s-wave or two nodeless gaps give similar curves; the multi-sheet Fermi surface (Fig. 3) makes them natural candidates.

**Standard practice.** Alternative gap models with goodness of fit. (P-9, P-11, P-16)

**Strongest reading.** The gap is nodeless (from specific heat). Isotropy and a single gap are consistent with the data but not demonstrated, and TF-µSR adds limited support as analysed.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1f, 4b, 4c
- **Would settle it:** Quantitative model comparison on Cel(T) and a consistent µSR analysis.
- **Summary:** Specific heat supports a nodeless gap; isotropic single-gap form is not discriminated, and the µSR analysis does not reproduce from its stated inputs.

### C-06: time-reversal symmetry preserved

**Claim (verbatim).** "while zero-field µSR confirms the preservation of time-reversal symmetry (TRS)" (Abstract)

**Internal evidence.** Spectra at 0.1 and 4.0 K nearly coincide; Λ is slightly lower, not higher, at 0.1 K and σZF is nearly unchanged. Only one temperature on each side is used and no upper limit on a spontaneous field is quoted.

**Literature.** ZF-µSR is the usual probe.

**Alternatives.** A TRS-breaking field below the sensitivity cannot be excluded.

**Standard practice.** A temperature series and a quoted bound would strengthen it; both are optional for the claim as a null result. (P-7, P-11)

**Strongest reading.** No spontaneous field detected.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d, S2b
- **Summary:** No rise of the zero-field relaxation appears below Tc; the statement holds within µSR sensitivity, which the body text notes.

### C-07: ZF parameters unchanged

**Claim (verbatim).** "Fitting parameters Λ (electronic relaxation rate) and σZF (nuclear depolarization rate) show no difference within the error limit" (p. 5, Fig. S2b)

**Internal evidence.** Read from a 600 dpi crop: Λ = 0.036 ± 0.001 µs⁻¹ (0.1 K) and 0.040 ± 0.001 µs⁻¹ (4 K); the bars do not overlap (about 2.5 combined standard errors). σZF ≈ 0.047 and 0.043, no bars visible.

**Literature.** —

**Alternatives.** Fit correlation between Λ and σZF is a likely cause.

**Standard practice.** Report values with uncertainties. (P-5)

**Strongest reading.** Λ does not increase below Tc.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S2b
- **Would settle it:** Tabulate Λ and σZF with errors, or fix σZF and refit.
- **Summary:** Λ differs between 0.1 and 4 K by more than its plotted error bars, though in the direction that does not indicate TRS breaking.

### C-08: λ above BCS value

**Check.** The gap and jump exceed weak-coupling BCS values, but there is no BCS value of the electron–phonon constant.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: SM p. 11
- **Summary:** The gap and jump exceed weak-coupling BCS values, but there is no BCS value of the electron–phonon constant.

## Group C summary

- Verdicts: 2 Supported, 5 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-05, C-06
- Registry changes made in this phase: none
