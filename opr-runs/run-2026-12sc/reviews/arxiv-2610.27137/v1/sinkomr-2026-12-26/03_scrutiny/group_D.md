# Scrutiny, group D: Suppression

### D-01: Matched traces 40 dB apart

**Claim (verbatim).** "This demonstrates the ∼ 40dB protection provided by the switch, also validating that the noise profile is unchanged regardless of Pd" (Fig. 3a caption, p. 4)

**Internal evidence.** The two traces nearly overlap over the whole detuning range, with pulsed slightly lower near the peak. Fig. 3b agrees: equal rates occur at input powers 35 to 41 dB apart.

**Literature.** None needed.

**Alternatives.** A compensating change in the noise shape would have to mimic the same profile, which is unlikely.

**Standard practice.** P-15: this equal-rate comparison does not depend on Eq. (1), which makes it the sturdiest evidence in the paper.

**Strongest reading.** At -30 MHz and near the resonator, about 40 dB more injected power is needed in pulsed operation for the same dephasing.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a, 3b
- **Summary:** Static at -30 dBm and pulsed at +10 dBm nearly coincide.

### D-02: Both datasets linear

**Claim (verbatim).** "Both datasets vary linearly with injected noise power here" (p. 4)

**Internal evidence.** From -10 to 0 dBm the static values have a log-log slope of about 1.04; a fit to the pulsed values gives about 0.54, and from 0 to +10 dBm about 0.64 (0.055 to 0.24).

**Literature.** None needed.

**Alternatives.** Floor scatter lowers the fitted slope in the window, but the above-floor points to +10 dBm are also sublinear.

**Standard practice.** P-10.

**Strongest reading.** The static data are linear in the window. The pulsed data rise more slowly.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3b
- **Would settle it:** Fit slopes with uncertainties for both datasets.
- **Summary:** The pulsed data rise about 5 to 6 dB per 10 dB of power, not 10.

### D-03: 32 dB from averaged ratios

**Claim (verbatim).** "averaging the ratio of residual n̄th in this region indicates 32dB of suppression" (p. 4; Fig. 3b caption)

**Internal evidence.** My reading of the 11 pairs gives ratios from 28.9 to 34.7 dB, mean 32.6 dB, so the arithmetic holds. Six of the pulsed values from -10 to -4 dBm are at or near the floor. The four above it give 34 dB. Equal-rate comparisons give 35, 37 and 41 dB for pulsed points at 0, +5 and +10 dBm. No uncertainty is given.

**Literature.** For thermal noise a ratio of rates equals a ratio of photons only where both are in the linear regime [C-003]; the static points here are not.

**Alternatives.** Because the two slopes differ, the value depends on the window chosen.

**Standard practice.** P-7: the figure should be stable against window and method.

**Reply from the paper.** The abstract and conclusion claim only more than 30 dB, which every estimate meets. But 32 dB is the number p. 4 sets against the on/off ratio, and it moves with the window and the conversion.

**Strongest reading.** The switch suppresses the injected-noise effect by somewhere between about 30 and 40 dB; 32 dB is one choice of window and estimator.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3b
- **Would settle it:** The suppression from equal-rate comparisons in the linear regime, with an uncertainty.
- **Summary:** The average reproduces, but over floor-level points and an invalid static conversion; other comparisons give 34 to 41 dB.

### D-04: Suppression above 30 dB

**Claim (verbatim).** "we show that the switch suppresses the resulting qubit dephasing by more than 30 dB" (Abstract, p. 1)

**Internal evidence.** The pulsed rates at 0, +5 and +10 dBm equal static rates reached near -35, -32 and -31 dBm (my reading, ±2 dB). Fig. 3a shows the same with a 40 dB power offset. At equal power, the above-floor points give rate ratios of about 34 dB. All exceed 30 dB, independently of the 2π error and of Eq. (1).

**Literature.** Rosenthal et al. [C-001] reported large TIB isolation and measured it with a qubit, so the size is plausible.

**Alternatives.** A change in the injected noise between modes is excluded in that both use one source and the same line. A rise in static-only dephasing from qubit driving would inflate equal-power ratios but not the low-power equal-rate comparison.

**Standard practice.** P-5: the static mode is the control. One switch, one qubit, one noise frequency (-30 MHz), as the paper states. P-8: the result is for noise injected between the switch and the circulators during idle time.

**Strongest reading.** For noise entering at the switch output during idle periods, near this resonator, the isolating switch reduces its dephasing effect by more than 30 dB.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a, 3b
- **Summary:** Equal dephasing needs 35 to 41 dB more injected power in pulsed operation, a comparison that needs no photon conversion.

### D-05: Agreement with the on/off ratio

**Claim (verbatim).** "consistent with its independently measured on-off ratio" (Abstract, p. 1; conclusion)

**Internal evidence.** Fig. 1c reads about 25 dB (±1 dB) at 7.14 to 7.17 GHz; the text gives 25 to 30 dB in the window. The dephasing analysis gives 32 dB (text), about 40 dB (Fig. 3a caption) and 35 to 41 dB (equal-rate points of Fig. 3b). The gap is 7 to 16 dB, a factor of 5 to 40 in power. The paper does not discuss it.

**Literature.** None needed.

**Alternatives.** The VNA measurement may have been taken at a level that compresses the switch (0 dBm source; cited 1 dB point -98 dBm [C-001]), the flux bias may have drifted between runs, or the VNA on-state reference may include a path the noise does not take. The isolating switch also turns the end of the feedline into a reflector (App. A), which could change how injected noise couples to the resonator, so the dephasing suppression need not equal the transmission ratio. None is tested. These are hypotheses.

**Reply from the paper.** The text gives 25 to 30 dB near the resonator, only 2 to 7 dB below 32 dB, and "more than 30 dB" could be called consistent with that to the order of magnitude. But Fig. 1c reads about 25 dB at the resonator and carrier frequencies, no uncertainty is given for either number, and the Fig. 3a caption gives about 40 dB.

**Standard practice.** P-16: state the level at the device and repeat the ratio at lower power.

**Strongest reading.** Narrower form: the dephasing suppression is at least as large as the measured on/off ratio, so the two are of the same order (tens of dB). Quantitative agreement is not shown: the paper's own numbers point to a discrepancy.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c, Fig. 3a caption, Fig. 3b
- **Would settle it:** On/off ratio measured in the same cooldown, at the flux points used, at several drive levels down to the single-photon range, compared with the equal-rate power offset.
- **Summary:** Near 7.14-7.17 GHz the on/off ratio is about 25 dB; the dephasing comparisons give 32 to 41 dB.

### D-06: Fit bias cancels

**Claim (verbatim).** "we do note that the primary results here regarding the on-off ratio of the switch is not affected by this discrepancy, as this overestimation applies equally to both coherence measurements" (App. E, p. 9)

**Internal evidence.** App. E reports a 25% overestimate of coherence times from the limited delays, then calls it an underestimation in the next sentence. No simulation output is shown. Delays are matched to each decay time with a 10 µs minimum, so the bias need not be the same for decays of 0.1 µs and of hundreds of µs, and Γφ is a difference near the floor.

**Literature.** None.

**Alternatives.** The bias could be power dependent.

**Standard practice.** P-7.

**Strongest reading.** A 25% error (about 1 dB) would not take the suppression below 30 dB; that the ratio is unaffected is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: App. E
- **Would settle it:** Show the simulation against delay range and decay time.
- **Summary:** The simulation is not shown, and a bias that depends on delay range need not cancel.

## Group D summary

- Verdicts: 2 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-04
- Registry changes made in this phase: none
