# Group E: SHG and electrostriction

Re-read: pp. 12–13, Fig. 4g–i (p. 27), Suppl. Notes 9–10 (pp. 39–43), Figs. S6–S7 (pp. 53–54).

### E-01: ΔI_SH/I0 follows E(t), ≈ −3% at −0.3 MV/cm, linear

**Check.** Fig. 4h shows the SH change tracking E(t) and Fig. 4i a linear dependence up to ~0.25 MV/cm reaching ~0.03; Fig. S6 confirms the detected 400-nm signal is quadratic in probe power. The plotted field range in Fig. 4i ends near 0.25 MV/cm, slightly below the quoted −0.3 MV/cm, which the delay trace (Fig. 4h, right axis) supports. The observation holds.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### E-02: θ dependence consistent with 3m symmetry

**Check.** Fig. S7 shows ΔI_SH/I0(0) following cos θ, maximal at 0°, zero at 90°, reversed at 180°, as Eq. (S12) predicts for a z-polarized probe. The scatter (e.g. the 0° point below the 15° points) is moderate. Consistent with the stated symmetry argument.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-03: ΔP_NL/P0 = ½ ΔI_SH/I0 ≈ −1.5%

**Check.** For a small change, I ∝ |P|² gives ΔP/P = ½ ΔI/I; ½ × 3% = 1.5%. This is the definition of ΔP_NL/P0 used in the paper, and the arithmetic holds. It assumes the THz field changes only the SH source amplitude and not the propagation of the SH (phase mismatch over 0.5 mm, Q-17); that assumption is examined under E-05.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-04: SHG change comparable to the linear dielectric response

**Claim (verbatim).** "The magnitude of the SHG response is consistent with that expected from the linear dielectric response." (Suppl. Note 9, p. 42)

**Internal evidence.** Recomputed: ε0(ε33 − 1)E/P_S = 8.854 × 10⁻¹² × 29 × 3 × 10⁷ / 0.7 = 1.10%, as stated, against 1.5% from SHG. The field used is the free-space field; at normal incidence on the x-cut crystal the internal field is reduced by about 2/(1+n_THz) ≈ 0.32–0.38 (n_THz ≈ 4.2–5.3, from the paper's own dispersion or ε33 = 28.6 [C-006]), which lowers the expected value to ~0.35–0.42%, three to four times below the SHG value. The static ε33 is used at 1.7 THz, where the paper's own model gives ε ≈ 18.

**Literature.** ε33 = 28.6 at constant stress [C-006].

**Alternatives.** Not applicable; the issue is the normalization.

**Standard practice.** P-37.

**Strongest reading.** With the incident field and the static dielectric constant, the SHG-derived ΔP is of the same order as ΔP from the linear dielectric response; with the internal field it is several times larger. "Consistent" holds only at order-of-magnitude level.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Suppl. Note 9; C-006
- **Would settle it:** The comparison redone with the internal field and ε at 1.7 THz.

### E-05: Assumption ΔP3/P_S ≈ ΔP_NL/P0

**Claim (verbatim).** "Assuming that ∆PNL/P0 reflects the relative change in P3, i.e., ∆P3/PS ~ ∆PNL/P0, we estimate the effective electrostriction coefficient" (p. 13)

**Internal evidence.** This is stated as an assumption and not tested. It requires χ(2) to scale linearly with P3, with no electronic (EFISH, χ(3)-type) contribution of its own. Suppl. Note 9 itself lists EFISH in many non-ferroelectric media (liquids, BBO, GaP, SrTiO3), where the SH modulation is not a change of spontaneous polarization. In a 0.5-mm crystal with no phase matching, a THz-induced index change (D-01) also changes the SH phase mismatch, which can modulate I_SH without any change in P_NL.

**Literature.** Wemple et al. [44] relate the linear EO effect to a quadratic effect biased by P_S [C-002, abstract], which supports a proportionality between optical nonlinearity and P in the static case; it does not separate electronic and lattice contributions at 1.7 THz.

**Alternatives.** Electronic EFISH; phase-mismatch modulation; both odd in E. Not excluded.

**Standard practice.** P-8, P-33.

**Strongest reading.** If χ(2) ∝ P3 holds dynamically, ΔP3/P_S ≈ −1.5%; the assumption is plausible from static arguments but not established for this measurement.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 13; Suppl. Note 9 (EFISH list; 0.5-mm transmission geometry); C-002
- **Would settle it:** A separation of the electronic and ionic contributions to the SH modulation (e.g. its frequency dependence across the THz spectrum, or comparison with a non-ferroelectric reference crystal in the same geometry), and a check that the SH phase mismatch is unchanged.

### E-06: Q33 = 2.03 × 10⁻³ m⁴/C², eight times below static (headline)

**Claim (verbatim).** "we obtain a magnitude of Q33 = 2.03 × 10−3 m⁴/C², which is eight times smaller than the estimated static value ~ 1.65 × 10⁻² m⁴/C² (Supplementary Note 10)." (p. 13; Abstract)

**Internal evidence.** Recomputed: Q33 = (Δc/c)/(2 P_S ΔP3) with ΔP3 = 0.015 × 0.71 = 0.0107 C/m² reproduces 2.03 × 10⁻³ only if Δc/c = 3.07 × 10⁻⁵, i.e. the rocking-curve strain (1.43 × 10⁻⁵ at 0.14 MV/cm) scaled linearly to 0.3 MV/cm. This scaling is not stated. The static value recomputes: 6 pm/V / [2 × 0.71 × 8.854 × 10⁻¹² × 29] = 1.65 × 10⁻² m⁴/C²; with the other static d33 the paper cites (16 pm/V [38]) it would be 4.4 × 10⁻². The ratio of the two values reduces to (d33,eff / d33,static) × (ΔP_dielectric / ΔP_SHG) = (1/6) × (1.1/1.5) ≈ 1/8.2. So the "eightfold departure" is the d33 discrepancy of B-05 multiplied by the E-04 ratio. It inherits: the incident-field normalization of d33 in the z-cut geometry (internal c-axis field ≤ ~0.06–0.10 of incident, B-04); a different normalization for the x-cut SHG sample (≈ 0.3); the untested E-05 assumption; and the factor-2.7 spread in static d33. Correcting the two field normalizations alone would change the ratio Q33,eff/Q33,static from about 0.12 to about 0.4–0.7 (reviewer's estimate: d33 per internal field ≈ 10–17 pm/V, Δc/c ≈ 1.0–1.7 × 10⁻⁴ at the x-cut internal field of ~0.1 MV/cm, hence Q33 ≈ 0.7–1.1 × 10⁻²).

**Literature.** P_S = 0.71 C/m² [C-002]; d33 = 16.2 pm/V and ε33 = 28.6 [C-006]; 6 pm/V [37] not verified (C-001 abstract gives no value).

**Alternatives.** Field normalization and choice of static d33 can account for the difference.

**Standard practice.** P-3, P-4, P-37, P-52: derived coefficients with propagated uncertainties, consistent normalization between samples.

**Strongest reading.** With the paper's normalizations, the effective Q33 computes to 2.0 × 10⁻³ m⁴/C². That it departs markedly from static polarization–lattice coupling is not established; the departure is within what field normalization and the spread of static d33 can produce.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-05, E-05
- **Basis:** paper: p. 13; Suppl. Note 10; Suppl. Note 5; C-006; C-002
- **Would settle it:** Q33 recomputed with internal fields for both geometries and with uncertainties on every input, including the range of static d33.

### E-07: Ultrafast polarization–lattice coupling not described by its static counterpart

**Check.** Rests entirely on E-06's departure, which is not established. Hedged ("suggests").

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-06
- **Basis:** paper: p. 13
- **Would settle it:** As for E-06.

### E-08: Polariton response may modify the effective electrostriction

**Check.** Hedged ("may"); no mechanism or estimate is given, and it depends on E-07 and on the polariton resonance of C-10. Nothing in the paper tests it.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-10, E-07
- **Basis:** paper: p. 13
- **Would settle it:** A model of the polariton contribution to strain and SH modulation compared with the measured magnitudes.

### E-09: BaTiO3 polarization–strain decoupling under above-gap excitation [45]

**Check.** Hoang et al. [45] (C-013, full text) report that "upon above-bandgap laser excitation of the prototypical ferroelectric BaTiO3, we induce and measure an ultrafast decoupling between polarization and strain", which they assign to photoexcited electrons. The citation supports the sentence.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

## Group E summary

- Verdicts: 4 Supported, 2 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-06
- Registry changes made in this phase: none
