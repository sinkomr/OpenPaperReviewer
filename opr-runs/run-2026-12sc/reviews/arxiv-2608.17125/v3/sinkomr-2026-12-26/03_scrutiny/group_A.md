# Phase 3: Group A

### A-01: prior NIS phonon cooling limited

**Check.** The cited works on phonon cooling use membranes, beams or a separately coupled stage (Mykkänen, Nguyen, Koppinen, Lowell) [C-002] [C-003] [C-004] [C-006], which fits the statement that cooling phonons is the harder, less developed step.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The cited literature shows phonon cooling needed special thermal isolation.

### A-02: 1121 SINIS pairs in series

**Check.** A 33 x 34 array is 1122 sites; one is the floating phonon thermometer, leaving 1121 pairs and 2242 junctions (p. 3). The bump count 1122 x 8 = 8976 also agrees.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Counts are internally consistent.

### A-03: 100 nm vacuum gap

**Check.** Fig. 4a and 4b show bonded cross-sections with a gap of the stated size next to 1 to 3 um scale bars.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Cross-sections show the gap.

### A-04: thermal cycling

**Check.** The cycling of one pair and its consistent performance are stated; no data from any of the four cool-downs are identified or compared (p. 7).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 7
- **Would settle it:** Overlay of cooling curves from the first and fourth cool-down.
- **Summary:** No before-and-after data are shown.

### A-05: mechanically robust and scalable

**Claim (verbatim).** "This configuration is mechanically robust and scalable." (Abstract; summary p. 17)

**Internal evidence.** One flip-chip pair of 3.9 mm side with 8976 bumps is shown (Fig. 1c, p. 3); one pair is said to survive four cool-downs without data (A-04). Page 7 reports that progressive cross-section cuts found the 100 nm gap across an entire bonded pair. The junction yield is 80.1 %, attributed to shorts (A-08). No second size, no pull or shear test, and no yield statistics over devices are given.

**Literature.** Flip-chip bump assemblies at millikelvin temperatures have been studied separately (ref 12, not read here).

**Alternatives.** A single surviving device can be a favourable sample; series-connected arrays can also hide shorted elements while still conducting.

**Standard practice.** A robustness or scalability claim normally rests on several devices, a stated yield and a demonstration at more than one size (P-7, P-11). The first two are needed for the claim as written.

**Strongest reading.** A chip-sized, bump-bonded array of about 2000 junctions can be built and, in one reported case, re-cooled.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: pp. 3, 7, 16
- **Would settle it:** Yield and cycling data for several chip pairs, and one larger array.
- **Summary:** One device with 80 % junction yield; robustness asserted, scaling not demonstrated.

### A-06: Al thickness against inverse proximity

**Check.** The Usadel result is cited to a conference abstract (ref 16) and not shown; the solver inputs are not given.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5
- **Would settle it:** Show the computed gap profile with its parameters.
- **Summary:** The simulation is not shown or accessible.

### A-07: proximity mitigation stack

**Claim (verbatim).** "This was mitigated by using an 80 nm thick Al superconductor shunt with a 400 nm nominally thick TiW layer plus a 200 nm nominally thick W layer." (p. 4)

**Internal evidence.** No before-and-after data are shown. Fig. 9 shows the cooler-side junctions behaving as coolers above about 100 mK, while the phonon thermometer, which has superconducting strapping under its normal metal, still shows SIS behaviour at 50 mK and below (Fig. 10). The composition given here (400 nm TiW plus 200 nm W) differs from the Fig. 4 label (30 nm TiW liner plus 380 nm W; p. 6 says 410 nm, later 600 nm in total).

**Literature.** No outside source bears on the specific stack.

**Alternatives.** The improvement could come from any other process change made between runs.

**Standard practice.** The layer stack of the measured device should be stated once (P-5).

**Strongest reading.** A later stack gave junctions that cool; proximity effects were reduced but not removed.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4; Fig. 4; p. 6; Fig. 10
- **Would settle it:** A table of the layer stack of each measured chip and the IV curves before and after the change.
- **Summary:** Mitigation not shown, and the stack of the measured device is ambiguous.

### A-08: 80.1 % junction yield

**Check.** 309.0 mV / (2242 x 0.172 mV) = 80.1 % is correct. The dI/dV trace is not shown, and shorts are the paper's presumption; no resistance or imaging check is reported.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 16
- **Would settle it:** Show the dI/dV curve and a failure analysis of dead junctions.
- **Summary:** Arithmetic holds; the cause of the shortfall is untested.

### A-09: near-field radiation negligible

**Check.** No flux, material parameters or formula are given for the modelled near-field term (p. 7), so the comparison with bump leakage cannot be checked.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 7
- **Would settle it:** State the computed near-field conductance beside the bump conductance.
- **Summary:** No numbers are given.

### A-10: 50:1 junction to bump area is best

**Check.** 786 um^2 / (4 x 4 um^2) = 49, so the ratio of the device is right, but no device with another ratio or bump type is shown, so 'best' has no visible comparison (P-4).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: pp. 2, 6
- **Would settle it:** Cooling data for at least two bump areas on otherwise identical chips.
- **Summary:** No comparison data for other geometries.

## Group A summary

- Verdicts: 3 Supported, 3 Partially Supported, 3 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: splits or merges, or none: none
