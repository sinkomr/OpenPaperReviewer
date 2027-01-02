# Group E: response near and away from the claimed exceptional point

### E-01: low-power baseline

**Claim (verbatim).** "At low pump powers, the transmission at both probe frequencies is nearly independent of the applied microwave perturbation." (Sec. IV)

**Internal evidence.** At 551.5 MHz the traces agree within about 0.5 dB. At 642.3 MHz the values from −80 to −55 dBm have a standard deviation of about 1 to 4 dB per trace (mean about 2.5 dB) and jumps up to about 9 dB, with no systematic trend. The scatter is noise, not a dependence on the pump; it matters for E-03.

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** No systematic low-power dependence, though 642.3 MHz is noisy.

### E-02: factor of about two

**Claim (verbatim).** "Using this measure, the variation in |S32| near 642.3 MHz is approximately twice as large as that observed at 551.5 MHz." (Sec. IV)

**Internal evidence.** Digitized from Fig. 5 (reading uncertainty about 0.3 dB on smooth parts), taking −15 dBm minus the −80 dBm value, for the seven responding frequencies: 551.5 MHz changes by 8.5 to 14.5 dB, 642.3 MHz by 21 to 38 dB; ratios 2.0 to 3.2. Referring to the mean over −80 to −55 dBm gives 2.2 to 2.7. The paper gives no averaging rule or uncertainty (P-3, P-6). In linear amplitude (6 dB offset removed) the same data give changes of 0.17 to 0.43 at 551.5 MHz and 0.10 to 0.20 at 642.3 MHz, a ratio of 0.46 to 0.62; in |S32|² it is 0.15 to 0.19.

**Defence.** The claim says "Using this measure", and the next sentence says the factor refers to dB, not linear amplitude. As a statement about dB excursions it holds. What the linear numbers undo is the inference drawn from it (E-03). The abstract omits the qualification.

**Strongest reading.** As written, for the dB measure.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5, Sec. IV
- **Summary:** About twice in dB, as stated; the linear change is about half.

### E-03: enhanced susceptibility near the exceptional point

**Claim (verbatim).** "The larger dB excursion near 642.3 MHz indicates an enhanced susceptibility of the microwave scattering response to the applied perturbation in the vicinity of the EP." (Sec. IV)

**Internal evidence.** Three things are needed: proximity to an exceptional point (not shown, B-02), a control farther from it (not provided, B-03), and a response measure that reflects susceptibility. On the last, the linear change is about half at 642.3 MHz (E-02), and the scatter is larger: dividing the dB change by the low-power standard deviation gives roughly 10 at 642.3 MHz (about 26 dB over about 2.5 dB) against roughly 40 at 551.5 MHz (about 11 dB over about 0.3 dB). So the smallest pump change one could detect in these data is not lower at 642.3 MHz. The onset powers at the two frequencies are also about the same (Fig. 5).

**Literature.** Enhanced signal power in two-mode sensors does not require an exceptional point, and noise has to be included to judge sensing [C-003]. By their titles, Refs. 20 to 22 and 26 concern sensing near exceptional or transition points [C-011, C-012, C-013, C-014]; they were not read.

**Alternatives.** Notch filling: a small added field or loss removes an interference cancellation, giving a large dB change from a deep minimum whatever the eigenvalue structure. Not excluded, and it predicts what is seen.

**Standard practice.** Response against perturbation strength, scaling exponent, and noise (P-19).

**Strongest reading.** A deeper transmission notch shows a larger change on a logarithmic scale.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Figs. 3, 4, 5; C-003
- **Would settle it:** Signal change and noise against calibrated pump power at parameter settings approaching and receding from a located exceptional point.
- **Summary:** No exceptional point is shown, and the larger dB change reflects the deeper notch.

### E-04: stated limitation on sensing precision

**Check.** The paper says noise-limited precision has not been analysed. That is correct, and the scatter in Fig. 5 suggests the analysis would matter (E-03).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** An accurate statement of a limit.

## Group E summary

- Verdicts: 3 Supported, 0 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-02, E-03
- Registry changes made in this phase: none
