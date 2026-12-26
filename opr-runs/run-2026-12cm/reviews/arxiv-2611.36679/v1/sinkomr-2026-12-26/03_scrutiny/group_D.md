# Group D: Transport

### D-01: Hysteresis lower by 80 % and 90 %

**Check.** From the vector coordinates of Fig. 4c: CS1/C1 = 0.13/0.71 V, an 82 % reduction; CS6 (both chips, 0.53 V) against C6 (4.91 V), 89 % (P-4). This is the measured difference; its cause is D-02.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The plotted device values give 82 % and 89 %.

### D-02: Shell reduces hysteresis

**Claim (verbatim).** "The ZnTe shell reduces the gate hysteresis" (Conclusion, p. 13; Abstract, p. 2)

**Internal evidence.** CS1 is below C1 (0.13 vs 0.71 V) and CS6 below C6 (0.53 vs 4.9 V). But: (i) in Fig. 4b (top panel unlabelled; read with the bottom panel's tick values) the CS1 traces end at +15 or +18 V and the C1 traces at +30 V; sweep rate and the ranges for other samples are not stated; (ii) the two bare samples differ sevenfold (0.71 vs 4.91 V), more than the shell effect in the first pair; (iii) in situ CS3 has 2.0±1.4 V, above bare C1. The hysteresis current level is chosen per sample (p. 9).

**Literature.** Trap-related hysteresis grows with sweep range and depends on rate; shown, for example, in graphene transistors, another channel material [C-006].

**Alternatives.** A smaller positive sweep limit fills fewer traps and alone lowers hysteresis in CS1 relative to C1. Differences in capacitance, batch, chip processing or measurement history are not excluded. For CS6/C6 the ranges are not given.

**Standard practice.** Hysteresis comparisons fix sweep window, rate and environment (P-7, P-19).

**Strongest reading.** In the two matched pairs measured, core-shell devices showed less hysteresis than their reference cores, under sweep conditions not shown to be equal.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4b, c; C-006
- **Would settle it:** Core and core-shell devices swept over the same range and rate, ideally several ranges and rates, on more than one growth per type.
- **Summary:** Lower in two matched pairs, but sweep ranges differ, bare cores differ sevenfold and CS3 is higher than bare C1.

### D-03: Lower trap density

**Claim (verbatim).** "this reduction indicates that the ZnTe shell lowers the trap density compared with bare InAs" (p. 10)

**Internal evidence.** Only the hysteresis voltage is given. Converting it to trapped charge needs C for each geometry and equal sweeps.

**Literature.** The CdTe/InSb study reads higher hysteresis as shell defects and says the mechanism is unknown [C-002].

**Alternatives.** Sweep window or rate; traps in the gate oxide, which the shell only moves relative to the channel; capacitance differences (P-9).

**Standard practice.** Trap densities are compared under identical bias protocols (P-19).

**Strongest reading.** The observation is compatible with fewer or less accessible traps.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b, c
- **Would settle it:** The D-02 measurement, with capacitances, giving trap charge per area; low-frequency noise.
- **Summary:** Hysteresis was not compared at established equal conditions and was not converted to a charge density.

### D-04: Contrast with CdTe on InSb

**Check.** Ref. 12 reports that CdTe shells grown by MBE after transfer from the core growth system show much larger hysteresis than bare InSb [C-002].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The source reports hysteresis increasing with ex situ CdTe shells.

### D-05: Mobility comparable to cores

**Claim (verbatim).** "the field-effect mobility is comparable in core-shell and reference core-only samples" (Abstract, p. 2; Fig. 4f)

**Internal evidence.** From Fig. 4f: CS1 8.6±1.8 (n=14) vs C1 11.8±3.4 (n=23), in 10³ cm²/Vs. The difference, 3.3, is smaller than the device-to-device SD of C1, as p. 12 says, but its standard error is sqrt(1.8²/13 + 3.4²/22) ≈ 0.9 (sample variances), so Welch t ≈ 3.7 and nominal p < 0.001. CS6/C6: 4.1 vs 5.1, 20 % lower, p ≈ 0.2 (n=17, 8). Both pairs go the same way. The two bare samples differ more than twofold (11.8 vs 5.1).

**Literature.** The fit formula is that of the cited work [C-005], which notes that capacitance uncertainty enters mobility directly.

**Alternatives.** Devices from one growth and chip are not independent, so p is optimistic; a capacitance model error for shelled wires or a radius difference could create or hide a shift.

**Standard practice.** Comparability is judged from the difference and its uncertainty, not the device SD (P-13, P-14, P-18).

**Strongest reading.** Core-shell mobilities are of the same order as core mobilities, about 20-30 % lower in the two matched pairs; only the first difference is resolved.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4f
- **Would settle it:** Replicate growths of matched pairs, with stated radii and capacitances, and the difference quoted with its uncertainty.
- **Summary:** CS1 is 28 % below its matched core, a difference well outside the uncertainty of the means.

### D-06: CS6 4100, C6 5400

**Claim (verbatim).** "For the CS6/C6 pair the values are 4100±1400 cm2 V−1 s−1 (average over both chips) and 5400±1700 cm2 V−1 s−1 ." (p. 12)

**Internal evidence.** The CS6 value checks: 17 plotted devices give 4.05±1.37. The eight plotted C6 devices give mean 5.08, SD 1.63 (population) or 1.74 (sample), and the plotted bar is 5.07±1.63. The caption counts nine C6 devices (D-13).

**Literature.** None needed.

**Alternatives.** The text may include the ninth device, which would need µ near 8.0; the figure then omits it.

**Standard practice.** Text and figure give one value (P-3).

**Strongest reading.** C6 mobility is about 5100 with SD about 1700; the comparison with CS6 is unchanged.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4f, p. 12
- **Would settle it:** The table of device values, including any device left out of the plot.
- **Summary:** Fig. 4f shows about 5100±1600 for C6, not 5400±1700.

### D-07: Core-shell averages 4000-9000

**Check.** Fig. 4f means: CS1 8.6, CS3 8.8, CS6 4.5 and 3.7, CS7x 7.7 (10³ cm²/Vs); the range is as stated to rounding. The paper says the fitted mobility is a relative metric (p. 3).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Plotted averages span 3.7 to 8.8 thousand.

### D-08: Contact resistance about 10 kΩ

**Check.** Means are 6.8 (CS1), 10.1 (CS6 chip 1), 7.3 (CS7x), 13 (CS3) and 33 kΩ (CS6 chip 2).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Plotted means agree.

### D-09: V_th more positive in matched pairs

**Claim (verbatim).** "in both matched pairs (C1/CS1 and C6/CS6 chip 2), it is more positive for the core-shell samples than for the core-only references" (p. 12, Fig. 4e)

**Internal evidence.** CS1 +0.8 vs C1 -1.6 V; CS6 chip 2 +5.1 vs C6 -2.4 V. CS6 chip 1 gives -4.1 V, below C6. The two CS6 chips differ by 9 V. Chip 2 also has threefold higher contact resistance, which the paper attributes to etching.

**Literature.** None needed.

**Alternatives.** Chip-to-chip processing moves V_th by more than the core to core-shell differences (P-15).

**Standard practice.** All chips of a pair are compared, or the choice is justified.

**Strongest reading.** CS1 has a slightly more positive average V_th than C1; no consistent shift is shown for CS6/C6.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4e
- **Would settle it:** More than one chip per sample for both members of each pair.
- **Summary:** True for the chip chosen; the other chip of CS6 shows the opposite sign.

### D-10: Ex situ mobility comparable

**Check.** CS7x 7.7±1.7 against CS1 8.6±1.8 and CS6 chip 1 4.5±0.8 (10³ cm²/Vs); the CS1 difference is not resolved (p ≈ 0.3). Seven devices of one growth (P-13, P-14).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** CS7x mobility lies within the in situ values.

### D-11: Ex situ hysteresis and V_th comparable

**Claim (verbatim).** "CS7x devices show hysteresis, mobility and threshold voltage comparable to those of the in situ samples with low contact resistance (CS1, CS6 chip 1)" (p. 12; hysteresis and threshold-voltage part of the sentence)

**Internal evidence.** Hysteresis: CS7x 0.79±0.18 V, CS1 0.13±0.06 V, CS6 chip 1 0.45±0.14 V. Threshold: CS7x -4.4±1.0 V, CS1 +0.8±0.7 V, CS6 chip 1 -4.1±2.2 V. CS7x agrees with CS6 chip 1 in V_th but not with CS1, which has the same nominal flux (S = 3 nm). CS7x hysteresis is also no lower than that of bare C1 (0.71 V), although p. 11 calls it low.

**Literature.** None needed.

**Alternatives.** The abstract compares with "in situ shells" generally; counting CS3 (2.0 V), CS7x falls inside the in situ spread. That spread is so wide that the statement then has little content.

**Standard practice.** Comparability is judged against the closest matched sample (P-3, P-14).

**Strongest reading.** CS7x matches CS6 chip 1 in V_th; its hysteresis is sub-volt like CS1 and CS6, but higher than both (1.8 times CS6 chip 1, six times CS1). The authors can say that the two named in situ samples themselves differ by a factor of 3.5 in hysteresis and 5 V in V_th (Fig. 4c, e), so CS7x is partly inside their spread.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c, e
- **Would settle it:** Equal-protocol sweeps on CS1 and CS7x from replicate growths.
- **Summary:** CS7x hysteresis is six times that of CS1 and its threshold differs by 5 V.

### D-12: Interfacial oxygen has no effect

**Claim (verbatim).** "The residual interfacial oxygen therefore does not translate into a measurable difference in these transport metrics." (p. 12)

**Internal evidence.** The oxygen observation is on CS2x (S = 21 nm, SI only); no devices from CS2x are reported, and no oxygen data for CS7x are given. CS7x differs from CS1 in hysteresis and V_th (D-11).

**Literature.** None needed.

**Alternatives.** CS7x may have more or less interfacial oxygen than CS2x; an effect may be masked by chip-to-chip spread.

**Standard practice.** A no-effect statement needs the variable measured on the tested samples and a bound on the effect (P-7, P-9).

**Strongest reading.** Ex situ CS7x devices work, with mobility within the in situ range.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-05, D-11
- **Basis:** paper: p. 12, Fig. 4
- **Would settle it:** Oxygen content and transport measured on the same ex situ and in situ samples, with replicate growths.
- **Summary:** Oxygen was reported for CS2x, transport for CS7x, and two metrics do differ from CS1.

### D-13: Pinched-off device counts

**Claim (verbatim).** "Number of pinched-off devices (see SI): 14 (CS1), 23 (C1), 5 (CS3), 8+12 (chip 1 + chip 2 CS6), 9 (C6), 8 (CS7x, ex situ shell)." (Fig. 4 caption, p. 11 ("Individual device values"))

**Internal evidence.** Counting vector markers: CS6 chip 2 shows 9 (8 for hysteresis) against 12 stated; C6 8 against 9; CS7x 7 against 8. CS1 shows 13 hysteresis values against 14. The plotted averages and error bars are those of the plotted points.

**Literature.** None needed.

**Alternatives.** Fits may have failed for some traces; markers may have been omitted for another reason. The SI may say.

**Standard practice.** Exclusions are stated (P-15).

**Strongest reading.** The counts may describe pinched-off devices; not all of them enter the statistics shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4 and caption
- **Would settle it:** A statement of which devices were left out of Fig. 4c-f and why.
- **Summary:** Fewer devices are plotted than counted for three groups, without explanation.

### D-14: Mean free path about 100 nm

**Claim (verbatim).** "current mean free paths are likely in the 100 nm range" (p. 12)

**Internal evidence.** Using l = (ħ µ / e)(3π² n)^(1/3) with µ = 5000 cm²/Vs gives about 47 nm at n = 1e17 cm⁻³ and 100 nm at 1e18 cm⁻³. The paper gives neither n nor this estimate.

**Literature.** Standard Drude relation.

**Alternatives.** Quasi-ballistic transport, which the paper mentions, would make the Drude estimate unreliable.

**Standard practice.** An estimate states its density.

**Strongest reading.** Mean free paths are of order tens to 100 nm, short of the micron scale wanted.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 12
- **Would settle it:** Carrier density from the fits and the resulting mean free path.
- **Summary:** The order of magnitude is plausible, but no carrier density or estimate is given.

### D-15: Abstract: ex situ comparable to in situ

**Claim (verbatim).** "their mobility and hysteresis remain comparable to those of in situ shells" (Abstract, p. 2)

**Internal evidence.** In situ averages: mobility 3.7-8.8 thousand cm²/Vs and hysteresis 0.13-2.0 V (CS1, CS3, CS6). CS7x, the only ex situ sample measured, has 7.7 thousand and 0.79 V, inside both ranges. Against CS1 (same S = 3 nm) mobility agrees (8.6) but hysteresis is 0.13 V.

**Literature.** None needed.

**Alternatives.** One ex situ growth and seven devices; chip-to-chip spread may hide or create differences (P-14).

**Standard practice.** A comparison with the closest matched sample, stated with the difference (P-11).

**Strongest reading.** Mobility of the one ex situ sample is comparable; its hysteresis lies within the in situ range but above the matched in situ sample.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-11
- **Basis:** paper: Fig. 4c, f
- **Would settle it:** Equal-protocol sweeps on flux-matched ex situ and in situ wires from replicate growths.
- **Summary:** Comparable only against the wide spread of all in situ samples; against flux-matched CS1 the hysteresis is six times larger.

## Group D summary

- Verdicts: 5 Supported, 7 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-02, D-11
- Registry changes made in this phase: the transport comparison sentence was registered as two claims, D-10 and D-11
