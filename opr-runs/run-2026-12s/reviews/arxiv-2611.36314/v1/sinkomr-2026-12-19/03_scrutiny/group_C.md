# Phase 3: Group C, Amplitude comparison, core-shell against ZIF-8

### C-01: 1.8-fold at 0.5 ppm and 2.5-fold at 20 ppm

**Claim (verbatim).** "The core–shell coating increased the acetone response by approximately 1.8-fold at 0.5 ppm and 2.5-fold at 20 ppm" (Abstract; Sec. III.A)

**Internal evidence.** Ratios recomputed three ways:

| Concentration | From fits (Table I) | From read data (Fig. 3) | From Table II |
|---|---|---|---|
| 0.5 ppm | 0.1036/0.0586 = 1.77 | 0.1006/0.0584 = 1.72 | not given |
| 20 ppm | 0.1802/0.0726 = 2.48 | 0.1683/0.0735 = 2.29 | 0.168/0.075 = 2.24 |

The abstract's 1.8 and 2.5 are the ratios of the fitted lines (Sec. III.A says "fitted responses"), but the abstract says "response". The conclusion (p. 4) gives the measured 20 ppm ratio as 2.24. The fitted line for core-shell acetone overshoots its 20 ppm point by about 7% (0.180 against 0.168), so the abstract's 2.5 is about 10% above the measured ratio. The read-off error on each ratio is about ±0.1.

**Alternatives.** The comparison is between two separate devices (one per coating as far as the paper shows), so the ratio also contains differences in coating mass and in operating point; see C-03.

**Strongest reading.** The core-shell device shows an acetone response about 1.7 to 1.8 times that of the ZIF-8 device at 0.5 ppm and about 2.2 to 2.5 times at 20 ppm (measured 2.2 to 2.3, fitted 2.5).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, Table I, Table II, p. 4 Conclusion
- **Would settle it:** state fitted and measured ratios with uncertainties, from replicate devices.
- **Summary:** 1.8-fold holds; 2.5-fold is the fitted value, the measured 20 ppm ratio is 2.2 to 2.3 and the conclusion itself says 2.24.

### C-02: 4.8-fold local sensitivity at 1 ppm

**Check.** S(1 ppm) = beta A: 0.15 x 0.115 = 0.01725 and 0.058 x 0.061 = 0.00354 (Table I: 0.017 and 0.0035), ratio 4.87; with the abstract exponents (0.145, 0.058) the ratio is 4.71. So 4.8 is correct from the table. Propagating only the regression SE of beta (0.012/0.143 = 8%; 0.006/0.058 = 10%) gives about ±13% (1σ), i.e. 4.9 ± 0.6, before device variation. The ratio is not a property independent of the exponents: S(C) ratio = 4.87 x C^0.092 (C in ppm), i.e. 4.6 at 0.5 ppm and 6.4 at 20 ppm, so "at 1 ppm" is the reference concentration chosen by the authors. The claim says "fitted", which is correct.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** 4.8-fold follows from Table I (4.7 to 4.9); the fit-only uncertainty is about ±13% and it depends on the chosen reference concentration.

### C-03: Architecture modifies amplitude and concentration scaling

**Claim (verbatim).** "These results show that core–shell architecture modifies both response amplitude and molecule-dependent concentration scaling." (Abstract; Sec. III.A)

**Internal evidence.** The data show (B-03, C-01) that the device coated with ZIF-8@ZIF-67 has a different amplitude (acetone about 1.7 to 2.5 times higher; methanol 0.8 to 1.4 times, depending on concentration) and different exponents from the ZIF-8-coated device, for both analytes. The claim as written asserts a cause, "core–shell architecture". Three things stand between the data and that cause. (1) The core-shell architecture is not shown (A-01). (2) One device per coating, with no statement of repeat devices or batches, no coating mass and no spectrum of the ZIF-8 device (B-03; Q-2, Q-8, Q-10). The amplitude in particular depends on how much MOF is on the device and on where the readout frequency sits on the dip, and the paper does not control either. (3) No bare-device exposure and no blank, so response offsets are not excluded (B-03 table).

**Possible reply.** The authors could point to Sec. II.B: controlled drop-casting with a glass slide above each device "to suppress coffee-ring formation and promote uniform deposition", and the same RF protocol for both. That addresses uniformity of the film, not the amount of MOF or the replicate count, and Sec. II.B gives neither a coating mass nor the number of devices, so the objection stands.

**Literature.** [C-004] (Devkota et al.) found that SAW sensitivity of ZIF-8 films increased with film thickness (100 to 300 nm), so amplitude differences between devices with unmatched coating are expected without any change of architecture.

**Alternatives.** Coating mass and thickness; operating point; batch-to-batch variation; the Co content independent of architecture (a Zn/Co mixed or ZIF-67-rich material would give a different adsorption chemistry); offset or noise-floor effects.

**Strongest reading.** For the two coated devices measured, the ZIF-8@ZIF-67-coated device responds differently from the ZIF-8-coated one in both amplitude and concentration scaling. Whether this is due to the core-shell architecture is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** none (judged on its own evidence; depends on A-01 and B-03)
- **Basis:** paper: Fig. 3, Tables I and II, Sec. II.B; C-004
- **Would settle it:** replicate devices and batches with matched coating mass, the ZIF-8 device spectrum, a physically mixed ZIF-8/ZIF-67 control and a bare-device control.
- **Summary:** the two devices differ in amplitude and exponents; attribution to the core-shell architecture lacks replicates, matched loading and a verified shell.

### C-04: Conclusion statement on 4.8-fold and 2.24-fold

**Check.** 4.8-fold from Table I (C-02); 0.168/0.075 = 2.24 from Table II, which also agrees with Fig. 3 (0.168 and 0.0735, giving 2.29, the same within ±0.1). Phase shifts +0.043° and +0.041° differ by 5%; no uncertainty on phase is given, so "comparable" is read at the precision of the table. The same paper gives 2.5 in the abstract for the same quantity (C-01).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** 4.8-fold and 2.24-fold both recompute from Tables I and II; phase shifts are equal to 5% without a stated uncertainty.

## Group C summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01 (C-03), C-03 (E-03)
- Registry changes made in this phase: none
