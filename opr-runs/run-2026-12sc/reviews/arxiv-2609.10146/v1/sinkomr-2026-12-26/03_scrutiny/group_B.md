# Group B

### B-01: Trimming works on a tightly packed array

**Claim (verbatim).** "We developed a post-fabrication correction method that is suitable for tightly packed arrays with a pixel pitch of 150 µm." (Abstract)

**Internal evidence.** Fig. 3 gives the procedure, Fig. 4 the transmission and yield before and after, Fig. 5 the scatter. The review loaded the deposited mapping file for device A: 1012 and 1020 resonances, scatter 1.11e-2 to 3.5e-4, collision-free count 782 to 962 of 1024, as stated.

**Literature.** Trimming by lithography is established [C-001, C-002, C-003]; the new element is doing it by electron beam at 150 µm pitch.

**Alternatives.** Improvement from re-fabrication alone, without the designed cuts, is excluded by the size of the change and by the agreement with the target comb.

**Standard practice.** One array, one iteration (P-3); sufficient for a demonstration.

**Strongest reading.** The method is demonstrated on one 1024-pixel array at 150 µm pitch.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 3–5, Table I
- **Summary:** Demonstrated on device A and reproduced from the deposited data.

### B-02: No extra finger or new simulation

**Check.** The cuts extend the existing fingers and the length–frequency relation is fitted to the measured data (Fig. 3c); the result in Fig. 5 shows this was enough for device A.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Shown by the method and its outcome.

### B-03: Spatial and frequency separations of the layout

**Check.** From the deposited design file: pixels adjacent in frequency are 2.68 mm apart, and horizontally adjacent pixels differ by at least 87 MHz. The sentence attaches 2.7 mm to "spatial neighbors" and 88 MHz to "frequency neighbors", which is the reverse; 32 pixels at 150 µm span only 4.8 mm.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Sec. II B 1 (array dimensions and allocation)
- **Would settle it:** Swap the two terms.
- **Summary:** The two neighbour types are swapped.

## Group B summary

- Verdicts: 2 Supported, 0 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
