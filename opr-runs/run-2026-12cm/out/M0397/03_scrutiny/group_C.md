# Group C: Linear viscoelasticity

### C-01: Two plateaus and a loss maximum

**Check.** Fig. 3A shows the two-step rise of G′ with an inflection near 0.4 rad/s and a G″ maximum, absent in the repulsive control. The low-frequency "plateau" is approached but not reached at 1e-3 rad/s.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Two-step G′ and G″ peak are clearly shown with a control.

### C-02: Havriliak–Negami description

**Check.** Fits in Figs. 3A and S2 follow G′ and the G″ peak. Recomputed for C = 15: G″max = (ΔG/2)tan(απ/4) = 164×0.387 = 63 Pa against ≈70 Pa measured. Eq. 2 as printed has a sign error (Eqs. 3–5 are consistent with the correct form).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fit quality is visible; printed Eq. 2 needs correction.

### C-03: No intermediate relaxation below 6 mg/g

**Claim (verbatim).** "The intermediate relaxation does not exist below C = 6 mg.g −1 , which is close to the jamming transition previously determined from the divergence of the low-shear viscosity" (§III.C, p. 13)

**Internal evidence.** Fig. 2A shows no intermediate relaxation at 2–4 mg/g; Fig. S2 shows it from 6 mg/g. No spectrum between 4 and 6 mg/g is shown. The stated jamming concentrations (3.5–4, 5.3, "close to" 6) differ.

**Literature.** None.

**Alternatives.** Onset anywhere between 4 and 6 mg/g is consistent with the data.

**Standard practice.** P-6.

**Strongest reading.** The relaxation is present at C ≥ 6 mg/g and not seen at C ≤ 4 mg/g.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 2A, S2
- **Would settle it:** A spectrum at 4.5–5.5 mg/g.
- **Summary:** Onset is bracketed, not located.

### C-04: G− equals repulsive modulus

**Check.** Fig. 3B symbols for G− and G0 overlap at every concentration plotted. G− is a fit parameter extrapolated below the data.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fitted G− and repulsive G0 coincide.

### C-05: Repulsive-like below ω0

**Claim (verbatim).** "behave like repulsive Soft Particle Glasses (SPG) below ω 0" (Abstract)

**Internal evidence.** Only the extrapolated plateau G− equals the repulsive modulus (C-04). At C = 15 mg/g (Fig. 3A) G′ of the associative glass is about 1.9× the repulsive one at 1e-2 rad/s (≈70 vs 38 Pa) and about 3× at 1e-1 rad/s (≈140 vs 43 Pa); G″ is about 7× and 12× larger. These are about 40× and 4× below ω0 ≈ 0.42 rad/s. With α ≈ 0.47 the relaxation spans several decades. The paper's reply is yielding: at C = 8 mg/g and 0.02 rad/s (Figs. 4A, S3) G′ (≈22 vs 23 Pa) and γy (≈0.1) match the repulsive glass, though G″ is still about 2× larger.

**Literature.** None needed.

**Alternatives.** A broad relaxation spectrum (the paper’s own α) is the ordinary reason the crossover is not sharp.

**Standard practice.** State the frequency at which the two systems agree (P-5).

**Strongest reading.** Associative glasses approach repulsive-glass elasticity and yielding only far below ω0 (≲ 1e-3 rad/s for G′ at C = 15).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3A; Figs. 4A, S3
- **Would settle it:** Spectra extended below 1e-3 rad/s (or time–temperature superposition) showing G′ and G″ converging.
- **Summary:** Below ω0 at C = 15, G′ differs 2–3× and G″ 7–12×; only yielding at C = 8 matches closely.

### C-06: Associations raise high-frequency modulus

**Check.** G+ exceeds G− and the repulsive G0 by up to an order of magnitude (Fig. 3B), with identical-composition repulsive control.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Control isolates the sticker contribution.

### C-07: τ0 rises weakly with concentration

**Check.** Fig. 3C: τ0 ≈ 1.9–2.0 s at 6–10 mg/g rising to 3.1 s at 20 mg/g, with error bars ±0.15 s.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Trend visible beyond the error bars.

### C-08: Arrhenius relaxation time

**Check.** Recomputed τ0 = 4 ns·exp(49000/(8.314 T)): 4.4 s (283 K), 2.2 s (293 K), 0.19 s (333 K), matching Fig. 3D. Slope from the end points gives 49 kJ/mol. No uncertainty on E or τ*.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fit reproduces the plotted data.

### C-09: 1 kBT per methylene

**Claim (verbatim).** "This activation energy corresponds to an energy of about 1 kBT per methylene group as already found in telechelic polymers [48]." (§III.C, p. 15)

**Internal evidence.** 49 kJ/mol ÷ (RT = 2.48 kJ/mol) = 19.8 kBT; ÷ 22 = 0.9 kBT. This assigns the whole barrier, including solvent-viscosity and any non-chain terms, to methylene groups.

**Literature.** The abstract of Annable et al. [C-005] reports Arrhenius behaviour for HEUR solutions but states no energy per CH2; the full text was not reachable.

**Alternatives.** A per-CH2 energy is normally the slope against alkyl length, not one total divided by n.

**Standard practice.** A chain-length series.

**Strongest reading.** The total barrier is of the order expected for pulling a C22 tail out of a hydrophobic domain.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §III.C; C-005
- **Would settle it:** Activation energy for two or more sticker lengths.
- **Summary:** One chain length cannot give an energy per group.

### C-10: Same activation energy at other concentrations

**Claim (verbatim).** "Similar results are obtained for the other concentrations with comparable values of the activation energy." (§III.C, p. 15)

**Internal evidence.** No data, figure or values for other concentrations are given.

**Literature.** None.

**Alternatives.** Not applicable.

**Standard practice.** Show the Arrhenius plots or a table (P-1).

**Strongest reading.** Shown at C = 15 mg/g only.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: §III.C
- **Would settle it:** Table of E and τ* by concentration.
- **Summary:** Asserted without data.

### C-11: Associations set the thermally activated relaxation

**Check.** Arrhenius τ0 (C-08), absence of the relaxation in the repulsive control, and the concentration insensitivity of α support a thermally activated, sticker-controlled relaxation at C = 15. The "flow behaviour" part is judged under E-12.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Temperature dependence and control support an activated sticker mode.

### C-12: Micromechanical theory of LVE

**Check.** The abstract of [50] [C-006] states two storage plateaus and a loss maximum near the hydrophobe dissociation rate.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Cited statement matches the abstract.

## Group C summary

- Verdicts: 8 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-08
- Registry changes made in this phase: none
