# Group A: Motivation and timing requirements

### A-01: The CMB-S4 Technology Book states each MCE board is controlled by an F

**Claim (verbatim).** "Existing TDM warm readout systems tackle the timing complexity by using field-programmable gate arrays (FPGAs)." (Sec. 1, p. 1)

**Check.** The statement is consistent with C-001, which says each circuit board of the NIST/UBC Multi-Channel Electronics is FPGA-controlled. Reference [5] itself was not opened. (Checklist: P-5.)

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. 1; C-001
- **Summary:** The CMB-S4 Technology Book states each MCE board is controlled by an FPGA.

### A-02: Arithmetic holds

**Claim (verbatim).** "Typical bolometric applications require the revisit rate to be ≈10 kHz to avoid aliasing detector noise. Combined with the desired multiplexing factors of ≈80, the required row visit time is around 1 µs." (Sec. 2, p. 2)

**Check.** 1/(10 kHz x 80) = 1.25 us, consistent with 'around 1 us'. Reference [6] (C-002) reports 33 rows per column, revisit rates of 15.46 and 25.25 kHz, and says the 15 kHz rate left a significant aliased-noise contribution. It supports the need for a fast revisit rate to avoid aliasing, not a factor of 80 or sufficiency of 10 kHz. Other work uses 7.8 kHz with 64 rows (C-003), so the figures are reasonable as rough design targets; the attribution is what fails. (Checklist: P-6, P-9.)

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 2; C-002
- **Would settle it:** Cite a source for a multiplexing factor near 80, or state it as the authors' design target.
- **Summary:** Arithmetic holds; the cited BICEP2 paper used 33 rows at 15-25 kHz revisit and does not give 80.

### A-03: Reported task times of 400 and 150 ns are consistent with rates above 

**Claim (verbatim).** "Even at switching frequencies above 1 MHz, the corresponding arithmetic throughput is well within the capability of modern embedded processors." (Sec. 2, pp. 2-3)

**Check.** The paper's own task timings (400 ns feedback, 150 ns filter, Fig. 3) sum to 550 ns, i.e. 1.8 MHz, within a few-hundred-MHz class dual-core microcontroller. (Checklist: P-12.)

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3
- **Summary:** Reported task times of 400 and 150 ns are consistent with rates above 1 MHz.

### A-04: The established system draws about 85 W per 32-column crate and few al

**Claim (verbatim).** "there are few viable low-power TDM systems available for stratospheric ballooning." (Sec. 5, p. 8)

**Check.** The established TDM warm electronics is the MCE, which has flown on Spider and draws 85 W per 32-column crate (C-001); Taurus states a tight power budget (C-004). The qualifier 'few' is compatible with what was found. 'Viable' is not quantified. (Checklist: P-5.)

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 4.1; C-001
- **Summary:** The established system draws about 85 W per 32-column crate and few alternatives are documented.

## Group A summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Registry changes made in this phase: none
