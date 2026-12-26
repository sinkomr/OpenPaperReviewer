# Phase 3: Group C, Devices before cycling

### C-01: Median PCE and FF rise with washing

**Check.** This claim covers PCE and FF only; JSC is split off as C-02. Under AM1.5G, median PCE read from Fig. 3a is 11.0/11.3 % (control), 12.1/12.1 (DMF), 11.4/11.8 (ethanol); median FF 60/66, 70/71, 66/70 %. The same ordering holds in Fig. 3e, f. The number of devices is not stated and the boxes overlap widely.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a, b, e, f
- **Summary:** Medians of PCE and FF are higher for washed layers in Fig. 3.

### C-02: Median JSC rises with washing

**Claim (verbatim).** "median PCE, FF, and JSC increase upon ethanol and DMF post-treatment relative to the control" (p. 9, Fig. 3c, g (JSC part))

**Internal evidence.** Fig. 3c (AM1.5G) shows median |JSC| of 19.1/19.1 mA/cm² for control, 17.0/17.1 for DMF and 17.9/17.4 for ethanol (±0.3): the control is highest. Under the 'AM0' panel (Fig. 3g) the changes are mixed (control 17.7/17.8, DMF 17.8/17.1, ethanol 18.3/18.3). The statement that the efficiency gain is 'driven predominantly by JSC' holds only for the single best devices of Table 1.

**Strongest reading.** The best washed devices have higher JSC than the best control; the batch medians do not.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3c, g
- **Would settle it:** Tabulated medians with device counts, and EQE-integrated JSC for several devices.
- **Summary:** Fig. 3c shows the control with the highest median JSC under AM1.5G.

### C-03: Champion PCE 10-12 % higher

**Claim (verbatim).** "representing a relative PCE improvement of approximately 10–12% for the treated HTLs over the control" (p. 9, Table 1)

**Internal evidence.** From Table 1, treated champions against control champions are 16.58-17.2 against 15.37-15.62 %: same-scan ratios give +7.6 % (RV ethanol) to +11.1 % (FW ethanol), DMF +7.9 % (FW) and +10.1 % (RV).

**Strongest reading.** Best-device PCE is about 8-11 % higher.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table 1
- **Would settle it:** Quote the ratio per scan direction.
- **Summary:** Recomputed gains are 8-11 %, from single best devices.

### C-04: Shunt and series resistance trends

**Claim (verbatim).** "the higher RSH and lower Rs obtained for DMF-treated devices are consistent with a cleaner, more continuous perovskite overlayer" (p. 9, Table 1)

**Internal evidence.** Table 1 gives Rsh 1867-2415 (DMF), 957-1356 (control) and 845-1160 Ω cm² (ethanol). The ethanol value is below the control, though the text calls it comparable. These are single devices, and Rsh spans a large range between scans.

**Alternatives.** Device-to-device variation in pinholes or edge leakage.

**Strongest reading.** The best DMF device has higher Rsh than the best control device.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table 1
- **Would settle it:** Rsh and Rs distributions over the batch.
- **Summary:** Holds for single DMF devices; ethanol Rsh is lower than control.

### C-05: Higher PCE under AM0

**Claim (verbatim).** "all devices show systematically higher absolute PCEs (17.28–18.75%) than under AM1.5G" (p. 10, Table 2)

**Internal evidence.** Table 2 implies the incident power used: JSC·VOC·FF/PCE = 18.54×1.10×0.7565/0.1814 = 85.0 mW/cm² (control FW); 85.0 (control RV), 85.1 and 84.8 (DMF FW, RV), 84.7 and 84.8 (ethanol FW, RV). The same calculation on Table 1 gives 99.9 mW/cm². AM0 at 1 AU is about 137 mW/cm² [C-004]. If the source had in fact delivered 136.7 mW/cm² with these J, V and FF, the control PCE would be 11.3 %, not 18.14 %. The tabulated values are higher than in Table 1, and the medians of Fig. 3e are above those of Fig. 3a. JSC under 'AM0' is also no higher than under AM1.5G, although AM0 carries more power and photons below the 775 nm edge.

**Literature.** AM0 irradiance 1367 W/m² [C-004].

**Alternatives.** A lamp with an AM0-like shape at 85 mW/cm² normalised by that power, in which case the numbers are right for that lamp but are not AM0 efficiencies; or a wrong Pin in the calculation. The paper states no Pin, and Fig. S1 is not supplied.

**Standard practice.** State the spectrum, its calibration and Pin, and apply a spectral-mismatch correction (P-10).

**Strongest reading.** Under the 'AM0-like' source the devices give the tabulated J, V and FF; these are not AM0 efficiencies.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table 2; paper: Table 1; C-004
- **Would settle it:** Measured spectral irradiance of the source and the Pin used.
- **Summary:** The PCEs imply Pin ≈ 85 mW/cm², well below AM0, so higher efficiency under AM0 is not shown.

### C-06: Washed layers better under both spectra

**Claim (verbatim).** "solvent-treated 2PACz yielding the improved overall combination of efficiency, shunt resistance, and hysteresis suppression under both illumination conditions" (p. 10, Tables 1 and 2)

**Internal evidence.** Batch medians favour the washed layers in PCE under both sources (Fig. 3a, e). The rest does not follow. In Table 2 the control has the highest champion PCE (18.14/18.75 against DMF 18.07/18.59 and ethanol 17.28/18.47) and FF. Hysteresis under AM1.5G is smallest for the control (1.6 % against 3.6 % DMF, 1.7 % ethanol in magnitude); under 'AM0' DMF is slightly below control (2.8 against 3.3 %) and ethanol is largest (6.4 %). Rsh is from champions only, and DMF RV under 'AM0' (1425) is below control RV (1582). The text gives control 'AM0' Rsh as 1425-1582 Ω cm²; Table 2 gives 1582-1821.

**Strongest reading.** Median PCE is higher for washed layers under both sources; champion DMF devices have higher Rsh under AM1.5G. Hysteresis suppression is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3a, e; paper: Table 2; paper: Table 1
- **Would settle it:** Batch statistics of PCE, Rsh and hysteresis per source, with a stated ranking metric.
- **Summary:** Median efficiency rises, but hysteresis is not consistently lower and champion results under 'AM0' favour the control.

## Group C summary

- Verdicts: 1 Supported, 3 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-05
- Registry changes made in this phase: median PCE/FF (C-01) split from median JSC (C-02)
