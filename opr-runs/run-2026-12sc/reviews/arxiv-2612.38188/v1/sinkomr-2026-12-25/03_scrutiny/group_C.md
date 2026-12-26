# Phase 3: Group C, Transfer protocols

### C-01: Double-swap efficiency

**Check.** Fig. 2k peaks near 0.53 at about 24 ns. No uncertainty is quoted and no readout correction is described (P-3).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2k
- **Summary:** The plotted maximum agrees; no uncertainty or readout correction is stated.

### C-02: Hybrid beats double swap

**Check.** Both maxima match the panels. The reviewer's model with the actual couplings (12.1/3.9 MHz for the swap) also ranks hybrid above double swap. The unload pulse was fixed at 72 ns rather than shown to be optimal, so 53% is the efficiency of this implementation.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2k,l
- **Summary:** The 13-point gap is visible in data taken for both protocols and agrees in direction with the model.

### C-03: Why hybrid wins

**Claim (verbatim).** "The higher efficiency of hybrid transfer can be understood from its shorter gate and lower average bus occupation in the ideal protocol model" (p.3)

**Internal evidence.** SM S2.1 is correct for matched couplings: the durations are π/g and π/(√2 g), bus occupations 1/2 and 1/4. The experiment used 12.1 and 3.9 MHz for the swap (SM S1.2), with 24 ns load and 72 ns unload, about 96 ns in total, against a hybrid maximum near 90 ns.

**Literature.** Consistent with the dark-mode hybrid scheme [C-008].

**Alternatives.** Pulse edges, the fixed unload duration and the unequal couplings.

**Standard practice.** Compare at the as-run parameters (P-8).

**Strongest reading.** The hybrid sequence keeps less population in the bus; its gate is not appreciably shorter than the swap actually run.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SM S1.2, S2.1
- **Would settle it:** Simulate both sequences with the as-run pulses, or run the swap with matched couplings.
- **Summary:** The ideal argument assumes matched couplings; the measured double swap used 12.1 and 3.9 MHz and was about as long as the hybrid gate.

### C-04: V-shaped band, longer gate

**Check.** The map shows the first transfer maximum moving to later times with |Delta|, on both signs, weaker on the negative side.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a
- **Summary:** The band and the lengthening transfer time are plain in the map.

### C-05: Detuning raises the maximum

**Claim (verbatim).** "Detuning both qubits from the bus reduces its occupation and increases the maximum transfer efficiency relative to resonant hybrid operation, at the cost of a longer gate." (Abstract)

**Internal evidence.** Fig. 3d: 0.787-0.788 at +18, +24, +27 MHz against 0.735 at resonance; a few other positive points lie at or slightly above it; all negative detunings lie below (about 0.54 at -24, 0.43 at -36). The abstract states no sign. Neighbouring points differ by up to about 0.15 (+27 to +30 MHz), and the resonant value itself was 66% in the Fig. 2l scan and 73.5% here, a difference larger than the 5.3-point gain. SM S1.2 notes that the two scans differ in sampling and averaging and compares maxima only within each; that removes the cross-scan comparison but gives no scatter within a scan. Each value is the largest of 46 noisy delays; no repeat or error bar is given. The longer gate is clear.

**Literature.** Not needed.

**Alternatives.** Drift between columns, frequency-dependent qubit coherence (see C-06), readout changes with operating frequency.

**Standard practice.** Repeated, interleaved maxima with uncertainties (P-2, P-9).

**Strongest reading.** In this scan, detunings of +18 to +27 MHz gave about 5 points more than resonance; negative detunings gave less.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d; SM S1.2
- **Would settle it:** Interleaved repeats of 0, ±18, ±24 MHz with fine time steps, with uncertainties.
- **Summary:** Seen only at some positive detunings, in one scan without uncertainties; every negative detuning is worse than resonance.

### C-06: Gain arises from less bus participation

**Claim (verbatim).** "The enhancement at finite detuning likewise arises from the reduced participation of the cavity mode in the excitation, quantified by the time-averaged population ⟨Pb ⟩." (p.4)

**Internal evidence.** <Pb> does fall with |Delta|. But the reviewer integrated Eq. (2) with the SM S3 parameters (geff/2π = 5.913 MHz, T1,bus = 140 ns, T1,q = 8.9 us, offset 0.032):
- Tphi held at the resonance value 183.5 ns: maximum PR = 0.75, 0.52, 0.48, 0.45 at 0, 12, 18, 24 MHz. Detuning lowers it.
- Tphi held at any value from 380 ns to 3 us: resonance stays the best.
- No dephasing at all: the best detuned maximum is only 1.03 times the resonant one (0.86 to 0.88). The measured ratio is 0.788/0.735 = 1.07.
- To match Fig. 3d the fit needs Tphi of about 0.18 us at 0, 1.2-1.3 us at +18 to +27 MHz, and 0.21-0.28 us at -24 and -36 MHz.
Reduced bus participation does matter: with the bus made lossless and each fitted Tphi kept (0.18 us at 0, 1.2 us at +24 MHz), the change from resonance to +24 MHz is -0.013 instead of +0.029, so the gain needs the lower bus loss. It also needs the fitted dephasing to fall about sevenfold; neither alone produces it.

**Literature.** Flux-tunable transmons dephase faster where frequency is more sensitive to flux [C-009].

**Alternatives.** Positive detuning raises the qubits from the 4.129 GHz bus toward Qa's 4.313 GHz idle point and, in Fig. 2a, toward the top of its flux curve, where flux-noise dephasing should fall. That would also explain the sign asymmetry, which the model (symmetric in Delta) cannot. Not tested; Qb's curve is not shown.

**Standard practice.** Measure T1 and T2 at each operating frequency (P-11).

**Strongest reading.** Reduced bus participation lowers bus loss at finite detuning and is a necessary part of the gain, but yields a net gain only if qubit dephasing is also far lower at those positive detunings (or negligible, giving about 3%).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. (2); SM S3; SM S4; Fig. 3d
- **Would settle it:** T1 and Ramsey/echo of Qa and Qb at each operating frequency, fed into the model without per-detuning fitting.
- **Summary:** Lower bus loss is necessary for the gain but not sufficient: the paper's own model also needs fitted dephasing to fall about sevenfold at positive detuning.

### C-07: Cycle-averaged bus population

**Check.** Half of the initial state is bright; it oscillates to the bus with mean probability 2geff²/(Delta² + 4geff²), giving <Pb> = geff²/(Delta² + 4geff²), 1/4 at resonance.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: SM Eqs. (S3)-(S6)
- **Summary:** The formula follows from the bright-state two-level problem.

## Group C summary

- Verdicts: 4 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-05, C-06
- Registry changes made in this phase: none
