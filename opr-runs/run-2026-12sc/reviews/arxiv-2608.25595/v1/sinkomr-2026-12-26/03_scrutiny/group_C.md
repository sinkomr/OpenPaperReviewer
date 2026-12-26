# Group C: Pulse processing and timing

### C-01: number of pulses in the template

**Claim (verbatim).** "The pulse template is obtained by averaging several hundred well-reconstructed particle pulses within the detector’s linear response range" (p. 15)

**Internal evidence.** Sec. 5.1 says several hundred pulses per channel. The Fig. 8a caption says the detector D template was obtained "by averaging 11 particle events", and Fig. 8b says these Fourier templates are used to build the optimum filters (P-4, P-6). The two cannot both describe detector D, the detector with the best quoted resolution. A separate illustrative template does not resolve this: Sec. 5.3 names the Fig. 8a template as the one used in the truncated fit, and the Fig. 8b caption says these templates build the optimum filters.

**Literature.** Ref. [8] describes averaging several hundred signals and using LED pulses when particle pulses were too few [C-001].

**Alternatives.** Fig. 8a could be a different, illustrative template; the text does not say so.

**Standard practice.** State the number of pulses in each template.

**Strongest reading.** Templates were averaged from particle pulses; for detector D the figure shows 11.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 15 against Fig. 8a caption, p. 16
- **Would settle it:** The number of pulses in the templates used for Table 1, per channel.
- **Summary:** Text says several hundred, caption says 11.

### C-02: time constants over six detectors

**Check.** Fig. 8a values for D (0.22, 0.59, 3.51 ms) lie within the quoted means and spreads; per-detector values are not tabulated, and the values assume calorimetric labelling, as stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Consistent with the one fit shown.

### C-03: calorimetric design regime

**Claim (verbatim).** "the thermal coupling of the TES to the heat bath is chosen sufficiently weak that the TES relaxation is slow compared with the phonon-collection timescale, resulting in a pulse decay time that is typically about one order of magnitude longer than the rise time." (p. 16)

**Internal evidence.** The measured τin/τath = 0.58/0.20 = 2.9, not much greater than 1, and the paper says the two are of the same order and that TES relaxation may limit collection. For two exponentials with this ratio the peak reaches only about 57 % of the ideal calorimetric height (r^(−1/(r−1)) with r = 2.9), which affects sensitivity, not proportionality to energy. The "order of magnitude" decay-to-rise statement holds for τth/τath ≈ 18 but not for τin/τath.

**Literature.** Ref. [8] found τin/τath ≈ 37 in a different design [C-001]. Ref. [17] was not opened.

**Alternatives.** With a ratio near 3 the pulse shape alone does not fix which constant is collection and which is relaxation; the paper assumes calorimetric assignment.

**Standard practice.** An independent estimate of the TES thermal relaxation time would fix the labelling.

**Strongest reading.** The design aims at calorimetric operation; the measured separation of time scales is only about a factor of three.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 16–17
- **Would settle it:** An independent thermal-relaxation measurement (heater step) on one TES.
- **Summary:** The regime is only marginally calorimetric, as the paper partly says.

### C-04: time constants shorter than in Ref. [8]

**Check.** Ref. [8] Table I gives 0.37, 13.8 and 44.2 ms for its CaWO4 detector [C-001]; ratios to the present means are 1.9, 24 and 12.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputed from the cited table.

### C-05: coincidence window and dead time

**Claim (verbatim).** "the measured pulse time scales indicate that the MDM detectors can be operated efficiently in coincidence with the surrounding veto systems … with an expected muon-induced dead time of only 4 %." (Sec. 6; p. 17)

**Internal evidence.** 120 µs follows from assuming the window scales with rise time (stated on p. 17); 325 Hz × 120 µs = 3.9 %. No timing-resolution measurement of these detectors is shown.

**Literature.** Ref. [8] set windows from measured time-difference distributions and found time resolution scaling as 1/E, and estimated 2–8 % dead time at this muon rate depending on detector response [C-001]; Ref. [16] repeats the range [C-005].

**Alternatives.** Time jitter near threshold depends on signal-to-noise and template, not only on rise time.

**Standard practice.** A time-resolution-versus-energy curve, as in Ref. [8].

**Strongest reading.** A dead time of order 4 % is plausible and inside the cited 2–8 %; it is a projection.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 17, Sec. 6; C-001
- **Would settle it:** LED or coincidence measurement of the time resolution of these detectors down to threshold.
- **Summary:** Scaling assumption; the conclusion drops the condition.

## Group C summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02
- Registry changes made in this phase: none
