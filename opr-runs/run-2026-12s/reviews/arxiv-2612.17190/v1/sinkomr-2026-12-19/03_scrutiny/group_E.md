# Group E: Resistance above Tc

### E-01: AL fluctuations matter only within 15 and 32 mK of Tc

**Check.** Recomputed: e²/(16ħ) = 1.52×10⁻⁵ S. The relative reduction of R by AL fluctuations is R□ σ_AL = 1.52×10⁻⁵ R□/ε. Setting this to 1%: ε = 1.52×10⁻³ R□ gives 4.7×10⁻³ (R□ = 3.10 Ω) and 1.52×10⁻² (9.98 Ω); times Tc, 15.0 and 32.3 mK, as stated. The formula uses the midpoint Tc, not the mean-field Tc; if the mean-field Tc is higher (inhomogeneity), the fluctuation conductance at a given T is smaller, so the conclusion is conservative. R□ carries the 18–30% geometric uncertainty (S1), which moves the distances by the same fraction.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** 15.0 and 32.3 mK recompute from Eq. (6) and Table II.

### E-02: BKT within about 1 mK of Tc

**Check.** The BKT condition is kB T = ε0d(T)/2 (Phase 7 rederived: Ks = Φ0²/(2π²μ0Λ) for the 2D stiffness and kB T = πKs/2). With the paper's near-Tc form ε0d(T) = 2.65 ε0d(0)(1 − t) and my recomputed ε0d(0)/kB = 3.80×10³ K (90 Å) and 1.83×10⁴ K (122 Å): 1 − t = 2T/(2.65 ε0d(0)/kB) with T in kelvin ≈ 4.2×10⁻⁴ (90 Å) and 1.3×10⁻⁴ (122 Å), i.e. 0.90 mK and 0.42 mK below the mean-field Tc (the Phase 3 text omitted the factor T in the formula; the numbers were right), "within about 1 mK". This is a pure-BKT estimate. With Λ ≈ 10 µm the logarithmic vortex interaction is cut off well below the 10 mm sample size, so a sharp BKT transition gives way to a finite free-vortex density, which does not change the order of the temperature scale. The sheet resistance is under 0.2% of h/4e² (6.45 kΩ; 0.15% at 10 Ω), where the BKT temperature lies close to the mean-field one (my own estimate above; the abstract of [45], C-016, gives only the relation between the Kosterlitz–Thouless temperature and the sheet resistance).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** My recomputation with the paper's ε0d gives 0.4–0.9 mK.

### E-03: Excess conductance far above the AL value

**Check.** From Fig. 6a (read ±20% in ratio), 122 Å: ratios of 55, 77, 79, 51, 30, 9, 3.5 and 5 for the plotted points, median about 40; 90 Å: ratios from 18 at ε = 0.007 falling to 6.5 at ε ≈ 0.12, median about 7. Both match the text. R□ enters Δσ□ = (Rn/R − 1)/R□ and carries the 18–30% geometric uncertainty, which does not change an order-of-magnitude ratio.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Ratios of about 40 and 7 recompute from the points of Fig. 6a.

### E-04: Rounding attributed to regions of higher local Tc

**Claim (verbatim).** "We attribute the rounding to regions whose Tc lies up to several tenths of a kelvin above the midpoint, further in the 122 Å film than in the 90 Å film." (Sec. III D, p. 6)

**Internal evidence.** Established: the rounding extends 0.08–0.72 K above Tc, far beyond AL (15–32 mK) and BKT (≈ 1 mK) (E-01 to E-03). The attribution is by elimination. The Maki–Thompson term is not quantified (the paper says so), the onset depends on the criterion and the normal-state background (S6: 0.35–0.72 and 0.08–0.28 K), and the paper calls the attribution "tentative". The 122 Å film's onset (3.66 K) is 0.47 K above its Tc.

**Literature.** [49] (C-019) could not be reached; [35] (C-003, abstract) shows that a bimodal local-Tc distribution gives tails in 2D superconductors.

**Alternatives.** Maki–Thompson and other fluctuation corrections in a dirty film with finite pair breaking; current-distribution effects in an unpatterned point-contact geometry; a normal-state background that is not constant (S6 tests constant and linear backgrounds).

**Standard practice.** A fluctuation analysis including MT and DOS terms, or a distribution of local Tc fitted to the zero-field R(T) (P-26).

**Strongest reading.** AL and BKT fluctuations cannot account for a rounding extending several tenths of a kelvin above the midpoint; a distribution of local Tc is the explanation the paper chooses, and it labels it tentative.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Would settle it:** A calculation of the Maki–Thompson term for the measured R□, or a local-Tc distribution fitted to the zero-field R(T).
- **Basis:** paper: Sec. III D, S6
- **Summary:** AL and BKT exclusion is sound; the choice of inhomogeneity over MT is by elimination and stated as tentative.

## Group E summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01, E-02 (F-01)
- Registry changes made in this phase: none
