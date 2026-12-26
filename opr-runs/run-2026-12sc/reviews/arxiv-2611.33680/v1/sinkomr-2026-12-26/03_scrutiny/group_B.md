# Group B: RF drive and PLL

### B-01: What the loop nulls

**Claim (verbatim).** "the RF signal frequency is adjusted to minimize the phase difference by the feedback loop, thereby automatically aligning the two frequencies" (Sec. 2.1, p. 3)

**Internal evidence.** The paper's detector output spans 0 to 1.8 V and the offset shifts it by −0.9 V, so zero control voltage is mid-range, not an extreme of the detector's characteristic. A detector monotonic in phase difference therefore rests at an intermediate phase. For the AD8302 mid-scale is, as recalled and not checked in this run, ±90° [C-008, unverified]. The frequency is aligned only if the manual phase shifter places the cavity resonance at that set point (Fig. 1).

**Alternatives.** The wording may mean 'minimize the error signal'.

**Standard practice.** Give the phase set point and how the loop phase is calibrated on resonance (P-8).

**Strongest reading.** The loop holds the phase difference at a fixed set point.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.1, p. 3
- **Would settle it:** State the lock set point and the phase-shifter calibration procedure.
- **Summary:** The loop servoes the detector to a set point set by the offset and phase shifter, not to a minimum phase difference.

### B-02: Network analyzer seeds the loop down to Tc

**Claim (verbatim).** "The network analyzer … was used both to provide the PLL with an initial seed frequency for the cavity’s resonant mode and to measure cavity scattering parameters … at temperatures as low as the critical temperature." (Sec. 2.1, p. 3)

**Internal evidence.** Stated in the past tense, but the next paragraph says the test was run "with the cryogenic system not yet implemented", and no S-parameter trace of a cavity appears anywhere. Fig. 7a shows a VNA trace near −100 dB with no resonance.

**Alternatives.** The sentence may describe intended use.

**Standard practice.** Show one S21 resonance trace, or write it as a design function.

**Strongest reading.** The design includes a switchable network analyzer for seeding the loop.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.1, p. 3
- **Would settle it:** A measured cavity S21 trace and the resulting seed frequency.
- **Summary:** No cavity or cryogenic data are shown, and the only test states the cryogenic system was not yet implemented.

### B-03: PLL mode suited to conduction-cooled cavities

**Claim (verbatim).** "The PLL mode offers high stability and precise control of the power and phase of the output from the solid-state power amplifier (SSPA), making it well-suited for accurate measurements of conduction-cooled SRF cavities." (Sec. 2.1, p. 3)

**Internal evidence.** Fig. 5 contains no SSPA and no resonator, and no power- or phase-stability data are shown. The statement is asserted.

**Literature.** VCO-PLL operation of SRF cavities is established practice (Powers [C-001]; Ozelis [C-002]), which supports the approach in general but not this implementation.

**Alternatives.** Stability may be adequate; it has not been shown here.

**Standard practice.** Phase error and forward-power stability with a resonant load of representative bandwidth (P-8).

**Strongest reading.** PLL operation is a standard method, and a loop was closed between two signal generators.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. 2.1, Fig. 5; C-001
- **Would settle it:** Closed-loop phase error and SSPA power stability measured with a high-Q resonator in the loop.
- **Summary:** No SSPA, power or phase stability, resonator or cavity measurement is presented.

### B-04: FM deviation limited by spurs

**Claim (verbatim).** "spurious components and spectral noise became apparent around the carrier, limiting the test to an FM deviation setting of approximately 450 kHz" (Sec. 2.1, p. 3)

**Internal evidence.** No spectrum at or beyond the onset is shown, and no criterion for 'apparent' is given. Fig. 6 marks an out-of-lock region from about 450 kHz/V; its largest data point is at 400 kHz/V. Fig. 7a shows a deviation setting of 500 kHz, above this limit, in an undated screenshot of unstated purpose.

**Standard practice.** Carrier spectra below and above the onset.

**Strongest reading.** A limit near 450 kHz is reported.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 2.1, p. 3
- **Would settle it:** Spectrum-analyzer traces at 400, 450 and 500 kHz/V.
- **Summary:** No spectra are shown, so the onset of oscillation cannot be judged.

### B-05: Stable tracking range

**Claim (verbatim).** "We achieved a maximum stable PLL operating range of slightly above 300 kHz" (Sec. 4, p. 6; Fig. 6)

**Internal evidence.** Fig. 6 reaches +319 059/−350 208 Hz at 400 kHz/V, so 'slightly above 300 kHz' is each side's half-range (669 kHz in total). Recomputed: 319059/400000 = 0.798 V and 350208/400000 = 0.876 V; the 1, 10 and 100 kHz/V settings give 0.797–0.798 and 0.876–0.878, and the integer values at 10 and 100 Hz/V agree within about 2 Hz, so the range is the deviation setting times the control-voltage swing, as a hold-in limit should be. How the lock edges were found is not stated, and there are no repeats or error bars. The test (Fig. 5) has no SSPA, cables to a cryostat, or resonator.

**Literature.** Powers describes VCO-PLL operation with cavities of order 1 Hz bandwidth [C-001]; nothing there makes a bench hold-in range predict it.

**Alternatives.** The edges could be computed from measured voltages rather than observed; the text does not say. A resonator changes the loop: transmitted amplitude collapses away from resonance, so the frequency from which lock can be acquired is not the hold-in range.

**Standard practice.** Separate hold-in and capture ranges, with a resonant load (P-8); uncertainties and repeats (P-2, P-7).

**Strongest reading.** With two signal generators and a common reference, the loop held lock over about ±0.32–0.35 MHz of source offset at 400 kHz/V.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5, Fig. 6, Sec. 2.1
- **Would settle it:** Lock and capture ranges measured with a high-Q resonator, with the edge criterion stated.
- **Summary:** Shown for a generator-to-generator bench loop, one-sided, without resonator, method or uncertainty.

### B-06: Range sufficient for microphonics

**Claim (verbatim).** "more than sufficient to accommodate typical frequency fluctuations due to microphonics in conduction-cooling systems" (Sec. 4, p. 6; Sec. 2.1)

**Internal evidence.** The ratio 300 kHz / 23 Hz = 1.3×10⁴ is correct. The 23 Hz is a peak shift in one 915 MHz conduction-cooled cavity [C-005], not a survey of 'typical' systems; that frequency is also below the paper's 1.3–1.6 GHz band. Sufficiency on a resonance of hertz width depends on residual phase error and loop stability with the resonator, not on hold-in range.

**Literature.** Ciovati et al. report a peak excursion of (23.0 ± 0.9) Hz, with spectral peaks at 1.2, 42 and 360 Hz [C-005]. The loaded bandwidth, and so the requirement, depends on coupling.

**Alternatives.** The loop may well follow 23 Hz excursions; a gain of hundreds of kHz per volt could also oscillate with a resonator and SSPA delay in the loop.

**Standard practice.** Closed-loop error spectrum with a resonator and an injected frequency modulation (P-8).

**Strongest reading.** The hold-in range of the bench loop is not what would limit tracking of tens of hertz.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. 2.1, Fig. 6; C-005
- **Would settle it:** Residual phase error on a high-Q resonator with 23 Hz, 1–400 Hz disturbances.
- **Summary:** 300 kHz far exceeds 23 Hz as a hold-in range; locking quality on a narrow resonance is untested.

### B-07: Cause of the asymmetry

**Check.** 319059/400000 = 0.798 V and 350208/400000 = 0.876 V, sum 1.67 V against the 1.7 V measured. The sign and size of the asymmetry follow.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 6 implies swings of 0.80 and 0.88 V, close to the stated +0.8 and −0.9 V.

### B-08: Cited microphonics value

**Check.** Abstract and Sec. VI.C of the source: peak excursion (23.0 ± 0.9) Hz [C-005].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-005
- **Summary:** The source reports a 23 Hz peak frequency shift.

## Group B summary

- Verdicts: 2 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-05
- Registry changes made in this phase: none
