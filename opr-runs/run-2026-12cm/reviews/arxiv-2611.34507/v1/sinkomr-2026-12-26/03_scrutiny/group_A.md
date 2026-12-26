# Phase 3: Group A

### A-01: architectural scaling

**Check.** Common background on transistor scaling; nothing in the paper depends on it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Routine background.

### A-02: complexity demands process control

**Check.** Common background that motivates the work.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Routine motivation.

### A-03: AFM is rapid, reliable and statistically robust

**Claim (verbatim).** see registry (Abstract, sentence 3).

**Internal evidence.** High lateral sampling is visible (Figs. 2-6). No scan time, pixel count, throughput, repeat scan, reproducibility figure or reference comparison is given, so "rapid", "reliable" and "robust statistical analysis" are asserted. The statistics shown come from one imaged region (Fig. 3) with a single dummy gate line (Fig. 5).

**Literature.** AFM is an established dimensional tool; none of the sources read here gives the speed or repeatability of this measurement. Ref. [1] is a proof of principle of parallel AFM [C-002].

**Alternatives.** Not an explanation of an observation; the gap is absence of data.

**Standard practice.** A tool-capability statement normally comes with repeatability and time per site (P-14, P-20).

**Strongest reading.** AFM gives high-resolution topography of these structures.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Abstract; Secs. 2-4 give no timing or repeatability
- **Would settle it:** Time per field and the spread of CD and height over repeated load-scan cycles.
- **Summary:** Speed and reliability are asserted without data; an introductory framing sentence on which no conclusion rests.

### A-04: limits of electron-beam metrology

**Check.** No evidence or citation is given, and "necessary resolution" has no stated requirement, so it cannot be tested as written. A stated vertical or CD uncertainty target with a cited CD-SEM figure would make it testable.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Sec. 1
- **Would settle it:** A stated resolution requirement and a cited CD-SEM performance figure.
- **Summary:** Uncited, and "necessary resolution" is undefined.

### A-05: AFM is non-destructive with in-line potential

**Check.** AFM needs no cross-section, unlike TEM; "holds potential" is a modest statement. No damage test of these samples is shown, a note only.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Modest statement consistent with common knowledge.

### A-06: FFTP gives nearly straight Z motion

**Claim (verbatim).** see registry (Sec. 2).

**Internal evidence.** No trajectory or lateral-deviation data are shown; "nearly perfect" has no number.

**Literature.** The only source is patent [3], which could not be opened in this run (C-004, unverified). Ref. [1] describes a four-unit parallel AFM proof of principle [C-002].

**Alternatives.** Lateral tip motion during approach would distort sidewalls; nothing in the paper bounds it.

**Standard practice.** A lateral-deviation-against-depth trace would be shown (P-5).

**Strongest reading.** The system has four scan heads and an FFTP mode; its straightness is not documented here.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2; C-004 not reached
- **Would settle it:** A measured lateral tip deviation in nm against Z travel over 300 nm.
- **Summary:** The supporting patent was not reached and no data are shown.

### A-07: probes and FFTP ensure accurate top and bottom profiling

**Claim (verbatim).** see registry (Sec. 2).

**Internal evidence.** Penetration to about 300 nm is visible (Figs. 2, 4). Accuracy at top and bottom is not: there is no reference measurement, and the raw floor opening is only about 0-3 nm (Fig. 2, read at z = -290 nm).

**Literature.** A reconstruction from an AFM image is an upper bound on the surface, and regions the tip cannot touch cannot be recovered [C-001].

**Alternatives.** A floor profile limited by the tip apex and flanks looks like a narrow flat floor; corners sharper than the apex are not resolved. Nothing excludes this.

**Standard practice.** Comparison with TEM or CD-AFM on the same structures (P-19).

**Strongest reading.** The probes reach the trench floor region of these structures.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, 4; C-001
- **Would settle it:** TEM cross-sections of the same structures overlaid on the AFM profiles.
- **Summary:** Deep penetration is shown; accuracy of the profile is not.

### A-08: 300 mm handling and tens of wafers per hour

**Check.** A product specification with no data, sites per wafer or citation that bears on it; Ref. [1] is a four-unit proof of principle [C-002] and does not report this throughput in the parts searched.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2
- **Would settle it:** A timing budget: sites per wafer, time per site, heads used.
- **Summary:** Specification with no supporting data in the paper.

### A-09: charge robustness and low noise

**Check.** No noise floor or charging test is reported.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2
- **Would settle it:** A Z noise floor in nm and a charged-sample comparison.
- **Summary:** No noise or charging data shown.

### A-10: high-bandwidth Z-scanners

**Check.** Ref. [2] could not be opened (C-003, unverified). Ref. [1], read, reports a miniaturized z-stage with 50 kHz resonance [C-002], but no data here show improved performance on these structures.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2; C-003 not reached
- **Would settle it:** The Ref. [2] text and a tracking-error comparison on a HAR sample.
- **Summary:** Cited source not reached; no performance data shown.

### A-11: significantly enhances monitoring and ensures reliability

**Check.** No process-monitoring study, excursion detection or before-and-after comparison is shown; "significantly" and "ensuring" have no measure.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 2
- **Would settle it:** A process split in which the AFM metric detects a known change.
- **Summary:** No process-monitoring evidence is offered.

## Group A summary

- Verdicts: 3 Supported, 1 Partially Supported, 3 Unsupported, 0 Contradicted, 4 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
