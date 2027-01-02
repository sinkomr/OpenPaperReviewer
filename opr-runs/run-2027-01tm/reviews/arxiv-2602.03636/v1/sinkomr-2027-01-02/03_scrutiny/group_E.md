# Phase 3: Group E, Scaling analysis

### E-01: α scales linearly with σ

**Claim (verbatim).** "This is confirmed by our experimental data in Fig. 4(c) over a broad temperature range" (p. 5, Fig. 4c)

**Internal evidence.** Seven points from σaa = 1.3 to 3.7×10⁶ S/m lie on a line; 4.1 is near it; 4.4, 4.8 and 5.3 fall away and reverse. The line has slope about 5.7 and x-intercept about 0.7×10⁶ S/m, so θ/E² is affine in σ, not proportional, while α ∝ τ ∝ σ requires proportionality. θ is also not α: the conversion may depend on temperature.

**Literature.** C-002 gives scaling laws as polynomials in conductivity for the analogous nonlinear Hall effect; a constant term is a separate contribution, not part of a τ-linear one.

**Alternatives.** At fixed field the Joule power density is σaa E², so a thermal 2ω signal would also give θ/E² rising with σaa, modulated by the temperature dependence of thermal conductance and optical constants. A linear stretch therefore does not single out magnetization.

**Standard practice.** Error bars and a stated fit range (P-3, P-18).

**Strongest reading.** Over roughly 50–200 K (inferred), θ/E² rises linearly with σaa with a negative offset.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4c
- **Would settle it:** θK2ω/E² versus σaa with error bars, all temperatures labelled, and a fit through the origin tested against an offset.
- **Summary:** Linear over part of the range, with a non-zero intercept and a turnover at low temperature.

### E-02: Deviation is slight and below 20 K

**Claim (verbatim).** "The slight deviation observed below 20 K in Fig. 4(c)" (p. 5)

**Internal evidence.** At σaa = 5.3 the line gives about 26 against a datum of 15.5 (41% low); at 4.8, about 24 against 16.4 (30% low); at 4.4, about 21 against 16.8 (20% low). Matching Fig. 3e amplitudes suggests 30 K lies at σaa ≈ 4.4 (00_extraction, section 3), so the departure may extend above 20 K. The paper does state a deviation, but calls it slight and concludes agreement over a broad range.

**Literature.** None needed.

**Alternatives.** The temperature assignment is this review's inference and is uncertain; the size of the deviation, on which the verdict rests, does not depend on it.

**Standard practice.** Quantify deviations.

**Strongest reading.** The data depart strongly from the fit at low temperatures.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4c and Fig. 3e
- **Would settle it:** Temperature labels on the Fig. 4c points.
- **Summary:** The deviation is not slight: it reaches about 40% and covers the three highest-conductivity points.

### E-03: Deviation caused by Fermi-surface broadening

**Claim (verbatim).** "Fermi-surface broadening becomes non-negligible at these temperatures" (p. 5)

**Internal evidence.** The derivative of the Fermi function has full width about 3.5 k_B T: about 6 meV at 20 K and 60 meV at 200 K. Broadening is smallest below 20 K, where the deviation is, and largest where the data follow the line. The model feature in Fig. 4b is about 0.2 eV wide. The paper ties the effect to a Fermi level near the band edge; that can make broadening matter, but it still matters more at the higher temperatures, which follow the line.

**Literature.** Fermi–Dirac statistics.

**Alternatives.** Temperature-dependent band structure or chemical potential, multiple carrier types, other scattering mechanisms, or a non-magnetic contribution; none is tested.

**Standard practice.** Compute the proposed correction.

**Strongest reading.** A low-temperature deviation exists and is unexplained.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. (2), Fig. 4b and p. 5
- **Would settle it:** A calculation of α(T) with the Fermi distribution, compared with Fig. 4c.
- **Summary:** Thermal broadening shrinks on cooling (about 6 meV full width at 20 K, 60 meV at 200 K), so it cannot explain a departure that appears only on cooling.

### E-04: SMOKE–Hall linear scaling supports interpretation

**Claim (verbatim).** "This interpretation is further supported by the linear scaling between the SMOKE signal and the nonlinear Hall signal [Fig. 4(d)], as both effects share the same relaxation-time dependence" (p. 5, Fig. 4d)

**Internal evidence.** The x-axis is E⊥/E², a field ratio χ/σ, not a Hall current coefficient. The fit has intercept about 6.2, and the two points with no Hall signal have θ/E² of 3.5 and 5.6 (23% and 36% of the 8 K value). Pairing equal θ/E² values in Figs. 4c and 4d, E⊥/E² rises from about 0.1 to 1.7×10⁻³ µm/V and falls to 0.9 as σaa keeps rising, so it is not proportional to σaa.

**Literature.** For the Berry-dipole (intrinsic) part, dividing by the longitudinal conductivity removes τ: C-002 states that in this variable the intrinsic and side-jump parts become disorder independent. In few-layer WTe2, C-001 finds E⊥/E² = ξσ² + η. Neither is proportional to τ, whereas Eq. (2) makes α ∝ τ. A linear relation between the two axes is therefore not what the stated mechanisms predict.

**Alternatives.** Two quantities that both vary with temperature correlate without a common mechanism.

**Standard practice.** Scale each against σ (P-23).

**Strongest reading.** Both signals generally grow on cooling.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** C-002; C-001; paper: Fig. 4c,d
- **Would settle it:** Fit E⊥/E² and θ/E² each against σaa over the same temperatures.
- **Summary:** E⊥/E² does not share the τ dependence of α; the intercept is large and non-zero.

### E-05: Scaling analysis indicates orbital dominance

**Claim (verbatim).** "Theoretical analysis and scaling law identify the orbital contribution as the dominant mechanism to this nonlinear magnetization" (p. 5; abstract)

**Headline flag.** The headline result is orbital dominance (D-06, headline); this claim is about one of its two supports, so it is not counted as headline itself.

**Internal evidence.** Eq. (2) multiplies the sum of the spin and orbital polarizabilities by the same τ. Figs. 4c,d test a σ dependence that both parts share.

**Literature.** None needed.

**Alternatives.** Not applicable.

**Standard practice.** A scaling analysis discriminates only mechanisms with different exponents.

**Strongest reading.** The theoretical analysis indicates orbital dominance within the effective model (D-06); the scaling data are at most consistent with a τ-linear mechanism, which spin and orbital parts share.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. (2), Fig. 4b, p. 5
- **Would settle it:** Drop the scaling part of the statement, or give a scaling form that differs between spin and orbital terms.
- **Summary:** The model supports orbital dominance; the scaling law cannot, since by Eq. (2) spin and orbital parts both scale as τ.

## Group E summary

- Verdicts: 0 Supported, 2 Partially Supported, 0 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
