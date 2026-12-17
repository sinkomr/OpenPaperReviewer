# Group F: Zero-field Josephson diode (Fig. 6, End Matter B)

### F-01: Nonreciprocal switching currents, eta = -21%

**Check.** Internal evidence: Fig. 6b shows two well-separated histograms (I_SW^+ about 5.0 nA, |I_SW^-| about 7.8 nA, widths of order 0.1-0.2 nA, reading +-0.1 nA); eta = (5.0 - 7.8)/(12.8) = -22%, and (5 - 8)/13 = -23% with the rounded values in the text, consistent with the quoted (-21 +- 2)% within rounding. The statistical error from the histogram widths alone is below 1%, so the +-2% presumably includes the offset correction, whose size is not given here (in [44], C-003, it was 175 pA, about 3.5% of 5 nA, and independent of field and gate). The measurement is taken at V_BG = 10 V, V_PG = 5 V, with the reference junction depleted. Not stated: the magnetic preparation of the zero-field state (in [44] a defined demagnetisation sequence was needed to obtain superconductivity at H = 0). Literature: [44] reports diode efficiencies of roughly 8-9% in its device and a sign that does not follow the magnetisation; here 21% is larger, with a different shell geometry. Standard practice: offsets, repeats and a control junction (P-27, P-28).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A large, statistically clear nonreciprocity is shown; the offset correction and the magnetic preparation are not specified here.

### F-02: Independent evidence for intrinsic symmetry breaking

**Claim (verbatim).** "it cannot arise from interference between two individually reciprocal junctions [47], providing independent evidence … for intrinsic symmetry breaking" (p. 3; Conclusion)

**Internal evidence.** The first half is sound: [47] (C-006, full text of the first pages read) analyses interferometers made of two junctions that are not diodes themselves but have non-sinusoidal current-phase relations, and the diode of the present data is measured in the isolated target junction (reference depleted), so an interferometric origin is excluded as far as the reference junction is truly open. The second half, "intrinsic symmetry breaking", needs more. Not shown: that eta reverses or changes with the magnetisation state, that a nonmagnetic junction (the reference junction is available) shows eta = 0 under the same protocol (in [44], C-003, "Control measurements on an otherwise similar nonmagnetic Al/InAs junction shown a suppressed diode response"), the preparation of the zero-field state, or any gate or field dependence. [44] also reports that "reversing the global magnetization direction does not invert the diode polarity". A nonreciprocity in an isolated junction can also arise from extrinsic sources of broken time-reversal symmetry, for example flux from trapped vortices in the leads or the stray field of the EuS acting on a geometrically asymmetric junction (cf. C-04).

**Literature.** [47] (C-006): supports the exclusion of the interferometric origin. [21] (C-004) and [46] (C-005) support the link between diode and phi_0 (F-04). [44] (C-003) shows the effect in the same material system in a single junction and with a control.

**Alternatives.** Extrinsic breaking by trapped flux or stray field; a residual supercurrent in the "depleted" reference arm; an artefact of the current-offset correction.

**Standard practice.** Polarity versus magnetisation, a nonmagnetic control, and gate dependence (P-28).

**Strongest reading.** The isolated target junction shows a field-free nonreciprocal switching current, which establishes that the junction as measured breaks inversion and time-reversal symmetry in its zero-field state; that the origin is the intrinsic spin-orbit and magnetic structure, rather than extrinsic flux, is not tested.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Fig. 6; paper: End Matter B; C-003; C-006
- **Would settle it:** eta of the nonmagnetic reference junction under the same preparation, and eta after reversing the magnetisation (or at several remanent states).
- **Summary:** A field-free diode effect in the isolated junction is shown; attributing it to intrinsic symmetry breaking lacks a control and a magnetisation test.

### F-03: Supports an intrinsic diode effect from broken inversion and time-reversal symmetry (EuS remanence)

**Check.** The sentence is hedged ("consistent with"). The attribution of time-reversal breaking to the remanent EuS magnetisation is plausible and matches the interpretation of [44] (C-003: "the observed JDE remains tied to the EuS magnetization"), but [44] also finds that the polarity is not set by the sign of the global magnetisation and that a transverse magnetisation component is needed; neither is examined here. The preparation of the remanent state is not stated. The claim adds a mechanism to F-02 whose test is the same missing experiment; the conclusions of the paper stand with the attribution weakened to "plausible".

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: End Matter B; C-003
- **Would settle it:** eta versus magnetisation state, with the preparation stated.
- **Summary:** Plausible and consistent with [44], but untested here; the stronger attribution is judged under F-02.

### F-04: Diode effect linked to phi_0, with higher harmonics

**Check.** [21] (C-004, full text read) states that the phi_0 shift "is a necessary but not sufficient condition for the SDE" and that the latter "requires in fact the presence of higher harmonics in the CPR". [46] (C-005, abstract and relevant sections read) shows non-reciprocal behaviour from non-collinear magnetisation or spin-orbit coupling arising from anomalous sin(k phi) terms and gate-tunable diode efficiencies up to about 30%. Both support the sentence as written; neither is a measurement on this device.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** [21] and [46] say what they are cited for.

## Group F summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-01, F-02
- Registry changes made in this phase: none
