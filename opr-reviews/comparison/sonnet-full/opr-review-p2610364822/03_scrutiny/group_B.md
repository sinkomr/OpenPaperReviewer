# Phase 3: Scrutiny, Group B: Magnetization and ac susceptibility

Claims with two-digit ids (C-05) are claims; three-digit ids (C-003) are citations in `citations.json`. Checklist items P-n are in `01_checklist_and_references.md`.

### B-01: Two transitions that move down with field in M(T)

**Check.** Fig. 1 shows a kink near 8 K and a broad drop to a lower step (TcJ about 7.0 K at 15 Oe and 6.8 K at 35 Oe); the second feature moves down with field. The same sample, two ZFC runs. The shape is a recognisable two-step shielding curve. The values are read by eye; no criterion for TcJ is given (see B-04).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-02: Tc(0) = 8.2 K as the grain transition

**Check.** R(T) in Figs. 14 and 15 starts to fall at 8.2 K (labelled "onset"). The criterion is an onset, not the zero-resistance or midpoint value; no uncertainty is given. The ac susceptibility labels the grain transition "Tc(H)" at 7.3-7.6 K for 1-5 Oe (Figs. 3-6), 0.6-0.9 K below 8.2 K, a shift that fields of 1-5 Oe cannot produce given the slope of about 4 kOe/K of the paper's own Fig. 7; so "Tc(H)" is defined differently in the two probes. As an onset value of the highest-Tc grains the number is adequate.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-03: Real susceptibility less diamagnetic with dc field

**Check.** Figs. 3 and 5 show the lower-temperature shoulder moving from 6.87 K (1 Oe) to 6.67 K (3 Oe), with the quoted Tc(H) 7.64 K and 7.44 K. The signal scale is arbitrary (chi' reaches -4 to -6) so no shielding fraction is given. The statement holds as an observation of the curves.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-04: Lower transition TcJ from Josephson coupling through Cu

**Claim (verbatim).** "a lower TcJ(H), associated with Josephson coupling between grains through the Cu matrix" (Abstract; Sec. II.II; Figs. 1-6)

**Internal evidence.** A second, lower step in M(T) and chi'(T) that moves down with dc field (B-01) is the usual signature of intergranular (weak-link) shielding. The paper varies the dc field (1-5 Oe in chi', 15-150 Oe in M(T)) but holds h_exc = 5 Oe and 75 Hz fixed; it shows no ac-amplitude or frequency dependence, the usual test of an intergranular response (P-50, C-007). TcJ has no stated criterion, and the values from M(T) (7.3-7.6 K) and chi' (6.4-6.9 K) differ by up to about 1 K for the same family of samples. The Cu "matrix" is not shown to be continuous, and the cocoon effect (A-04) suggests Nb-rich shell and Nb-poor core, which could also produce two steps.

**Literature.** [34] (C-001) reports two superconducting transitions in Bi2Sr2-xLaxCuO6 single crystals and attributes the lower to Josephson coupling: it supports the use of two steps as a signature, but in a different system. [35] was not reached. [45] and [46] (C-008, C-007) are critical-state models for magnetization and ac susceptibility; they support the framework, not this assignment.

**Alternatives.** (i) Inhomogeneous Nb (a distribution of Tc across grains or a Nb-rich shell and a Nb-poor core); (ii) shielding currents over the strip with demagnetisation (the sample shape and field orientation are not given for the SQUID runs); (iii) proximity-induced Tc depression of small grains. The paper rules none out by measurement.

**Standard practice.** Amplitude and frequency dependence of the second step, an explicit definition of TcJ, and a normalised shielding fraction (P-25, P-27, P-50). (checklist: P-8, P-27, P-36, P-50, P-52, P-25)

**Strongest reading.** The magnetization and ac data show a two-step shielding response whose lower step shifts with field; this is consistent with an intergranular weak-link response and does not demonstrate it.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3-6 (h_exc fixed at 5 Oe); C-001; C-007
- **Would settle it:** chi'(T) and chi''(T) at several h_exc amplitudes and frequencies, with TcJ defined by a stated criterion.

### B-05: Characteristic fields of the grains: Hc1 = 400.03 Oe, Hc2 = 15 kOe

**Claim (verbatim).** "The characteristic fields Hc1=400.03 Oe and Hc2 = 15 kOe (grains)" (Abstract; Figs. 9, 12 (inset); Sec. II.II)

**Internal evidence.** Fig. 12 (inset) shows features near 400 Oe and 15 kOe. The values are given to five and two significant figures, with no uncertainty and no criterion (onset of irreversibility? minimum of M?). Hc1 of a strip in a perpendicular field depends on the demagnetising factor, which is not given. Fig. 12 is captioned Cu10wt%Nb but labelled Cu20wt%Nb, and the text assigns the values to Cu20wt%Nb (Q-5). A closing of the loop at 15 kOe may mark the irreversibility field or the end of an extended pinning regime and not Hc2.

**Literature.** For clean Nb, abstract-level sources report type-I or borderline behaviour (C-009, C-010), so that an Hc1 near 400 Oe and Hc2 near 15 kOe for disordered Nb in Cu is not implausible, but the paper does not compare with literature values for Nb of similar Tc.

**Alternatives.** Irreversibility and pinning (Hc2 is often confused with the irreversibility field); a demagnetisation-enhanced apparent Hc1.

**Standard practice.** State the criterion for each field, the sample orientation and demagnetisation correction, and give an uncertainty (P-3, P-35). (checklist: P-3, P-9, P-15, P-35)

**Strongest reading.** Features in the M(H) loop at about 0.4 kOe and about 15 kOe at 2 K, which the authors identify with Hc1 and Hc2 of the Nb grains; two- or three-digit precision is not justified.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 12 inset; paper: Fig. 12 caption vs panel label
- **Would settle it:** Stated criteria and uncertainties, sample orientation, and a demagnetisation-corrected Hc1.

### B-06: Intergranular fields Hc1J = 99.93 Oe and Hc2J = 199.25 Oe

**Claim (verbatim).** "Hc1J = 99.93 Oe and Hc2J=199.25 Oe (intergranular coupling)" (Abstract; Figs. 9-13; Sec. II.II)

**Internal evidence.** No criterion defines Hc1J or Hc2J, no uncertainty is given, and the values carry five significant figures. Cu10wt%Nb at 3 K gives 3.61 and 43.9 Oe (Fig. 11), against 99.93 and 199.25 Oe at 2 K for the Cu20wt%Nb or Cu10wt%Nb sample (the caption of Fig. 12 and its label disagree): factors of 28 and 4.5 for a change of 1 K and of composition, unexplained. The text defines Hc2J as the field where the coupling "ceases to exist" and sets it equal to where the Ic oscillations vanish, a statement that rests on the missing Ic(H) figure (C-06). Fig. 9's field axis is labelled "H [kOe]" with a scale to 300, which cannot be kOe.

**Literature.** No literature is cited for such an identification. Rosenblatt's model [23] (C-003) uses the Meissner limit of the whole sample (H_1) and not a pair Hc1J, Hc2J; the paper sets H_1 to either 15 Oe or Hc1J in different places (D-06).

**Alternatives.** Low-field features of a loop of a strip in perpendicular field are dominated by demagnetisation, remanent field of the magnet (the paper measured 0.21 Oe after a stated procedure) and flux jumps; a granular loop has intergranular Bean-like penetration fields that scale with sample size.

**Standard practice.** A stated definition, uncertainties, field orientation and a field-corrected loop (P-3, P-35, P-48). (checklist: P-3, P-9, P-16, P-27, P-35)

**Strongest reading.** Low-field features appear in M(H) at 2 K; their identification with Hc1J and Hc2J and the digits quoted are not established.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 11 vs Sec. II.II values at 2 K; paper: Fig. 9 axis labels
- **Would settle it:** M(H) loops at several temperatures for both samples, with a stated criterion for Hc1J and Hc2J and uncertainties.

### B-07: Tc reduced from 9.25 K to 8.2 K by dissolved Cu

**Claim (verbatim).** "an amount of Cu dissolved in Nb (also possible Nb dissolved in Cu)" (Sec. II.II (end); Sec. II.III (Fig. 14 discussion); Sec. III)

**Internal evidence.** The sample compositions after processing are not measured (EDX/EDS "will be showed elsewhere"). A shift of about 1 K for 0.07 wt% Cu is not shown to be quantitatively plausible. The bulk value (9.25 ± 2.02) K is attributed to [1], a 1911-1922 Leiden communication series (see F-02) and a ±2.02 K uncertainty is not plausible for Nb's Tc.

**Literature.** [24]-[26] concern the Cu-Nb system; their content was not opened. No source for the Tc suppression by Cu in Nb is given.

**Alternatives.** Strain, oxygen/nitrogen/hydrogen content, disorder from rapid cooling, grain-size and proximity effects with the Cu matrix, and use of an onset criterion (8.2 K from the onset, 9.25 K is a bulk midpoint) can each lower the observed value.

**Standard practice.** Measured composition of the Nb grains and a Tc-versus-composition reference (P-29, P-39). (checklist: P-29, P-39, P-8)

**Strongest reading.** Tc of the Nb grains is about 1 K below the bulk value; the paper does not establish why.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II.I "qualitative and quantitative EDX and EDS will be showed elsewhere"
- **Would settle it:** EDX or WDS of the Nb grains and a calibrated Tc versus Cu content in Nb.

### B-08: Response of bulk Nb plus weakly coupled grains

**Check.** "Consistent with" is a weak claim and the two-step magnetization and ac response fits it. The matrix is called "non-superconducting" while Sec. III says the Cu acquires proximity-induced superconducting properties and a Meissner effect. The wording also covers a wide range of structures. The weak form is acceptable.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III (proximity-induced properties of the Cu side)
- **Would settle it:** Not needed for the weak form.

### B-09: Defects and grain boundaries have no impact on superconductivity

**Check.** Eq. 5 recomputes to about 2 eV with the inputs given, of the order the paper states. It shows that destroying all pairs in a coherence volume costs energy much larger than the gap, which says nothing about whether defects suppress or pin superconductivity. The conclusion also contradicts the paper's own weak-link picture, in which the grain boundaries and the Cu barrier produce the second transition.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. 5 and the TcJ analysis of Sec. II.II
- **Would settle it:** Not applicable; the statement should be withdrawn or restricted to the intragranular coherence volume.

## Group B summary

- Verdicts: 3 Supported, 4 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-04, B-05, B-06
- Registry changes made in this phase: none
