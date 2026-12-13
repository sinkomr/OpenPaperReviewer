# Group B: Crystal structure

Re-read: Sec. II "Single crystal X-ray diffraction", Table I, Tables II, IV–XI, Sec. III.A, Fig. 2.

### B-01: Same NiAs-type structure for all three

**Claim (verbatim).** "Single-crystal X-ray diffraction (SC-XRD) confirms that CrSb crystals grown by all three methods have the same hexagonal NiAs-type structure." (Sec. III.A, p. 5)

**Internal evidence.** Table I gives P63/mmc for all three with R(F) 0.011–0.020 and wR 0.026–0.052; Cr on 2a and Sb on 2c with full occupancy; displacement parameters small and positive (Tables II, IV, VI, VII, IX, X); bond lengths consistent across crystals (2.735–2.740 Å Cr–Sb). The Sb-flux table lists Sb at z = 0.75 and the others at z = 0.25; for a 2c site in P63/mmc these are the same orbit under an origin choice, so no inconsistency. Goodness-of-fit values of 1.37–1.68 are somewhat above 1, which usually signals slightly underestimated weights rather than a wrong model. Fig. 2(b) shows a clean hexagonal (hk0) precession image.

**Literature.** The NiAs-type structure of CrSb is the established one; the cited references [31], [28] use the same structure [C-001, C-002].

**Alternatives.** Twinning or a minor second phase would not change the space-group assignment of the main domain; the low R values argue against significant twinning.

**Standard practice.** Refinement statistics and atomic parameters are reported (P-23). CIFs or deposition numbers are not provided (P-1), and occupancies were not refined, so off-stoichiometry is not tested (P-19).

**Strongest reading.** As written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table I, Tables II, IV–XI, Fig. 2(b)

### B-02: Lattice-parameter spreads

**Check.** From Table I: a ranges 4.1148–4.1171 Å, (4.1171 − 4.1148)/4.1148 = 0.056 % (< 0.06 %); c ranges 5.4166–5.4527 Å, (5.4527 − 5.4166)/5.4166 = 0.667 % (≈ 0.67 %). The arithmetic agrees; whether the spread reflects growth is B-03/B-04.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-03: CVT crystal has the largest c

**Claim (verbatim).** "Notably, CVT-grown crystals exhibit the largest c-axis lattice parameter, followed by Sb-flux- and Bi-flux-grown crystals." (Sec. III.A, p. 5)

**Internal evidence.** The ordering CVT 5.4527(3) > Sb 5.4340(4) > Bi 5.4166(15) Å matches Table I, and the differences (0.019 and 0.017 Å) are more than ten times the stated e.s.d.s. But Table I gives the data temperature as 250.00 K for the CVT crystal and 120(2) K for the other two (see B-06). The comparison is therefore not at a common temperature for the crystal that heads the ranking. The CVT unit-cell volume (80.043 vs 79.757 Å³, +0.36 %) carries the same caveat. Only one crystal per method was measured, and e.s.d.s from a refinement describe precision, not the accuracy of absolute cell constants between separate data collections.

**Literature.** [37] reports a-axis negative thermal expansion only above 360 K (abstract) [C-005]; the thermal expansion of c between 120 and 250 K was not found in any source opened in this run, so how much of the 0.019 Å CVT–Sb difference is thermal cannot be stated.

**Alternatives.** (i) Thermal expansion between 120 and 250 K, if Table I's temperature is right; (ii) a typographical error in Table I, in which case the comparison is valid; (iii) calibration differences between runs. Nothing in the paper separates these.

**Standard practice.** Lattice-parameter comparisons between samples are made at one temperature, ideally in one session with a reference crystal (P-22).

**Strongest reading.** At the temperatures listed in Table I, the reported c values order CVT > Sb flux > Bi flux; that the CVT crystal has the largest c at 120 K is not shown, because Table I lists its data at 250 K.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** B-06
- **Basis:** paper: Table I (temperature row and c values); C-005
- **Would settle it:** Confirmation of the CVT data-collection temperature, or a re-collection of the CVT crystal at 120 K.

### B-04: c axis sensitive to growth conditions

**Claim (verbatim).** "These observations suggest that the crystallographic c-axis is particularly sensitive to growth conditions, potentially reflecting subtle differences in stoichiometry, defect concentrations, or residual strain." (Sec. III.A, p. 5)

**Internal evidence.** The inference rests on one crystal per method (B-03), with the CVT value possibly at another temperature (B-06). No composition is reported (A-04), occupancies were fixed, and no defect or strain measurement is given. SAED cannot test c (the paper says so).

**Literature.** None cited.

**Alternatives.** Temperature mismatch; crystal-to-crystal variation within one method; refinement-to-refinement calibration differences. None is excluded.

**Standard practice.** Several crystals per method, at one temperature, with measured composition (P-19, P-36, P-38).

**Strongest reading.** One crystal from each method gave a different c in Table I; whether this is a property of the growth route is not tested. The claim is hedged ("suggest", "potentially").

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** B-03
- **Basis:** paper: Table I; paper: Sec. III.A
- **Would settle it:** Refined c (with refined occupancies) for several crystals from each route at 120 K, together with measured Cr:Sb ratios.

### B-05: SAED lattice parameters agree with SC-XRD

**Check.** SAED a = 4.13(1), 4.07(3), 4.14(1) Å vs SC-XRD 4.1168, 4.1148, 4.1171 Å: differences 0.013 (1.3σ), −0.045 (1.5σ), 0.023 (2.3σ) Å, consistent within about 2σ of the SAED uncertainty, as the paper says; HAADF images in Fig. 2(c, e, g) show the expected hexagonal arrangement. The paper notes the SAED precision is too low to resolve the SC-XRD differences. The "additional diffraction features" in Fig. 2(d, f, h) are not explained (P-26), but no claim rests on them.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-06: All SC-XRD at 120 K

**Claim (verbatim).** "Structural characterization was performed using single-crystal X-ray diffraction (XRD) at T = 120 K." (Sec. II, p. 2)

**Internal evidence.** Table I, "Temperature (K)": Sb-flux 120(2), Bi-flux 120(2), CVT 250.00. The CVT entry also differs in format (no e.s.d.). One of the two statements is wrong.

**Literature.** Not applicable.

**Alternatives.** A typographical error in Table I; or the CVT crystal was measured at 250 K and the Methods sentence is wrong. The paper gives no way to tell which.

**Standard practice.** Measurement conditions stated consistently (P-3).

**Strongest reading.** The Sb-flux and Bi-flux crystals were measured at 120 K; the temperature of the CVT data set is uncertain.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II vs Table I, temperature row
- **Would settle it:** The CVT data-collection temperature from the raw frame headers or CIF.

## Group B summary

- Verdicts: 3 Supported, 1 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01 (F-03)
- Registry changes made in this phase: none
