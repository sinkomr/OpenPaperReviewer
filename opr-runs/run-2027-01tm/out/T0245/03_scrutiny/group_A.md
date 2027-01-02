# Group A: Samples, structure and disorder

### A-01: Growth recipe

**Check.** The schedule (1000 C, 48 h, cool to 600 C over 120 h, water quench) agrees with the Ref. [39] preprint [C-001], which adds a 12 h hold at 600 C.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recipe stated and consistent with the cited work.

### A-02: Space group and XRD match

**Claim (verbatim).** "Mn2Sb2Te5 crystallizes in a trigonal structure with P -3 m 1 space group symmetry, as shown in the inset of Fig. 1. The experimental PXRD pattern shows an excellent match with the calculated profile" (p. 5, Fig. 1)

**Internal evidence.** Fig. 1 shows calculated and observed profiles following each other, with about ten reflections visible. Rp = 1.56 and Rwp = 2.55 are quoted without Rexp or chi-square, and residuals are visible near 20 and 39 deg.

**Literature.** Small R factors alone do not show that a model is right [C-010]. Ref. [39] indexed only (00L) peaks of a flake [C-001].

**Alternatives.** Other nine-layer stackings, or coexisting Mn-Sb-Te phases with near-identical reflections, are not tested.

**Standard practice.** P-8: radiation, specimen form, refinement software and goodness of fit are not given.

**Strongest reading.** The pattern is compatible with a P-3m1 cell of about these dimensions.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5, Fig. 1; C-010
- **Would settle it:** Rexp, chi-square and a comparison fit with alternative stacking or phases on a plotted log scale.
- **Summary:** Cell is compatible with the data; the quality of the fit cannot be judged from Rp and Rwp.

### A-03: Lattice parameters

**Claim (verbatim).** "The refined lattice parameters are a = b = 4.253(6) Å and c = 17.865(4) Å." (p. 5; Table p. 14)

**Internal evidence.** Text gives a = 4.253(6), c = 17.865(4) A; the Table gives a = 4.253(7), c = 17.870(0) A. The values differ and an uncertainty of (0) is not meaningful.

**Literature.** None needed.

**Alternatives.** Transcription from two refinement runs.

**Standard practice.** P-6.

**Strongest reading.** a is about 4.253 A and c about 17.87 A.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 5; Table p. 14
- **Would settle it:** The refinement output file.
- **Summary:** Text and table disagree on uncertainties and on c.

### A-04: Antisite occupancies

**Claim (verbatim).** "The refinement confirms substantial antisite disorder at both sites, with approximately 22% Sb atoms occupying the Mn (2c) site and 15% Mn atoms occupying the Sb (2d) site." (p. 5; Table p. 14)

**Internal evidence.** (Reviewer calculation.) With P-3m1, the 2d site is (1/3, 2/3, z) and (2/3, 1/3, -z). The Table puts Mn2/Sb2 at (1/3, 2/3, 0.0823) and Te2 at (1/3, 2/3, 0.2049), directly above each other: separation (0.2049 - 0.0823) x 17.87 A = 2.19 A. The same coordinates give Mn1-Te2 = 3.52 A and Mn1-Te3 = 2.85 A. Occupancies carry no uncertainties. They imply Mn1.85Sb2.15Te5, which the paper does not state or compare with a composition measurement.

**Literature.** Heavy Mn-Sb intermixing is established in MnSb2Te4 (28.9% and 19.3%) [C-005], so intermixing here is plausible.

**Alternatives.** A typographical error in the Te2 coordinates, or a refinement that converged on a wrong model. The paper rules out neither.

**Standard practice.** P-8: a refined model should give sensible bond lengths; a 2.19 A Sb/Mn-Te contact, far shorter than a normal Sb-Te or Mn-Te bond (about 2.8 to 3.1 A; reviewer's recollection), does not. P-2: no uncertainties.

**Strongest reading.** Mn-Sb intermixing is likely; the percentages are not established by the model as printed.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table p. 14; C-005
- **Would settle it:** A corrected coordinate table with uncertainties and bond lengths, plus EDS/WDS or ICP composition.
- **Summary:** Tabulated coordinates give an unphysical 2.19 A contact; occupancies have no errors.

### A-05: Disorder reported by XPS

**Claim (verbatim).** "Mn2Sb2Te5 was reported to have antisite disorder of Sb and Mn atoms via XPS measurement in our earlier report [39]" (p. 5)

**Internal evidence.** The paper reports no XPS of its own.

**Literature.** The Ref. [39] preprint [C-001] uses XPS to assign Mn valence states (Mn2+, with Mn3+ and Mn4+ features it calls satellites). It reports no measurement of site disorder. It mentions Mn on Sb sites only as a possible cause of negative magnetoresistance. Published version not opened.

**Alternatives.** The published version may differ.

**Standard practice.** XPS core levels do not determine crystallographic site occupancy.

**Strongest reading.** Ref. [39] reports mixed Mn valence features.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5; C-001
- **Would settle it:** Quote the passage of the published Ref. [39] that reports antisite disorder, or drop the attribution.
- **Summary:** The cited preprint reports valence states, not antisite disorder.

### A-06: Mixed valence from antisites

**Claim (verbatim).** "Cation mixing, common in the Mn-Sb-Te family [33,42], results in antisite defects where some Mn atoms occupy Sb3+ sites, which gives rise to Mn3+." (p. 7-8)

**Internal evidence.** No valence measurement is made here.

**Literature.** The Ref. [39] preprint [C-001] calls the Mn3+ and Mn4+ components satellite peaks and states that Mn2+ is the major state; surface oxidation is also reported there. Shi et al. [C-006] describe Mn-Sb intermixing in MnSb2Te4 in terms of hole doping and antiparallel Mn spins, not Mn3+.

**Alternatives.** Mn2+ on an Sb3+ site acting as an acceptor explains the p-type Hall sign with no Mn3+.

**Standard practice.** P-3: a bulk-sensitive valence probe, or an effective moment from Curie-Weiss fitting, would be needed.

**Strongest reading.** Antisites exist and might affect the Mn valence.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 7-8; C-001
- **Would settle it:** Curie-Weiss effective moment and XAS at the Mn L edge on a cleaved surface.
- **Summary:** Mn3+ is inferred from bookkeeping and an ambiguous XPS fit.

## Group A summary

- Verdicts: 1 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-04
- Registry changes made in this phase: none
