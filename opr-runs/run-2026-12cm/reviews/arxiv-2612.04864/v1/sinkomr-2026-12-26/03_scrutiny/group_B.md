# Phase 3: Group B, AC and DC transport

### B-01: ambient AC and DC follow similar curves

**Claim (verbatim).** "At ambient pressure, measured on a separate crystal outside the cell, low-frequency AC (1.5 Hz) and DC measurements follow closely similar temperature dependences (Fig. 2b), as expected for an ordinary conductor" (Results, p3)

**Internal evidence.** Fig 2b: DC and 1.5 Hz AC at 0.5 uA agree to about 10%. Fig S9b: the DC peak resistance falls from about 147 to 47 to 13 kOhm as the current goes from 0.5 to 5 to 50 uA, a factor of 11. The ambient comparison uses equal currents; the 6 GPa comparison uses 10 uA AC against 0.5 uA DC.

**Literature.** Nonlinear and third-harmonic transport in EuCd2P2 at ambient pressure is reported by [30] [C-002].

**Alternatives.** Self-heating or percolative nonlinearity at ambient; either way the control at the high-pressure protocol is missing (P-4).

**Standard practice.** A matched-protocol control (P-4).

**Strongest reading.** At matched 0.5 uA, AC at 1.5 Hz and DC agree at ambient pressure.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig S9b
- **Would settle it:** Compare AC and DC at ambient with the 10 uA AC and 0.5 uA DC used under pressure.
- **Summary:** The curves agree, but the same crystal is strongly non-ohmic, so it is not an ordinary conductor.

### B-02: AC and DC curves separate at 4.5-6 GPa

**Claim (verbatim).** "by 4.5–6 GPa AC and DC measurements made at the same pressure, temperature and field no longer follow the same resistance curve" (Results, p3)

**Internal evidence.** Fig 2c at 34 K: AC about 380, DC about 265 kOhm; at 60 K: AC about 45, DC about 110 kOhm. Fig 4f shows the same kind of split at 2.5 T. Only 6 GPa is shown as a direct AC-DC overlay; at 4.5 GPa the DC data are at 4.2 GPa.

**Literature.** Not applicable.

**Alternatives.** Protocol effects (different current, separate runs); those bear on the interpretation (B-05), not on the difference in readings.

**Standard practice.** No repeat runs or uncertainties on the two curves (P-2).

**Strongest reading.** As written for 6 GPa.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The 6 GPa AC and DC curves differ by 100 kOhm and more near and above the peak.

### B-03: AC resistance exceeds DC despite larger current

**Claim (verbatim).** "For an ohmic conductor the AC and DC resistances would coincide. Here the DC resistance decreases smoothly and reversibly with increasing current (Supplementary Fig. S5), so the larger AC amplitude should, if anything, give a lower resistance; it gives a higher one." (Results, p3)

**Internal evidence.** At 35 K, AC about 365 kOhm against DC about 245 (Fig 2c). The text says both magnitude and in-phase part exceed DC, but Fig 2c does not say which it plots and no in-phase curve is shown. If it is the magnitude, the in-phase part at a phase of about -40 degrees (Fig S1c) is about 280 kOhm, still above DC by about 15%. S5 gives 227 kOhm at 35 K near zero current and 252 kOhm at 39 K (see B-06).

**Literature.** Not applicable.

**Alternatives.** Drift between runs; an error in the DC reading (offsets, see B-07).

**Standard practice.** Matched-amplitude AC and DC (P-4).

**Strongest reading.** Amplitude-dependent heating cannot make the AC reading higher than the DC one.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig 2c, Fig S5, Fig S1c
- **Would settle it:** Plot the in-phase component at 6 GPa with DC at 0.5 and 10 uA from one run.
- **Summary:** The argument from current amplitude is sound in direction, but the S5 data it uses disagree with Fig 2c at 39 K, and the in-phase AC data are not shown.

### B-04: quasi-static sweeps retrace at every rate

**Claim (verbatim).** "Quasi-static DC sweeps retrace themselves at every ramp rate" (Results, p4)

**Internal evidence.** Fig S5 shows up and down ramps at 39 K (0.4 and 0.2 uA/s) and a third ramp to 10 uA at 0.044 uA/s. The 35 K data have one rate and direction. The loop measurements ramp at about 40 uA/s, a hundred times faster.

**Literature.** Not applicable.

**Alternatives.** None needed.

**Standard practice.** Intermediate ramp rates would show where hysteresis sets in.

**Strongest reading.** At 39 K and 6 GPa, slow sweeps (0.044-0.4 uA/s) are reversible.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig S5
- **Would settle it:** Sweeps at rates up to the 40 uA/s used in the loop measurements.
- **Summary:** Retracing is shown at 39 K for rates of 0.044-0.4 uA/s only.

### B-05: two distinct transport branches selected by excitation

**Claim (verbatim).** "Pressure both creates distinct transport branches, selected by AC or DC excitation" (Abstract; Results, p3-4)

**Internal evidence.** Readings differ at 6 GPa (B-02). But the two protocols differ in current (20 times), frequency and instrument option; no run alternates them; no amplitude-matched pair exists; and the S5 quasi-static value at 39 K (252 kOhm) is near the AC curve (about 265) rather than the DC curve (about 170) of Fig 2c. In the paper's favour, a DC valley appears in separate sweeps at every field (Fig 4c,f). The Table S1 caption adds that the high-resistance state is recovered under AC excitation and at DC bias down to 10 nA (no data shown), so the low branch may be selected by DC bias level.

**Literature.** The sources read do not report an AC-DC branch split for this compound.

**Alternatives.** (1) Run-to-run or thermal-history drift between data sets. (2) Offset or drive-mode effects in the DC option, whose settings are not given. (3) Inhomogeneous current paths with non-ideal van der Pauw contacts, which the paper invokes for the negative voltage. (4) High contact resistance affecting one instrument. None is excluded by a measurement (P-5, P-11).

**Standard practice.** Switching between states on one sample with matched conditions is the normal demonstration (P-4).

**Strongest reading.** At 6 GPa the DC (0.5 uA) and AC (1 Hz, 10 uA) readings of this sample differ strongly in temperature profile.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig 2c, Fig S5, Fig S9b; Methods p9
- **Would settle it:** In one loading, interleave AC (10 and 0.5 uA) and DC (0.5 and 10 uA) at fixed T, switch back and forth, and repeat with the current and voltage contacts permuted.
- **Summary:** The AC and DC readings differ, but that these are two reproducible states of the crystal is not shown.

### B-06: branches recur over repeated cycles

**Claim (verbatim).** "These branches recur over repeated temperature and current cycles and are separated by resistance differences far exceeding the measurement uncertainty" (Results, p3-4)

**Internal evidence.** Fig S1a shows AC cooling and warming pairs at 5.7 and 6 GPa that nearly overlap, so the AC curve does recur. No repeated DC R(T) at the same conditions is shown; the DC valley does appear in separate sweeps at several fields (Fig 4c,f). At 6 GPa, 0 T, S5 reads 252 kOhm at 39 K near zero current; Fig 2c and Fig 4c read about 170 +- 10 kOhm (interpolated between 38 and 40 K). S5 also rises from 35 to 39 K while the DC curve of Fig 2c falls. No measurement uncertainty is quoted anywhere.

**Literature.** Not applicable.

**Alternatives.** S5 may come from another loading or thermal history, which in a history-dependent sample could give another value; the paper does not say. So the discrepancy casts doubt on recurrence without disproving it.

**Standard practice.** Repeats with stated uncertainty (P-2, P-10).

**Strongest reading.** The AC curve repeats between cooling and warming.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig S5, Fig 2c, Fig 4c
- **Would settle it:** Show repeated DC and AC R(T) cycles from one loading with an uncertainty, and say which run each figure comes from.
- **Summary:** No repeated DC curve is shown, and the DC resistance at 39 K, 6 GPa is 252 kOhm in Fig S5 against about 170 kOhm in Fig 2c.

### B-07: negative four-terminal DC voltage read as current redistribution

**Claim (verbatim).** "we interpret it as evidence of current redistribution rather than as an intrinsic property" (Results, p4; Fig 2c inset)

**Internal evidence.** Minimum about -5 kOhm at 0.5 uA, that is -2.5 mV. Table S1 lists baseline voltages of 0.86-16.8 mV at 24 K and 6 GPa. Methods do not say whether the DC option reverses polarity to cancel offsets. The negative window moves with field (Fig 4c), which a fixed offset alone would not give.

**Literature.** Not applicable.

**Alternatives.** Uncancelled thermoelectric or contact offset; common-mode effects at unbalanced contacts; real current redistribution. The data shown do not choose.

**Standard practice.** Polarity reversal and contact permutation (P-11).

**Strongest reading.** The DC reading is negative in a narrow window; its origin is open.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig 2c inset, Table S1
- **Would settle it:** Measure the DC voltage with both current polarities at 24 K and report V(+I), V(-I) and V(0).
- **Summary:** The negative reading corresponds to about 2.5 mV, within the zero-current offsets of 1-17 mV the paper records at the same pressure and temperature.

## Group B summary

- Verdicts: 1 Supported, 4 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
