# Phase 3: Group E

### E-01: current jetting excluded

**Claim (verbatim).** see registry (p. 3)

**Internal evidence.** The test is in Supplementary Note 1, which was not supplied.

**Literature.** Comparing voltage drops at different positions is an accepted test [C-012].

**Alternatives.** Current jetting is not expected to be strong in a narrow Hall bar with this modest anisotropy, but that is a judgement, not a measurement seen.

**Standard practice.** Data from contact pairs at different positions (P-18).

**Strongest reading.** Not assessable.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3
- **Would settle it:** Supplementary Note 1.
- **Summary:** The evidence is in unsupplied material.

### E-02: not weak localization

**Check.** Δσ ≈ 4.5×10⁶ S/m × 13.7 nm = 0.062 S, about 1600 e²/h (e²/h = 3.9×10⁻⁵ S).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The arithmetic and conclusion hold.

### E-03: τinter bound of 12 ps

**Claim (verbatim).** see registry (p. 4)

**Internal evidence.** Recomputed: τ = β·2πh(ε−εF)²/(e⁴υ³) with β = 2.4×10⁴, ε−εF = 2.66 meV, υ = 1.34×10⁵ m/s gives 11.4 ps. But the formula needs µ ≫ ħωc. The first Landau level spacing υ√(2eħB) is 18 meV at 14 T, and the quantum limit is reached at B = µ²/(2eħυ²) = 0.30 T for µ = 2.66 meV. Over almost the whole fit range the assumed regime does not apply. In the quantum limit one node pair gives Δσ = e³υτB/(4π²ħ²) ≈ 2×10⁵ S/m at 14 T with τ = 11.4 ps, 23 times less than the 4.7×10⁶ S/m fitted.

**Literature.** Son and Spivak state the semiclassical equations are valid if µ ≫ ħωc [C-001]; Burkov treats a weak field [C-002]. υ and µ = 15.4 meV in ref. 12 come from a surface Weyl-orbit fit, and its τq = 0.34 ps at 13.7 nm is for a surface orbit at 2.5 K [C-003].

**Alternatives.** With µ = 15.4 meV the same formula gives about 380 ps and a quantum limit near 10 T; τ scales as (ε−εF)², so the "lower bound" is set by the chosen node energy.

**Standard practice.** A validity check of the regime (P-17) and uncertainty on ε−εF (P-12).

**Defence.** The paper uses the value only as a lower bound, to argue τinter ≫ τintra (p. 4). In the quantum-limit form the same β at 14 T would need τ of order 270 ps, which is longer still, so the inequality is not shown to be false. But that form is linear in B while the fitted curve is quadratic, and the number of contributing node pairs is not fixed. The 12 ps bound is therefore not established, rather than shown wrong.

**Strongest reading.** No intervalley lifetime can be extracted from these data with this formula and node energy.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 4; C-001
- **Would settle it:** Transport theory for the calculated tilted nodes in the quantum regime, with node energies fixed by an independent probe.
- **Summary:** The weak-field formula is used far inside the quantum limit set by the paper's own numbers.

### E-04: negative MR due to the chiral anomaly

**Claim (verbatim).** see registry (p. 4)

**Internal evidence.** NLMR at H ∥ I is seen (B-01). The attribution rests on the τ estimate (E-03), the αM calculation (E-05) and the exclusion of AMR (F-02), none of which carries it. Negative MR of comparable size also appears at H ⊥ I (−0.18 for α = 90° and −0.10 for α = 0° at 25 K, Fig. 4a), where E·B = 0.

**Literature.** Takiguchi et al. attribute linear NLMR in higher-quality SrRuO3 films to the anomaly [C-006]. Rao et al., which the paper cites as agreeing (ref. 37), report negative MR with H ∥ I and attribute it to suppression of spin fluctuations near Tc and to AMR at low temperatures [C-005].

**Alternatives.** Suppression of spin-disorder scattering (negative, near isotropic), noncrystalline AMR with ρ∥ < ρ⊥, crystalline AMR, and M reorientation. None is separated from the anomaly.

**Defence.** At 2 K the H ⊥ I MR is near zero (+0.03 and −0.03) while the H ∥ I MR is −0.28 and −0.15 (Fig. 4a), the contrast an anomaly would give. AMR gives the same kind of contrast, and a near-zero H ⊥ I value can be a sum of terms of opposite sign, so the contrast does not single out the anomaly.

**Standard practice.** Isotropic-part subtraction, angular width of the NLMR, dependence on Fermi level or thickness (P-9, P-19).

**Strongest reading.** A negative MR that is larger with H ∥ I than with H ⊥ I is observed; a chiral-anomaly contribution is possible but is not isolated by these data.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(a); p. 4; C-001; C-005
- **Would settle it:** Show a contribution that follows (E·B)² after isotropic and AMR terms are measured, for example above and below a controlled node position.
- **Summary:** The data do not separate an anomaly from ordinary magnetic sources of negative MR.

### E-05: unified picture through Weyl-node tuning

**Claim (verbatim).** see registry (p. 4; Abstract)

**Internal evidence.** Fig. 5(d) has no node within about 50 meV at αM = 22.5° (closest ≈ 54 meV), as at 45°. The paper argues that a 50 meV distance suppresses the anomaly at α = 45°. The α = 22.5° device with H ∥ I (αM = 22.5° if M follows H) nevertheless shows Δρxx/ρxx = −0.14 (2 K, 12 T), more than four times the α = 45° value (−0.03) and more than α = 90° (−0.13), where the calculation has a node near 1 meV. The text does not discuss α = 22.5° in this comparison.

**Literature.** No outside source is needed.

**Alternatives.** M may lag H (D-01). For H at 22.5° from [001]o at 12 T, the uniaxial estimate puts the in-plane projection of M near 29° and M about 19° out of the plane, not closer to [001]o; no calculated angle covers this state. The lag would leave the comparison untestable, not confirmed. Noncrystalline AMR gives an MR at H ∥ I that varies with α without Weyl nodes.

**Standard practice.** A prediction of Δρ for each α from the node set, compared with all four devices (P-10).

**Strongest reading.** The calculation shows nodes move with M; it does not account for the measured α dependence.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 3 (α = 22.5°, 45°, 90°); Fig. 5(d)
- **Would settle it:** Computed magnetoconductivity versus α and φ with the actual M direction, against all devices.
- **Summary:** The α = 22.5° device shows large negative MR where the calculation puts no node near the Fermi level.

### E-06: domain walls negligible

**Check.** At 12–14 T the walls are annihilated [C-008], and ref. 18 finds little change on field reversal [C-007]. The stated margin of more than tenfold is not clear: Klein et al.'s 10⁻¹⁵ Ω m² per wall at 200 nm spacing gives about 0.5 µΩcm, a factor of four below 2 µΩcm.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Walls are absent at high field, whatever the zero-field margin.

### E-07: built-in field dictates Hall angle dependence

**Claim (verbatim).** see registry (p. 4)

**Internal evidence.** Two problems. Fig. 3 plots Δρyx = ρyx(H) − ρyx(0), so a field-independent anisotropy term cancels and cannot set its φ dependence. And E = Δρa(â·j)â with â ∥ [001]o and Δρa = +1.8 µΩcm makes ρ larger for j ∥ [001]o, while Fig. 1(d) has ρ smallest there (α = 0°) and largest at α = 90°. The isotropic term, the largest, is omitted.

**Literature.** Genish et al. find the same ordering, [1-10]o above [001]o [C-011]. The link to tilted nodes is in Supplementary Note 4, not supplied.

**Alternatives.** The φ dependence of Δρyx follows from magnetic (M-dependent) terms.

**Standard practice.** A full resistivity tensor with isotropic, crystalline and M terms (P-20).

**Strongest reading.** The zero-field Hall offset at tilted current directions comes from resistivity anisotropy.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1(d); Fig. 3; p. 4; C-011
- **Would settle it:** Write the tensor model and overlay it on Fig. 3.
- **Summary:** A field-independent term cancels in Δρyx, and the stated axis has the wrong sense.

### E-08: Hall proportional to sin α

**Claim (verbatim).** see registry (p. 4)

**Internal evidence.** In E = Δρa(â·j)â the magnitude |Ea| = Δρa j |cos α| itself depends on α. Its component perpendicular to j is |Ea| sin α = Δρa j sin α cos α = (Δρa j/2) sin 2α, which is the paper's Fig. 1(d) fit. The claim as written, with |Ea| in it, is correct. Traced 2 K Δρyx amplitudes have A(22.5°)/A(45°) = 0.74, near sin 2α (0.71).

**Literature.** No outside source is needed.

**Alternatives.** None for the projection. The φ dependence of Δρyx is a separate matter (E-07).

**Standard practice.** Elementary tensor projection (P-4).

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1(d); p. 4
- **Summary:** |Ea| sin α contains cos α through |Ea| and equals the sin 2α form.

### E-09: chiral-anomaly-dominant regime below 25 K

**Claim (verbatim).** see registry (p. 4, Fig. 4(a))

**Internal evidence.** The growth of |ΔMR| comes from H ⊥ I (C-02). For α = 90°, ΔMR at 100 K (−0.125) equals its 2 K value (−0.124), so the size does not mark a new regime there.

**Literature.** No outside source is needed.

**Alternatives.** Freezing out of spin fluctuations and growing mobility change both channels below 25 K. The T² resistivity (Supplementary Note 5) is not supplied.

**Standard practice.** A quantity specific to the anomaly tracked versus T (P-19).

**Defence.** ΔMR, the quantity the sentence names, does rise below 25 K for both devices (Fig. 4a, lower panel; p. 3), so the data do not contradict the rise. They do not show that it marks an anomaly-dominated regime.

**Strongest reading.** Something changes in the H ⊥ I response below 25 K.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4(a)
- **Would settle it:** Separate T dependences of the isotropic and anisotropic MR.
- **Summary:** The rise is in the wrong channel for a growing anomaly, and is not unique to low T.

## Group E summary

- Verdicts: 3 Supported, 0 Partially Supported, 3 Unsupported, 2 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: E-03, E-04, E-07
- Registry changes made in this phase: E-09 headline flag set to no (same reason as C-02)
