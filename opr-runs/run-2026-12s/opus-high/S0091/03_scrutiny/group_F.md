# Group F: Process change, yield and significance

Passages re-read: Abstract; Introduction p. 2; pp. 5, 12–13; Figs. 1G, 6F. The yield statistics are written out in `05_methods.md` (M-4).

### F-01: Cooling profile changed to 10 mbar and 6 °C/min

**Check.** The final conditions agree between the Discussion and the Methods (10 mbar O2, 6 °C/min, p. 12–13). The Conclusion calls the change "a post-deposition oxygen annealing treatment" (p. 12), a different procedure in name. The starting conditions, needed to know what was changed, are not given (see A-05).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 12 (Discussion and Conclusion), p. 13
- **Would settle it:** the cooling (or annealing) conditions before and after the change
- **Summary:** The final cooling conditions are stated, but the original ones are not, and the Conclusion calls the change an annealing treatment.

### F-02: Optimized film has a more homogeneous Mn oxidation state

**Check.** No EELS, c-mapping or any other measurement of the optimized film is shown; Fig. 6F gives only its capacitor yield. The statement is asserted without evidence.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 12; Fig. 6F (yield only)
- **Would settle it:** Mn L3/L2 across regions of the optimized film, compared with Fig. 5D and 5G
- **Summary:** No measurement of the optimized film's Mn oxidation state or oxygen stoichiometry is shown.

### F-03: 100% yield, 10 tested, on one film

**Check.** Fig. 6F shows 100% ferroelectric for the optimized sample, matching "10 tested" on "a film" (p. 12). The exact binomial (Clopper–Pearson) 95% interval for 10/10 is 69–100% (M-4).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 6F and the text agree: 10 of 10 capacitors on one film were ferroelectric.

### F-04: Simple modifications, phase unchanged, reproducibly 100% ferroelectric

**Claim (verbatim).** "Guided by these mechanistic insights, we introduce simple modifications to the processing conditions, without altering the optimized ferroelectric phase, that suppress the competing electrochemical pathways and reproducibly yield 100% ferroelectric devices." (Abstract S8, p. 1)

**Internal evidence.** Each part checked against what is shown.

- **"Reproducibly."** One film, 10 capacitors (p. 12: "on a film"). No second optimized film.
- **"Without altering the optimized ferroelectric phase."** No XRD, pole figure or STEM of the optimized film is shown.
- **"Suppress the competing electrochemical pathways."** No biased-scan topography, c-AFM or EELS of the optimized film (F-02).
- **"Modifications."** The starting process is not stated, and the variability films are described as processed under "identical optimized conditions" (A-05).
- **Yield comparison (M-4).** Optimized 10/10 vs best earlier film 6/8: one-sided Fisher exact p = 0.18. vs moderate 4/9: p = 0.011. vs leaky 0/9: p ≈ 1 × 10⁻⁵. The 95% intervals are 69–100% (10/10) and 35–97% (6/8). The best earlier film is missing from Fig. 6F, which compares the optimized film only with the leaky and moderate ones.
- **Classification.** In the best film, the two non-ferroelectric capacitors broke down before wake-up (p. 5), so its shortfall is breakdown rather than leakage.

**Literature.** Not needed.

**Alternatives.** Film-to-film variation unrelated to the process change (the earlier "best" film already reached 6/8 without it); a different choice of which capacitors were tested; a change in electrodes or measurement protocol. Nothing in the paper excludes these.

**Standard practice.** P-13, P-14, P-21, P-28: "reproducibly" normally means several films per condition, with yield intervals, and structure and diagnostic data on the new films.

**Strongest reading.** One film grown with 10 mbar / 6 °C/min cooling gave 10 of 10 ferroelectric capacitors (95% CI 69–100%). That is more than the leaky (0/9) and moderate (4/9) films, and not distinguishable from the best earlier film (6/8). Phase, pathway suppression and reproducibility are not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Depends on:** F-01, F-02, F-03, E-06
- **Basis:** paper: p. 12, Fig. 6F, Fig. 1G, p. 5; calculation M-4 in 05_methods.md
- **Would settle it:** yield, XRD and biased-scan/EELS data on several optimized films grown in separate runs
- **Summary:** One optimized film gave 10/10; reproducibility, unchanged phase and suppressed pathways are not shown, and the gain over the best earlier film is not significant.

### F-05: Operando surface measurements as a sensitive probe of reliability electrochemistry

**Claim (verbatim).** "Here, we demonstrate that operando nanoscale surface measurements serve as a sensitive probe of the local electrochemical processes governing reliability in hafnia ferroelectric devices." (Abstract S3, p. 1)

**Internal evidence.** Shown: biased-tip topography separates a leaky film from a ferroelectric one by a factor of ≈10 in RMS (B-07). Its changes coincide with subsurface changes in STEM: thickening with an interfacial layer in the ferroelectric film (D-01), deformation in the leaky one (D-02). Not shown: that these tip-induced processes are the ones that operate in the W-electrode devices (B-03, C-01), or that the probe identifies the electrochemistry. Mechanism claims E-04 and E-06 hold only in narrower forms, and the oxygen-evolution and electron-source parts are not demonstrated (E-06, E-07). "Sensitive" is not quantified (no detection limit, no comparison with another diagnostic). One film per type.

**Literature.** Tip charge injection and electrostatics are known to affect SPM on hafnia, and field-driven electrochemistry under a tip on other oxides [C-006], which is why separating tip-induced from device-relevant processes matters here.

**Alternatives.** The topography may report the film's response to tip electrochemistry in ambient, which differs from device electrochemistry. It would still discriminate between films, but it would not probe the device processes.

**Standard practice.** P-6, P-13, P-14: a diagnostic claim normally shows the measurement predicting device outcome across several samples, and validates its readout against device-level structure.

**Strongest reading.** For one leaky and one ferroelectric film, biased-tip AFM topography discriminates between them and its changes coincide with subsurface changes seen by STEM.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Depends on:** B-07, C-05, E-04, E-06
- **Basis:** paper: Fig. 3I, Fig. 5B–C, Fig. S6; C-006
- **Would settle it:** biased-scan topography on several films of each class (including the moderate film) compared blind with their capacitor yields
- **Summary:** Biased-tip topography discriminates the two films examined, but its link to device electrochemistry and its sensitivity are not established.

### F-06: Establishes a powerful diagnostic and a practical route

**Claim (verbatim).** "More broadly, this work establishes operando surface evolution as a powerful nanoscale diagnostic of hidden electrochemical processes and provides a practical route for improving the reliability and reproducibility of hafnia-based ferroelectric devices." (Abstract S9, p. 1)

**Internal evidence.** The diagnostic part rests on F-05 (two films, one system). The "practical route" rests on F-04 (one optimized film, no diagnostic data on it). The loop, in which the diagnostic identifies a cause, the fix removes it, and the diagnostic confirms the removal, is not closed, because the optimized film was not re-examined (F-02).

**Literature.** Not needed.

**Alternatives.** As for F-04 and F-05.

**Standard practice.** P-14: "establishes" and "reproducibility" call for more than one film per condition.

**Strongest reading.** In one material system, biased-tip topography with STEM-EELS distinguished a leaky from a ferroelectric film, and a change of cooling conditions was followed by one film with 10/10 ferroelectric capacitors.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Depends on:** F-04, F-05
- **Basis:** paper: Fig. 3I, Fig. 5, Fig. 6F, p. 12
- **Would settle it:** the diagnostic applied to the optimized films, showing the leaky signature absent, across several growth runs
- **Summary:** A two-film demonstration and a one-film process result do not establish a general diagnostic or a reproducible route.

### F-07: Device-to-device variability in identical films is common but rarely reported

**Check.** The sentence carries no citation or data, beyond this paper's own films (Fig. 1G, S1). "Commonly observed yet rarely reported" cannot be tested as written. It would become testable with citations to reports of yield variability across structurally identical hafnia films.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 2
- **Would settle it:** citations or survey data on yield variability among structurally identical hafnia films
- **Summary:** Asserted without citation or data; too vague to test as written.

### F-08: Structurally similar samples respond differently, highlighting defect distribution

**Check.** The first half holds for the two films shown: same θ–2θ (A-09), different response to biased scanning (B-07). The second half ("highlighting the strong influence of local defect distribution and oxygen vacancy dynamics") rests on D-10, which is not established. The narrower reading: structurally similar films (by θ–2θ) respond very differently.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Depends on:** B-07, A-09
- **Basis:** paper: Fig. S1, Fig. 3I
- **Would settle it:** the same comparison over several films per class, with LSMO EELS on each
- **Summary:** Two films with matching θ–2θ respond very differently; the attribution to defect distribution is not established.

## Group F summary

- Verdicts: 1 Supported, 5 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
