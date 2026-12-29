# Group C: Time-resolved measurements and fits

### C-01: Repetition period

**Check.** 10 ms / 148 µs = 68. This assumes no much slower component, which the traces up to 640 µs cannot exclude.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4a
- **Summary:** 10 ms is over sixty times the longest fitted time constant.

### C-02: Temperature scale of the transients

**Claim (verbatim).** "At each time step, the resonant frequency is extracted and converted to a temperature using a pre-calibrated frequency-temperature relation" (Sec. IV, Fig. 3)

**Internal evidence.** Tmax in Fig. 4b (100 mK) minus peak ΔT in Fig. 3, at highest power: 765 − 545 = 220, 530 − 318 = 212, 505 − 278 = 227 mK; at lowest power 290 − 65 = 225, 228 − 12 = 216, 240 − 10 = 230 mK. A 100 mK base would give about 100. The TMXC of Fig. 3 is not stated. If it were 200 mK, the lowest-power points are still hard to reconcile: a 0.5 µW heater raising 200 to 212 mK would raise a 100 mK chip to only about 150 mK for T^4 conduction, not 228 mK. In addition the calibration is nearly flat below 250 mK, and one spectrum has 31 mK noise at 100 mK.

**Literature.** [23] found that its chip sat at 350 mK because of static on-chip power [C-006].

**Alternatives.** The chip may sit near 220 mK under a 100 mK mixing chamber (static heater leakage, readout power); Tbase may be fitted differently for the two figures; Fig. 3 may be at another TMXC.

**Standard practice.** Calibration per device and a stated baseline temperature (P-3).

**Strongest reading.** Relative heating traces are measured; their absolute temperature and baseline are not established.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 1d, 3b-d, 4b
- **Would settle it:** State TMXC for Fig. 3 and tabulate the pre-pulse thermometer temperature at each TMXC and each device.
- **Summary:** Peak temperature rises in Fig. 3 and peak temperatures in Fig. 4b differ by about 220 mK at a nominal 100 mK base.

### C-03: Single time constant as a measure

**Claim (verbatim).** "parametrising the transient with a single time constant provides a robust measure of the average relaxation rate across parameter space" (Sec. IV)

**Internal evidence.** The window starts 26 µs after the pulse ends. At 32 µW the trace at that point has fallen from 545 to about 210 mK at 0.2 mm (61% of the rise already gone), from 318 to 210 mK at 1.6 mm (34%) and from 278 to 205 mK at 2.5 mm (26%). The fitted tau therefore describes a different fraction of the relaxation at each distance, and not an average rate. No other window is tried.

**Literature.** On-chip thermometry elsewhere has needed two time constants to describe cooling [C-007].

**Alternatives.** Lateral diffusion gives a fast local component near the heater, then a common slow tail; this would explain distance-dependent fit results without a change of bottleneck.

**Standard practice.** Show residuals and the sensitivity of tau to the window start (P-6).

**Strongest reading.** tau is a reproducible time constant of the late tail (t > 26 µs).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3b-d, fit window
- **Would settle it:** Fit two exponentials to the whole decay, or show tau against window start for each distance.
- **Summary:** The fit starts after most of the decay at 0.2 mm, so it measures only the slow tail.

### C-04: Shorter relaxation at higher temperature

**Claim (verbatim).** "shortening thermal relaxation times across all spatial separations" (Abstract; Fig. 4a)

**Internal evidence.** All series in Fig. 4a fall between 100 and 400 mK, by roughly 35% to 50%. The quantity is the late-tail tau (C-03).

**Literature.** Cooling faster at higher temperature is the usual behaviour when conductance rises faster than heat capacity.

**Alternatives.** A change in the fast component cannot be assessed from these fits.

**Standard practice.** No uncertainties are given, but the trend exceeds the spread between powers (P-2).

**Strongest reading.** Late-time relaxation is faster at higher base temperature at all three distances.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4a
- **Summary:** The fitted late-tail time constant falls from 100 to 400 mK at all three distances.

### C-05: Range of cooling times

**Claim (verbatim).** "τcooling decreases monotonically from 120−150 µs at 100 mK down to 75 µs at 400 mK" (Sec. IV.a)

**Internal evidence.** At 0.2 mm and 100 mK the values are 106 to 121 µs, below the stated 120 to 150 µs; Sec. IV.b itself gives 105 to 120 µs. One 2.5 mm series rises slightly from 300 to 400 mK.

**Literature.** Not applicable.

**Alternatives.** Not applicable.

**Standard practice.** Consistent ranges (P-8).

**Strongest reading.** From about 105 to 150 µs at 100 mK to about 67 to 83 µs at 400 mK.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4a
- **Would settle it:** Correct the range.
- **Summary:** At 100 mK the plotted values are 106 to 148 µs.

### C-06: Distance dependence at 100 mK

**Claim (verbatim).** "at 100 mK, where cooling rates vary with heater distance" (Abstract; Fig. 4a)

**Internal evidence.** 106 to 121 µs at 0.2 mm, 122 to 137 µs at 1.6 mm and 143 to 148 µs at 2.5 mm.

**Literature.** Not applicable.

**Alternatives.** Different devices (A-03) and the different fraction of decay fitted (C-03) could contribute; the statement as worded concerns fitted rates only.

**Standard practice.** No error bars (P-2); the separation exceeds the power-to-power spread.

**Strongest reading.** Late-tail cooling times at 100 mK increase with distance.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a
- **Summary:** Fitted late-tail times differ by distance beyond the spread between powers.

### C-07: Uniform cooling at 400 mK

**Claim (verbatim).** "at an elevated temperatures, τcooling is independent of distance (d = 0.2−2.5 mm) and averages 75 µs across all applied powers" (Sec. IV.c)

**Internal evidence.** Values at 400 mK run from 67 to 83 µs with overlapping ranges; their mean is about 76 µs.

**Literature.** Not applicable.

**Alternatives.** Scatter of about ±8 µs would hide a distance dependence of that size.

**Standard practice.** An uncertainty on tau would set the limit (P-2).

**Strongest reading.** Any distance dependence at 400 mK is below about 10 µs.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a
- **Summary:** At 400 mK the three distances overlap within their scatter near 75 µs.

## Group C summary

- Verdicts: 4 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03, C-04, C-06, C-07
- Registry changes made in this phase: none
