# Group A: Sample, static characterization and prior work

### A-01: Film retains Cm symmetry

**Check.** SI Fig. 3 and Note 2 show four-lobed rotational-anisotropy patterns for both analyzer settings, fitted to the Cm forms with R² = 0.82 and 0.77. The fitted ratio d11 : d12 : d26 ≈ 1 : -1.05 : 1.01 differs from the quoted film and crystal value 1 : -1.1 : 1.5 in d26 by about a third; the paper calls it "comparable in sign and order of magnitude", which is a fair description. A four-lobed pattern with these axes is the expected form for Cm, and the film's orientation to the substrate agrees with what the paper cites from earlier film reports (refs. 35-37, not opened: C-014, C-016, C-017). Cm versus C2 is not separated by this geometry, but the claim is only that the film has the same point group as the crystals the earlier work assigned. The R² values are modest, the fit is of a single film, and ref. 37 carries an erratum whose content was not read (Phase 1).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Polarimetry on the measured film gives the Cm pattern; modest R² and a d26 ratio unlike the earlier value.

### A-02: Polar Cm-symmetric single crystal

**Check.** The polar Cm assignment is supported (A-01). The main text (p. 9) describes the growth process as one "previously shown to yield single-domain epitaxial YbFe2O4 films, free of the 60°-rotated twin domains"; the SI for the film studied reports a minority twin fraction. "Single crystal" is stronger than the paper's own SI p. 4, which reports a minority 60-degree twin fraction ("nearly, but not perfectly, single-domain") and weak Fe3O4 and hexagonal YbFeO3 secondary-phase reflections (SI Fig. 1, Fig. 2a asterisks). The fractions are not given, so the contribution of the secondary phases and the twin domains to the SHG and diffraction signals cannot be bounded from the paper. None of the conclusions depends on this beyond a caveat; the strongest reading is a predominantly single-domain, c-axis-oriented film with minor secondary phases.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI p. 4, SI Fig. 1b
- **Would settle it:** Phase fractions (secondary phases and twin domain) with an uncertainty.
- **Summary:** The film is mostly single-domain Cm, not a single crystal; secondary-phase and twin fractions are not quantified.

### A-03: Film "deep within" the charge-ordered phase at room temperature

**Check.** SI Fig. 2b shows the (1/3 1/3 14.5) intensity at about 30e3 below 140 K, about 11e3 (+-1e3) at 300 K and about 0 at 390 K, with a steep slope between 300 and 390 K. Room temperature is therefore about 90-100 K below the extinction temperature, at about a third of the low-temperature intensity. The paper itself gives T_CO about 400 K (p. 7). "Deep within" is an overstatement of a position on the steep part of the curve. The consequence matters for the nanosecond response, where a modest temperature rise would reduce the superlattice intensity statically (see G-03, G-06). As a statement about the static curve, the correction is one of wording. The finding is not confined to wording, though: the paper makes no estimate of the heating anywhere (its only mention of lattice heating is a Debye-Waller remark on the (0 0 9) intensity, SI p. 9), and this sentence is its only statement of how far the sample is from the transition. If room temperature is on the steep part of the curve, a modest temperature rise suffices to cut the superlattice intensity statically, and the headline claims G-03 and G-06 (the nanosecond decay is not thermal; the lattice cannot rate-limit the melting) depend on that being excluded. Severity set at Major in Phase 7 (it had been Minor); see `07_verification.md`.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: SI Fig. 2b
- **Would settle it:** An estimate of the pump-induced temperature rise set against the T dependence in SI Fig. 2b.
- **Summary:** Room temperature is within about 100 K of the extinction of the superlattice intensity, not deep inside the ordered phase.

### A-04: Prior LuFe2O4 time-resolved SHG result

**Check.** Ref. 22 (opened, arXiv preprint of the same work, C-002) reports a steep decrease of the in-plane SHG with τ1 ≈ 0.12 ps and τ2 ≈ 0.29 ps, a slight recovery and no return to the pre-excitation value after 200 ps; and a c-axis SHG that decreases, then increases after about 0.2 ps, with d33 about 3% above its pre-excitation value. The paper's summary agrees. Version note: the published PRMaterials text was not opened.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-002
- **Summary:** The cited preprint reports these in-plane and out-of-plane SHG changes.

### A-05: Gap in prior work

**Check.** Ref. 22 uses SHG only and states that "time-resolved crystallographic studies on the 100 fs scale ... are needed" (C-002). Ref. 30 (terahertz-driven SHG in LuFe2O4; C-013) was not opened beyond its record, so the statement about it is not verified. The statement is a fair description of the gap in ref. 22.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-002
- **Summary:** The cited SHG study had no structural probe; the second cited work was not read.

## Group A summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01 (B-04, B-05, G-04), A-03 (G-03, G-06)
- Registry changes made in this phase: none
