# Group D: trilayer coupling

### D-01: Normal metal would not support modes

**Check.** Order of magnitude: a thin Au film of about 1 Ω/sq has R far above ω times the geometric sheet inductance (of order 0.01-0.1 Ω at 100 GHz), so a thin broadside line is overdamped. Assumes film resistance near 1 Ω/sq.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p.5
- **Summary:** RC-like behaviour follows from the estimate.

### D-02: Dispersing and fixed modes

**Check.** Fig. 4b shows fixed features near 62, 94, 149 and 172 GHz and gate-dependent features near 125-135 GHz and faintly below 48 GHz (P-4).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4b
- **Summary:** Visible in the measured map.

### D-03: Harmonic-by-harmonic identification

**Claim (verbatim).** "Comparison between Figs. 4b and 4c allowed us to identify each harmonic individually, with strongly dispersing features corresponding to SNGP modes and weakly dispersing features corresponding to KIBC modes" (p.5)

**Internal evidence.** The λ/2 cavity mode (62 GHz) and coupler modes are clear; the SNGP 3λ/2 feature disperses; SNGP λ/2 is faint. SNGP 5λ/2 is labelled in the simulation only. λ* is at about 136 GHz in Fig. 4b against about 116 GHz in the infinite-system Fig. 4c.

**Literature.** No outside source applies.

**Alternatives.** Coupler-loaded modes shift frequencies, so assignments by proximity are not unique in the crowded 120-175 GHz range.

**Standard practice.** Show fitted branch positions against the model (P-6).

**Strongest reading.** The low modes are identified; the higher SNGP harmonics are assigned by model.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b-d
- **Would settle it:** Fitted peak positions versus gate overlaid on the model.
- **Summary:** Not every labelled harmonic is individually visible.

### D-04: Avoided crossing

**Claim (verbatim).** "which exhibit avoided crossings with cavity modes." (Abstract; p.5, Fig. 4b)

**Internal evidence.** One cavity feature is affected: the 3λ/2 dip near 172 GHz shifts and broadens for gate voltages of a few volts (arrows). Line cuts rebuilt in this review from the colour scale of the raster embedded in Fig. 4b (approximate; the feature is a dip in Re Zin): at |V| of 4 V or more, one dip near 171 GHz about 5 GHz wide and a very shallow one near 180 GHz; at |V| about 2.5-3.5 V the first moves to about 170 GHz and weakens and the second is clearer, giving two broad minima about 10 GHz apart; below about 1.5 V, one broad minimum at 172-178 GHz. The upper minimum is shallow and does not visibly disperse, so its identification as the second branch is uncertain. The partner SNGP 5λ/2 branch is not visible elsewhere in the data. Gate voltage is not converted to density, so the position cannot be compared with Fig. 4c (crossing near 2.6e12 cm^-2). The simulation puts it near 184 GHz. The abstract's wording joins this to polaritons 'as low as 0.04 THz', which show no crossing.

**Literature.** Anticrossing between graphene and gate-cavity plasmons has been resolved before at higher frequency [C-004].

**Alternatives.** A gate-dependent change in damping or loading, a second gate-independent background feature near 180 GHz, or overlap with the steep background at the top of the band could give a similar shape. The near-symmetry in gate voltage favours a density-resonant effect.

**Standard practice.** Resolved branches, line cuts and a fit (P-6, P-14).

**Strongest reading.** The 172 GHz feature shows a gate-symmetric anomaly, with a hint of two branches, consistent with coupling to a graphene mode.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b-d
- **Would settle it:** Line cuts through the crossing with a two-mode fit and a gate-to-density calibration.
- **Summary:** Anomaly consistent with coupling at one crossing; branches only marginally separated and not shown as line cuts or fit.

### D-05: Strong coupling

**Claim (verbatim).** "thereby demonstrating strong light-matter coupling between confined plasmonic modes in our hybrid KIBC/quantum material architecture." (p.5; title)

**Internal evidence.** No coupling rate g, linewidths, splitting or cooperativity is given anywhere in the main text. Line cuts rebuilt in this review from the colour scale of the raster embedded in Fig. 4b (approximate; the feature is a dip in Re Zin): at |V| of 4 V or more, one dip near 171 GHz about 5 GHz wide and a very shallow one near 180 GHz; at |V| about 2.5-3.5 V the first moves to about 170 GHz and weakens and the second is clearer, giving two broad minima about 10 GHz apart; below about 1.5 V, one broad minimum at 172-178 GHz. Two-dip fits give widths of roughly 5-15 GHz, strongly dependent on the assumed background. If the two minima are the branches, 2g/2π is about 10 GHz, of the order of the widths: marginal strong coupling is possible but not established (my estimate).

**Literature.** Strong coupling means g exceeding the losses [C-009].

**Alternatives.** Weak or intermediate coupling also bends and broadens a resonance. The authors could answer that Fig. 4b shows the arrows, Fig. 4c the expected crossing and Fig. 4d a simulation with avoided crossings; none of these gives g against the losses for the data.

**Standard practice.** Show a resolved splitting and compare 2g with both linewidths (P-14).

**Strongest reading.** The two modes interact; that the interaction exceeds the losses is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b; C-009
- **Would settle it:** Fitted g and both linewidths at the crossing.
- **Summary:** No g or linewidth comparison in the paper; a resolved splitting is not demonstrated.

### D-06: Coupler-graphene hybridization

**Check.** Evidence is in the Supplementary Information only; a slight gate dependence of the 94 GHz ridge is visible in Fig. 4b but no coupling can be extracted from the main text.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.5
- **Would settle it:** The Supplementary Information fits.
- **Summary:** Quantitative evidence unsupplied.

### D-07: Trilayer model accounts for modes

**Claim (verbatim).** "the model calculation accounts for all of the modes observed in the experiment, with some discrepancies in the frequency or amplitude of some of the modes and avoided crossings." (p.5, Fig. 4d)

**Internal evidence.** Fig. 4d reproduces the pattern of modes, but 3λ/2 is near 184 GHz against 172 in the data and an extra λ mode appears near 193 GHz; the paper itself states discrepancies and blames the coupler parameters.

**Literature.** No outside source applies.

**Alternatives.** With adjustable coupler parameters, matching mode count is a weak test.

**Standard practice.** Give parameters and residuals (P-9, P-11).

**Strongest reading.** The model reproduces the set of modes qualitatively, with offsets up to about 12 GHz.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4b, 4d, p.5-6
- **Would settle it:** Parameter table and overlaid peak positions.
- **Summary:** Qualitative match with stated offsets.

### D-08: Trilayer lifetime 15 ps

**Claim (verbatim).** "our trilayer device exhibits a surprisingly long graphene plasmon lifetime of roughly τ ≈ 15 ps" (p.6)

**Internal evidence.** Fig. 4d is computed with 15 ps; the estimate itself is in the Supplementary Information. The measured SNGP features are broad and no width is quoted.

**Literature.** Same literature as C-05 [C-004, C-005].

**Alternatives.** As C-05.

**Standard practice.** A fitted width with interval (P-13).

**Strongest reading.** Cannot be judged from the main text.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p.6, Fig. 4d
- **Would settle it:** The extraction with line-shape fits.
- **Summary:** Extraction is in unsupplied material.

## Group D summary

- Verdicts: 2 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: D-05
- Registry changes made in this phase: D-08 set to Headline no
