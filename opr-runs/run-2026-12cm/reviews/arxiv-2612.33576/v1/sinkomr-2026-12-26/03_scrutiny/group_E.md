# Group E: Capacitor leakage

### E-01: Similar current at low fields

**Claim (verbatim).** "At low electric fields (|E| < 2.5 MV/cm), the two samples exhibit similar current densities" (Electrical properties, p. 6, Fig. 5a)

**Internal evidence.** Fig. 5a, 300 dpi: outbound branches overlap within about a factor of 2 below 2.5 MV/cm. On the positive return branch at 2 MV/cm TZ lies near 1×10^-6 A/cm2 and TH near 2×10^-7 A/cm2.

**Literature.** None.

**Alternatives.** Not applicable.

**Standard practice.** None.

**Strongest reading.** Outbound currents are similar at low field.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5a
- **Would settle it:** Say that the statement refers to the outbound branch.
- **Summary:** True for the outbound sweeps; the positive-bias return sweeps differ by about an order of magnitude below 2.5 MV/cm.

### E-02: Zr-first capacitors leak more

**Claim (verbatim).** "Compared with Hf-first devices, Zr-first capacitors exhibit higher leakage currents at elevated electric fields" (Conclusion, p. 8; Abstract)

**Internal evidence.** Read from Fig. 5a (factor about 1.3 reading uncertainty): +5 MV/cm, TZ 5-6×10^-3, TH about 9×10^-4 A/cm2; -5 MV/cm, TZ 2.5×10^-4, TH 3-4×10^-5 A/cm2. The groups do not overlap. The abstract's 'under positive bias' is narrower than the data: the excess is at least as large under negative bias.

**Literature.** None.

**Alternatives.** These concern the cause (E-09). One deposition per condition (P-12), so wafer-to-wafer scatter is unknown.

**Standard practice.** Five devices per film is normal; repeat depositions would be needed to call it a property of the sequence.

**Strongest reading.** On these two wafers, the Zr-first film leaks more at high field in both polarities.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5a
- **Summary:** About 6 times at +5 MV/cm and 8 times at -5 MV/cm, with five devices per sample that agree closely.

### E-03: Zr-first devices show more temperature-dependent hysteresis

**Claim (verbatim).** "TZ 50c shows pronounced temperature-dependent hysteresis under positive bias, with the current density during the return sweep exceeding that of the outbound sweep" (Electrical properties, p. 6, Fig. 5b)

**Internal evidence.** Fig. 5b shows the positive return branch opening steadily from 10 to 70 °C; Fig. 5c (TH) shows small loops. Fig. 5a shows the 25 °C loop on five devices each.

**Literature.** None.

**Alternatives.** Cause of the hysteresis (E-06, E-09). Sweep rate, sweep order and prior cycling are not reported (P-16); temperature order on the single device is not stated, so cumulative stress could add to the apparent temperature dependence.

**Standard practice.** P-16.

**Strongest reading.** Observed as stated for these devices; the temperature dependence rests on one device per sample.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5a-c
- **Summary:** The loop is large on all five TZ devices at 25 °C and grows with temperature on the one device followed.

### E-04: 0.75 eV activation energy at all fields with hysteresis

**Claim (verbatim).** "yielding an apparent activation energy of approximately 0.75 eV across all electric fields where the hysteresis is observed" (Electrical properties, p. 6; Supp. Note 5)

**Internal evidence.** Supp. Fig. 8a legend: 0.876 eV (2.0 MV/cm), 0.835 (2.5), 0.794 (3.0), 0.752 (3.5), 0.752 (4.0), 0.763 (4.5). Fig. 8b adds about 1.6 eV at 1.0 MV/cm and 1.15-1.25 eV at 1.1-1.3 MV/cm (read ±0.1 eV), well outside the error bars. Fig. 5b shows hysteresis from about 1 MV/cm.

Supp. Note 5 shows Arrhenius plots for 2-4.5 MV/cm only and states "approximately 0.75 eV across the field range of the hysteresis".

**Literature.** None.

**Alternatives.** Not applicable.

**Standard practice.** The quoted errors are regression standard errors on five temperatures from one device.

**Strongest reading.** The apparent activation energy of the return-minus-outbound current falls with field and is 0.75-0.8 eV from about 3 to 5 MV/cm.

**Defence pass.** Severity lowered to Minor. Between 2 and 5 MV/cm the values are 0.75-0.88 eV (Supp. Fig. 8a,b), still comparable with the barriers cited; the mechanism is worded only as plausible (p. 7), and the Conclusion (p. 8, "may involve") uses no value. Quoting the field range corrects the statement and leaves the conclusions standing.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Supplementary Fig. 8a,b; paper: Fig. 5b
- **Would settle it:** Quote the field dependence, or the field window (about 3.5-4.5 MV/cm) over which 0.75 eV holds.
- **Summary:** Supp. Fig. 8 shows about 1.6 eV near 1 MV/cm and 0.88 eV at 2 MV/cm, falling to 0.75 eV only near 3.5-4.5 MV/cm.

### E-05: Earlier work found traps 0.17-0.27 eV above the TiN Fermi level

**Claim (verbatim).** "oxygen-vacancy-related trap states in HZO were identified approximately 0.17 to 0.27 eV above the Fermi level of the TiN electrode" (Electrical properties, pp. 6-7)

**Internal evidence.** Citation only.

**Literature.** The abstract of [10] is about replacing the top electrode of ferroelectric tunnel junctions and reports no trap energies [C-008]; the publisher page refused access.

**Alternatives.** Not applicable.

**Standard practice.** Not applicable.

**Strongest reading.** Not judged.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-008
- **Would settle it:** Check the full text of [10] or cite the work that reports the trap energies.
- **Summary:** The cited article's abstract does not mention trap levels and its full text could not be opened.

### E-06: 0.75 eV matches oxygen-vacancy migration

**Claim (verbatim).** "the apparent activation energy of 0.75 eV is comparable to reported oxygen-vacancy migration barriers in hafnia-based oxides, making a vacancy-migration-controlled contribution to the measured current plausible" (Electrical properties, p. 7)

**Internal evidence.** The value holds only in part of the field range (E-04) and belongs to a difference of two currents.

**Literature.** Monoclinic HfO2: 0.7 eV for the doubly charged vacancy, 2.4 eV neutral [C-005]. Amorphous HfO2: 0.6 eV neutral, 2.4 eV crystalline [C-006]. [39] concerns zirconia and its abstract gives no value [C-007].

**Alternatives.** Trap emission, Poole-Frenkel conduction with field-lowered barrier, proton motion.

**Standard practice.** None.

**Strongest reading.** Vacancy migration is one candidate consistent in magnitude; the paper words it as plausible.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-005; C-006; C-007
- **Would settle it:** State which vacancy charge state and phase are meant; add sweep-rate dependence.
- **Summary:** Matches some charge states and phases only; an energy match cannot identify the process.

### E-07: Negative-bias current fits Poole-Frenkel with permittivity 5.11

**Check.** The inset shows five temperatures with fit lines over -5 to -4 MV/cm. The inset is too small to judge residuals, no uncertainty or thickness error is given, and the two supplement sources for the comparison value were not opened. The text places the inset in Fig. 7b; it is in 7a.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Basis:** paper: Supplementary Fig. 7a inset
- **Summary:** The inset shows the fit following the data; the value cannot be re-derived from what is shown.

### E-08: The device films are about 5 nm thick

**Claim (verbatim).** "50 cycles of HZO (approximately 5 nm) were deposited on TiN at 200 °C" (Methods, p. 9)

**Internal evidence.** No method or value of thickness measurement appears. A nominal value is used for both films' field axes.

**Literature.** None.

**Alternatives.** A different first-pulse uptake, as claimed for TZ, would if it recurred in the device reactor make the films differ.

**Standard practice.** P-17.

**Strongest reading.** 50 cycles were run; 5 nm is nominal.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Methods, p. 9
- **Would settle it:** Measure both films (XRR or ellipsometry) and report composition.
- **Summary:** No thickness measurement is reported for either film, yet it sets the field axis.

### E-09: Leakage differences come from the TiN/HZO interface

**Claim (verbatim).** "Such deviations from conventional ALD growth may promote the formation of electrically active defects at the interface, potentially contributing to the higher leakage currents and stronger hysteresis observed for TZ 50c" (Electrical properties, p. 8; Conclusion)

**Internal evidence.** No interface or film measurement is made on the capacitors. Devices come from a different reactor (Picosun) with its own dosing. If the precursors alternate over the 50 cycles, as in the AP-XPS runs, Zr-first ends with Hf and Hf-first ends with Zr, so the W/HZO interface differs as well. TZ leaks about 6-8 times more even at -5 MV/cm, where Supp. Note 5 says electrons are injected from W and fits them with a bulk-limited Poole-Frenkel law.

**Literature.** ZrO2 seed layers change HZO crystallisation and ferroelectric properties [C-010], [C-011], which would also change leakage through the bulk.

**Alternatives.** Thickness difference, crystallinity or phase difference, top-interface difference, composition, or ordinary wafer-to-wafer variation.

**Standard practice.** P-16, P-17.

**Defence pass.** The authors can reply that they say only "may promote" and "potentially contributing" (p. 8). The hedge does not mention the different reactor or the changed top interface, and the Abstract goes on to draw a lesson about controlling buried interfaces (F-03). Kept.

**Strongest reading.** The two recipes gave different leakage; where in the stack the cause lies is not determined.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a; paper: Methods, p. 9
- **Would settle it:** Films with the same top layer and supercycle body that differ only in the first cycle, with measured thickness, phase and composition, made in several runs.
- **Summary:** The device films were grown differently, not characterised, and the reversed order also changes the top interface.

## Group E summary

- Verdicts: 3 Supported, 2 Partially Supported, 2 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: E-02, E-09
- Registry changes made in this phase: none
