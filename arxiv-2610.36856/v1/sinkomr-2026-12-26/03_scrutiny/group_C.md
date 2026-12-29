# Group C: Nanowire imaging

### C-01: 80 nm spacings resolved

**Claim (verbatim).** "we resolved 80 nm spacings between the superconducting nanowires utilizing a second probe with an optimized junction-to-tip distance" (Abstract; Results p. 6)

**Internal evidence.** Fig. 4d shows stripes. From the embedded image the period is 276 ± 10 nm, the wire pitch (200 + 80 nm). The dark stripes are about half a period wide, not 80 nm. The column-averaged profile spans −26.2 to −20.1 mT (fundamental 2.3 mT); pixel scatter about the row mean is 1.5 mT rms, against about 10 µT expected from the system noise (90 ms pixel assumed). The mean is −23 mT at −10 mT applied.

**Literature.** Field from a periodic source of period p decays at least as exp(−2πz/p). At z ≥ 122 nm (hJ = 83 + ht, ht ≥ 39 nm assumed) the factor for p = 280 nm is at most 0.065. For 6 nm NbN wires [C-005] and λ of 200–500 nm (assumed), the Pearl length 2λ²/d is 13–83 µm; a thin-strip calculation at 10 mT gives a 280 nm fundamental of about 0.0005–0.003 mT at z = 122 nm, against 2.3 mT seen.

**Alternatives.** Heating, mechanical or electrical pickup, height variation or a read-out near the V(B) extremum could produce periodic voltage contrast. Height feedback is off during scans (p. 9), which limits feedback crosstalk, but no control (above Tc, zero field, field reversal, second height) is shown.

**Standard practice.** P-4, P-5, P-11.

**Strongest reading.** A periodic contrast at the 280 nm wire pitch is detected. That it is the diamagnetic field, at the stated size, is not established; an 80 nm feature is not resolved at its size.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c,d; C-005
- **Would settle it:** Line profiles with a field-dependence control, and an isolated edge or two features 80 nm apart.
- **Summary:** Image shows the 280 nm pitch, not an 80 nm width; magnitude is unexplained.

### C-02: Resolution better than 80 nm

**Claim (verbatim).** "demonstrating that the probe’s spatial resolution is better than 80 nm" (Results p. 6; Discuss p. 6; Conclusion p. 8)

**Internal evidence.** The inference is from seeing a gap in a periodic 280 nm pattern. Seeing that pattern needs a response at spatial period 280 nm, not at 80 nm; its second harmonic (140 nm) would be damped by a further factor of at least exp(−2π·122/280) = 0.065. No edge or point response is measured. The standoff (≥ 83 nm + ht) and the bridge width (121 nm for probe 1; probe 2 not stated) both exceed 80 nm.

**Literature.** Resolution is set by sensor size and standoff [C-001].

**Alternatives.** Any periodic signal at the wire pitch looks the same.

**Standard practice.** A resolution criterion applied to a line cut (P-11, P-12).

**Strongest reading.** Narrower form: probe 2 shows contrast from a structure of 280 nm period, so its response extends to that scale if the contrast is magnetic. Nothing shows a response at 80 nm.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4, Methods hJ; C-001
- **Would settle it:** Edge-spread or two-line measurement with probe 2 at known height, plus its vortex FWHM.
- **Summary:** Only the 280 nm pitch is shown; 80 nm resolution is not.

### C-03: Probe 2 behaves like probe 1

**Claim (verbatim).** "The field dependence of the critical current exhibited behavior to the previous probe in Figure 1." (Results, p. 6)

**Internal evidence.** A word such as 'similar' is missing. No V(B), Ic, bias or noise for probe 2 is shown, although Fig. 4 depends on them.

**Literature.** None.

**Alternatives.** None possible.

**Standard practice.** Show the data (P-3).

**Strongest reading.** Cannot be judged.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 6
- **Would settle it:** V(B) and noise of probe 2.
- **Summary:** No data shown for probe 2.

## Group C summary

- Verdicts: 0 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02
- Registry changes made in this phase: none
