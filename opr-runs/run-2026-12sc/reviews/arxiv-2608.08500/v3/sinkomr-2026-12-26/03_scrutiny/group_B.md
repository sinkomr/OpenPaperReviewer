# Phase 3: Group B, Zero-field junction transport

### B-01: Supercurrent in all devices

**Check.** Shown for A (Fig. 1e); Table 1 gives ISW for B to F; their traces are in the SI.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Device A's I-V is shown and Table 1 lists a switching current for all six.

### B-02: Strong Josephson coupling

**Claim (verbatim).** "exhibit strong Josephson coupling" (Abstract; p. 2; Conclusion)

**Internal evidence.** eRN·ISW/Δ = 1.0 to 1.9 uses Δ = 56.5 µeV from Tc = 372 mK, the temperature where ISW(T) of device A vanishes. The paper's own p. 3 gives Δtri = 532 µeV (Tc 3.5 K) for the as-grown film. With 532 µeV the six values are 0.20, 0.17, 0.18, 0.21, 0.15, 0.11 (IcRN = 58 to 109 µV), against π/2 for Ambegaokar-Baratoff and π for the short ballistic limit. No electrode Tc after fabrication is given.

**Literature.** Ref. 16 reports Tc = 3.5 K for the trilayer and states that the trilayers still need to be developed into full Josephson devices [C-001].

**Alternatives.** (i) Superconductivity near the junction weakened by processing to Tc ≈ 0.37 K: then the ratios stand, but relative to a gap far below the cited film's. (ii) Intact electrodes and a current confined to weakly superconducting paths. A weak uniform junction between intact 3.5 K electrodes is disfavoured: EJ/kB ≈ 13 K for 0.56 µA, so it should not vanish at 0.37 K. The perpendicular suppression field (0.05 T against 0.79 T in the film) also points to weakened superconductivity.

**Standard practice.** Measure electrode Tc and gap independently (R(T) of each layer on the device; tunnelling), then form IcRN/Δ. (P-10, P-12, P-25)

**Strongest reading.** A supercurrent with IcRN of 58 to 109 µV, comparable to Δ/e times π/2 if Δ is the 56.5 µeV inferred from the junction's own ISW(T). It is not shown to be strong against an independently measured electrode gap.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table 1 caption; p. 3; C-001
- **Would settle it:** R(T) of each Ga:Ge layer and of the junction on the measured chip.
- **Summary:** Coupling is strong only relative to a gap inferred from where ISW itself vanishes; no electrode gap is measured, and against the cited film's gap eRN·ISW/Δ is 0.11 to 0.21.

### B-03: Crystalline Josephson junctions demonstrated

**Claim (verbatim).** "we have demonstrated crystalline Josephson junctions based on superconducting Ga-doped Ge" (Conclusion)

**Internal evidence.** Zero-resistance branch (Fig. 1e) and its temperature and field dependence. No Fraunhofer pattern, SQUID, Shapiro steps or other phase-sensitive result.

**Literature.** In a junction whose electrodes are thinner than λ, an in-plane field threads flux through an effective thickness that includes the barrier and part of each film, giving an interference pattern [C-007].

**Alternatives.** Localised paths (pinholes, Ga-rich filaments, sidewall shorts) give a supercurrent without a tunnel or uniform weak link through crystalline Si.

**Standard practice.** In-plane interference pattern consistent with the area, or Shapiro steps / microwave spectroscopy. (P-11, P-24)

**Strongest reading.** A supercurrent flows between two Ga:Ge layers separated by a thin Si-containing layer.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1e; Fig. 3a; Fig. 4b; C-007
- **Would settle it:** Finely stepped in-plane interference measurement on a small junction, with Shapiro steps.
- **Summary:** A supercurrent passes between the Ga:Ge layers, but no interference, microwave or other phase test shows a junction through the barrier, and the field data argue against a uniform one.

### B-04: Comparison with theoretical limits

**Claim (verbatim).** "eRN ISW /∆ for the six JJs with varying junction area, mostly exceeding the Ambegaokar-Baratoff limit while remaining below the short ballistic limit" (Fig. 2 caption; p. 5)

**Internal evidence.** Recomputed all six values from RN and ISW: 1.91, 1.58, 1.65, 1.93, 1.45, 1.02, as printed; four exceed π/2. With the cited film's 532 µeV all are 0.11 to 0.21.

**Literature.** The limits are standard; they are written for the electrodes' gap.

**Alternatives.** See B-02.

**Standard practice.** Independent gap. (P-4, P-25)

**Strongest reading.** The arithmetic and the placement between the limits hold for the gap inferred from device A's ISW(T), an assumption also applied to devices B to F.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table 1; p. 3
- **Would settle it:** Independent electrode gap.
- **Summary:** The ratios are correct for Δ = 56.5 µeV, but that gap is inferred from device A's ISW(T), not measured, and applied to all six devices.

### B-05: Area scaling

**Claim (verbatim).** "We find that ISW and RN scale reasonably well with AJ and 1/AJ , respectively." (Fig. 2 caption)

**Internal evidence.** Log-log fit of Table 1 (my calculation): ISW ∝ A^0.63, RN ∝ A^-0.86. J = 1.87, 1.54 (300 µm²), 1.73, 1.38 (675), 1.18, 0.83 (1200) nA/µm². Pairs of equal area differ by up to 40%.

**Literature.** Not applicable.

**Alternatives.** Non-uniform current paths; inaccurate RN.

**Standard practice.** State the fitted exponent. (P-18, P-21)

**Strongest reading.** Both quantities move in the expected direction; ISW is clearly sublinear.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table 1
- **Would settle it:** More areas over a wider range, including small junctions.
- **Summary:** RN goes roughly as A^-0.86 but ISW only as A^0.63; current density falls from 1.9 to 0.8 nA/µm².

### B-06: SNS character from charge transfer

**Claim (verbatim).** "The resulting charge build-up at the interfaces is expected to give the junction SNS character." (p. 5)

**Internal evidence.** Order of magnitude (my estimate): kF = (3π²n)^1/3 = 5.0e9 m^-1; channels N = A·kF²/4π = 5.9e8 for 300 µm²; G/(2e²/h) = (1/192 Ω)/(7.75e-5 S) = 67; mean transmission 1e-7. Single parabolic band assumed; a factor 10 in N changes nothing.

**Literature.** Ref. 8 attributes proximity-like behaviour in thin NbSe2/WSe2 junctions to interfacial charge transfer [C-002]; a different materials system.

**Alternatives.** A uniform tunnel barrier (average τ ~1e-7) or a few transparent spots; both differ from a uniform SNS link.

**Standard practice.** Barrier-thickness series; subgap conductance. (P-13, P-26)

**Strongest reading.** SNS character is a hypothesis.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table 1; C-002
- **Would settle it:** IV and RN against barrier thickness.
- **Summary:** No band calculation or measurement; RN implies an area-averaged transmission of order 1e-7, unlike a metallic weak link.

### B-07: Cited crossover

**Check.** Checked against ref. 8 (preprint v2) [C-002].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The preprint of ref. 8 reports this crossover and attributes it to interfacial charge transfer.

### B-08: Hysteresis consistent with proximity junctions

**Check.** Fig. 3c stays below 1.3; IR in Fig. 4a falls with T within scatter. Ref. 8 uses the same markers [C-002].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The data show both features, and the paper itself says the comparison is not conclusive.

### B-09: Excess current

**Claim (verbatim).** "The excess current IE is extracted from the resistive branch of the I–V curve." (p. 2)

**Internal evidence.** Fig. 1e: the dashed line crosses V = 0 near 0.31 µA, fitted near 100 µV, about 2Δ/e for the paper's Δ; no number is reported anywhere.

**Literature.** Not applicable.

**Alternatives.** The extrapolated intercept depends on the voltage range.

**Standard practice.** Fit range well above 2Δ/e and the value with uncertainty. (P-2, P-14)

**Strongest reading.** The resistive branch has a positive extrapolated intercept.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1e
- **Would settle it:** IE values with fit range.
- **Summary:** A linear extrapolation is drawn, but no value, fit range or use of IE is given.

### B-10: Junction gap

**Claim (verbatim).** "The superconducting gap ∆ is estimated from Tc = 372 mK as extracted from the fit in Figure 4a." (Table 1 caption)

**Internal evidence.** Δ = 1.764 kB × 372 mK = 56.5 µeV (recomputed). Tc is a fit parameter of ISW(T) for device A, then applied to all six devices.

**Literature.** Ref. 16: trilayer Tc = 3.5 K [C-001], ten times 0.37 K.

**Alternatives.** Degraded electrodes; a weakly superconducting region in the current path; an inappropriate model.

**Standard practice.** Independent Tc from R(T). (P-22, P-25)

**Strongest reading.** 0.37 K is where device A's supercurrent extrapolates to zero, a usable scale for that junction; it is not a measured electrode gap, nor shown to apply to devices B to F.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table 1 caption; p. 3; C-001
- **Would settle it:** R(T) of the electrodes on this chip.
- **Summary:** The estimate gives a scale for device A's supercurrent, not a measured electrode gap; the cited film's gap is about ten times larger.

### B-11: Device A values agree

**Claim (verbatim).** "Devices summary. All six devices present on the chip with varying junction area." (Table 1 caption)

**Internal evidence.** Zero field: Table 1 0.562 µA; Fig. 3b about 0.65; Fig. 4a 0.53; Fig. 4b 0.50. At 160 mT: Fig. 3b about 0.87; Fig. 4a 0.685; Fig. 4b about 0.63 to 0.75 at ±150 mT (21 mK). Reading uncertainty 0.03 µA or less.

**Literature.** Not applicable.

**Alternatives.** Different cooldowns, sweep rates or ISW criteria.

**Standard practice.** State conditions per figure and uncertainties on Table 1. (P-3, P-21)

**Strongest reading.** The table lists one measurement per device; device A varies between measurements.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table 1; Fig. 3b; Fig. 4a; Fig. 4b
- **Would settle it:** Cooldown, sweep rate and criterion for each figure.
- **Summary:** Device A's ISW differs between Table 1 and Figs. 3 and 4 by up to about 30%, with no cooldown or criterion stated.

## Group B summary

- Verdicts: 3 Supported, 7 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02, B-03, B-10
- Registry changes made in this phase: none
