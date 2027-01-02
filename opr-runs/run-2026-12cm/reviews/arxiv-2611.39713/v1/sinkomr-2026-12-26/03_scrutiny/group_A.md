# Group A: Setup and equivalent circuit

### A-01: Stray capacitance 0.5 pF

**Claim (verbatim).** "The chip keeps the stray capacitance at 0.5 pF and lets us compare several matching circuits on the same microscope." (Abstract; Sec. III, Fig. 2b)

**Internal evidence.** Fig. 2b legend: 515.59, 530.49, 530.3 fF for three chips. Phase fits in Fig. 2c are close. No uncertainty; the value depends on the inductor and microstrip model.

**Literature.** Marbey et al. report 0.5-1 pF as typical for an STM tank circuit [C-005], so 0.5 pF is plausible.

**Alternatives.** The fitted value could absorb inductor parasitics; agreement across 180 and 220 nH chips argues against a large error.

**Standard practice.** P-2: digits are quoted to 0.01 fF with no uncertainty.

**Strongest reading.** Fitted stray capacitance is about 0.5 pF on all three chips.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b
- **Summary:** Off-sample fits give 515.6-530.5 fF on three chips; model-dependent and without uncertainty.

### A-02: One model describes all circuits

**Claim (verbatim).** "A single equivalent-circuit model, with only two parameters that vary between chips, describes all circuits." (Abstract; Sec. II, Figs 2b,c)

**Internal evidence.** Phase (Fig. 2c) follows the model closely. From the vector curves of Fig. 2b: data minus model in magnitude is about 0.29 dB rms (220 nH and 220 nH + CM) and 0.26 dB (180 nH, 495-525 MHz excluded), maxima about 1.0-1.3 dB, against main dips of 1.7-2.9 dB. The 220 nH + CM data show two minima (about 308 and 330 MHz) where the model has one near 324 MHz. The 180 nH data carry a -11.7 dB spur at 509.7 MHz. The values of the 18 parameters are not listed.

**Literature.** Not a literature question.

**Alternatives.** The ripple is attributed to standing waves from connector mismatch (Sec. II), which is reasonable but not modelled or measured.

**Standard practice.** P-1, P-2, P-3: uncalibrated reference division; parameters not tabulated.

**Strongest reading.** The model reproduces the phase response and the main resonance position and approximate depth of each chip.

**Defence check.** Sec. II states that standing-wave ripple remains in Fig. 2b. It does not account for all of the mismatch: data minus model is 0.66-0.77 dB rms within 20 MHz of each model resonance, against 0.16-0.28 dB elsewhere (510 MHz region excluded).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2b
- **Would settle it:** A table of all 18 parameters with fit residuals, ideally after a one-port calibration that removes the cable ripple.
- **Summary:** Phase is reproduced; magnitude differs by about 0.3 dB rms overall and 0.7-0.8 dB rms near the resonances.

### A-03: Stray resonance unrelated to circuits

**Claim (verbatim).** "This stray resonance is therefore unrelated to our matching circuits, most likely related to stray coupling of the STM cables" (Sec. II, p. 2)

**Internal evidence.** The text says the 510 MHz feature is also visible without a matching circuit, but that trace is not shown. Fig. 2b shows the feature strongly in the 180 nH chip data and weakly in the others.

**Literature.** None.

**Alternatives.** Interaction between the feature and a nearby chip resonance would depend on the chip.

**Standard practice.** P-5: the spline-removed reference is not shown.

**Strongest reading.** A feature near 510 MHz exists; its independence from the circuits is asserted.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II
- **Would settle it:** Show the reference trace without circuit, before and after the spline.
- **Summary:** The no-circuit reference trace that would show it is not displayed.

### A-04: Cryogenic resistivity factor

**Check.** Patra et al. reproduce 4 K behaviour with a fivefold copper conductivity increase [C-003]; that is thin-film on-chip metal rather than inductor wire, and the paper calls the value an assumption.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The cited work uses a factor 5 for copper at 4 K (on-chip metal).

### A-05: Stray capacitance against usual values

**Claim (verbatim).** "two to twenty times smaller than the 1 to 10 pF usually quoted for microwave scanning probes" (Sec. III, p. 3)

**Internal evidence.** The comparison rests on refs [7], [16], [26], [30].

**Literature.** Barber et al. [7] give about 1 pF for a commercial MIM probe [C-004]. Marbey et al. give 0.5-1 pF for STM tank circuits [C-005]. Refs [16] and [26] could not be opened [C-006, C-007].

**Alternatives.** Larger values may hold for other probe designs.

**Standard practice.** P-11.

**Strongest reading.** The chip's 0.5 pF is at the low end of reported values.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-004; C-005
- **Would settle it:** State the value taken from each cited source.
- **Summary:** Cited review and a recent RF-STM give about 1 pF or below, so the usual advantage is at most about twofold against them.

### A-06: Remount frequency shift

**Claim (verbatim).** "this frequency shifts slightly, due variations in stray capacitance of ∼10s of aF upon reinserting the tip-chip" (Sec. IV, p. 4)

**Internal evidence.** f0 for the 220 nH chip is quoted as 432.3 (Fig. 3), 432.8 (Fig. 4f) and 433.3 MHz (Figs 2e, 4b). With f0 proportional to C^-1/2 and C about 0.53 pF, dC = 2 C df/f = 2 x 530 fF x (1.0/433) = 2.4 fF. Tens of aF would move f0 by about 10 kHz.

**Literature.** None.

**Alternatives.** The three values may come from different circuit states or definitions of f0; the paper does not say whether they are separate mountings.

**Standard practice.** P-7, P-8.

**Strongest reading.** f0 varies between data sets at the 0.2 % level.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs 2e, 3, 4b, 4f
- **Would settle it:** A list of f0 for repeated mountings.
- **Summary:** Quoted f0 values span 1 MHz, which would correspond to a few fF, and no remount data are shown.

## Group A summary

- Verdicts: 2 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
