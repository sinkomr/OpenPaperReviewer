# Group A: Synthesis and structure

### A-01: Self-flux growth

**Check.** Recipe (1:1:7, 1150 °C, 1.6 °C/h to 500 °C, centrifuging) is specific enough to repeat; Fig. 1(c) shows a needle crystal.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: II.A; Fig. 1c
- **Summary:** Recipe and crystal photograph given.

### A-02: EDS stoichiometry

**Claim (verbatim).** "Energy dispersive X-ray analysis performed in a FE-SEM Zeiss Ultra+ scanning electron microscope with a Bruker SDD detector confirmed the Yb3 Pd4 Bi8 stoichiometry." (II.A, p.2)

**Internal evidence.** No measured atomic fractions, uncertainties, standards or number of points are given, so the agreement cannot be checked. This matters more than usual because Table II lacks a Bi site (A-05).

**Literature.** Not needed.

**Alternatives.** A crystal with vacancies or a nearby composition would also be described as consistent by EDS; occupancies are not reported.

**Standard practice.** Report measured composition with scatter (P-2).

**Strongest reading.** EDS was performed.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: II.A, no composition values
- **Would settle it:** Report the EDS atomic percentages with uncertainties.
- **Summary:** Stoichiometry is asserted with no numbers.

### A-03: Structure type

**Claim (verbatim).** "The structure of Yb3 Pd4 Bi8 is isostructural to Ca3 Pd4 Bi8 [22]. As depicted in Table I, the fit to the data employing orthorhombic P bam symmetry is excellent" (III.A, p.3; abstract)

**Internal evidence.** Cell (10.811, 17.049, 4.143 Å), Pbam, 741 unique reflections, RF=4.5% with 47 parameters. The cell matches that reported for the Ca compound [C-001]. Table III contacts follow from Table II once the Ca-compound Bi4 site is added (A-05).

**Literature.** Ovchinnikov and Mudring give the prototype with two cation, two Pd and four Bi sites [C-001].

**Alternatives.** A different space group or partial occupancy is not discussed; nothing suggests either beyond the high GoF (A-04).

**Standard practice.** A CIF and validation report would normally accompany this [C-006] (P-11).

**Strongest reading.** The claim as to structure type and space group stands; the quality wording is judged in A-04 and the tables in A-05.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table I; C-001
- **Summary:** Cell, symmetry and residuals match the prototype.

### A-04: Quality of refinement

**Claim (verbatim).** "the fit to the data employing orthorhombic P bam symmetry is excellent (RF = 4.5%)" (III.A, p.3)

**Internal evidence.** RF=4.48%, wRF=6.45% are good. But Table I gives GoF=5.09 (expected near 1 for correct weights and model), residual density −5.5/+4.36 e/Å3, one ADP that went negative on free refinement, and U22 much smaller than U11 and U33 on most sites (Table II). The authors attribute the Bi1 problem to absorption (µ=64.8 mm−1).

**Literature.** Automated validation checks these items [C-006].

**Alternatives.** Imperfect absorption correction (their explanation), underestimated σ, or model error.

**Standard practice.** Explain a large GoF and name the absorption correction (P-3, P-11).

**Strongest reading.** The model reproduces the intensities with RF=4.5%; residual systematic errors remain.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table I; Table II
- **Would settle it:** Publish the CIF, weighting scheme and absorption correction.
- **Summary:** Low R, but GoF 5.09 and ADP problems go unexplained.

### A-05: Table II as the refined model

**Claim (verbatim).** "The refined atomic coordinates and atomic displacement parameters are listed in Table II." (III.A, p.3; Table II)

**Internal evidence.** Table II lists seven sites: Yb1 (2a), Yb2, Pd1, Pd2, Bi1, Bi2, Bi3 (multiplicity 4 each). That is 6 Yb, 8 Pd and 12 Bi per cell, i.e. Yb3Pd4Bi6, not Yb3Pd4Bi8 (Z=2 needs 16 Bi). Generating all contacts from Table II gives a shortest Bi–Bi distance of 3.264 Å, whereas Table III quotes 3.123 Å. The Ca analogue has a fourth Bi site, Bi4 (4g; 0.130, 0.461, 0) [C-001]; adding it gives 3.104 Å, close to 3.123. The parameter count agrees: the listed sites account for about 41 parameters and one more 4g site adds 6, giving the 47 of Table I. The DFT cell has 30 atoms, which also requires 16 Bi.

**Literature.** [C-001] lists four Bi sites.

**Alternatives.** A transcription omission is by far the likeliest; a different composition is contradicted by the 30-atom DFT cell and Table III.

**Standard practice.** All independent sites must be listed (P-11).

**Strongest reading.** The refinement very probably included Bi4, but the printed table does not describe the compound. Table I (47 parameters), Table III (3.123 Å) and the 30-atom cell (II.B) carry the site, so restoring the row leaves every conclusion as written.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table II, Table III, Table I; C-001
- **Would settle it:** Restore the Bi4 row (coordinates and ADPs) and deposit the CIF.
- **Summary:** Table II omits one of four Bi sites; it describes Yb3Pd4Bi6.

### A-06: ADP constraint

**Claim (verbatim).** "this constraint has a negligible effect on the overall structural model." (Table II caption, p.3)

**Internal evidence.** No comparison of constrained and free refinements is shown. Separately, the printed Yb1 tensor (U11=0.039, U22=0.00042, U12=−0.0089) is not positive definite (smallest eigenvalue −0.0015 Å2), and (U11+U22+U33)/3=0.0221 disagrees with the printed Ueq=0.0235(6). U22=0.0042 would give 0.0234, so a digit error is likely.

**Literature.** Not needed.

**Alternatives.** Typographical error in U22 of Yb1.

**Standard practice.** Report R values with and without the constraint.

**Strongest reading.** Positions are unlikely to depend on it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table II
- **Would settle it:** Give free and constrained refinements and correct Yb1 U22.
- **Summary:** Effect not shown; printed Yb1 tensor is unphysical, probably a typo.

### A-07: Short Pd–Pd contact

**Check.** I recompute 2.865 Å from Table II. It matches 2.861 Å in the Ca analogue [C-001]. The wording is suggestive only.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table II; C-001
- **Summary:** Distance reproduces and the inference is hedged.

### A-08: Ionic-radius rationale

**Check.** Shannon's tables were not opened [C-008]; from recollection the sixfold radii of Ca2+ and Yb2+ differ by about 0.02 Å. The paper itself calls this a qualitative guide.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Basis:** paper: III.A
- **Summary:** Hedged, conventional size argument.

## Group A summary

- Verdicts: 4 Supported, 1 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-03
- Registry changes made in this phase: none
