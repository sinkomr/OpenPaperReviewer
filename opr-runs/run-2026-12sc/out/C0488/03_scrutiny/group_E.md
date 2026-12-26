# Phase 3: Group E: Simulation, optimization and limits

### E-01: Overdamping lowers excitation tenfold

**Claim (verbatim).** "predict that the DAC excitation rate can be lowered 10 times further by overdamping the Josephson junction (JJ) in the DAC load loop." (Abstract; Fig. 8)

**Internal evidence.** Fig. 8: leakage falls from about 5e-5 to 7e-5 at 10 ps to below 5e-6 above about 50 ps, and total error to about 4e-6, so at least tenfold in the model. The claim is what the simulations predict, and Fig. 8 shows it. Caveat: the model's present-device value (5e-5) is ten times below the measured 5e-4 (C-03), so the prediction may not carry over to the measured rate. Sec. IV and the Fig. 5 caption state that the model has one DAC and gives less excitation than measured.

**Literature.** No outside source bears on it beyond those cited; none cited.

**Alternatives.** Excitation from other DACs, drive crosstalk or heating would not be removed.

**Standard practice.** P-15.

**Strongest reading.** The claim as written, as a simulation prediction.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 5, 8
- **Would test it on hardware:** Fabricate load-junction shunts giving L/R near 60-115 ps and measure the excitation map.
- **Summary:** Fig. 8 shows more than tenfold lower simulated excitation; the single-DAC model already gives about ten times less than measured, so hardware benefit is untested.

### E-02: Leakage floor slew time

**Claim (verbatim).** "the average soliton DAC-induced leakage error is minimized when the slew rate is 175 ps or slower" (Sec. IV)

**Internal evidence.** Blue points reach about 2e-8 by 120 ps, show a bump to about 5e-8 at 140-160 ps and then drift slightly lower. The stated link to 1/f01 = 147 ps is looser than the text says.

**Literature.** No outside source bears on it beyond those cited; none cited.

**Alternatives.** None that changes the verdict beyond what is said above.

**Standard practice.** See checklist items P-9.

**Strongest reading.** Leakage is small and flat for slew times above about 120 ps.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 8
- **Would settle it:** State the criterion used for the minimum.
- **Summary:** In Fig. 8 leakage reaches its floor near 110-120 ps, not 175 ps.

### E-03: Optimum slew time and error

**Check.** The moving average is flat at about 3-4e-6 over that range within its scatter.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 8
- **Summary:** The moving average is flat at about 3-4e-6 over that range within its scatter.

### E-04: Below surface-code threshold

**Check.** 4e-6 is far below percent-level thresholds (recalled; [37] not opened); the sentence states what is left out.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 8
- **Summary:** 4e-6 is far below percent-level thresholds (recalled; [37] not opened); the sentence states what is left out.

### E-05: Quasiparticle photons drive the qubit

**Claim (verbatim).** "During the quasiparticle relaxation process, lower, GHzfrequency photons can be emitted which directly drive qubit transitions[35]." (Sec. IV)

**Internal evidence.** The cited work treats quasiparticle relaxation by phonon emission; it does not report photon emission driving qubits.

**Literature.** Savich, Glazman and Kamenev [C-004] (preprint full text and published abstract) find relaxation of low-energy quasiparticles 'dominated by phonon emission'; the preprint does not contain the word photon.

**Alternatives.** None that changes the verdict beyond what is said above.

**Standard practice.** See checklist items P-5.

**Strongest reading.** High-frequency radiation can create quasiparticles; the photon step is not supported by this citation.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-004
- **Would settle it:** Cite a source for photon emission and qubit driving, or reword to phonons.
- **Summary:** The cited work treats quasiparticle relaxation by phonon emission; it does not report photon emission driving qubits.

### E-06: Timing resolution bounds phase error

**Claim (verbatim).** "which would result in a lower bound for the S-gate phase error of approximately 0.1%." (Sec. IV)

**Internal evidence.** Phase rate (π/2)/5.6 ns. A 200 ps error gives θ = 0.056 rad and θ²/4 = 8e-4; rounding to the nearest step (≤100 ps) gives at most 2e-4, and zero if the target falls on the grid. Fig. 4 shows hold time also varies continuously with amplitude, which would remove the grid limit.

**Literature.** No outside source bears on it beyond those cited; none cited.

**Alternatives.** None that changes the verdict beyond what is said above.

**Standard practice.** See checklist items P-8.

**Strongest reading.** Timing quantization can contribute up to roughly 0.1% phase error.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. IV
- **Would settle it:** Show the calculation and whether drive amplitude trims the hold time.
- **Summary:** About 0.08% is what a full 200 ps timing error would give, an upper-type figure, not a lower bound.

### E-07: Simulated excitation of the built design

**Check.** Fig. 5b peak 0.042 at 800 gates is 5.3e-5 per gate.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5b
- **Summary:** Fig. 5b peak 0.042 at 800 gates is 5.3e-5 per gate.

## Group E summary

- Verdicts: 4 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
