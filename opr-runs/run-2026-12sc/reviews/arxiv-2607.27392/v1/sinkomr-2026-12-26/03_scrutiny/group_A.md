# Phase 3: Group A, Devices, fitting and extracted parameters

### A-01: Film stack and Tc

**Check.** A vendor specification; no measurement of Tc or RRR is shown, and none is needed for the conclusions beyond the Tc used in Eq. 5.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. II
- **Summary:** Vendor specification of commercial films; nothing in the paper conflicts with it.

### A-02: Complex Qc in the circle fit

**Check.** The model follows the circle-fit convention of Probst et al. [C-009], including a complex Qc. Fig. 1(b,c) shows one good fit at one power. Fitted Qc values and fit residuals are not reported (P-2).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. 1; C-009
- **Summary:** Complex coupling Q is the standard treatment of asymmetric resonances.

### A-03: Zero-temperature penetration depths

**Claim (verbatim).** "The extracted zero-temperature penetration depths are λab(0) = 232±6 nm for chip 1 and λab(0) = 160 ± 9 nm for chip 2." (Sec. III, p. 4; Fig. A1)

**Internal evidence.** Fig. A1 values (read from the plot, ±3 nm): chip 1 about 228, 225, 232, 240, 239 nm (mean 233); chip 2 about 163, 147, 169, 149, 169 nm (mean 159). The quoted ±6 and ±9 nm equal the scatter of these five values per chip.

**Literature.** No outside comparison is offered by the paper.

**Alternatives.** λab(0) is inferred from fr against a simulated fs (Eq. A1). An estimate, not a measurement: with Lk'/Lg' = r ≈ 0.08 (assumed: G ≈ 8×10⁴ m⁻¹, Lg' ≈ 4×10⁻⁷ H/m), d ln Lk/d ln fs = 2(1+r)/r ≈ 27 and d ln Lk/d ln λ = 1 + 2u/sinh 2u ≈ 1.6 (u = d/λ ≈ 0.9), so a 0.5 % error in fs moves λ by about 8 %. The factor scales roughly as 1/r.

**Standard practice.** Propagate the uncertainty of fs, G, film thickness and substrate permittivity (r-plane sapphire is anisotropic) (P-13). The paper states none of these.

**Strongest reading.** The data give λab(0) of order 230 nm and 160 nm under the stated simulation inputs, with a chip-to-chip difference larger than the within-chip scatter.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: App. A, Fig. A1
- **Would settle it:** An uncertainty budget for fs, G and d, or an independent λ measurement on the same films.
- **Summary:** The quoted errors are resonator-to-resonator scatter and omit the simulation systematics, which dominate the absolute value.

### A-04: Consistency across geometries

**Check.** Fig. A1 shows within-chip scatter of about 3 % (chip 1) and 7 % (chip 2) across five resonators of two designs. Which resonator has which gap width is not stated, so the reader cannot check for a design-dependent offset.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: App. A, Fig. A1
- **Summary:** Within each chip the five values agree to a few per cent although two gap widths are used.

### A-05: λ difference set by growth method

**Claim (verbatim).** "which is dominated by the growth method of the respective film." (App. A, p. 6)

**Internal evidence.** The two chips differ in λab(0) by a factor of about 1.45. One chip was made from each film type.

**Literature.** None cited for this attribution.

**Alternatives.** Film-to-film variation within one growth type, oxygen content, wet-etch damage and thickness differences would give the same pattern; nothing excludes them.

**Standard practice.** Several chips or films per type, or a structural and compositional characterization of the two films (P-12).

**Strongest reading.** The two chips have different fitted λab(0); they were grown with different compositions.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II, App. A
- **Would settle it:** λab(0) from two or more chips of each film type, patterned in the same run.
- **Summary:** One chip per film type cannot separate growth chemistry from film-to-film or processing variation.

## Group A summary

- Verdicts: 3 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: see Depends on lines in the registry
- Registry changes made in this phase: none
