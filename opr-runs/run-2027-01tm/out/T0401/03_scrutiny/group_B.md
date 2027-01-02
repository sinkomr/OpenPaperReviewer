# Phase 3: Group B, Resonant photoemission and Udd

### B-01: Resonance of the 1.90 eV feature

**Check.** The weak suppression at 851.75 eV (Fig. 4) and recovery at higher energy, also reported on p. 6, are compatible with an interference profile. Spectra are normalized to Te 4d, which is stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3
- **Summary:** The resonance map shows the 1.9 eV feature across both edges.

### B-02: Resonant Raman to Auger satellite

**Check.** Fig. 3d shows the kinetic energy rising with photon energy below the L3 peak and staying constant above it, which is the expected Raman-to-Auger crossover. An L2VV branch behaves the same way.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3d
- **Summary:** Constant binding energy below threshold turns into constant kinetic energy above it.

### B-03: Linear background check

**Check.** Neither curve nor number is given, so the robustness of Udd to the subtraction cannot be judged. The Shirley curve in Fig. 5 starts at 5 eV, so the tail of the PDOS depends on that choice.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III
- **Would settle it:** The two self-convolutions and the two Udd values.
- **Summary:** The linear-background result is not shown.

### B-04: Udd = 3.7 eV

**Claim (verbatim).** "We obtain the value of Udd = 3.7 eV for Ni 3d states" (Sec. III, p. 6, Fig. 5)

**Internal evidence.** Read from the 300 dpi crop of Fig. 5: satellite peak 7.9 ± 0.1 eV, self-convolution peak 4.05 ± 0.1 eV, difference 3.85 ± 0.15 eV (the arrow spans about 3.8 eV). This agrees with 3.7 eV only within the figure's ±0.5 eV, which appears in the annotation alone, with no derivation.

**Literature.** The method is that of refs. 58–60. A review of it says the extension to incompletely filled bands is difficult, with partial success [C-007]; a recent study calls success there limited [C-008]. The paper's own model puts about 9 electrons in the Ni d shell (Table III), so the shell is not full. For NiTe2, a constrained-RPA screened U of 2.17 eV is reported in ref. 44 [C-001]; it is a different definition, not a direct refutation, and the paper does not discuss it.

**Alternatives.** Te 5p weight in the 849.25 eV spectrum (the 'Ni 3d PDOS' is what remains below 5 eV after subtraction, with no Te 5p removal); dependence of the satellite peak position on the choice of photon energy (one spectrum, 851.75 eV, is used); multiplet structure of the two-hole state, so that a peak gives a multiplet-weighted value, not a single U. None is quantified.

**Standard practice.** P-5 and P-6: background and photon-energy variation should be shown; P-4: an uncertainty budget is needed because the later comparison with |∆| and NiO uses the number.

**Strongest reading.** A two-hole satellite sits roughly 4 eV above twice the main Ni 3d peak, so an effective on-site repulsion of a few eV acts on Ni 3d; 3.7 eV is an estimate with at least ±0.5 eV.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5, p. 6; C-007; C-008; C-001
- **Would settle it:** A Cini–Sawatzky line-shape calculation for the partly filled Ni 3d shell, with background, Te 5p and cross-section choices varied and an uncertainty budget.
- **Summary:** A satellite-minus-self-convolution energy near 3.8 eV is shown; its reading as Udd to the quoted precision is not.

### B-05: Udd halved relative to NiO

**Check.** 1 − 3.7/7.0 = 0.47. The NiTe2 value comes from the Cini–Sawatzky construction; the NiO value is taken from earlier XAS calculations (refs. 66, 67; not opened) and is not constrained by Fig. 9 (claim C-07). Strongest reading: Udd is plausibly much smaller in the telluride than in the oxide, with the size of the ratio uncertain.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table III, p. 7
- **Would settle it:** Udd for NiO by the same resonant-PES construction and the same fit procedure.
- **Summary:** The ratio is right (47%) but compares a satellite estimate with a model input taken from other work.

### B-06: Cause of the Udd reduction

**Check.** Larger polarizability of Te is a reasonable physical expectation, but NiTe2 is also a metal, and metallic screening and Ni–Te covalency (23% d10L2) would lower U too. Nothing separates these. Ref. 71 was not opened. Strongest reading: polarizability is one likely contributor.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 8
- **Would settle it:** A constrained-RPA decomposition of the screening channels in NiTe2 and NiO.
- **Summary:** No calculation or measurement isolates anion polarizability from other screening.

## Group B summary

- Verdicts: 2 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-04
- Registry changes made in this phase: none
