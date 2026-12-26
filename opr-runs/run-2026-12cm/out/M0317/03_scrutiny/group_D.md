# Phase 3: Group D, Thermal cycling

### D-01: In-situ behaviour of the three devices

**Check.** Fig. 4a-c shows this for the devices plotted: apart from the first heated point, where the ethanol device falls to 0.64, it stays at 0.80-0.90 (FW) and 0.89-1.02 (RV); control falls to about 0.5; DMF falls to 0.66 and recovers. One trace per treatment is shown, with no device number or spread.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4a-c
- **Summary:** Fig. 4a-c shows these traces as one trace per treatment.

### D-02: Retention straight after cycling

**Claim (verbatim).** "the control devices retained 81.3% and 86.9% of their initial FW and RV scan PCE, respectively, compared with 90.5% and 78.3% for ET treated devices and 77.6% and 84.0% for DMF-treated devices" (p. 12, Fig. 4d)

**Internal evidence.** The numbers agree with the Fig. 4d bars but not with the end points of the in-situ traces at RT. Fig. 4b ends at about 0.855 (FW) and 0.95 (RV) for ethanol, against 90.5 and 78.3 % here: the FW/RV ordering is reversed and RV differs by 17 points. DMF ends at 0.905/0.95 against 77.6/84.0 %. The control agrees to within 2 points. Scan directions of one device differ by up to 12 points.

**Alternatives.** Fig. 4's caption defines Post as measured 'immediately after testing'; it may still be a separate measurement under another source, which the paper does not say.

**Strongest reading.** The bar chart gives these retentions for some measurement after cycling, with device count unstated.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b, c, d; p. 12
- **Would settle it:** State what Post is, how many devices, and give the raw J-V values (Table S2).
- **Summary:** Quoted values disagree with the in-situ end points by up to 17 points.

### D-03: Losses governed by fill factor

**Claim (verbatim).** "thermal cycling-induced efficiency losses were primarily governed by FF degradation rather than substantial declines in JSC" (p. 12, Fig. 4e-g)

**Internal evidence.** For most cases FF carries the largest loss. For ethanol RV the Post values are FF ≈ 0.90, VOC ≈ 0.91, JSC ≈ 0.96 (product ≈ 0.78), so VOC is as large as FF there.

**Strongest reading.** FF is the largest term except for the ethanol RV scan, where VOC matches it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4e-g
- **Would settle it:** Tabulated factors per device.
- **Summary:** Holds except ethanol RV, where VOC loss equals FF loss.

### D-04: EQE and integrated JSC unchanged

**Claim (verbatim).** "The EQE spectra of the control, ET and DMF-treated devices [Figures. 4(h–j)] exhibited minimal variations following thermal cycling and recovery" (p. 12, Fig. 4h-j)

**Internal evidence.** Fig. 4j (DMF) is unchanged (20.8 → 20.6 mA/cm²) and Fig. 4i nearly so (20.5 → 19.9). In Fig. 4h the control EQE drops across the visible and the integrated JSC falls from 20.0 to 18.8 mA/cm² (-6 %, ±1 %).

**Weight.** Fig. 4e still shows J-V JSC retained above 95 % for all devices (p. 12), so this corrects the wording without changing a headline; what EQE says about location is judged in D-05.

**Strongest reading.** EQE shape and band edge are preserved; DMF is unchanged, ethanol changes by about 3 % and the control by about 6 %.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4h-j
- **Would settle it:** EQE on several devices with a repeatability figure.
- **Summary:** The control loses about 6 % of integrated JSC in Fig. 4h.

### D-05: Differences arise at the buried interface

**Claim (verbatim).** "the observed differences in photovoltaic performance due to thermal cycling and recovery period are most probably associated with the buried 2PACz/perovskite interface rather than with the bulk" (p. 13)

**Internal evidence.** The argument is that the absorber is nominally the same and EQE/JSC barely change. EQE at short circuit is insensitive to the recombination and resistance that set FF and VOC, so unchanged EQE does not exclude changes in the bulk. It also says nothing about the other layers and contacts.

**Alternatives.** PCBM/BCP morphology, Ag reaction or diffusion at 150 °C in vacuum, contact delamination or series resistance, bulk non-radiative defects. None is measured.

**Standard practice.** Half-stacks or impedance, VOC-limiting PL maps, and cross-sections of cycled devices.

**Strongest reading.** The treatment of the buried interface is the only intended difference between the devices, so it may matter.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 13; paper: Fig. 4h
- **Would settle it:** Cycle devices that differ only in top contact, and examine cycled cross-sections.
- **Summary:** Unchanged EQE does not separate the buried interface from the bulk or the top contact.

### D-06: Heating coefficients

**Claim (verbatim).** "During heating from RT to +150 °C, the control devices exhibited the largest negative coefficients of −0.392% °C-1 (FW) and −0.369% °C⁻¹ (RV), followed by DMF-treated (−0.215 and −0.187% °C-1) and ethanol-treated devices (−0.135 and −0.062% °C-1)" (p. 13, Fig. S5)

**Internal evidence.** All six values equal (P(150)-P(RT))/P(RT)/130 K using the single points of Fig. 4a-c at the '150' tick: (0.49-1)/130 = -0.392, (0.52-1)/130 = -0.369, (0.825-1)/130 = -0.135, (0.92-1)/130 = -0.062 %/°C. So they are two-point slopes. The ethanol trace drops to 0.64 at its first heated point and comes back; no linear coefficient describes it. DMF's minimum lies after the tick.

**Alternatives.** Time-dependent change (light soaking, ion migration, irreversible loss) rather than a temperature dependence; the traces are not retraced on cooling.

**Standard practice.** Fit a reversible temperature range after stabilisation, on several devices (P-5).

**Strongest reading.** Normalised PCE at the 150 °C point was 0.49-0.52 (control), 0.72-0.76 (DMF) and 0.83-0.92 (ethanol) of its start value in one trace each.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4a-c; p. 13
- **Would settle it:** Coefficients from reversible up and down ramps with intermediate points fitted.
- **Summary:** Two-point end-value slopes that skip a 36 % dip; not temperature coefficients.

### D-07: Small coefficient confirms robust interface

**Claim (verbatim).** "Ethanol treated devices show a smaller heating-stage coefficient despite the simultaneous application of different LEO like stressors, further confirming the robust 2PACz and the subsequent TCA quality" (p. 13)

**Internal evidence.** The literature values quoted (-0.36 and -0.12 %/°C for triple-cation PTAA and NiOx devices, up to 80 °C) match [36] [C-005]. They are not obtained the same way as this paper's two-point values (D-06), and a smaller slope does not identify the 2PACz interface.

**Alternatives.** A transient recovery in the ethanol device after its first-point dip.

**Strongest reading.** The ethanol device shown lost less PCE at the 150 °C point than the control shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 13; C-005
- **Would settle it:** Same-protocol coefficients on several devices.
- **Summary:** Compares unlike quantities and does not test the interface.

### D-08: Cooling-stage coefficients

**Claim (verbatim).** "the DMF treated devices showed a positive temperature coefficient of PCE (~0.07%/°C) whereas the control and ethanol treated devices show relatively lower (less than 0.02%/°C) temperature coefficients" (p. 13, Fig. 4c)

**Internal evidence.** DMF PCE rises from 0.66 after the 150 °C point to 0.87 at -150 °C, about 0.07 %/K in magnitude over 300 K. It rises as temperature falls, so dPCE/dT is negative, and it keeps rising on reheating to RT, so it is a time-dependent recovery.

**Strongest reading.** The DMF device recovered during cooling.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c
- **Would settle it:** Separate time and temperature with dwells.
- **Summary:** A recovery in time, with the sign convention reversed.

### D-09: Series resistance changes

**Claim (verbatim).** "the FW series resistance increased by approximately 79.5% and 55.0% for the control and DMF-treated devices, respectively, whereas ET treated devices exhibited a 31.4% reduction" (p. 12, Fig. S4)

**Internal evidence.** The values are in Fig. S4 / Table S2, not supplied.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 12
- **Would settle it:** Supply Fig. S4 and Table S2.
- **Summary:** Evidence is only in missing supplementary material.

### D-10: 48 h recovery values

**Check.** The text matches the RC bars of Fig. 4d. Device count and repeatability are not stated, which bears on the ranking claimed from these values (F-04), not on the values.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d
- **Summary:** Matches Fig. 4d.

## Group D summary

- Verdicts: 2 Supported, 5 Partially Supported, 2 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-01, D-06, D-10
- Registry changes made in this phase: none
