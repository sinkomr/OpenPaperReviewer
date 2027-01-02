# Phase 3: Group C, relaxation

### C-01: Shrinking steps

**Claim (verbatim).** "the observed increments progressively decrease due to cumulative relaxation processes." (Sec. 3.2, p. 6)

**Internal evidence.** Steps shrink (R1: 8.3, 3.3, 2.3, 1.8, 1.3 Ω).

**Alternatives.** Each run restarts at the last current of the previous one; a front moving into the widening arm sees lower current density and adds less resistance. The unstated read delay (B-04) also matters. None is separated from relaxation.

**Strongest reading.** Steps shrink; relaxation is one likely contributor.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a–c
- **Would settle it:** Runs with equal waiting times on a uniform-width arm, comparing values at the stop and after waiting.
- **Summary:** Other causes of shrinking steps are not excluded.

### C-02: Functional form

**Check.** The curves in Fig. 2e have a fast start and long tail, which a stretched exponential can describe. No fitted curve, residual, fit window, t0 or R∞ is shown (P-2, P-5), and other forms (two exponentials, logarithmic) are not compared.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e, Eq. (3)
- **Would settle it:** Fits overlaid with residuals.
- **Summary:** The decay is clearly non-exponential, but no fit or residual is shown.

### C-03: Time constants

**Claim (verbatim).** "with time constants τ ranging from 13.75 to 2.08 minutes between 300 K and 330 K. The obtained averaged stretched exponent β = 0.455 ± 0.004" (Sec. 3.2, p. 6; Fig. 2 caption)

**Internal evidence.** Final R(t)/R(0) goes from 0.955 at 300 K to 0.988 at 330 K (±0.002): the recorded amplitude falls from 4.5 % to 1.2 %. With τ = 2 min and samples about 1 min apart, much of the fast part at high temperature probably precedes the first reading or occurs during the run. β scatter and τ at each temperature are not tabulated.

**Strongest reading.** τ falls from about 14 to 2 min; quoted precision (0.004 on β) is a fit statistic from one device.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e
- **Would settle it:** Faster sampling and a table of τ, β, ΔR, R∞ per temperature.
- **Summary:** Values are plausible but rest on unshown fits; amplitude falls fourfold with temperature.

### C-04: Activation energy

**Claim (verbatim).** "applying an Arrhenius fit, we obtain an activation energy of Ea = 0.52 ± 0.01 eV" (Sec. 3.2, p. 6; Sec. 4; Fig. 2f)

**Internal evidence.** An unweighted fit to values read from Fig. 2f (13.75, 9.9, 6.9, 5.2, 3.9, 2.9, 2.08 min) gives 0.530 ± 0.007 eV, consistent with the quoted value.

**Standard practice.** The range spans 30 K on one device. Temperature calibration, fit-window choice and the fast part lost at high T (C-03) are not in the uncertainty (P-2).

**Strongest reading.** An apparent activation energy of about 0.5 eV for τ on this device between 300 and 330 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2f, Sec. 3.2
- **Would settle it:** A second device and a wider temperature range with a stated uncertainty budget.
- **Summary:** Refit reproduces 0.53 eV; the ±0.01 eV is statistical only.

### C-05: Comparison with diffusion energies

**Claim (verbatim).** "we obtain an activation energy of Ea = 0.52 ± 0.01 eV, within the range of oxygen diffusion energies reported for YBCO [43, 44]." (Sec. 3.2, p. 6)

**Literature.** Ref. [43] reports 0.97 ± 0.03 eV for ab-plane tracer diffusion (300–850 °C) [C-001]. Ref. [44] reports about 0.96 eV for oxygen ordering near 7−δ = 6.5 below 150 °C [C-007]. Neither abstract gives a value near 0.5 eV. The conclusion repeats the claim ("consistent with established values for lattice oxygen diffusion in YBCO") and uses it to support diffusion-driven recovery.

**Alternatives.** Lower values do exist: an in-situ resistivity study found 0.5 eV for in-diffusion at δ = 0.38 in ceramic, and 1.3 eV at δ = 0 [C-003]. Ref. [52] uses 0.39 eV [C-008]. The paper cites neither for this point, and its films start near δ ≈ 0.1.

**Standard practice.** The gap to the cited values is not mentioned (P-11).

**Strongest reading.** 0.52 eV lies inside a wide literature spread that includes values near 0.5 eV for some samples; it is about half of what the two cited works report.

**Reply from the paper.** The wording is "within the range", and published values do span about 0.4–1.3 eV [C-003; C-008], so the narrower statement holds. The sources the paper cites do not show it.

This claim was first listed as headline; it is not, because neither title nor abstract states the energy or the comparison (the abstract's gradient-driven relaxation is C-06).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-001; C-007; C-003
- **Would settle it:** Cite measurements that give 0.4–0.6 eV for comparable films and explain the difference from 0.97 eV.
- **Summary:** 0.52 eV lies within a wide literature spread, but both cited sources report about 0.97 eV.

### C-06: Driver of relaxation

**Claim (verbatim).** "The associated changes in resistance exhibit relaxation on a timescale of minutes, driven by the vacancy concentration gradient." (Abstract; Sec. 4)

**Internal evidence.** Relaxation over minutes is clearly measured (Fig. 2e, S1d). The driver is inferred from the simulation (Fig. 7), which by construction contains only gradient diffusion, and from Ea (C-05).

**Alternatives.** Local reordering of chain oxygen changes Tc and structure at constant composition, over days at room temperature in the cited study of quenched samples [C-007]; it needs no long-range gradient. Resistance is not reported in the abstract read, and the time scale is longer than the minutes seen here. Trapped charge or surface exchange are also not tested. No measurement follows the spatial profile during relaxation, and no sample with a similar resistance change but no gradient is compared (P-3, P-4). The simulated τ (81 min) is six times the measured 13.75 min at 300 K.

**Strongest reading.** The resistance relaxes on a scale of minutes, thermally activated; gradient-driven diffusion is one consistent explanation.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e, Fig. 7; C-007
- **Would settle it:** Time-resolved imaging or XRD of the front during relaxation, or a uniform quench-disordered control.
- **Summary:** Minute-scale relaxation is shown; the gradient as its driver is modelled, not isolated.

## Group C summary

- Verdicts: 0 Supported, 5 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
