# Scrutiny, group E: Electronic structure and phonons

### E-01: SOC splitting at Γ

**Check.** Fig. 1(e) inset shows the level near −1.05 eV splitting to about −0.9 and −1.35 eV. The sentence omits the twofold set.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 1(e), S2(a)
- **Summary:** The inset shows a split of about 0.4–0.45 eV into a fourfold and a twofold set.

### E-02: Band inversion at L

**Claim (verbatim).** "which splits due to SOC. This indicates a possibility of band inversion" (II.c, Fig. S2(b))

**Internal evidence.** Fig. S2(b) shows a spot of differing J character on a band at L about 1 eV above EF. No parity or orbital-ordering analysis is given.

**Literature.** Not checked beyond C-002.

**Alternatives.** An avoided crossing mixes characters without changing topology.

**Standard practice.** Parity eigenvalues or an invariant (P-17).

**Strongest reading.** A SOC-gapped crossing with mixed character exists at L well above EF.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Fig. S2(b)
- **Would settle it:** Parity products or Z2 indices.
- **Summary:** An orbital-character exchange is suggested by the plot but not quantified.

### E-03: Dynamical stability

**Check.** Fig. S3(a) shows no negative frequencies along the high-symmetry paths with a 4×4×4 q mesh.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S3(a)
- **Summary:** No imaginary branches appear on the plotted paths.

### E-04: Calculations agree with experiment

**Claim (verbatim).** "The theoretically estimated λe−ph ≃ 0.67, which gives a superconducting transition temperature Tc ≃ 3.56 K (details in SM [46]). All these calculations are in good agreement with our experimental values" (II.c; Abstract)

**Internal evidence.** Fig. S4 shows the cumulative λ reaching about 0.67. Allen–Dynes with µ* = 0.13 gives 3.56 K against 3.74–3.80 K measured. The experimental λ uses the same µ*, so the two λ values share that assumption. Eq. 5 as printed lacks a factor 2 (λ = 2∫α²F/ω dω) against Eqs. 4 and 7; Fig. S4 agrees with the stated 0.67.

**Literature.** Ref. [47] could not be read [C-008].

**Alternatives.** Agreement within 5% in Tc partly reflects the choice of µ*.

**Standard practice.** Convergence with q mesh is not shown; broadening dependence is.

**Strongest reading.** An electron–phonon calculation with a conventional µ* is compatible with the measured Tc and λ.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. S3, S4; SM Eqs. 4–7
- **Summary:** λ 0.67 against 0.66 and Tc 3.56 K against 3.74 K agree, with µ* chosen as 0.13.

### E-05: Calculations substantiate topology

**Claim (verbatim).** "perform complementary band-structure and phonon calculations, which further substantiate the presence of a non-trivial band topology in SnAs." (I)

**Internal evidence.** The calculations show SOC splitting and a possible inversion at L about 1 eV above EF. No Z2 index, parity analysis or slab calculation appears, and II.c says SOC matters little for superconductivity.

**Literature.** Sharma et al. report Z2 invariants and surface states for SnAs [C-002]; that is their result, not one substantiated by these calculations.

**Alternatives.** Band splitting and mixed character occur in trivial materials.

**Standard practice.** P-17.

**Strongest reading.** The calculations are compatible with, but do not test, published topological classifications.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: II.c; C-002
- **Would settle it:** Z2 indices and parity analysis.
- **Summary:** No topological invariant or surface state is calculated in this paper.

## Group E summary

- Verdicts: 3 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-04, E-05
- Registry changes made in this phase: none
