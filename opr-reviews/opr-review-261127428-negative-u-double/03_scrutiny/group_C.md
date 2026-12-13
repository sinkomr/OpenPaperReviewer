# Group C: Single-dot negative-U energy scales

### C-01: Resonances bifurcate above BP, splitting linear in B

**Check.** Fig. 2f shows resonances that remain single at low B∥ and split into two branches whose separation grows with field; Fig. 3g marks single peaks at 0 and 0.5 T and double peaks from ~1 T. Linearity at high field is stated from fits (S5); the fitted splittings themselves are not plotted, only the derived BP and g.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-02: Doubled diamonds above BP

**Check.** Fig. 2e (B∥ = 3 T) shows twice as many diamond edges as Fig. 2d (B∥ = 0) along the same cut; the panels show visibly different data.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-03: Consistent with negative-U physics in LAO/STO QDs

**Claim (verbatim).** "These observations are fully consistent with previous reports of electron pairing and negative-U physics in LAO/STO QDs19,21,25 ." (p. 5)

**Internal evidence.** C-01 and C-02, the 2e charge steps at B∥ = 0 vs single steps at 3 T (Figs. 3a, 3d), the averaged BP = 0.4 ± 0.1 T > 0, and persistence at 300 mK (S4).

**Literature.** Cheng et al. report "two-electron conductance resonances ... that bifurcate above a critical pairing field Bp" with "a linear Zeeman-like energy splitting" in LAO/STO SETs [C-001]. Prawiroatmodjo et al. model a gated LAO/STO dot with "a negative effective charging energy U" and g = 1.5 [C-002]. Ref. 25 reports negative-U centres in freestanding membranes [C-003]. The pattern here matches. BP = 0.4 T is lower than the 1-4 T of [C-001] and |U| = 35 µeV smaller than 160 µeV in [C-002]; the claim is of consistency, not of equal values.

**Alternatives.** (i) Positive-U dot with U below the linewidth: splitting would grow from B = 0 with a negative intercept. The averaged intercept is positive, but individual intercepts scatter across zero (C-04), so this rests on averaging. (ii) Two near-degenerate orbitals: would split at B = 0. (iii) Superconducting proximity: excluded by B⊥ = 200 mT and S4. The zero-field pairing gap in bias spectroscopy, used in [C-002], is not reported and would likely be below the resolution at |U| ≈ 35 µeV.

**Standard practice.** Field and temperature dependence are given; a direct bias-spectroscopy pairing gap would be an independent line (P-11), optional.

**Strongest reading.** As written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-04: BP and g uniform across resonances and dots

**Claim (verbatim).** "Within fitting uncertainties, BP = 0.4±0.1 T and g = 1.5±0.1 do not vary among different resonances of the same QD, between the two QDs, or with VG1 and VG2 (Supplementary Section S5)." (p. 5)

**Internal evidence.** Fig. S5b,c plot BP and g for three resonances against gate voltage. Read from Fig. S5b, the resonance plotted in blue (the QD2 resonance, per the colour of α22/α21) gives BP ≈ 2.05, 1.9 and 1.1 ± 0.2 T, all far above 0.4 ± 0.1 T. About eight QD1 estimates in Fig. S5c and two in Fig. S5b are negative (e.g. −0.87 ± 0.2, −0.36 ± 0.08, −0.27 ± 0.03 T), while others are +0.76 ± 0.02 T (S5c) and +0.65 ± 0.02 T (S5b); many points differ from the mean by several times their error bars. The scatter far exceeds the "fitting uncertainties", so the error-weighted average with a 68% interval of ±0.1 T describes neither the spread nor its sign changes. Individual g values range from ≈ 0.9 to ≈ 2.4, mostly overlapping 1.5 within their larger error bars, so the g part is closer to holding.

**Literature.** Not applicable.

**Alternatives.** The scatter may reflect nearby resonances (triple-Lorentzian fits are mentioned), charge jumps, or the unspecified "high field range" of the linear fit; any of these is a processing issue that the summary value hides (P-16, P-29, P-31).

**Standard practice.** When scatter exceeds error bars, a reduced χ² or a scatter-based uncertainty is reported, and outlying resonances discussed (P-20, P-31).

**Strongest reading.** Averaged over all estimates, BP is positive and of order 0.4 T for QD1; g ≈ 1.5 within broad scatter. BP is not uniform within fitting uncertainties, and the QD2 resonance gives values of 1-2 T.

- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. S5b,c
- **Would settle it:** A table of BP per resonance with fit ranges, a scatter-based (or χ²-scaled) uncertainty, and a separate BP and |U| for QD2.

### C-05: |U| = 35 ± 8 µeV

**Claim (verbatim).** "Finally, the on-site interaction is estimated as |U| = gµB BP = 35 ± 8µeV." (p. 5)

**Internal evidence.** Recomputed: 1.5 × 57.88 µeV/T × 0.4 T = 34.7 µeV; relative error sqrt(0.25² + 0.067²) = 0.26, giving ±9 µeV, consistent with ±8. The arithmetic holds. The inputs do not: C-04 shows BP scattering from below zero to 2 T, and the QD2 resonance implies |U| ≈ 1.5 × 57.88 × (1.1-2.05) ≈ 95-178 µeV. The value also depends on lever arms (g ∝ α), which differ by ~20-25% between the two methods in S5 (α12 9.6 vs 7.5; α22 15 vs 12), not propagated (P-22, P-23). Linewidths (HWHM 68-167 µeV, Table I) exceed |U|, so BP comes from extrapolation, not a resolved zero-field feature (P-32).

**Literature.** [C-002] measured |U| directly as a bias-spectroscopy pairing gap; no such check here.

**Alternatives.** A single |U| for both dots is assumed; the data allow different |U| per dot.

**Standard practice.** Separate values per dot with scatter-based uncertainties.

**Strongest reading.** |U| for QD1 is positive and of order tens of µeV; the ±8 µeV uncertainty and its application to both dots are not established.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-04
- **Basis:** paper: Fig. S5b,c; S5 lever arms; Table I
- **Would settle it:** Per-dot |U| with uncertainties that include the scatter of BP and the lever-arm systematics, ideally checked against a zero-field pairing gap in finite-bias data.

### C-06: Eadd = 350 ± 50 µeV

**Check.** Fig. 2d diamonds extend to |VSD| ≈ 0.3 mV, consistent with an addition energy of a few hundred µeV. Method (diamond height) is standard; how the ±50 µeV was obtained is not stated.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-07: Pairing persists above Tc and critical field

**Claim (verbatim).** "Notably, the pairing persists above both the superconducting transition temperature and the critical magnetic field (Supplementary Section S4)." (p. 5)

**Internal evidence.** All low-temperature data are at B⊥ = 200 mT, above the stated B⊥c ≈ 150 mT, and show the splitting pattern, so the field part follows from the main data if B⊥c holds. For temperature, Fig. S4 shows splitting at one temperature, 300 mK, against a stated Tc ≈ 220 mK; neither Tc nor B⊥c for this device is shown or cited in S4, and S4 writes "B⊥ = 200" without a unit.

**Literature.** Pairing far above Tc was reported to 900 mK in [C-001].

**Alternatives.** If Tc of this device were above 300 mK, the temperature part would fail; no resistance-vs-T is shown.

**Standard practice.** Show Tc and Bc for the same device, and a temperature series (P-34).

**Strongest reading.** Pairing signatures persist at 300 mK and at B⊥ = 200 mT, which are above the quoted (not shown) Tc and B⊥c.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: S4, Fig. S4
- **Would settle it:** R(T) and R(B⊥) of the same membrane showing Tc and B⊥c, and the splitting at several temperatures.

### C-08: B⊥ = 200 mT suppresses superconductivity but keeps negative U

**Check.** The negative-U part is supported by the paper's own data, all taken at B⊥ = 200 mT. The suppression part rests on Ref. 28 (not opened in this run; no identifier given) and on S4's unshown B⊥c ≈ 150 mT.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low

### C-09: Paired ground state at low field, odd states above BP

**Claim (verbatim).** "spectroscopy identifies a paired-electron ground state at low magnetic fields, with odd-occupancy states becoming accessible above the pairing field." (Abstract)

**Internal evidence.** At B∥ = 0 the stability diagram shows only even-even regions (Fig. 3a), with labels relative to unknown even offsets; at 3 T, (0,1), (1,1), (1,2), (2,1) regions appear (Fig. 3d), and Fig. 3g follows the doubling with field. Fig. 2e shows doubled diamonds.

**Literature.** Same phenomenology as [C-001], [C-002].

**Alternatives.** That "even" is the right parity rests on the negative-U interpretation (C-03); a positive-U dot with unresolved small splitting would look similar at B = 0 but the field evolution and positive averaged intercept favour pairing.

**Standard practice.** Field-dependent spectroscopy is shown. Absolute occupation is unknown, as the paper states.

**Strongest reading.** As written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

## Group C summary

- Verdicts: 6 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03, C-05
- Registry changes made in this phase: none
