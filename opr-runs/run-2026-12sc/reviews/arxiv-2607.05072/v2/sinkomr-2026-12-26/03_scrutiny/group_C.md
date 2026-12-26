# Phase 3: Group C: Gate operation, excitation and relaxation

### C-01: 5.6 ns S gates on transmons

**Claim (verbatim).** "Our initial demonstration shows that the DAC can successfully perform 5.6 ns S-gates on transmons." (Abstract)

**Internal evidence.** Fig. 6a: the interleaved decay is only slightly faster than the reference. A fit of the plotted points gives p_ref ≈ 0.960 and p_int ≈ 0.936 (digitization ±0.003). The quoted value of the error is treated in D-02. 'Transmons' is plural; one is shown.

**Literature.** IRB estimates carry systematic bounds [C-002]; with p ≈ 0.96 for the reference they are of order ±3%, larger than the estimate, and are not quoted.

**Alternatives.** An S gate with a wrong angle would raise the interleaved error; the small error limits this.

**Standard practice.** P-11: bounds missing.

**Strongest reading.** A transmon underwent an approximately π/2 Z rotation in 5.6 ns with error of order percent.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6a; C-002
- **Summary:** Interleaved decays show an error of order 1-2% per gate, far from the 1/3 an identity would give; data are for one transmon.

### C-02: Excitation pattern agrees with simulation

**Claim (verbatim).** "Quantum simulations show qualitative agreement with the measured data" (Abstract; Sec. IV; Fig. 5)

**Internal evidence.** Simulated peaks near 2.4, 2.7, 3.2 and 4.0 V; measured bright columns near 2.45, 2.9 and 3.5 V (±0.1 V). The measured excess over baseline at N = 800 is about 0.12 against 0.042 simulated. Fringes are expected from two edges separated by an amplitude-dependent hold time: a period of 1/f01 = 147 ps.

**Literature.** No outside source bears on it beyond those cited; none cited.

**Alternatives.** None that changes the verdict beyond what is said above.

**Standard practice.** See checklist items P-15.

**Strongest reading.** Qualitative agreement, as claimed.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5
- **Summary:** Both panels show a threshold and fringes against amplitude; magnitudes and fringe positions differ.

### C-03: Excitation of 0.05% per gate

**Claim (verbatim).** "yielding an average excitation probability per gate of 0.05% over the first 100 gates at the peak (maximal destructive interference)" (Sec. IV; abstract)

**Internal evidence.** Baseline 0.055, strongest column about 0.104 at N = 100: (0.104 - 0.055)/100 = 0.049% per gate (colour-bar reading ±0.01, so about ±0.015%). Accumulation is not exactly linear: at N = 20 the same method gives up to 0.12%, within that reading error. The largest excitation is called 'maximal destructive interference'; it is the condition where the two edges' excitation amplitudes add.

**Literature.** No outside source bears on it beyond those cited; none cited.

**Alternatives.** Part of the rise could come from drive-line heating; the sharp threshold and fringes argue for a DAC-edge origin.

**Standard practice.** P-14: leakage to higher levels not measured.

**Strongest reading.** The claim as written, as a worst-case value for one qubit.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a
- **Summary:** Reading Fig. 5a gives about 0.045-0.05% per gate at the strongest amplitude; no uncertainty, one qubit, excitation from |0⟩ into |1⟩ only.

### C-04: Soliton is removed after each pulse

**Claim (verbatim).** "the data in Fig. 5 demonstrates that the injected soliton is removed each time the DAC input drive is turned off." (Sec. IV)

**Internal evidence.** If a soliton stayed in the load loop after the first pulse, later pulses would change the flux little and P(1) would not keep rising with N.

**Literature.** No outside source bears on it beyond those cited; none cited.

**Alternatives.** A state toggling between injected and empty on alternate pulses is not excluded by accumulation alone; IRB with interleaved S (Fig. 6a) makes it unlikely.

**Standard practice.** See checklist items P-7.

**Strongest reading.** The claim as written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a
- **Summary:** Excitation that keeps growing with pulse number needs the flux to change on each pulse.

### C-05: Relaxation below the T1 limit

**Claim (verbatim).** "find that the DAC-induced relaxation rate from the qubit |1⟩ state is below the intrinsic T1 rate limit of the transmon." (Abstract; Sec. IV)

**Internal evidence.** Sec. IV says the sequence was run from |1⟩ and no dependence on amplitude was observed, hence the relaxation rate was 'determined purely by the intrinsic decoherence'. No curve or number follows. A null needs its sensitivity: intrinsic decay over one 5.6 ns gate is 5.6 ns / 8 µs = 0.07%, about the size of the reported excitation, so whether an added rate of 0.05% per gate would have been seen is the question, and it cannot be answered from the paper. Fig. 6a's total error of order 1-2% does not bound it at the 0.07% level.

**Literature.** No outside source bears on it beyond those cited; none cited.

**Alternatives.** Insufficient sensitivity would also give 'no dependence'.

**Standard practice.** P-2: no upper limit stated.

**Strongest reading.** The text reports that no amplitude dependence was noticed; the size of the excluded rate is unknown.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Sec. IV (no figure, table or rate for |1⟩ preparation)
- **Would settle it:** Plot P(1) against N and drive amplitude from |1⟩ preparation, with a fitted DAC-induced rate and its upper limit per gate.
- **Summary:** The measurement is described in one sentence; no data, rate, uncertainty or bound is given.

### C-06: Excitation is a small part of gate error

**Check.** 1.8%/0.05% = 36 (38 with the 1.9% S value); excitation is small beside the total.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 5a, 6a
- **Summary:** 1.8%/0.05% = 36 (38 with the 1.9% S value); excitation is small beside the total.

### C-07: Why simulation shows less excitation

**Claim (verbatim).** "the simulated excitation probability is lower, in part due to the fact that the physical layout contained 30 soliton DACs which are simultaneously triggered" (Fig. 5 caption)

**Internal evidence.** No excitation measurement varies the number of firing DACs, and ancilla excitation is not shown.

**Literature.** No outside source bears on it beyond those cited; none cited.

**Alternatives.** Single-DAC effects left out of the model (drive-line crosstalk, heating, waveform differences from parasitics) would also raise excitation.

**Standard practice.** See checklist items P-5, P-13.

**Strongest reading.** The other DACs are one candidate cause.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 5, 6b
- **Would settle it:** Measure the Fig. 5 map with one DAC on its own line, or ancilla excitation against amplitude.
- **Summary:** No excitation measurement varies the number of firing DACs, and ancilla excitation is not shown.

## Group C summary

- Verdicts: 5 Supported, 0 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-03, C-05, C-07
- Registry changes made in this phase: none
