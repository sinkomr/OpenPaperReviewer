# Phase 3: Group A, Prior art and sequence

### A-01: Coherent exchange previously seen only for the strongest defects

**Claim (verbatim).** "the Rabi chevrons that signal coherent exchange have been observed only for the most strongly coupled defects" (Abstract)

**Internal evidence.** The paper offers Fig. 1(b) and refs. [14], [18], both studies of junction TLSs with couplings of several MHz.

**Literature.** Lisenfeld et al. (the paper's ref. [12]) report coherent swap oscillations with g/2π = 150–520 kHz in about 3% of more than 100 T1 minima of surface TLSs, with coherence times of a few µs; its Fig. 4(c) plots one such time trace, oscillating at about 0.22 MHz [C-001]. Gao et al. (ref. [39]) show chevrons at 2g/2π down to 1.4 MHz [C-002]. Shalibo et al. and Chen et al. do cover only several MHz upward [C-003, C-004].

**Alternatives.** The authors could reply that the sentence is about chevrons, meaning two-dimensional maps, and [12] plots time traces at single field values, not a map; on that literal reading the priority of the maps is not touched. The sentence, though, names chevrons as the signal of coherent exchange and says that exchange had been seen only for the strongest defects, and [12] these coherent swap oscillations in resonantly coupled qubit-TLS systems, and they are far from the most strongly coupled defects.

**Standard practice.** A priority statement should name the closest earlier result (P-5).

**Strongest reading.** Coherent exchange had been resolved mostly for strongly coupled defects, and occasionally (about 3% of surface-TLS dips in [12]) for sub-MHz ones.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-001; C-002
- **Would settle it:** Statement in the text of how the [12] observation differs, or removal of 'only'.
- **Summary:** Reference [12], cited by the paper, reports coherent swaps of weakly coupled surface TLSs at 150–520 kHz.

### A-02: Prior limits on interaction time and swap rate

**Claim (verbatim).** "coherent detection of TLSs, i.e., resolving Rabi exchange, has been limited to interaction times below 1 µs and swap rates 2g/(2π) above several MHz" (Introduction, p. 1; Fig. 1(b))

**Internal evidence.** Asserted, with refs. [14], [18].

**Literature.** Ref. [12] reports oscillations at g/2π = 150–520 kHz with coherence times of a few µs [C-001]; one period at those rates exceeds 1 µs. Its Fig. 4(c) trace runs to 20 µs with a period of about 4.5 µs (about 0.22 MHz, fitted here to the digitised curve), so the contradiction does not depend on how g is converted.

**Alternatives.** None needed.

**Standard practice.** As A-01.

**Strongest reading.** For junction TLSs as studied in [14], [18], the limits are fair.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** C-001
- **Would settle it:** As A-01.
- **Summary:** The sub-MHz oscillations of ref. [12], with few-µs coherence, lie outside both stated limits.

### A-03: FFA sequence and what it buys

**Claim (verbatim).** "we introduce a sequence with fast flux pulses only at state preparation and readout, switched off during the energy-relaxation delay for finer frequency resolution and longer interaction times" (Abstract)

**Internal evidence.** Fig. 2(a) shows the sequence; Figs. 2(b) and S1 show chevrons in 0.1 MHz steps out to 1 ms delays. The delay is then set by DC bias alone, so long-pulse distortion cannot enter it.

**Literature.** DC flux lines with AC-coupled fast pulses are established; no source opened in this run shows the same sequence earlier.

**Alternatives.** A 0.1 MHz step is not by itself 0.1 MHz resolution: TLS or bias drift sets the true resolution. The chevron being confined to about four slices limits any smearing to roughly that width.

**Standard practice.** A side-by-side run against the long-pulse sequence would be usual but is optional for this design statement.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2; Fig. S1
- **Summary:** The sequence is described and yields 0.1 MHz-stepped chevrons over delays up to 1 ms.

### A-04: No long-pulse calibration; DC-limited noise

**Claim (verbatim).** "By switching the FF completely off during the T1 delay, we eliminate the need to calibrate long flux pulses and reduce flux noise to the level set by the DC source alone." (p. 2)

**Internal evidence.** The first half follows from the sequence. No noise measurement is shown for the second half.

**Literature.** No source needed.

**Alternatives.** The fast-flux line stays connected through the bias tee and can carry noise or a slow transient after the pulse even when the source outputs nothing.

**Standard practice.** A noise or drift measurement with and without the FF line would show it (P-11).

**Strongest reading.** Long-pulse calibration is not needed; residual noise is expected, not shown, to be DC-limited.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 2
- **Would settle it:** A Ramsey measurement during the delay with the FF source connected and disconnected.
- **Summary:** The calibration part follows from the design; the noise level is not measured.

### A-05: Attribution of sensitivity to FFA

**Claim (verbatim).** "Our higher detection sensitivity comes from the FFASWAP pulse sequence shown in Fig. 2(a)." (p. 2)

**Internal evidence.** Argued from flux-pulse distortion. The paper itself names time-domain sampling as 'a second key ingredient' (p. 2).

**Literature.** Ref. [12] resolved sub-MHz oscillations without this sequence [C-001].

**Alternatives.** Long qubit T1, 0.1 MHz stepping, 51 delays and two-component fitting each contribute.

**Standard practice.** A comparison on one TLS with a conventional long-pulse sequence at equal averaging is what would attribute the gain (P-3).

**Strongest reading.** The sequence enables long-delay, finely stepped spectroscopy; its share of the gain is not isolated.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 2
- **Would settle it:** The same TLS measured both ways.
- **Summary:** No comparison isolates the sequence from the dense time sampling and low qubit loss.

### A-06: State of flux-line calibration

**Claim (verbatim).** "State-of-the-art methods calibrate these distortions on timescales up to ∼ 10 µs, achieving residual frequency errors down to ∼ 1 MHz [22]." (p. 2)

**Internal evidence.** Cited only.

**Literature.** The arXiv version of Hellings et al. reports 'sub-permille residual frequency errors on time scales ranging from nanoseconds to tens of microseconds', reduced to about 0.5 MHz, and its spectroscopic step works beyond the qubit coherence time [C-006]. The next sentence of the paper (both limits set by T2*) does not fit that method.

**Alternatives.** The published version may differ; it was not opened.

**Standard practice.** Not applicable.

**Strongest reading.** Calibration reaches tens of µs with sub-MHz error; long delays of 1 ms remain out of reach, so the motivation stands.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-006
- **Would settle it:** Quoting [22]'s stated range.
- **Summary:** The preprint of [22] reports sub-permille errors out to tens of µs, down to about 0.5 MHz.

## Group A summary

- Verdicts: 1 Supported, 4 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-03
- Registry changes made in this phase: none
