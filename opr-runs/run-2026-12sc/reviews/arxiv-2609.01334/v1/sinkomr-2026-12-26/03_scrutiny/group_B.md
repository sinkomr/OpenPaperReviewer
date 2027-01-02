### B-01: Fidelity above 99%

**Claim (verbatim).** "we have demonstrated novel, microwave-free methods for both preparation and readout of superconducting qubits with >99% fidelity" (Abstract)

**Internal evidence.** Fig. 2C (one device) reaches SPAM errors of about 1.1×10^-3 (|0⟩) and 4.3×10^-3 (|1⟩), so above 99% is measured there. Fig. 2D (N = 282) does not show this as typical. Digitised here: median error 5.3×10^-3 (|0⟩) and 2.4×10^-2 (|1⟩); plotted means about 1.3×10^-2 and 4.0×10^-2; only about 15% of devices have |1⟩ error below 1%. The mean of the two state means is about 2.7×10^-2 (fidelity about 97.3%). A state-averaged error below 1% needs |1⟩ error below 2%, which at most about 43% of devices have. The device in Fig. 2C lies in the best few percent of the |1⟩ distribution.

**Literature.** No outside source is needed.

**Alternatives.** Selection of the shown device is the ordinary explanation for the gap between Fig. 2C and 2D; the paper does not say how it was chosen. Post-selection or heralding is not mentioned either way.

**Standard practice.** Per-state fidelities with shot numbers, uncertainties and the selection rule are expected (P-2, P-11, P-14). The per-state CDF is a strength; the abstract does not use it.

**Strongest reading.** The best devices prepare and read |0⟩ and |1⟩ with better than 99% SPAM fidelity; the median of 282 devices is about 99.5% for |0⟩ and 97.6% for |1⟩.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2C, Fig. 2D, p. 4
- **Would settle it:** The median and yield of the state-averaged SPAM fidelity over all 282 devices, at a stated anneal duration.
- **Summary:** Above 99% holds for selected devices; the median |1⟩ fidelity is near 97.6%.

### B-02: 10 ns for either operation

**Claim (verbatim).** "in only 10 ns for either operation" (Abstract)

**Internal evidence.** Fig. 2C plots error against the α anneal duration; its caption calls about 10 ns the optimal 'anneal duration'. The readout signal then needs amplification (2.5 ns per QFP stage and under 1 ns for the ADC, Fig. 4A), which the abstract counts separately in its 15 ns. Preparation is a sequence (Fig. 2A): anneal, Δ pulse, unanneal, Δ pulse removal. At 10 ns for each of the two α ramps it cannot take 10 ns in total. No total preparation time is given. |0⟩ has no preparation step shown and no reset time.

**Literature.** Dispersive readout times in the literature include the whole pulse or integration window [C-001].

**Alternatives.** The '10 ns' may mean the unanneal ramp alone; the text does not say how the other legs are timed. The first anneal and the Δ steps might overlap or be done in advance, for example during reset; neither is stated. For readout the reply is good (the state is held as a current after one ramp, and amplification is counted in the 15 ns); it does not cover 'either operation'.

**Standard practice.** Operation time should cover every step needed to obtain the result and to return to a usable state (P-13). Neither a waveform timing diagram nor a repetition time is given.

**Strongest reading.** Each α ramp of the flux qubit can be about 10 ns long with near-minimal error.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2A, Fig. 2C caption, Fig. 4A; C-001
- **Would settle it:** A timing diagram of the full preparation and readout sequences with measured durations.
- **Summary:** 10 ns is one ramp; preparation needs at least two ramps and Δ pulses, and reset is not addressed.

### B-03: Consistent fidelities approaching 99% across devices

**Claim (verbatim).** "We demonstrated this solution with consistent fidelities approaching 99%" (Sec. I, p. 1)

**Internal evidence.** Fig. 2D spans about 4×10^-4 to 3×10^-1 in error, nearly three decades. Medians are about 99.5% (|0⟩) and 97.6% (|1⟩); plotted means about 98.7% and 96.0%.

**Literature.** Not applicable.

**Alternatives.** Device-to-device TLS differences (Appendix C) would explain the spread; this explains it and does not remove it. The authors could answer that 'approaching 99%' matches the two medians' average (about 98.5%). It does, for the median; 'consistent' does not: a quarter of devices have |1⟩ error above about 4%, and the state-averaged mean is about 97%.

**Standard practice.** Report the distribution (done) and word the summary to match it, with yield and exclusions (P-11).

**Strongest reading.** Across 282 devices the typical SPAM fidelity is about 98.5% averaged over the two states' medians, with a long tail of poor devices.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2D
- **Would settle it:** Median, mean, quartiles and exclusions stated numerically.
- **Summary:** The distribution is broad and its means are 96-99%, so 'consistent ... approaching 99%' overstates it.

### B-04: Optimal 10 ns across 282 qubits

**Check.** Fig. 2C gives the anneal-duration optimum for one device; Fig. 2D gives errors for 282 devices at an unstated duration. No optimum per device is shown (P-11).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2C, Fig. 2D
- **Would settle it:** A histogram of the optimal anneal duration per device.
- **Summary:** No data show the optimum duration across the 282 devices.

### B-05: Top devices reach 99.7%

**Check.** The Fig. 2C device gives (1.1 + 4.3)/2 ×10^-3 ≈ 2.7×10^-3, a state-averaged 99.73%, and Fig. 2D has devices at or below these errors. No uncertainty or shot number is given (P-2); a few tenths of a percent do not change the statement.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2C, Fig. 2D
- **Summary:** The best devices reach about 99.7% state-averaged SPAM fidelity.

### B-06: Landau-Zener errors at short ramps

**Check.** Fig. 2C errors rise steeply, by two decades, below about 7 ns for both states, as expected for non-adiabatic transitions, and the simulation-guided design discussion is consistent. No separate measurement identifies which gap is crossed diabatically (P-5).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2C
- **Summary:** The steep fall of error with ramp time has the expected form.

### B-07: Value of τLZ

**Check.** Calculation from Fig. 2C: |0⟩ falls from about 2×10^-1 at 1.5 ns to 2×10^-3 at 7 ns, giving τ = 5.5/ln 100 ≈ 1.2 ns; |1⟩ gives about 1.1 ns. No fit, range or uncertainty is given, and only one device is shown although the text says 'the devices' (P-2).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2C
- **Would settle it:** The fit and its range, per device.
- **Summary:** The plotted slope suggests about 1.1-1.2 ns, with the fit method unstated.

### B-08: Origin of the long-ramp error

**Check.** The rise of the |1⟩ error beyond about 100 ns fits energy decay. The split between FQ dielectric loss and TLS is argued from a generic model and one decay-rate trace (Fig. S3), with no error budget for the Fig. 2C device. The |0⟩ error also rises, about tenfold by 1 µs, which photon loss cannot cause (P-5).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2C, Fig. S3
- **Would settle it:** An error budget from measured Γ1(α) integrated over the ramp, compared with the data.
- **Summary:** Decay explains the |1⟩ trend; the named mix of causes is not separated by a measurement.

### B-09: Thermalization beyond 10 µs

**Check.** Fig. 2C ends at 1 µs, and no other figure shows ramps of 10 µs or more.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2C
- **Would settle it:** The error against anneal duration beyond 10 µs.
- **Summary:** The data referred to are not shown.

### B-10: Why |1⟩ errors are larger

**Check.** The larger |1⟩ error in Fig. 2C and 2D is shown. Decay and swap-gap Landau-Zener transitions are both plausible, and preparation errors add too (two ramps), but nothing separates them (P-5).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2C, Fig. 2D
- **Would settle it:** Delay and ramp-rate dependences that separate preparation, swap and decay errors.
- **Summary:** The asymmetry is measured; its split into causes is asserted.

### B-11: Independent of CQ frequency, no recalibration

**Claim (verbatim).** "Both the preparation and readout methods presented in this article have wide operating margins and are robust to changes in the CQ frequency allowing for the CQ frequency to be freely tuned" (Discussion, p. 7)

**Internal evidence.** No figure gives SPAM error against CQ frequency. Fig. 3B varies the frequency by about 1.5 MHz out of 6.766 GHz (2×10^-4) and shows Ramsey spectra, not SPAM fidelity. The device-to-device data of Fig. 2D give no frequencies.

**Literature.** Not applicable.

**Alternatives.** The paper's reply (p. 5) is that the methods work at any CQ frequency between the min. gap and the upper sweet spot, as adiabatic transfer should; but the swap position, ramp speed at the crossing and TLS encountered all change with frequency. Fig. S3 shows frequency-dependent loss along the sweep.

**Standard practice.** A robustness claim needs the fidelity measured while the parameter is varied with fixed calibration (P-4, P-7).

**Strongest reading.** Design and model suggest the calibration should tolerate CQ frequency changes; this has not been measured.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3B, Fig. 2, Discussion
- **Would settle it:** SPAM error against CQ frequency over, for example, hundreds of MHz with one fixed waveform.
- **Summary:** No SPAM data at different CQ frequencies are shown.

### B-12: No microwave coupling to quantum circuits needed

**Claim (verbatim).** "eliminates the need for microwave tone coupling to quantum circuits" (Sec. I, p. 1)

**Internal evidence.** The sentence is about the SPAM architecture, so gates are outside it. Preparation and the flux-qubit projection use flux ramps only (Figs. 2A, 3A). The signal is then read either by an ADC or by a flux-tunable resonator 'using standard microwave techniques' (p. 6); the authors say they performed readout with both, but show no ADC data and do not say which chain gave Figs. 2, 3 and S2. Spectroscopy (Fig. S1B) used microwaves.

**Literature.** The authors' earlier QFP chain reads a tunable resonator with microwaves [C-004].

**Alternatives.** If the Fig. 2 data used the resonator chain, those measurements were not microwave-free end to end. The design claim would still hold for the ADC path.

**Standard practice.** The readout chain behind each result should be stated (P-3, P-13).

**Strongest reading.** Preparation and state projection need no microwave drive; a microwave-free path to a digital bit is described and said to work.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 1, Figs. 2A, 3A, p. 6; C-004
- **Would settle it:** A statement of the chain used per figure, and SPAM data taken with the ADC.
- **Summary:** Shown for preparation and projection; the ADC path is stated without data, and the chain behind the figures is not given.

## Group B summary

- Verdicts: 2 Supported, 7 Partially Supported, 2 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-01, B-02, B-11
- Registry changes made in this phase: splits or merges, or none: none
