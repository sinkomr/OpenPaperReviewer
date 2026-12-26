# Group B: Superconducting state

### B-01: Bulk type-I superconductivity

**Claim (verbatim).** "we report bulk type-I superconductivity below Tc ∼ 0.9 K in YbBi2" (Abstract)

**Internal evidence.** Zero resistance (0.89 K), ZFC and FC diamagnetism (0.87 K), a heat-capacity jump (0.91 K) and a triangular M(H) returning to zero near 42 Oe. Reviewer cross-check with the Rutgers relation, ΔC/Tc = (dHc/dT)² Vm/4π in cgs: from Fig. 1(f), dHc/dT at Tc = -2×51/0.91 = -112 Oe/K; Vm = 52.2 cm³/mol (lattice parameters, Z = 4); ΔC/Tc = 112² × 52.2/12.57 = 5.2×10⁴ erg mol⁻¹K⁻² = 5.2 mJ mol⁻¹K⁻². The measured jump is 1.2×4.8 = 5.8. Agreement to about 10% shows that the whole sample takes part and that the field where M vanishes behaves as a thermodynamic critical field (a type-II Hc2 would overshoot by about 2κ²).

**Literature.** Increased in-field heat-capacity peaks from latent heat are used as type-I evidence in PdTe2 [C-003]; YbSb2 was identified from the same set of signatures with κ estimated [C-004].

**Alternatives.** Minority-phase superconductivity is excluded by the jump size. Type-II with κ close to 1/√2 is not excluded by the shape alone but is disfavoured by the Rutgers agreement and the latent heat.

**Standard practice.** No κ, coherence length or penetration depth is estimated (P-9); that would be good to have. The in-field heat capacity disagrees with Fig. 1(f) on field scale (B-10), which does not remove the zero-field evidence.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1; C-003; C-004
- **Summary:** Jump, Meissner signal, zero resistance and M(H) shape agree, and the jump matches the Rutgers value.

### B-02: Meissner fraction

**Check.** The factor N = 0.85 is "determined from volume magnetization M(H)", with no sample dimensions, so a corrected signal near -1 is partly built in: it multiplies the raw signal by 0.15. The transition shape supports superconductivity, and bulk character is established independently by the heat capacity (B-06). The magnitude alone does not show it (P-4).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: II.B, Fig. 1(a,b)
- **Would settle it:** Crystal dimensions and orientation, and N computed from geometry.
- **Summary:** The signal size depends on a demagnetisation factor obtained from the magnetisation itself.

### B-03: M(H) shape

**Check.** M rises linearly, then returns roughly linearly to zero with hysteresis, as for an intermediate state. The larger extremum (about 4.6 emu/cm³) exceeds the equilibrium Hc/4π ≈ 3.3 emu/cm³ for Hc ≈ 41 Oe; delayed flux entry from edge or geometric barriers gives such excursions [C-005]. The paper does not discuss it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(b); C-005
- **Summary:** Linear rise and linear return to zero with hysteresis fit an intermediate state.

### B-04: Resistive transition

**Check.** The inset shows a sharp step to zero within noise, centred near 0.83-0.87 K with onset near 0.89 K, consistent with 0.87 K from χ(T). The quoted 0.89 K is the onset. The normal-state level question is under A-03.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1(c) inset
- **Summary:** A sharp drop to the noise floor near 0.85 K is shown.

### B-05: Tc from heat capacity

**Check.** The construction is drawn on the zero-field data and places Tc ≈ 0.908 K. It is a local construction on the jump; data stop at 0.845 K here, so it is not a full entropy balance. No uncertainty is given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1(d)
- **Summary:** The construction is shown and gives 0.91 K.

### B-06: Jump ratio and coupling

**Claim (verbatim).** "The normalized heat-capacity jump ∆C/γn Tc = 1.2 is slightly smaller than the weak-coupling BCS value of 1.43, suggesting weak electron-phonon coupling" (II.B, p. 2)

**Internal evidence.** The jump in Fig. 1(d) is (12.9 - 7.1) = 5.8 mJ mol⁻¹K⁻²; divided by γ = 4.8 it gives 1.21, as quoted. But γ comes from Fig. 1(e), whose normal-state values lie about 0.9 mJ mol⁻¹K⁻² below those of Fig. 1(d) (B-08). If the difference is a scale factor (about 1.14), the ratio is near 1.06; if an additive offset to the electronic term, γ rises and the ratio falls toward 1.0.

**Literature.** The BCS value 1.43 is textbook.

**Alternatives.** Gap anisotropy or multiple gaps can also lower the ratio below 1.43; a low jump does not by itself measure electron-phonon coupling strength.

**Standard practice.** An uncertainty on the ratio (P-2) and heat capacity well below Tc.

**Strongest reading.** A jump of about 1.0-1.2 γTc, compatible with weak coupling.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** B-08
- **Basis:** paper: Fig. 1(d,e)
- **Would settle it:** Reconcile Fig. 1(d) with 1(e).
- **Summary:** The ratio divides a jump from one data set by γ from a set that disagrees with it.

### B-07: Sharpening in field

**Check.** Peak heights rise from 12.25 (0 Oe) to 13.4 (5 Oe) and 14.4 (10 Oe) mJ mol⁻¹K⁻², the latent-heat signature used in [C-003]. The field values themselves are questioned under B-10.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(d); C-003
- **Summary:** Peak height grows with field, as latent heat would produce.

### B-08: Sommerfeld coefficient and Debye temperature

**Claim (verbatim).** "yields γ = 4.8 mJ mol−1 K−2 and a corresponding Debye temperature θD = 148 K" (II.B, p. 3, Fig. 1(e))

**Internal evidence.** The fit line in Fig. 1(e) has intercept 4.8 and slope 1.80 mJ mol⁻¹K⁻⁴ (which reproduces θD = 148 K). At T = 0.95 K it predicts C/T = 4.8 + 1.80×0.90 = 6.4, and the plotted points there are 6.3-6.5. Fig. 1(d) shows the normal state at 0.95 K as 7.2-7.3 mJ mol⁻¹K⁻², at zero field and at 15 Oe. The gap, 0.9 mJ mol⁻¹K⁻², is many times the reading uncertainty (±0.1). The superconducting-state points differ by a similar amount (11.4 in (e) at 0.89 K, 12.3 in (d)). At 0.83 K the 15 Oe normal-state curve reads 7.5 and rises on cooling, where the fit gives 6.0.

**Literature.** The earlier value 28 mJ mol⁻¹K⁻² attributed to [23] was not checked (abstract only) [C-002].

**Alternatives.** Different crystals, different addenda subtraction between runs, a molar-mass or scale error in one panel, or a low-temperature upturn (nuclear or impurity) not included in Eq. (1). The paper mentions none.

**Standard practice.** One data set, or an explanation of the difference; fit range and uncertainty (P-2).

**Strongest reading.** The Fig. 1(e) data set, fitted from 0.94 to 1.85 K, gives γ = 4.8. Which panel is right is unknown, so γ is established only to about 20% (about 4.8 to 5.7). θD follows from the slope of the same fit.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1(d) against Fig. 1(e)
- **Would settle it:** Plot both data sets on one axis, state crystals and addenda, and refit γ and β.
- **Summary:** The fit gives 4.8, but the paper's other heat-capacity panel differs at the same temperatures, leaving γ uncertain by about 20%.

### B-09: McMillan coupling constant

**Check.** With θD = 148 K, Tc = 0.91 K and µ* = 0.13, Eq. (3) gives 0.501. λ depends only logarithmically on θD, so the open question about the heat capacity (B-08) does not change "weak coupling". µ* is assumed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. (3)
- **Summary:** Recomputation gives 0.50; weak coupling is insensitive to the θD question.

### B-10: Critical-field curve

**Claim (verbatim).** "follows the expected quadratic behavior for a conventional type-I superconductor, yielding Hc (0) = 51(1) Oe and Tc = 0.91(1) K" (II.B, p. 3, Fig. 1(f))

**Internal evidence.** The M(H) points and the zero-field Tc fit Hc = 51(1 - T²/0.91²) well. That line puts Tc at 0.864 K for 5 Oe and 0.816 K for 10 Oe. The transition midpoints in Fig. 1(d) are about 0.895 and 0.862 K (0.905 K at zero field; ±0.005 K). At 10 Oe and 0.86 K the line allows only about 5 Oe, yet the sample is still partly superconducting (C/T ≈ 10-11 against 7.3 normal). The heat capacity shifts about half as fast with field as Fig. 1(f) predicts. 15 Oe showing no transition above 0.825 K is compatible with both. The 5 Oe susceptibility in Fig. 1(a) (Tc = 0.87 K) agrees with Fig. 1(f), not with the 5 Oe heat-capacity curve. The shift within Fig. 1(d) itself is too small, so a thermometer offset between instruments would not explain it.

**Literature.** In a type-I superconductor the intermediate state broadens the in-field transition toward lower, not higher, temperature than the Hc(T) line [C-003].

**Alternatives.** A difference between nominal and true field in one instrument, or different crystals. Demagnetisation cannot keep superconductivity above Hc(T). The Rutgers relation (B-01) agrees with the M(H) slope, not with the roughly twice steeper slope the heat capacity implies.

**Standard practice.** Hc(T) from all probes on one diagram with field uncertainty (P-2, P-8). The quoted ±1 Oe is a fit error and includes no field calibration.

**Strongest reading.** The M(H) data follow a parabola with Hc(0) ≈ 51 Oe; the heat-capacity field values do not agree with it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1(d) against Fig. 1(f)
- **Would settle it:** Overlay Hc(T) from C(H,T) on Fig. 1(f) and report the remanent field of both magnets.
- **Summary:** The in-field heat capacity places the transition far from the fitted line.

### B-11: Lower γ than earlier report

**Check.** The abstract of [23] gives no γ and no open copy was found [C-002]. If the quoted 28 is right, 4.8-5.7 is much smaller under either reading of B-08.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-002 (abstract only)
- **Would settle it:** The relevant passage of ref. 23.
- **Summary:** The earlier value is not in the abstract of the cited work, and no open copy was found.

## Group B summary

- Verdicts: 6 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-01, B-08
- Registry changes made in this phase: none
