# Phase 3: Group A, Apparatus and data

### A-01: Steered optical scanning

**Check.** Fig. 1 shows the assembly. For an enhanced version of the same type of scanner, Ref. [15] reports 91 µm (camera) and 116 µm (fibre) at 625 nm at room temperature and 97 µm at 10 mK at 660 nm, and states spot sizes below 100 µm across its spectral range [C-003].

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1; C-003
- **Summary:** Scanner and spot size are documented and backed by Ref. [15].

### A-02: Nb volume reduction

**Claim (verbatim).** "The volume of niobium was decreased from 1.2×106 µm3 to 1.8×105 µm3" (Sec. II.A)

**Internal evidence.** 1.8×10⁵ µm³ at the stated 70 nm thickness is an area of 1.8e5/0.07 = 2.6e6 µm² = 2.6 mm². Table II gives a Nb film area of 7.39 mm², which at 70 nm is 5.2e5 µm³, 2.9 times the stated volume.

**Literature.** None needed.

**Alternatives.** Table II may count Nb that the volume figure leaves out (for example frame or bond-pad metal). Nothing in the paper says so.

**Standard practice.** One value per quantity (P-16).

**Strongest reading.** The Nb volume was reduced; its value is stated inconsistently.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II.A; Table II
- **Would settle it:** The mask areas of all Nb features, and the area used in the G4CMP geometry.
- **Summary:** Text volume and Table II area differ by a factor of 2.9.

### A-03: Scan pulse settings

**Claim (verbatim).** "our generator frequency was then tuned to be on resonance (f = fr ), and the LED was set to pulse at maximum voltage amplitude of 2.5 V for 12 µs pulse widths at a 20 Hz repetition rate" (Sec. III.B)

**Internal evidence.** The sentence applies to both the L-scan and the V-scan ('Both scans followed the same measurement procedure'). Table I gives 10 µs at 20 Hz for the L-scan and 12 µs at 0.5 Hz for the V-scan; App. A also attributes the V-scan's higher cut fraction to its 0.5 Hz rate.

**Literature.** None needed.

**Alternatives.** A transcription error in either place.

**Standard practice.** One set of conditions per scan (P-16).

**Strongest reading.** The scans used 2.5 V pulses; the width and rate per scan are those of Table I or of the text, not both.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III.B; Table I
- **Would settle it:** The acquisition logs for the two scans.
- **Summary:** Width and repetition rate in the text disagree with Table I.

### A-04: Run-to-run consistency

**Claim (verbatim).** "all position- and temperature-dependence we report were consistent across both runs" (Sec. II.D)

**Internal evidence.** No figure compares Run 1 and Run 2. The temperature scan is described only for Run 2. Position data from Run 2 are said to appear in Sec. III but are not labelled.

**Literature.** None.

**Alternatives.** Not applicable.

**Standard practice.** Show the repeated measurement.

**Strongest reading.** The authors report consistency; the data showing it are not in the paper.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II.D; Sec. IV.A-B
- **Would settle it:** An overlay of Run 1 and Run 2 radial profiles.
- **Summary:** No comparison of the two runs is shown.

## Group A summary

- Verdicts: 1 Supported, 0 Partially Supported, 0 Unsupported, 2 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
