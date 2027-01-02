# Group B

### B-01: c_q extraction

**Claim (verbatim).** "Away from these regions, the MIM data can be inverted to obtain 𝑐𝑞 and 𝜎𝑥𝑥 [Fig. 2(e)]." (II, p. 5)

**Internal evidence.** Fig. 2e: compressible c_q ≈ 0.2–0.75 µF/cm². With c_b = 3.5ε0/30 nm = 0.103 µF/cm², c_q = 0.58 µF/cm² (the 0.15 eV/V background of S4) means a gate capacitor 15 % below geometric (0.58/0.68 = 0.85).

**Literature.** Capacitance of graphene on hBN at 12 T stays close to the geometric value between Landau-level minima, and exceeds it near half fillings (negative c_q) [C-001]. A 15 % reduction there is not seen; a reduction under 2 % needs c_q above about 5 µF/cm². Static μ measurements find μ falling with ν within Landau levels [C-002]. Both are other devices at higher field. Independently of them, Landau-level spacing caps the total μ rise (B-02), so the compressible-region c_q must be well above the fitted values.

**Alternatives.** MIM depends on c_q only through its series combination with the tip and gate capacitances, so for large c_q the inversion is ill-conditioned (S3.3 says trajectories converge). Errors in gain, offset, tip height or spatial averaging would then be absorbed into c_q. None is bounded.

**Standard practice.** No validation of the inversion on a state of known c_q, no uncertainty band on Fig. 2e (P-9, P-11).

**Strongest reading.** Structure in the fitted c_q follows Landau-level fillings, so MIM is sensitive to compressibility changes; the numbers are effective fit parameters, not the quantum capacitance.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e, S3.3, S4; C-001; C-002
- **Would settle it:** Co-measure transport capacitance on the same device, or invert a state of known c_q; give c_q uncertainty bands.
- **Summary:** Fitted c_q is about an order of magnitude below what graphene capacitance data allow.

### B-02: μ and gaps

**Claim (verbatim).** "allowing MIM to extract the chemical potential and thermodynamic gaps of QH states" (Abstract; II, Fig. 2f,g)

**Internal evidence.** The paper’s own numbers disagree. It identifies Δ±2 ≈ 150 meV with ℏω_B (p. 6), so ν = ±3, inside the N = ±1 levels, should differ by at most about 0.30 eV; even adding all integer gaps of Fig. 2g gives only 0.41 eV. Fig. 2f reads 0.97 ± 0.06 eV. About 0.40 eV of this is the 0.15 eV/V "smooth background" integrated over 2.7 V; plateau flanks outside the integration windows add more.
The integer gaps also reproduce as (0.86 − 0.15 eV/V) × width of the V_G window where MIM-Re is in the noise: 0.21 V → 149 meV (ν=±2); 0.085 V → 60 (ν=0); 0.045, 0.03 V → 32, 21 (ν=±1). The 0.86 is c_q fixed at its detection limit (an upper bound), so the number is a plateau width set by a noise threshold.

**Authors’ best reply.** Charge conservation: with c_b fixed, plateau positions in V_G set how far μ must rise. But physical μ (at most ±0.1–0.2 eV at ν=±2) then needs c_b ≈ 0.08 µF/cm², against 0.103 for the stated 30 nm hBN. So c_b or μ is wrong.

**Literature.** Capacitance data give μ(n) flat between integers, Δ±2 near 100–110 meV at 8 T and Δ0, Δ±1 of order 2–15 meV (read from Fig. 4b) [C-001], with μ staying within about ±0.2 eV even at 12 T (Fig. 4a); √2ħv_F/l_B = 115 meV for v_F = 1.12×10⁶ m/s [C-006]. Static measurements show small, falling μ within levels [C-002].

**Alternatives.** Localized states that cannot charge at GHz frequencies widen the MIM plateau without being part of the gap; nothing excludes this (P-12). An error in c_b (nominal hBN thickness, ε⊥) or in c_q scales every value.

**Standard practice.** A thermodynamic gap needs a static or demonstrably equilibrated measurement [C-002]; error bars include background and window choice only.

**Strongest reading.** MIM-Re and MIM-Im locate the incompressible fillings, and plateau widths rank the states (±2 > 0 > ±1 > fractions). Absolute μ and gaps are not established.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** B-01
- **Basis:** paper: Fig. 2f,g, S4; C-001; C-002; C-006
- **Would settle it:** Compare with μ measured statically on the same stack, and correct the inversion until Fig. 2f agrees with the Landau-level energies.
- **Summary:** μ spans two to three times what the paper’s own gaps allow; integer gaps are plateau widths, above benchmarks.

### B-03: agreement with literature

**Claim (verbatim).** "The extracted energy gaps at 𝐵 = 8 T are consistent with literature values [36,37], supporting the validity of our model." (II, p. 6)

**Internal evidence.** No literature values are quoted or plotted.

**Literature.** Ref. 36 reports transport activation gaps of broken-symmetry states only; its ν=0 slope g⊥ ≈ 23 corresponds to about 11 meV at 8 T [C-003] against 60 meV here (activation gaps are lower bounds on the thermodynamic gap). Ref. 37 gives 53 meV for ν=0 at higher field on an hBN-aligned-type sublattice gap device and no ν=±2 gap [C-002]. Neither supplies Δ±2, the largest gap and the one the polarizability comparison uses. Ref. 35, cited nearby, gives Δ±2 ≈ 100–110 meV and Δ0, Δ±1 several times smaller than here [C-001].

**Alternatives.** Gaps depend on disorder and substrate alignment, so the ZLL values alone could differ between devices; this does not cover Δ±2, a single-particle cyclotron gap.

**Standard practice.** A table of values with fields and methods is the normal support for this sentence.

**Strongest reading.** Orderings and rough scales of some zeroth-level gaps are comparable with Ref. 37.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2g; C-001; C-002; C-003
- **Would settle it:** Tabulate each gap against published values at the same field.
- **Summary:** The cited and neighbouring measurements do not bear out the gap values.

### B-04: negative c_q near ν=1

**Claim (verbatim).** "each colored experimental point lies outside its corresponding dome, indicating 𝑐𝑞 < 0 within this charging model" (S5, p. S14)

**Internal evidence.** Fig. S5c: the polarization offsets P1–P3 are chosen within the plateau range, one per point, and the domes are only for those choices.

**Literature.** Negative compressibility in graphene Landau levels is established [C-001; C-002].

**Alternatives.** A slightly larger P would place each point inside its dome; spin-texture dynamics (named by the paper) is another route.

**Standard practice.** P would need to be fixed independently at each V_G.

**Strongest reading.** For the P values chosen, the points fall outside the c_q > 0 envelope; the paper itself calls both explanations open.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S5; C-001; C-002
- **Would settle it:** Temperature, field and frequency dependence, as the paper proposes.
- **Summary:** The sign inference depends on a freely chosen polarization offset.

## Group B summary

- Verdicts: 0 Supported, 1 Partially Supported, 0 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02
- Registry changes made in this phase: none
