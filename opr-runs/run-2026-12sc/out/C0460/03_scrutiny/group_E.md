# Group E: Overall conclusions

### E-01: Power savings are supported (C-07)

**Claim (verbatim).** "For TDM, switching to an FPGA-free architecture results in cost and power savings" (Sec. 5, p. 8)

**Check.** Power: see C-07. Cost: the paper gives no price, bill of materials, or comparison. That a commodity microcontroller is a much cheaper part than an FPGA of the class used in the MCE is general knowledge (not verified in this run), which supports only a processor-part saving. Sec. 1 argues that FPGAs cost more than purpose-built processors, without figures. System cost includes ADCs, DACs, boards and development, none quantified. (Checklist: P-2, P-11.)

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Secs. 4.1, 5
- **Would settle it:** A per-column parts cost for picoMUX beside the MCE or a comparable FPGA board.
- **Summary:** Power savings are supported (C-07); no cost figure of any kind is given.

### E-02: A plain C servo loop is described

**Claim (verbatim).** "as well as a significant reduction in complexity." (Sec. 5, p. 8)

**Check.** Supported narrower statement: the feedback and filtering are ordinary C on a CPU core and can be changed and reflashed quickly. No metric (development effort, code size, part count) is compared, and the design adds PIO programs, DMA chains and an external serial-to-parallel stage, and uses one microcontroller per column plus one per readout card. (Checklist: P-5.)

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Secs. 3, 4.2, 5
- **Would settle it:** A stated measure of complexity, for example part count and firmware size against the FPGA system.
- **Summary:** A plain C servo loop is described; 'significant reduction' in system complexity is not measured.

### E-03: A column-module prototype on a 4 K bench, with no TESs and no multi-ro

**Claim (verbatim).** "picoMUX demonstrates how recent advances in microcontrollers enable simpler, low-power, low-cost TDM readouts for kilopixel TES arrays." (Abstract)

**Check.** The paper shows a design, task timings, one SQ1 sweep and single-row noise from a cryostat without TESs. It states that the performance is preliminary and that TES tests are planned (Sec. 5), but the abstract's sentence does not carry that limit. No multiplexed data, multi-card synchronisation or full readout card results are shown, so operation at kilopixel scale is projected. Narrower statement: a microcontroller column module has been built and can drive and lock SQUIDs, with timing and power figures that make a low-power kilopixel system plausible. (Checklist: P-5, P-8.)

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: abstract, Secs. 4.2, 5
- **Would settle it:** A full column of rows with TESs multiplexed at the target dwell, then several columns synchronised.
- **Summary:** A column-module prototype on a 4 K bench, with no TESs and no multi-row data, is shown; kilopixel readout is a design goal.

### E-04: Basic bias, sweep, lock and noise acquisition are shown

**Claim (verbatim).** "The heart of the picoMUX system, the column module and frontend, have been validated in the 4 K test cryostat at Princeton." (Sec. 5, p. 8)

**Check.** Fig. 4 shows the module biasing, sweeping, locking on the SSA and recording noise. 'Validated' should be limited to these single-row functions; the next sentences of the paper note that low-noise testing with TESs is still to come. (Checklist: P-8.)

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4, Sec. 4.2
- **Would settle it:** Multi-row, closed-loop data from the same module.
- **Summary:** Basic bias, sweep, lock and noise acquisition are shown; multiplexing and TES operation are not.

## Group E summary

- Verdicts: 0 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Registry changes made in this phase: none
