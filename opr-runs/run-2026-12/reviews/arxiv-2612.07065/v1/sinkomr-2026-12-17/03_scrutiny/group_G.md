# Group G: Timing, fluence and instrument

### G-01: XFEL response limited by the 30-fs pump

**Check.** X-ray pulse below 10 fs, pump 30 fs, residual shot-to-shot timing accuracy about 7 fs rms after correction (Methods pp. 25-26): the convolution is dominated by the pump, about 30 fs. The IRF is derived, not measured with a cross-correlation on the sample, and time zero is not described, but the superlattice step in Fig. 3a is consistent with a response of this order. Refs. [54], [55] (records match) are cited for timing; not opened.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** pump-limited response of about 30 fs follows from the stated pulse durations and timing accuracy

### G-02: SHG response limited by the 100-fs pump pulse

**Internal evidence.** The probe pulse duration (from an optical parametric amplifier at 1300 nm) and the pump-probe cross-correlation are not given; the instrument response is at least as long as the pump and the probe pulses combined. In Fig. 2c the rise (10 to 90 per cent about 0.15 ps) is only modestly longer than a 100-fs response would give (about 0.11 ps; C-01). The consequence is limited: the SHG timescale is only used as "before the lattice".

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Methods p. 27; Fig. 2c
- **Would settle it:** the probe pulse duration and a cross-correlation on the sample or a reference crystal
- **Summary:** probe duration and cross-correlation are not given; the response is probably somewhat longer than 100 fs

### G-03: Linear amplitude and unchanged dynamics with fluence

**Internal evidence.** SI Fig. 6a,b: Δq at +15 ps (0.5 to 5.1 mJ cm-2) and the superlattice ΔI/I at 150 fs (0.5 to 4.0 mJ cm-2) are linear with intercepts consistent with zero ((-2 ± 3)e-5 Å-1; (1 ± 3)e-3). SI Fig. 7: the superlattice trace at 0.93, 1.86 and 3.7 mJ cm-2 collapses approximately when divided by fluence over 0 to 3 ps, including the dip and partial recovery. Not shown: the dynamics of Δq at different fluences, and the dynamics at tens of ps and ns at different fluences. The statement is general ("the photoinduced X-ray-diffraction responses"); the linear tests are at single delays and for the first 3 ps of one observable. The fluence range is a factor of 4 for the dynamics.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI Fig. 6a,b; SI Fig. 7
- **Would settle it:** fluence series of Δq(t) and of ΔI/I(t) at 10 ps to 1 ns
- **Summary:** linearity shown at single delays, dynamics at three fluences for the superlattice to 3 ps only

### G-04: The linear-response conclusion "applies equally" to the synchrotron data

**Internal evidence.** The argument extends the XFEL fluence tests (G-03) to the synchrotron measurement because both used "this same fluence" (SI p. 14). The synchrotron geometry, spot sizes, pump incidence angle and repetition rate differ (Methods pp. 25-26), so the same incident fluence does not guarantee the same absorbed fluence or the same state, and no fluence series was taken in the synchrotron experiment. The conclusion that the ns timescales are "not distorted by saturation" is untested there.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI p. 14; Methods pp. 25-26
- **Would settle it:** a fluence series at the synchrotron beamline
- **Summary:** linearity was tested at the XFEL only, and is extended by assumption to the synchrotron

### G-05: The ab-plane SHG saturates above about 3 mJ cm-2

**Check.** SI Fig. 6c: linear to about 2.4 mJ cm-2, then flat at about -0.26 for three points above about 3 mJ cm-2, with point scatter about 0.02 and no per-point uncertainty. The behaviour is as stated, on three points. The main-text SHG (3.2 mJ cm-2) sits at its onset (relevant to C-09).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** three high-fluence points flatten at about -0.26, without error bars

### G-06: One "self-consistent time frame" for the charge order, lattice and polarization

**Internal evidence.** The three records come from three experiments: XFEL (3.7 mJ cm-2, pump at 1° to the X-ray beam, 30 Hz), synchrotron (3.7 mJ cm-2, about 15°, 945 Hz) and an all-optical setup (3.2 mJ cm-2, 1 kHz) (Methods pp. 25-27). How time zero was fixed for each and how the three were aligned is not described, and the absorbed fluence is not given. For the order-of-magnitude statement that the sub-picosecond responses precede the 15-ps shift, an offset of 100 fs or so is immaterial. For amplitudes and slow timescales (B-07, E-01) the differences matter.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 9; Methods pp. 25-27
- **Would settle it:** the time-zero procedure for each experiment and the absorbed fluence in each geometry
- **Summary:** three separate experiments; ordering is robust, amplitude and slow-timescale comparisons are not shown to be on one scale

## Group G summary

- Verdicts: 2 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: G-06 (B-07, E-01)
- Registry changes made in this phase: none
