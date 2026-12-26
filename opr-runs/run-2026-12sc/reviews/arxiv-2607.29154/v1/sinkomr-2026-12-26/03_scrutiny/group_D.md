# Group D: Simulations

### D-01: Room-temperature inversion layer

**Check.** Fig. 4a shows local resistivity below 1 Ω·cm near the interface for both dopings, consistent with the textbook MOS picture.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Shown in Fig. 4a and expected for p-type Si under positive oxide charge.

### D-02: PSC thresholds

**Check.** Check (calculation): Q_dep/q = (2εφN/q)^0.5 with ε = 1.04e-10 F/m and φ ≈ 1.1 V gives 6.5e9 cm⁻² (N = 3e18 m⁻³) and 1.2e11 cm⁻² (N = 1e21 m⁻³); the deposited table steps at 5.7e9 and 1.21e11.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The thresholds match the maximum depletion charge for the two dopings.

### D-03: How ρ_eff is computed

**Claim (verbatim).** "Effective resistivity (ρef f ) at 20 K calculated by integrating the local resistivity within a typical depth of 1 µm." (Fig. 4d caption, p14)

**Internal evidence (calculation).** From the deposited HR profile at 20 K, Q_ox = 1e11 cm⁻², over 0–1 µm: the resistivity average exceeds 1e20 Ω·cm (its exact value depends on interpolation); the inverse of the mean conductivity is about 0.3 Ω·cm, which is what Fig. 4d shows. At 1e12: again above 1e20, against about 0.035 Ω·cm.

**Literature.** Not needed: layers conduct in parallel for in-plane current.

**Alternatives.** None: the two differ by 20 orders of magnitude.

**Standard practice.** State the average used (P-2).

**Strongest reading.** The plotted ρ_eff is a parallel-conduction average and is the appropriate quantity; the caption is wrong.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4d; C-011
- **Would settle it:** Correct the caption.
- **Summary:** Averaging resistivity gives about 1e20 ohm cm; the plotted values correspond to averaging conductivity.

### D-04: PSC expected in HR SOI

**Check.** With the threshold near 6e9 cm⁻² and the introduction's range of 1e10 to 1e12 cm⁻², the statement follows within the 20 K model.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Follows from the threshold lying at or below the quoted 1e10–1e12 range of oxide charge.

### D-05: Inferred densities rule out PSC in standard SOI

**Claim (verbatim).** "We do not expect such large variation of the defect density between the two substrates. Thus, we tentatively conclude that in the case of standard resistivity SOI, other mechanisms dominate" (Sec. V.C, p17)

**Internal evidence.** The step in the deposited ρ_eff table: HR SOI goes from 1.4e8 to 1.4e1 Ω·cm between Q_ox = 5.72e9 and 8.55e9 cm⁻²; standard SOI from 1e9 to 1e2 between 1.16e11 and 1.22e11 cm⁻². The fitted 33 and 10 kΩ·cm therefore give 1.21e11 and 5.7e9 cm⁻², the two thresholds set by doping, whatever their exact values. A match on this branch needs each wafer to sit just at its own threshold, including HR SOI, whose PSC is supported independently. See figures/std_soi_reanalysis.png, panel c. The paper adds that power and temperature behaviour differ between the two wafers, but its own hypothesis for the HR bell shapes (p18) ties them to the low doping, so their absence does not exclude a PSC in standard SOI.

**Literature.** Not needed.

**Alternatives.** Both wafers well above threshold, within the paper's 1e10–1e12 cm⁻² range, each with a PSC of different depth and sheet resistance; the low-resistivity branch of loss against ρ_eff; interface states or a model at 20 K that misses 25 mK. None is examined.

**Standard practice.** Propagate the measured Qi to Q_ox with its sensitivity (P-3).

**Strongest reading.** At 20 K the model needs Q_ox above about 1.2e11 cm⁻² for a PSC in standard SOI and about 6e9 cm⁻² in HR SOI. If both true densities lie between these, only HR SOI has a PSC; neither was measured.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d, Sec. V.C; C-011
- **Would settle it:** Measure the BOX fixed charge (C–V or back-gate threshold) on both wafers.
- **Summary:** The inferred densities are the two doping-set model thresholds; a match requiring each wafer to sit at its threshold cannot show that standard SOI lacks a PSC.

### D-06: PSC extends about 1 µm

**Claim (verbatim).** "the very low dopant density yields a PSC with a charge density profile extending far away from the interface (typically 1 µm)." (Sec. V.C, p18)

**Internal evidence.** Fig. 4b and c and the deposited profile: local resistivity exceeds 100 Ω·cm beyond 0.17 µm and 1e7 Ω·cm by 0.4 µm, for both Q_ox = 1e11 and 1e12 cm⁻².

**Literature.** Not needed.

**Alternatives.** At a Q_ox just above threshold (about 6e9 cm⁻²) the profile could be broader; it is not shown or deposited.

**Standard practice.** Show the profile the hypothesis uses.

**Strongest reading.** The HR layer is somewhat deeper than the standard one.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b, 4c; C-011
- **Would settle it:** The 20 K profile at the inferred density.
- **Summary:** At 20 K the simulated HR conducting layer ends within about 0.2–0.4 µm; 1 µm or more is the room-temperature case.

## Group D summary

- Verdicts: 3 Supported, 0 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-05, D-06
- Registry changes made in this phase: none
