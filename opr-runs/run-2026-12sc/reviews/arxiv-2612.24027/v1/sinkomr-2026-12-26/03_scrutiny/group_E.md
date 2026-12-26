# Scrutiny, group E

### E-01: Orbital character and K donation

**Check.** Fig. 4b,c shows Mo-dominated DOS near EF and a small K contribution. It rests on one ordered K configuration; the others are said to have similar energies but their band structures are not shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Shown by the calculation as described.

### E-02: DOS enhancement and Tc

**Claim (verbatim).** "This trend suggests that the enhanced DOS associated with alkali-metal electron donation contributes to the higher Tc of the intercalated compounds." (p. 7)

**Internal evidence.** Calculated DOS rises from Mo6Se8 to K1.33 to the reported Na values, as does Tc.

**Literature.** Calculated Tc tracks total DOS across five Chevrel sulfides [C-005]; the Na values are from Ref. 10, whose abstract reports a DOS enhancement [C-002].

**Alternatives.** Phonon changes on intercalation could also raise Tc; the paper's two Debye temperatures point to changed lattice dynamics.

**Standard practice.** Worded as a suggestion of a contribution.

**Strongest reading.** DOS enhancement plausibly contributes.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 7; C-002; C-005
- **Summary:** A hedged trend consistent with calculation and literature.

### E-03: Electron–phonon constant and bare DOS

**Check.** Recomputed: 3γn/(π²kB²NA) = 25.5; McMillan with ΘD = 189.2 K, Tc = 8.4 K, µ* = 0.13 gives λ = 0.94; 25.5/1.94 = 13.1. No uncertainty: µ* from 0.10 to 0.15 gives roughly 12.7–13.7, and using 155.7 K roughly 12.4.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Arithmetic reproduces; the value is an estimate with a spread of order 1 state/eV.

### E-04: Calculations against experimental bare DOS

**Claim (verbatim).** "The calculations reproduce the bare DOS observed experimentally." (p. 7)

**Internal evidence.** The paper's own numbers: Mo6Se8 experiment 10.98, calculated 7.98 (no SOC) and 5.21 (SOC), 27% and 53% low; K compound 13.13 vs 10.47 and 11.12, 20% and 15% low; Na 24.30 vs 18.3 and 21.7, 25% and 11% low.

**Literature.** The Mo6Se8 experimental value is attributed to Refs. 3 and 43, which were not opened [C-007, C-008].

**Alternatives.** A broader sense of 'reproduce' as order of magnitude or trend.

**Standard practice.** P-9, P-12.

**Strongest reading.** The calculations give the same ordering of the three compounds and lie 11–53% below the inferred values.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 7 numbers
- **Would settle it:** Restate as a trend, or explain the Mo6Se8 discrepancy.
- **Summary:** The quoted numbers differ by up to a factor of two (Mo6Se8 with SOC).

### E-05: Importance of SOC from the DOS

**Claim (verbatim).** "For both K1.33Mo6Se8 and NaMo6Se8, including SOC brings the calculated DOS closer to the experimentally inferred value, indicating its importance to their electronic structures." (p. 7)

**Check.** The first half holds arithmetically: 10.47 → 11.12 against 13.13, and 18.3 → 21.7 against 24.30. For NaMo6Se8 the SOC change (3.4 states/eV, values taken from Ref. 10) is appreciable. For the K compound it is 0.65, smaller than the spread of the inferred value from µ* and ΘD alone (E-03), so that comparison cannot show importance.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 7
- **Would settle it:** An experimental DOS with an uncertainty smaller than the SOC shift in the K compound.
- **Summary:** SOC moves both values closer; only the Na shift is large enough to suggest importance, the K shift is within the inferred value's uncertainty.

### E-06: Mean free path

**Check.** The inputs (carrier density or Fermi velocity, which DOS) are not given. With a calculated vF of 7.5×10⁴ m/s, the bare DOS gives ℓ ≈ 0.31 nm and the unrenormalized thermodynamic DOS (25.5) about 0.16 nm, close to the quoted value but combining a renormalized DOS with a band velocity. Either is near or below the Mo–Mo spacing, so it reflects the pellet's resistivity more than intragrain scattering, as the paper partly says.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 8
- **Would settle it:** State the inputs; measure a crystal or film.
- **Summary:** The inputs are not stated, and a value below interatomic spacing reflects pellet resistivity rather than an intragrain mean free path.

### E-07: Short mean free path and low velocity explain the orbital field

**Check.** The calculated rms velocities (6–9×10⁴ m/s) are low and the dirty-limit scaling Hc2 ∝ Tc/(ℓvF) is standard; the statement is offered as an explanation, with the intragrain ℓ said to be uncertain. The 72.9% two-band share is not shown in a table or figure.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A reasonable hedged explanation.

### E-08: Multiband enhancement above the single-band orbital field

**Claim (verbatim).** "the combined results suggest that multiband effects may contribute to the enhancement above the single-band orbital upper critical field." (p. 8)

**Internal evidence.** The argument is 26.7 T against 22.45 T and η. The 22.45 T uses a slope of −3.64 T/K of unstated origin; our single-band WHH fit to the 90% points prefers about 4.0 T/K and gives 24.7 T, about 1 T below the two-band values. The two-band curve still fits better (0.07 vs 0.16 T rms). η is unconstrained (D-07), so its agreement in order of magnitude with the DFT ratio 2.12 is weak evidence.

**Literature.** Two-gap theory allows enhancement and curvature [C-003].

**Alternatives.** Choice of slope; grain anisotropy; distribution of Tc.

**Standard practice.** P-6.

**Strongest reading.** Slight curvature is compatible with a multiband contribution of modest size.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: pp. 4, 8; C-003
- **Would settle it:** State how the slope was obtained and compare single- and two-band fits to the same data.
- **Summary:** The data permit a multiband contribution; the size suggested by 22.45 vs 26.7 T depends on the slope used.

### E-09: Pair-breaking mechanism

**Claim (verbatim).** "This unusually high upper critical field is likely dominated by orbital pair breaking, with a short mean free path, low Fermi velocity, and possible multiband effects enhancing the orbital limiting field, while spin-orbit interactions may suppress paramagnetic pair breaking." (Abstract)

**Internal evidence.** The paper's fits are orbital-only and λso is not determined (stated, p. 8). Its data nevertheless rule out unsuppressed paramagnetic limiting in a one-band singlet picture. With the quoted slope 3.64 T/K the Maki parameter is about 1.9, and at λso = 0 Hc2(0) = Horb/√(1+α²) ≈ 10 T, below the 14 T already measured at 5.1 K (Fig. 2b,c). Our WHH fits with a spin term to the 90% points give rms 1.6 T at λso = 0, 0.41 T at 3, 0.21 T at 20, and 0.16 T with no spin term. So paramagnetic pair breaking is strongly reduced, and orbital limiting as the dominant mechanism follows as a likely reading.

**Literature.** Spin-orbit scattering counteracts paramagnetic limitation [C-006]; Ref. 10 reports strong spin-orbit scattering in NaMo6Se8 [C-002].

**Alternatives.** A strong-coupling Pauli enhancement (17.7–20.6 T from the gaps) lowers α only to about 1.55, still too little (Hc2(0) ≈ 12 T). Multiband effects or unconventional pairing are not excluded, and the source of the suppression (spin-orbit) is offered only as "may".

**Strongest reading.** As written: a hedged statement that the data and theory favour.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: pp. 7–8, Fig. 2b,c; C-002; C-006
- **Would settle it:** Hc2(T) to low temperature in pulsed fields, fitted with multiband WHH-type theory including spin terms.
- **Summary:** The measured fields exclude unsuppressed paramagnetic limiting, so likely orbital dominance holds as hedged; the spin-orbit origin is not measured.

### E-10: Spin-orbit parameter needed

**Check.** 1.33 × √1.5 × 16.6 = 27.0 T (recomputed), but the formula is stated by the paper for the strong-scattering limit and is applied at λso = 1.5. Treat the threshold as order-of-magnitude.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: pp. 7–8; C-006
- **Would settle it:** Solve the full WHH equation with λso.
- **Summary:** Arithmetic is right; the formula is used outside its stated limit.

### E-11: Promising platform

**Claim (verbatim).** "These findings suggest that K1+δMo6Se8 is a promising platform for exploring the interplay between multiband electronic structure, spin-orbit effects, and high-field superconductivity in selenium-based Chevrel phases." (Abstract)

**Internal evidence.** Rests on the high extrapolated Hc2 (D-02), multiple calculated bands (Fig. 4) and heavy elements.

**Literature.** Ref. 11 and Ref. 10 report high fields in alkali selenide Chevrel phases [C-001, C-002]; the present work extends the former, which already reported 26.4 T.

**Alternatives.** None that would change a statement of promise.

**Standard practice.** No novelty of the Hc2 value is claimed.

**Strongest reading.** A reasonable outlook statement.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: abstract; C-001; C-002
- **Summary:** A hedged outlook consistent with the established results.

## Group E summary

- Verdicts: 6 Supported, 4 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-06, E-08
- Registry changes made in this phase: none
