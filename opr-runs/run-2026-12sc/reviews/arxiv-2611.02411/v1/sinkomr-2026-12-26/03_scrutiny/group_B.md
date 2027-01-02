# Phase 3, group B: Zero-bias peaks in the strong-coupling regime

### B-01: clean gap

**Check.** At VSG 0.935 and 2 V the line cuts show sharp coherence peaks and subgap conductance a few per cent of the peak height; reproduced from the deposit.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1c
- **Summary:** Gap with low subgap conductance is shown.

### B-02: two kinds of ZBP in distinct field ranges

**Claim (verbatim).** "robust and non-robust ZBPs are observed in distinct magnetic field ranges." (Abstract)

**Internal evidence.** Sharp crossings below 0.13 T and a flat peak from about 0.14 to 0.30 T are visible. 'Robust' is never defined. Using a peak within 25 µV of zero as the rule, the longest contiguous spans in strong-coupling scans are 69-198 mT against 22-44 mT in weak-coupling ones (deposit; 3i and 3j are the short strong-coupling cases).

**Literature.** Similar two-stage behaviour is discussed for dot-nanowire systems [C-015].

**Alternatives.** Coalescing trivial Andreev states or quasi-Majoranas also give long flat peaks [C-015, C-010]; the claim is about field ranges, not origin.

**Standard practice.** A stated criterion for robustness (P-9); its absence does not change what the panels show.

**Strongest reading.** As written, for the gate settings shown.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2b,c, S3
- **Summary:** The two behaviours are visible and separated in field.

### B-03: angular range

**Check.** Fig. S2a marks 78.5°-136°, and the second lobe 258°-316°. The text's upper limit differs by 3°, a cosmetic point.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S2a
- **Summary:** Range agrees with the waterfall within a few degrees.

### B-04: field range of the robust ZBP

**Check.** Re-processing Fig. 2b puts a maximum within 25 µV of zero from 0.130 to 0.307 T, and within 10 µV from 0.14 to 0.30 T.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2b,c
- **Summary:** Reproduced from the raw data.

### B-05: low peak height explanation

**Claim (verbatim).** "The peak height is well below 2e2/h, possibly due to thermal broadening and gap softening at finite fields" (Sec. on Fig. 2)

**Internal evidence.** Total G at the peak is 0.32 (2e²/h) at most, of which about 0.1 is above the local background. Full width at half maximum above background is 55 µV at 0.15-0.17 T, 129 µV at 0.20 T and 57 µV at 0.27 T (deposit). 3.5 kBT is 15 µV at 50 mK and the excitation is 8 µV.

**Literature.** Cited broadening mechanisms were not opened; none is needed for the numbers above.

**Alternatives.** Trivial or unresolved split states have no reason to reach 2e²/h.

**Standard practice.** Compare width with temperature and tunnel coupling.

**Strongest reading.** Height is below 2e²/h. Thermal broadening alone is unlikely to explain widths of 55-130 µV unless the electron temperature is several times the base temperature; the width varying with B suggests overlapping states.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c; deposit Fig. 2b data
- **Would settle it:** Electron temperature, and width versus barrier transmission and B.
- **Summary:** Widths are several times thermal and vary with field.

### B-06: stable under the chemical-potential gate

**Check.** Along the line in Fig. 3b, VSG 1.93-2.05 V, the maximum stays within about 10 µV of zero (deposit). That the line changes only µ is an assumption; no lever arm converts it to an energy.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c
- **Summary:** Peak stays at zero over the 0.12 V sweep.

### B-07: stable while dot states cross

**Check.** In the re-processed Fig. 3d data the maximum stays within about 11 µV of zero wherever it is above the noise, down to near pinch-off.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3d, Fig. S3b
- **Summary:** Reproduced from the raw data.

### B-08: every scan shows robust ZBPs

**Claim (verbatim).** "All scans reveal robust ZBPs, indicating their prevalence across the whole explored parameter space in Fig. 3(b)" (Sec. on Fig. 3)

**Internal evidence.** Panels e-h show clear peaks over about 0.14-0.29 T. In i the near-zero span is shorter (peak offset up to 20 µV). In j the peak rises only about 0.01-0.03 (2e²/h) above background between 0.20 and 0.24 T and the marked range is 0.17-0.25 T (deposit).

**Literature.** None.

**Alternatives.** Scan j could as well be read as a weak or borderline case.

**Standard practice.** A stated criterion applied to every scan. The six settings cluster at VSG 1.92-2.04 V and VTG 3.77-3.8 V.

**Strongest reading.** Five of the six scans show a near-zero peak over a sizeable field range; the sixth is weak. 'Whole explored space' means the neighbourhood sampled.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3e-j, Fig. S3
- **Would settle it:** A quantitative robustness criterion applied to all scans.
- **Summary:** One or two of the six are marginal and no criterion is given.

### B-09: emerge from coalescing levels

**Check.** Each map shows two branches meeting at zero near 0.13-0.17 T.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2b, 3e-j
- **Summary:** Visible in every map.

### B-10: crossover equivalent to gap reopening

**Claim (verbatim).** "This crossover is equivalent to the reopening feature when the nanowire length is finite" (Sec. on Fig. 3)

**Internal evidence.** No length, spectrum calculation or excited-state fit ties the second level seen here to a finite-size topological crossover.

**Literature.** [C-011] predicts that finite size smooths the transition into a crossover and proposes excited-state field and density dependence as tests; it does not identify any measured feature.

**Alternatives.** An ordinary second Andreev level or dot state gives a similar line.

**Standard practice.** Model the spectrum for the device length, or non-local conductance.

**Strongest reading.** A second level behaves in a way that finite-size theory would allow.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3; C-011
- **Would settle it:** Length-dependent modelling or non-local conductance.
- **Summary:** Compatible with finite-size theory, not shown to be that feature.

### B-11: pinned over B, VSG and VTG

**Claim (verbatim).** "The robust ZBPs in the strong coupling regime remain pinned at zero bias (non-split) over a substantial range of B, VSG , and VTG" (Sec. on Fig. 3, end)

**Internal evidence.** Peak positions sit within about 20 µV of zero over 0.14-0.30 T and the gate sweeps shown (deposit). Zero bias rests on a fixed offset of -0.175 mV applied in processing and not mentioned in the paper; the B = 0 coherence peaks are then symmetric to about 15 µV in most scans, which supports it.

**Literature.** None needed.

**Alternatives.** A splitting smaller than the width (55-130 µV) cannot be excluded.

**Standard practice.** Position versus field with uncertainty.

**Strongest reading.** As written, at the resolution set by the peak width.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, 3; deposit
- **Summary:** Positions reproduced; splitting below the linewidth not excluded.

### B-12: prevalence over more than 1 V

**Claim (verbatim).** "Robust ZBPs are prevalent in the low-µ regime, spanning a VSG range exceeding 1 V" (Sec. on Fig. 4)

**Internal evidence.** Field scans with robust peaks are at VSG 1.5-2.04 V. The only field scan above that and below 3.45 V, at 2.48 V (Fig. S6j), shows a crossing near 0.16 T and no flat peak; the re-processed near-zero span is at most 48 mT (deposit), comparable to weak-coupling scans (22-44 mT). The point lies on the S6d,f sweep lines (Fig. S6a), and the S6 caption's wording places scans (j-k) with the loss of robust peaks. Fig. S6d,f show near-zero peaks in gate sweeps at 0.16 T up to about 2.7-2.8 V, so the span can exceed 1 V. S6e splits above 2.2 V, the sweeps change VTG too, and 2.2-2.8 V lies outside the text's own 'strong' range (1-2 V). µ is not measured.

**Literature.** None.

**Alternatives.** Single-field gate sweeps do not show robustness in B.

**Standard practice.** Field scans at the upper end of the range.

**Strongest reading.** Robust peaks are shown over about 0.5 V (1.5-2.04 V); near-zero conductance at one field reaches about 2.7 V on some gate trajectories, which does not show robustness in B.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, 3, S4, S6
- **Would settle it:** Field scans at VSG 2.3-2.8 V.
- **Summary:** Robust field scans span 1.5-2.04 V; the one at 2.48 V shows none, and larger spans rest on single-field sweeps.

### B-13: dot state can mimic

**Check.** Fig. 3j shows a crossing at zero near 0.15 T that splits again; theory supports dot states of this kind [C-015].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3j; C-015
- **Summary:** Feature visible and of a known kind.

## Group B summary

- Verdicts: 9 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
