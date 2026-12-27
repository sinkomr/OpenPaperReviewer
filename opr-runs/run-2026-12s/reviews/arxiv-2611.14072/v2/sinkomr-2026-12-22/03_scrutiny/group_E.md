# Group E: ground state and conclusions

Reviewer's ionic check used below: d7 full multiplet, effective 10Dq 0.603 eV, ζ = 66 meV, F2 = 8.70 eV, F4 = 5.41 eV; no explicit ligands. Ground doublet: |⟨S_z⟩| = 0.827, |⟨L_z⟩| = 0.635, |⟨P L_z P⟩| (P = t2g projector) = 0.293; gap 42.8 meV.

### E-01: hole count

**Check.** Weights sum to 1.001. n_d = 7(0.854) + 8(0.143) + 9(0.004) = 7.158, so 2.84 holes (2.85 after normalizing), not 2.86. The d7 predominance is unaffected.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Sec. 5
- **Would settle it:** unrounded weights.
- **Summary:** Predominant d7 holds; the printed weights give 2.84–2.85 holes.

### E-02: Jeff = 0.833

**Claim (verbatim).** "From the calculated ground-state wavefunction, we obtain an effective total angular momentum of Jeff = 0.833." (Sec. 5)

**Internal evidence.** No definition or operator is given in v2. The published version [C-013] defines J_eff = L_eff + S with L_eff restricted to t2g; read literally (no sign reversal of L) this gives 1.12 in the ionic check, not 0.833. It was not used to re-judge v2.

**Literature.** In the ideal Jeff = 1/2 state (S = 3/2, L_eff = 1) the projection ⟨Jeff,z⟩ is 1/2 and ⟨S_z⟩ is (1/2)(3/2) + (1/3)(1/2) − (1/6)(1/2) = 5/6 = 0.833. With Jeff = S + L_eff and L_eff = −P L P, the reviewer's ionic model gives 0.827 − 0.293 = 0.53, not 0.833. The opposite sign for L_eff gives 1.12.

**Alternatives.** A different definition (for example a magnitude √(J(J+1)) or a spin expectation value reported as Jeff) or covalency absent from the ionic model. Covalency is unlikely to move 0.53 to 0.83, since the model reproduces the paper's ⟨S⟩, ⟨L⟩ and gap.

**Standard practice.** Define the operator (P-8).

**Strongest reading.** The ground doublet is close to the ideal Jeff = 1/2 doublet.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 5
- **Would settle it:** the operator definition and code that produced 0.833.
- **Summary:** Undefined number; an independent check gives about 0.53, and 0.833 is the ideal spin value.

### E-03: admixture explains enhancement

**Check.** The explanation accounts for a value that is itself not established (E-02); the model that reproduces the other quantities gives Jeff near 0.53, a small departure from 1/2.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** E-02
- **Basis:** paper: Sec. 5
- **Would settle it:** same as E-02.
- **Summary:** There is no established enhancement to explain.

### E-04: predominantly 3d7

**Check.** Fig. 2 matches a Co2+ calculation and Eq. (1) gives 85 % d7.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2; Sec. 5
- **Summary:** Spectra are those of divalent Co.

### E-05: effectively cubic environment

**Claim (verbatim).** "In this chemically disordered system, the Co2+ ions retain an effectively cubic crystal-field environment" (Abstract)

**Internal evidence.** The cubic model reproduces the peak pattern and thermal change. It is not preferred over the ±100 meV models by line shape, and only the negative-sign cases are disfavoured by the 20–150 K data (C-09). "Effectively" is not quantified.

**Literature.** Ref. [31] is a local Jahn–Teller case in a cubic host, showing that XAS can detect such fields when analysed with temperature dependence [C-004].

**Alternatives.** A distribution of low-symmetry fields of order tens of meV, averaging to cubic; not excluded. The published version [C-013] adds "on average", as the arXiv listing does [C-014]; the reviewed PDF does not. Sec. 3 of the reviewed PDF does say the spectra may be a spatial average, but the abstract and Sec. 5 state the conclusion without that limit.

**Standard practice.** P-7, P-12.

**Strongest reading.** The average spectra are compatible with a cubic field, and large uniform negative-sign distortions of 100 meV are disfavoured.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Depends on:** C-09
- **Basis:** paper: Secs. 3, 5
- **Would settle it:** the Δ fit described under C-09.
- **Summary:** Spectra are compatible with cubic symmetry but do not establish it per ion.

### E-06: pseudospin-1/2 doublet

**Claim (verbatim).** "The resulting ground state is a spin–orbit-entangled Jeff = 1/2-like doublet, confirming that the low-energy magnetic degrees of freedom can be described in terms of Co2+ pseudospin-1/2 moments." (Sec. 6)

**Internal evidence.** High-spin Co2+ (Fig. 2) with a Kramers doublet separated by 42 meV in cubic symmetry, and by at least 17.5 meV for the ±100 meV cases (Fig. 3).

**Literature.** Ref. [7] recovers about 73 % of R ln 2 below 15 K and treats the system as effective spin 1/2 [C-001].

**Alternatives.** Larger distortions would still leave a Kramers doublet ground state for d7; its composition would depart from ideal Jeff = 1/2.

**Standard practice.** P-6, P-7.

**Strongest reading.** As written: the low-energy states, on the scale of exchange of about 1 meV, are a single doublet per ion.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, 3
- **Summary:** An isolated Kramers doublet survives every case examined.

### E-07: 10Dq = 0.603 eV

**Check.** The value is a model output; no fit, uncertainty or sensitivity is shown, so three-figure precision is not established. The spectra are consistent with a value near 0.6 eV; the conclusions do not depend on the digits.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Secs. 5, 6
- **Would settle it:** residual against 10Dq.
- **Summary:** About 0.6 eV is consistent; the quoted precision is not demonstrated.

### E-08: platform for disorder studies

**Check.** Follows from E-06 and the random B-site occupancy (A-04).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 6
- **Summary:** Disorder plus an isolated doublet motivates such studies.

## Group E summary

- Verdicts: 3 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
