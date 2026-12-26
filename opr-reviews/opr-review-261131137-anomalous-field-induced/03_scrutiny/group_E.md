# Group E: Single-ion analysis of γ(H)

Re-read before writing: Sec. II.d (pp. 5-6), Fig. 3(a) at 250 dpi, Supp. d (Tmax analysis), reference deep-dive `04_references/ref_31.md`.

### E-01: γ(H) should be proportional to A↑(0,0,H)

**Claim (verbatim).** "γ(H) should be proportional to A(H)." (II.d, p. 5)

**Internal evidence.** Asserted, with the justification that "a detailed calculation of γ(H) can not be found in the literature".

**Literature.** Costi [C-001, full text] computes the impurity spectral density at the Fermi level, which the Friedel sum rule ties to the phase shift: A↑(0,0,H) = sin²δ↑(H)/(π²N(0)), with A(0,0,0) = 1/π for any TK. The specific heat is not calculated in [31], and the proportionality is not stated there. Because γ(0) ∝ 1/TK while A(0,0,0) is independent of TK, A at the Fermi level is not a quasiparticle density of states in the sense that sets γ; the two need not share a field dependence. The paper's own reference [32] (Rajan, Lowenstein, Andrei) states in its abstract that "the impurity magnetization, susceptibility, and specific-heat curves are obtained as functions of the temperature for different magnetic fields" [C-003], so an exact single-ion γ(H) appears to exist in the cited literature.

**Alternatives.** The good agreement in Fig. 3(a) could arise because any monotonically falling curve with two free scale factors fits a monotonically falling γ(H); the agreement then does not test single-ion physics.

**Standard practice.** P-58 (model choice justified) departs.

**Strongest reading.** A↑(0,0,H) can serve as an empirical template for the shape of γ(H); its field scale is not the single-ion Kondo field scale without a calculation of γ(H) itself.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: II.d, p. 5; C-001; C-003
- **Would settle it:** fitting γ(H) with the Bethe-ansatz specific heat in field for the S = 1/2 Kondo model (as in [32]) instead of the spectral density.

### E-02: Very good agreement of γ(H) with Costi's A↑(H)

**Claim (verbatim).** "Figure 3(a) shows a very good agreement between the theoretical A(H) taken from Fig. 2 of [31] and the scaled experimental γ(H)." (II.d, p. 5)

**Internal evidence.** Fig. 3(a): ten γ values from 0.3 to 8 T (H/H*γ = 0.13-3.6) lie on the scaled dashed curve within a few percent after choosing α = 13.8 and H*γ = 2.25 T. The 0.3 and 0.5 T points lie in or at the edge of the ordered phase (C-03). The γ values carry the unreported uncertainty of the nuclear subtraction (D-04). The abstract states this result as a phenomenological description, which is what Fig. 3(a) shows.

**Literature.** The theoretical curve is Costi's Fig. 2 inset [C-001]; it is reproduced faithfully as far as can be judged by eye (A↑ falls from about 0.16 at H = 0 to about 0.02 at H/TK ≈ 4.5).

**Alternatives.** Two scale factors on a monotonic curve guarantee a reasonable fit; the agreement is a description, not a test (E-01).

**Standard practice.** No residuals, no parameter uncertainties (P-60, P-63 depart). These limit what the field scale can be used for, not the statement that the curve describes the data.

**Strongest reading.** As written, as a phenomenological description with two adjustable scales.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-03: TK definitions in [31] and [32] correspond

**Claim (verbatim).** "We checked that the definition of TK in [31] corresponds to the definition in [32]." (II.d, p. 5)

**Internal evidence.** Asserted; the check is not shown.

**Literature.** [31] defines TK from the half-width at half-maximum of the T = 0 Kondo resonance [C-001]. [32] was reached only as an abstract [C-003], which does not state its TK definition.

**Alternatives.** Kondo-scale definitions in the literature differ by factors of order unity; a mismatch would shift TK,γ(0) relative to TK,Hγ and so affect E-06.

**Standard practice.** Not applicable.

**Strongest reading.** Cannot be judged from what was available.

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-001; C-003
- **Would settle it:** the definition of TK in [32] set against Costi's HWHM definition, with the conversion factor stated.

### E-04: TK,γ(0) = 3.96 K from γ = 2.2 J/mol K²

**Check.** With γ = πR/(3TK): π × 8.314/(3 × 3.96) = 2.199 J/mol K², so the arithmetic is right. The relation is attributed to [31], which does not contain it (ref_31.md); it is the standard Bethe-ansatz result for the S = 1/2 model in one common TK convention, and [32] was reached only as an abstract, so the convention could not be checked. The quantity follows from the stated relation; its meaning depends on E-03.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-05: g ≥ 1.6 and TK,Hγ* = 2.42 K

**Check.** msat = g/2 µB with msat ≥ 0.8 µB gives g ≥ 1.6. With µB/kB = 0.6717 K/T, 2.25 T × 0.6717 = 1.51 K and × 1.6 = 2.42 K, as stated. The arithmetic is correct; its physical meaning depends on E-01 (whether H*γ is a Kondo field).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### E-06: The small field scale reflects an enhanced field sensitivity of the effective mass

**Claim (verbatim).** "indicating that the real origin of this small field scale is an enhanced sensitivity of the quasiparticle effective mass to magnetic field." (II.d, p. 6)

**Internal evidence.** The argument is that recovering TK,γ(0) = 3.96 K from H*γ would need g = 2.62 (msat = 1.31 µB), larger than "any direct estimation of msat". But the supplement's own Schottky analysis gives msat = 1.04 µB (Supp. d), i.e. g ≈ 2.1 and TK,Hγ ≈ 1.51 × 2.08 = 3.1 K, within about 20% of 3.96 K. The field orientation of the specific-heat sample is not stated, and the moment is anisotropic by a factor of two (0.8 vs 0.44 µB, Supp. c), so the relevant g is uncertain by up to that factor.

**Literature.** E-01: H*γ comes from a spectral-density template, not from γ(H) of the Kondo model [C-001]; E-03: TK conventions unchecked [C-003].

**Alternatives.** (i) The gap between 2.4-3.1 K and 3.96 K is within the uncertainty from the g-factor, the TK convention and the proxy curve. (ii) Lattice effects (intersite correlations, the nearby suppressed order) could change the field scale; the paper's interpretation is one of these, not singled out.

**Standard practice.** P-4 (uncertainty carried into derived scales) departs; P-16 departs (msat values not reconciled).

**Strongest reading.** The field scale fitted to γ(H) corresponds to a Kondo temperature of 2.4-3.1 K depending on the g-factor used, somewhat below the 3.96 K from γ(0); the cause is not identified.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: II.d; Supp. d (msat = 1.04 µB); C-001
- **Would settle it:** γ(H) for field along the measured easy axis on an oriented crystal, compared with the Bethe-ansatz γ(H) using the measured g.

## Group E summary

- Verdicts: 3 Supported, 0 Partially Supported, 2 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: E-01 and E-02 (F-04, F-13: H*γ as a Kondo field scale)
- Registry changes made in this phase: none
