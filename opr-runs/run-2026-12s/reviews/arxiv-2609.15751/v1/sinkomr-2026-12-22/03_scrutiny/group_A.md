# Group A

### A-01: 10 kHz exchange in a record-fidelity experiment

**Check.** The preprint (arXiv:2608.11072) states the residual exchange is estimated well below 10 kHz, to minimize it, with π/2 fidelities above 99.999% [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The cited preprint says what is attributed to it.

### A-02: Source of drive-induced frequency shifts

**Claim (verbatim).** "in prior experiments [18, 19], heating and off-resonant excitations from microwave pulses were the dominant sources of qubit frequency shifts" (p. 1, introduction)

**Internal evidence.** Imported statement; nothing in this paper tests it.

**Literature.** Undseth et al. [C-003] treat microwave-driven heating as the origin of the transient frequency shifts they study, including under off-resonant pulses. Xue et al. [C-002] report a drive-induced shift of order 2 MHz and crosstalk that persists under off-resonant drive, but state that they ruled out a number of sources including the AC Stark effect, heating and residual coupling for that crosstalk.

**Alternatives.** Not applicable.

**Standard practice.** A citation should carry each half of a joint attribution (P-22).

**Strongest reading.** Prior experiments saw frequency shifts from off-resonant microwave excitation [18, 19]; heating as the cause is argued in [19], not in [18].

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-002; C-003
- **Would settle it:** Attribute heating to [19] only, or point to a passage of [18] that does.
- **Summary:** [19] supports heating; [18] reports excitation-induced shifts but says heating was ruled out for its crosstalk.

### A-03: Not thoroughly investigated

**Claim (verbatim).** "the influence of exchange coupling on simultaneously driven spins has not been thoroughly investigated" (p. 1, introduction)

**Internal evidence.** Asserted.

**Literature.** Residual exchange under simultaneous drive has been analysed in theory (Heinz and Burkard [C-006]; Heinz et al. [C-007]), neither cited. Xue et al. [C-002] examined simultaneous-drive crosstalk experimentally and report having excluded residual coupling as its cause. I found no experiment equivalent to this one in the searches made; the search was not exhaustive.

**Alternatives.** Not applicable.

**Standard practice.** A novelty statement should cite the nearest theory.

**Strongest reading.** A systematic measurement against J of this kind was not found in this review's limited search; theory exists.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-006; C-007
- **Would settle it:** Cite and compare with the existing residual-exchange analyses.
- **Summary:** Directly relevant theory with mitigation proposals is not cited.

### A-04: Drives set on resonance at every J

**Claim (verbatim).** "For each exchange pulse amplitude, we adjust the microwave drive frequencies to drive both qubits on resonance." (p. 2)

**Internal evidence.** No drive frequencies, spectroscopy or calibration data are given. Eq. (2) at exact resonance with equal Rabi frequencies predicts two Q2 frequency components of nearly equal weight (ratio 0.82 to 0.93 at J/h = 0.16 to 0.425 MHz). Fits to the plotted data (this review, 05_methods.md) give ratios of 0.26 for Fig. 1b, 0.24 for the 187 kHz trace and 0.54 to 0.68 for the other Fig. 2a traces. The resonant model leaves rms residuals of 0.035 to 0.066 in P2, against 0.023 to 0.032 with drive detunings of about 0.1 to 0.3 MHz added. Unequal Rabi frequencies (about 1.07 and 1.12 MHz) at resonance also lower the residual, to about 0.03, except at 187 kHz. The drive condition therefore appears to differ from the one modelled; which parameter differs is not identified.

**Literature.** Not applicable.

**Alternatives.** Detuning, unequal Rabi frequencies, imperfect initialization of Q1, exchange-pulse timing, readout. None is excluded.

**Standard practice.** Drive frequencies and their calibration would normally be reported (P-5, P-24).

**Strongest reading.** The frequencies were adjusted (p. 2) and set at the uncoupled resonances for Fig. 4 (p. 3); how accurately is not shown.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 2, no calibration data; paper: Fig. 1b; paper: Fig. 2a
- **Would settle it:** Publish the drive frequencies and the conditional spectroscopy of both qubits at each J.
- **Summary:** No data show the resonance condition that the model comparison assumes.

## Group A summary

- Verdicts: 1 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-04
- Registry changes made in this phase: none
