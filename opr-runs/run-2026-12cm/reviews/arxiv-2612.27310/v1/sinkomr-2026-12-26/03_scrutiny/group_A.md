# Group A: samples and structure

### A-01: solid-state synthesis

**Check.** Section 2 gives precursors, temperatures and times. The composition described is nominal; its verification is B-05.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The synthesis route is described; the compositions are nominal.

### A-02: cubic spinel

**Claim (verbatim).** "X-ray diffraction (XRD) analysis confirmed a cubic spinel structure with the Fd3̅m space group for both spinels." (abstract)

**Internal evidence.** Fig. 1 shows the indexed spinel reflections with flat difference curves; Table 1 gives a = 8.0892 and 8.0895 Å, and v = a³ recomputes correctly (529.32, 529.38 Å³).

**Literature.** This is the ordinary structure of the host.

**Alternatives.** Degree of cation inversion is not reported; it does not change the space group.

**Standard practice.** Rietveld factors are given; refined parameters lack uncertainties (P-14).

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Indexed reflections and refinements show the spinel phase in both samples.

### A-03: ZnO impurity

**Check.** Fig. 1 marks ZnO reflections, Table 1 gives 4.76 and 1.50 %, and Fig. 6 shows a ZnO shoulder. No uncertainty on the fractions, and the unit (mass or mole) is not stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** ZnO is visible as a minor second phase.

### A-04: Cr3+ on the octahedral Al site

**Claim (verbatim).** "The octahedral location of Al3+ ions is replaced by the trivalent cations Ho3+ and Cr3+" (3.1; Cr3+ part, Ho3+ is A-05)

**Internal evidence.** Fig. 2 is a drawing, not evidence. The Cr3+ d-d band (Fig. 10), PLE bands (Fig. 11) and the g ≈ 3.8 EPR line (Fig. 14) fit Cr3+ in a distorted octahedral site.

**Literature.** Cr3+ in ZnAl2O4 shows this kind of PLE and low-field EPR signal [C-002].

**Alternatives.** Some Cr in another phase or oxidation state is not excluded.

**Strongest reading.** Cr3+ occupies octahedral sites.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Optical and EPR signatures fit octahedral Cr3+; the structure drawing adds nothing.

### A-05: Ho3+ incorporated in the lattice

**Claim (verbatim).** "The presence of these transitions indicates that Ho3+ ions have been well incorporated into the normal spinel" (3.7)

**Internal evidence.** (a) The optical features offered also appear in the Ho-free sample (E-04). (b) Table 2 reports 1.24 at.% Ho against a nominal cation fraction 0.001/3 = 0.033 %, 37 times more, and the Fig. 5 spectrum shows no peak at the Ho 6.7 keV marker (B-05). (c) Δa = 0.0003 Å with no uncertainty. (d) Mass fraction: 0.001 × 164.9 / 183.4 = 0.09 wt% Ho, at or below what routine EDS can detect (typically of order 0.1 wt%; recalled, not verified). (e) ZnO content, Eg and Eu differ between samples, but two single preparations cannot assign that to Ho.

**Literature.** Ho3+ level positions [C-001] do not rescue the assignment (E-04).

**Alternatives.** Ho2O3 unreacted, segregated at grain boundaries or in a minor phase would not be detected at this level; nothing excludes it.

**Standard practice.** A trace dopant needs a sensitive, site-specific probe: luminescence of Ho3+, ICP analysis, or a concentration series (P-6, P-16, P-18).

**Strongest reading.** Ho2O3 was weighed into one batch. Whether Ho is in the spinel lattice is not shown.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 10, Table 2, Fig. 5
- **Would settle it:** ICP analysis plus Ho3+ luminescence (or f-f absorption against the x=0 spectrum) in a series of Ho contents.
- **Summary:** No measurement shown detects Ho in the lattice: the f-f features also occur without Ho and the EDS numbers are far from nominal.

### A-06: crystallite sizes 66 and 68 nm

**Claim (verbatim).** "The obtained values are very similar (66 for 68 nm for the compound without and with Holmium, respectively)" (3.1)

**Internal evidence.** By Eq. 1 the size is Kλ divided by the intercept. Read from Fig. 3, both fitted lines have slope 2.14e-3, and intercepts are 1.95e-3 (x=0) and 2.06e-3 (x=0.001), ±0.03e-3. With K = 0.9 and λ = 0.15406 nm: D = 0.9 × 0.15406 / 1.95e-3 = 71 nm and 0.9 × 0.15406 / 2.06e-3 = 67 nm. Because the x=0.001 line is above the x=0 line, x=0.001 must give the smaller size for any K. The text and Table 1 give the reverse order.

**Alternatives.** A plotting or labelling swap of the two series.

**Standard practice.** K, the instrumental-width correction and uncertainties are not stated (P-14). The points lie very close to the lines, including two weak reflections; how the widths were obtained should be said (P-13).

**Strongest reading.** Both sizes are about 70 nm and differ by about 5 %.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3, Eq. 1
- **Would settle it:** The tabulated widths, instrumental width, K and fit results.
- **Summary:** Fig. 3 implies the Ho sample has the smaller size, the reverse of 66 and 68 nm.

### A-07: Ho has negligible effect on size

**Claim (verbatim).** "which means that the presence of Holmium has a negligible impact on particle size" (3.1)

**Check.** Fig. 3 shows XRD crystallite sizes about 5 % apart, from one sample each. This is crystallite size, not particle size; the SEM particle modes differ (304, 399 nm) though the histogram means do not (B-02). The statement holds for crystallite size only, and cannot isolate Ho from batch variation.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, Fig. 4
- **Would settle it:** Replicate batches with uncertainties.
- **Summary:** XRD crystallite sizes are similar; this is not particle size and one batch each cannot isolate Ho.

## Group A summary

- Verdicts: 4 Supported, 1 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-05, A-06
- Registry changes made in this phase: none
