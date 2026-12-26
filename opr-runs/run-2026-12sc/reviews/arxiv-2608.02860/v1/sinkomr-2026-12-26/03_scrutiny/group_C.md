# Group C: Software

### C-01: software library

**Check.** Figs. 4 and 5 show the GUI tabs and sweep diagnostics that §3.5 describes. The code itself is judged under F-03.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Screenshots show the described interface.

### C-02: processing order

**Check.** A design statement that cannot be checked without the code. Note that filtering, flagging and correlated-noise removal do not commute in general, so results depend on the order chosen.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Would settle it:** The source code.
- **Summary:** The code is not available to check.

## Group C summary

- Verdicts: 1 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
