# Group C: Coulomb coupling and regime

### C-01: Bulk-edge coupling estimate

**Claim (verbatim).** "the observed predominance in the AB regime is consistent with a weak bulk–edge coupling (Δ ≈ 0.034) estimated by electrostatics" (Abstract)

**Internal evidence.** Recomputed: C_L = ε0·4·0.048 µm²/17 nm = 1.0×10⁻¹⁶ F; C_IL = (2L ε0 ε_r/2π²) ln(4d/l_B) = 3.5×10⁻¹⁸ F; Δ = 0.034.

**Literature.** The same form of estimate is used in [C-001].

**Alternatives.** The model uses only the top gate, though split gates lie 10 nm below (screening length and extra bulk capacitance both lower Δ). If the loop area is larger than assumed (B-09), C_L grows faster than C_IL and Δ falls. So the smallness is robust; the second digit is not. The model charging energy, 0.8 meV, is not small compared with the 0.55 meV energy scale of E-07; Δ is a ratio and does not show interactions are negligible.

**Strongest reading.** As written: a small estimated Δ is consistent with the AB-type slope.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: S3; Fig. 2E–G
- **Summary:** The arithmetic reproduces; the coupling stays small under other reasonable inputs, and the claim is worded as consistency.

### C-02: Comparison with graphene coupling

**Claim (verbatim).** "The value is also comparable to the reported one for AB-dominated graphene FP interferometers26,27." (p.6)

[C-001] (arXiv version of [27]) gives ξ = 0.006 for the graphite-back-gated device and 0.03–0.07 for Si-back-gated ones; S3 quotes 0.05–0.08. [C-002] states only that ξ ≪ 0.1. The value is comparable to the Si-gated graphene devices, and several times the graphite-gated one. The published versions were not read.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001; C-002
- **Would settle it:** Correct the quoted range and say which gate geometry is compared.
- **Summary:** The cited preprint gives 0.006 for graphite-gated graphene and 0.03 to 0.07 for Si-gated, not 0.05 to 0.08.

### C-03: Modulations attributed to Coulomb effects

**Claim (verbatim).** "the presence of additional periodic modulations on top of the fringes indicate the non-negligible Coulomb interaction effects" (p.5–6)

The maps show amplitude changes with B, horizontal streaks and a few phase irregularities. The paper neither extracts a period nor excludes charge switching or instrumental drift along the slow axis. Coulomb effects may well be present; they are not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2E–G
- **Would settle it:** A 2D Fourier analysis identifying the extra periods and matching them to the harmonics expected from [9].
- **Summary:** No modulation is isolated, measured or compared with a model; the maps also show row-wise noise and jumps.

## Group C summary

- Verdicts: 1 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
