# Group B: Architecture

### B-01: The architecture is described concretely and no FPGA appears in it

**Claim (verbatim).** "We present picoMUX, a new TDM readout electronics architecture that replaces the FPGA typically used in such systems with a complement of modern microcontrollers." (Abstract)

**Check.** Sec. 3 and Fig. 2 give one RP2350 per column module, a module reused on the address card, and a separate low-power aggregating processor per readout card. The description is specific enough to judge the design choice. A search in this run found no earlier microcontroller-only TDM readout; that is a limited search, so novelty is not independently established. The claim as written is about what is presented. (Checklist: P-5.)

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. 3, Fig. 2
- **Summary:** The architecture is described concretely and no FPGA appears in it.

### B-02: A design capability that follows from two independently addressed mult

**Claim (verbatim).** "These 1-16 multiplexers can be used to either drive a modern two level-switching readout with one bank acting as row-select and the other as chip-select, or they can be used independently to drive a 32 row single-level system." (Sec. 3.2, p. 5)

**Check.** Two DACs, two 1:16 multiplexer banks: 16+16 lines, 256 rows with two-level addressing or 32 single-level. No measurement of the address card driving row switching is shown (see D-02). (Checklist: P-9.)

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.2
- **Summary:** A design capability that follows from two independently addressed multiplexer banks.

### B-03: Two-level switching is described

**Claim (verbatim).** "Designed around the current generation NIST multiplexer, it fully exploits its differential nature and two-level switching." (Abstract)

**Check.** Two-level switching is addressed by the two multiplexer banks (Sec. 3.2). The only other mention of differential signalling is that differential return lines are omitted from Fig. 1; Secs. 3 and 4 describe no differential drive or readout stage and no measured benefit. Not marked headline: it is a design descriptor and no conclusion of the paper depends on it. (Checklist: P-5.)

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: abstract, Secs. 3.1-3.2, Fig. 1 caption
- **Would settle it:** A description or schematic of the differential front end and row drivers, and ideally a common-mode rejection measurement.
- **Summary:** Two-level switching is described; nothing describes how the differential design is exploited.

### B-04: Design is consistent with deterministic peripherals handling I/O

**Claim (verbatim).** "In fact, all timing critical tasks are performed using PIO and DMA to guarantee that the strict timing requirements outlined in section 2 are adhered to." (Sec. 3.1, p. 4)

**Check.** Fig. 2 places DAC output, LDAC, row counting and ADC sampling on PIO blocks triggered by row sync. That removes instruction-timing jitter from output edges by design. No jitter or FIFO-underrun measurement is shown; that would be a useful addition, not a condition for the design statement. (Checklist: P-12.)

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.1, Figs. 2-3
- **Summary:** Design is consistent with deterministic peripherals handling I/O; jitter itself is not measured.

### B-05: No achieved data rate or error count is reported

**Claim (verbatim).** "To support this mode, picoMUX uses an additional PIO block to emulate a parallel digital camera style interface capable of sustaining the increased data rate." (Sec. 3.1, p. 4)

**Check.** The text motivates rates above 10 MB/s but reports no measured throughput, duration or dropped-sample count. (Checklist: P-2.)

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.1
- **Would settle it:** Report sustained rate and lost-packet count over a long acquisition.
- **Summary:** No achieved data rate or error count is reported.

### B-06: The cited work could not be opened in this run

**Claim (verbatim).** "A row-select multiplexer, while not used by the MCEs, has been demonstrated in other TDM readout systems." (Sec. 4, p. 5)

**Check.** Reference [7] (C-010) exists with matching record, but neither the publisher nor the repository copy could be opened here. (Checklist: P-5.)

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Sec. 4
- **Would settle it:** Reading the full text of ref. [7].
- **Summary:** The cited work could not be opened in this run.

## Group B summary

- Verdicts: 3 Supported, 0 Partially Supported, 2 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Registry changes made in this phase: none
