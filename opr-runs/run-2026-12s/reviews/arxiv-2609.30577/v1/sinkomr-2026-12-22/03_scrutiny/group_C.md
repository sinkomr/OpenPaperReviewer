# Phase 3: Group C, Shared critical geometry

### C-01: Both gaps close at θ = 0

**Check.** At θ = 0 both angles vanish whatever δθ is, so both gaps close. This is a property of the multiplicative parameterization: at that point δθ has no effect at all.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: §2.3; Eqs. 2-6
- **Summary:** With θu = (1±δθ)θ, θ = 0 makes both angles zero.

### C-02: Both invariants detect inversion restoration

**Claim (verbatim).** "both detect the same critical restoration of inversion symmetry" (§2.3, p. 10)

**Internal evidence.** Two cases follow from the paper's equations. (i) δθ = 0, θ ≠ 0: the two rotors are equivalent, the finite-frequency couplings are equal (|A/B| = 1, gap closed) while the static determinant stays gapped. (ii) θu = −θl ≠ 0, average angle zero: S7 (Eq. 43) shows the static gap closed for every θ, while S3 (Eq. 26) gives a finite-frequency transition only where δ4² = δ5², which Fig. S6 places at θ = 0 alone. So restoring the symmetry closes the finite gap without a static transition, and an average angle of zero closes the static gap without a finite-frequency transition.

**Literature.** No cited source claims a general link.

**Alternatives.** The coincidence is produced by the parameterization: θ multiplies both the average angle and the asymmetry, so θ = 0 removes both at once. §2.3 says as much ('a structural consequence of this parameterization'), but the abstract and this sentence do not.

**Standard practice.** Not marked headline: the abstract wording is judged in C-03. A symmetry-controlled transition should survive a change of parameterization (P-9).

**Strongest reading.** In the one-parameter family θu,l = (1±δθ)θ at fixed δθ ≠ 0, both gaps close at θ = 0, where inversion symmetry is restored.

**Severity.** Minor: the sentence refers to that point, and the paper says in the next paragraph (§2.3, p. 10) that the shared transition is 'a structural consequence of this parameterization' with a general proof open, and repeats the condition in §3 (p. 16). The unqualified abstract wording is judged in C-03.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §2.2; supplement S3 (Eqs. 21-26), S7 (Eq. 43), S4
- **Would settle it:** Map both gaps over independent (θu, θl); the loci of gap closing show at once whether they coincide beyond the point θu = θl = 0.
- **Summary:** Both invariants change at θ = 0 in the chosen family; inversion restored by δθ = 0 moves only one, a dependence on parameterization that §2.3 states.

### C-03: Common symmetry-controlled critical geometry

**Claim (verbatim).** "the two channels undergo topological transitions at a common symmetry-controlled critical geometry" (Abstract)

**Internal evidence.** C-01 establishes the common point at θ = 0 for the chosen family. C-02 shows it is not tied to inversion symmetry or average angle in general. Each invariant also has further transitions the other lacks (w at ±π/7, n near ±0.45π).

**Literature.** No prior work found that states this link; the search was limited.

**Alternatives.** Parameterization artefact: at θ = 0 the structure is the single straight-rotor configuration.

**Standard practice.** Tier 3 wording needs invariance under reparameterization, which is not tested; the authors state that a general proof is open. §2.3 and §3 limit the statement to this parameterization; the abstract drops that condition, which is why the finding stays Major.

**Strongest reading.** For θu,l = (1±δθ)θ both invariants have a transition at θ = 0, among other transitions they do not share.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: §2.3; supplement S3, S7; Figs. S6, S15
- **Would settle it:** Same two-angle gap map as C-02.
- **Summary:** A shared closing point exists in one parameterization; it is not controlled by inversion symmetry alone.

## Group C summary

- Verdicts: 1 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-03
- Registry changes made in this phase: none
