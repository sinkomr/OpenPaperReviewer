# Group C: Reset and dephasing

### C-01: dedicated resonators suppress qubit interactions

**Claim (verbatim).** "To enable fast reset while suppressing filter-mediated interactions between qubits, we couple each qubit to a dedicated reset resonator." (Abstract; Sec. IV, V)

**Internal evidence.** The paper argues from the design (κrst ≫ 2χrst, dedicated resonators). All qubit data are for Q1 apart from the separate dephasing sample. No exchange coupling, ZZ or simultaneous-reset data appear, and no calculation of the filter-mediated coupling is given.

**Literature.** Gu et al. (preprint) name residual ZZ through shared filter modes as a concern for direct coupling, without reporting its size [C-005].

**Alternatives.** The dedicated resonators still couple inductively to one shared filter, so a second-order path through resonator and filter remains; its size is not estimated.

**Standard practice.** Two-qubit ZZ or exchange measurement, or at least a circuit calculation of the transfer impedance between qubit ports (P-4).

**Strongest reading.** Each qubit is coupled to a dedicated reset resonator that gives fast reset. That this also suppresses mediated interactions is a design expectation, not a result.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. IV; paper: Sec. III, first paragraph; C-005
- **Would settle it:** Measure ZZ and exchange between neighbouring qubits, or compute Z12 from the circuit model of Fig. 9.
- **Summary:** Each qubit has its own reset resonator and resets fast, but suppression of mediated interactions is not measured or calculated.

### C-02: swap envelope and reset-resonator linewidth

**Claim (verbatim).** "The decay envelope of the red curve is dominated by the reset-resonator linewidth, with a decay time constant of approximately 17.6 ns (corresponding to κrst /2π ≈ 18 MHz)." (Fig. 4 caption; Sec. I, IV)

**Internal evidence.** The data of the Fig. 4(c) red curve reappear as the orange curve of Fig. 10. Its maxima, read from the vector paths, are (14 ns, 0.70), (24, 0.58), (38, 0.38), (50, 0.24), (66, 0.12), (80, 0.064). exp(−t/17.6 ns) is 0.26 at 24 ns, 0.11 at 38 ns and 0.023 at 66 ns. A log-linear fit to the maxima gives τ = 30 ns (10–70 ns) or 25 ns (20–85 ns), so 2/(2πτ) = 11–13 MHz. The drawn 'κrst/2' curve runs through the middle of the oscillations, not along the envelope; for an underdamped swap the maxima themselves follow exp(−κt/2).

**Literature.** None needed.

**Alternatives.** Detuning from a drifting flux pulse, visible as the tilt in Fig. 4(b), would slow the decay of the mostly-qubit mode; then κrst may be 18 MHz from another measurement but it does not set the plotted envelope.

**Standard practice.** Fit a damped-swap model with detuning and quote parameters (P-6).

**Strongest reading.** The excitation is removed with an envelope time of about 25–30 ns in this flux trajectory.

**Authors' reply considered (Phase 7).** κrst/2π = 18.0 MHz is listed in Table I, the Fig. 4(b) caption reports a tilt from flux pulse distortion, and the reset result is measured directly at 100 ns (Sec. IV, Fig. 4(d)). The reply does not restore a 17.6 ns envelope for the plotted curve, so the verdict stands. It does limit the effect: the 100 ns result and the underdamped condition (gq,rst/2π = 32 MHz against κrst/8π ≈ 3–5 MHz) hold with either time constant.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4(c); paper: Fig. 10
- **Would settle it:** An independent spectroscopic κrst and a fit of the time trace with g, κ and detuning.
- **Summary:** The measured oscillation maxima decay with 25 to 30 ns and lie two to five times above an exp(-t/17.6 ns) envelope.

### C-03: underdamped swap

**Check.** g/2π = 32 MHz against κ/8π = 4.5 MHz. The predicted resonant period 1/(2g/2π) = 15.6 ns is close to the roughly 14 ns seen.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4(c)
- **Summary:** Oscillations are plainly seen and 32 MHz exceeds 18/4 MHz by a wide margin.

### C-04: excitation reaches baseline within 100 ns

**Claim (verbatim).** "with κrst /2π ≈ 18 MHz, the qubit excitation decays to the baseline within 100 ns" (Sec. IV, Fig. 4(c))

**Internal evidence.** The Fig. 10 trace with filters is 0.4 % at 86 ns, 3.1 % at 91 ns, 0.5 % at 100 ns and 1.7 % at 105 ns. It settles near or below 1 % only later.

**Literature.** None.

**Alternatives.** Single-point noise in the line cut; the recurring maxima at the swap period argue for residual oscillation.

**Standard practice.** Residual against duration with shot-noise bars (P-11).

**Strongest reading.** Pe is below about 3 % after 90 ns and below 1 % at favourable times near 100 ns.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 10
- **Would settle it:** High-shot-count residual from 80 to 150 ns.
- **Summary:** Around 90 to 105 ns the trace still reaches 1.7 to 3 percent between minima.

### C-05: 20 ns reset at the first minimum

**Claim (verbatim).** "the reset pulse can be shortened to approximately 20 ns by ending it at the first minimum of the qubit excited-state population" (Sec. IV, Fig. 4(c))

**Internal evidence.** The green curve (3.98 GHz, against 4.08 GHz nominal resonance) has Pe ≈ 0.02 at 20 ns and rebounds above 0.4 by about 27 ns, then stays near 0.05 at long times.

**Literature.** None.

**Alternatives.** The flux trajectory makes the effective resonance differ from the label.

**Standard practice.** Single-shot residual and timing tolerance (P-11).

**Strongest reading.** A pulse ending at about 20 ns leaves a few percent excitation.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(c)
- **Would settle it:** Single-shot residual at the 20 ns setting against duration.
- **Summary:** A minimum near 20 ns of about 2 percent is seen off the nominal resonance, without a single-shot residual.

### C-06: 100 ns reset with 99.6 % efficiency

**Claim (verbatim).** "100 ns reset with 99.6% efficiency" (Abstract; Sec. IV, V; Fig. 4(d))

**Internal evidence.** 1 − 0.37/92.67 = 0.9960. The quoted percentages and the smallest histogram bins fit 3000 shots per state (inference: 2780/3000 = 92.667 %, 11/3000 = 0.37 %), so the binomial standard error on the residual would be about 0.11 %. The excited-state residual is below the 0.60 % found for the ground state after reset, so it is at the readout floor. The value is for the chosen 100 ns point; nearby durations differ (see C-04).

**Literature.** Sunada et al. report a 100 ns reset with residual below 1.7 % by a different method [C-001]; Ding et al. (preprint) 2.7 % in 100 ns [C-004].

**Alternatives.** Readout assignment error could bias the ratio; dividing by Pe without reset removes most of it, and the g-state control is shown.

**Standard practice.** State shots and uncertainty (P-2, P-9).

**Strongest reading.** At 100 ns, with 5 GHz high-pass filters fitted, Q1's excited-state assignment fraction fell to 0.37 %, i.e. about 99.6 ± 0.1 % removal.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(d); paper: Sec. IV
- **Summary:** The histograms give this value at the chosen duration; it is one qubit, one cooldown, without a stated uncertainty.

### C-07: origin of the residual population

**Claim (verbatim).** "The residual population is primarily due to readout-induced state transitions and the finite thermal occupation of the reset resonator." (Sec. IV)

**Internal evidence.** No error budget is given. The measured envelope (C-02) is still about 3 % at its maxima near 90 ns, so incomplete decay can produce 0.4 % depending on the phase at 100 ns. The count of 11 events, if 3000 shots, does not resolve three contributions.

**Literature.** None.

**Alternatives.** Incomplete swap decay; readout assignment error; qubit heating.

**Standard practice.** Vary duration, readout power and temperature separately (P-5).

**Strongest reading.** Thermal occupation and readout transitions are candidate contributors.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. IV; paper: Fig. 10
- **Would settle it:** Residual against duration and against readout power with many more shots.
- **Summary:** No measurement separates these sources, and leftover swap oscillation is of the same size.

### C-08: effect of the high-pass filters

**Claim (verbatim).** "Without these filters, the residual thermal population rises to 1.87% in a separate cool-down" (Sec. IV; App. E, Fig. 10)

**Internal evidence.** The two Fig. 10 traces come from different cool-downs and have different oscillation phase and period. The long-time levels differ clearly (about 2–3 % against under 1 %).

**Literature.** None.

**Alternatives.** Different thermalisation, stray radiation or qubit temperature between cool-downs.

**Standard practice.** Same cool-down with a switch, or independent thermometry of the resonator (P-4).

**Strongest reading.** The cool-down with filters had a much lower residual, consistent with less thermal radiation.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 10
- **Would settle it:** Same-cool-down comparison, or a repeat in both orders.
- **Summary:** The difference is measured, but cooldown and pulse tuning changed along with the filters.

### C-09: seventy-fold lower dephasing sensitivity

**Claim (verbatim).** "suppresses photon-shot-noise-induced dephasing by a factor of 70 compared to the readout resonator" (Abstract; Sec. IV, V; Fig. 4(e))

**Internal evidence.** 70.4/1.02 = 69. The data are from 'a separate sample' with κrst/2π = 14.4 MHz and χrst/2π = 0.16 MHz; its readout κ and χ, its T1 and the calibration of n̄add are not given. With per-photon shift 2χ = 2π·0.32 MHz, Γφ/n̄ = κ(2χ)²/(κ² + (2χ)²) = 90.5 µs⁻¹ × 4.9×10⁻⁴ = 0.045 µs⁻¹, against 1.02 measured (23×; 91× if 0.16 MHz is the full shift). For the readout, the same formula is bounded by κ, so 70.4 µs⁻¹ needs κro/2π ≥ 11 MHz, above Q1's 7.58 MHz; the separate sample's value may differ.

**Literature.** Yan et al. give Γφ = n̄κ·4χ²/(κ² + 4χ²) and calibrate n̄add from the Stark shift [C-002]; Wang et al. give the same with χ the full shift [C-003].

**Alternatives.** An n̄add scale error for the reset line; extra dephasing from the injected noise by another route (heating, direct drive, flux noise); χrst different from the quoted value. A scale error common to both lines would cancel in the ratio, but the two resonators have separate calibrations.

**Authors' reply considered (Phase 7).** The excess is on the reset slope, so if only theory were trusted the suppression would be larger than 70, not smaller. That holds only if n̄add is calibrated correctly on both lines; a scale error on one line moves the ratio either way, and the paper gives no calibration.

**Standard practice.** Calibrate n̄add from the measured Stark shift and compare each slope with the formula (P-12).

**Strongest reading.** On one separate sample, injected noise labelled by n̄add dephased the qubit about 70 times less per unit through the reset resonator than through the readout resonator; the direction agrees with theory.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(e) and caption; C-002; C-003
- **Would settle it:** Report κ, χ of both resonators of that sample, the n̄add calibration and the Stark-shift slopes.
- **Summary:** The plotted slopes differ 69-fold on a separate sample, but the reset slope is about 23 times the standard formula and the photon calibration is not given.

### C-10: mismatch protects against residual photons

**Check.** For κ ≫ 2χ the rate per photon is small [C-002]. With the measured 1.02 µs⁻¹ and n̄ ≈ 0.02 (the unfiltered residual, taken as a stand-in for resonator occupation) Γφ ≈ 0.02 µs⁻¹, or 1/Γφ ≈ 50 µs; with filters it is smaller.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(e); C-002
- **Summary:** Theory and the measured slope both give small dephasing for percent-level thermal occupation.

### C-11: no need to wait for depletion

**Claim (verbatim).** "eliminating the need to wait for resonator photon depletion and opening a practical route to 10-ns-scale reset." (Sec. V)

**Internal evidence.** No Ramsey or echo after a reset with a filled resonator is reported. An estimate for one leftover photon decaying in 1/κ ≈ 9–11 ns gives phase of order 2χ/κ ≈ 0.02 rad using the quoted χ, which favours the claim; using the χ that would reproduce the measured slope (2χ/κ ≈ 0.11) it is about 0.1 rad. The shortest demonstrated point is about 20 ns at a few percent residual (C-05).

**Literature.** None.

**Alternatives.** Re-excitation from the occupied resonator if the qubit is brought back near it, and incomplete reset.

**Standard practice.** Measure qubit phase and population after reset as a function of wait time (P-5).

**Strongest reading.** The penalty from waiting photons is expected to be small; this has not been measured, and the sentence speaks of 10-ns scale only as a route.

**Authors' reply considered (Phase 7).** Sec. IV says the smaller penalty "may allow subsequent operations to begin before the reset resonator is fully depleted", and Fig. 4(e) gives a small dephasing per photon (C-10). With Sec. V read in that conditional form, the other conclusions stand, so this calls for a change of wording only.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV, V; paper: Fig. 4(c)
- **Would settle it:** Echo or Ramsey started at variable delay after the swap.
- **Summary:** A small phase error is expected, but no coherence is measured after reset and 10 ns reset is not shown.

## Group C summary

- Verdicts: 3 Supported, 6 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01
- Registry changes made in this phase: none
