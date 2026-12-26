# Phase 3: Group A, Framework, context and model

### A-01: A cavity-resolved framework was lacking

**Check.** A web search in this run found no earlier condensing-gas CFD of a multicell SRF cavity; the closest item is a 2024 review announcing a 2D model of a one-cavity tube as future work [C-007], which is not cited. That announcement is not a framework with results, so the statement stands.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-007
- **Summary:** No earlier cavity-resolved result found; a 2024 announcement of the 2D model is uncited.

### A-02: Develop and experimentally validate the framework

**Claim (verbatim).** "Here we develop and experimentally validate a multidimensional computational framework that resolves these processes, and apply it to a full-scale nine-cell SRF cavity." (Abstract)

**Internal evidence.** The equations, closures and coupling are written out (pp. 2, 10-11). Validation consists of one parameter fit on a uniform tube (Fig. 1) and one tube with a single cylindrical cell (Fig. 2), judged by wall-temperature arrival times of up to 1.2 s (about 0.5 s at the cell). The nine-cell traversal takes 12-193 ms (Fig. 4c), at inflows of about 44-442 g/s (choked flow at 100 kPa through L_A times a 70 mm bore; Fig. 4a shows 0.17 kg/s at L_A = 0.2). The apparatus passes 18.3 g/s at 100 kPa [C-003]. Per unit bore area the ranges overlap (about 11-115 against 36 kg m⁻² s⁻¹), so the gap is one of total flow, bore, repeated cells and time scale. No shock, Mach number, pressure or frost quantity is compared with measurement.

**Literature.** A validation in the sense of [C-009] keeps calibration apart from comparison and covers the predicted regime.

**Alternatives.** Agreement in arrival times could come from a model that is right only for the narrow tube and slow front on which h was fitted; nothing in the paper tests a multicell, millisecond-scale case.

**Standard practice.** P-16 partly met (h fixed before the tube-cell run), P-17 not met, P-18 shown only for mass flow at two irises in an unsupplied figure.

**Strongest reading.** The model, with h fitted on a uniform tube, reproduces the pattern of tube-cell arrival times at 100 kPa to within a few tens of milliseconds.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 1, 2, 4c; C-003; C-009
- **Would settle it:** A comparison with measurements at a bore, cell number and time scale nearer the nine-cell cases, including a pressure or shock observable.
- **Summary:** Validated only by arrival times in one small single-cell geometry; multicell flow, shocks and frost are untested.

### A-03: Gas slows strongly in cold beamlines

**Check.** The group's 2024 review, opened here, reports the same facility results (about 3 m/s at DESY, about 10 m/s at Fermilab) [C-007]; the primary sources were not all opened.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-007
- **Summary:** Consistent with the reported facility results.

### A-04: 1D models reproduce uniform-tube data

**Check.** The part III and freeze-range papers report 1D models fitted to measured rise times and a freeze-range correlation from simulations [C-002, C-006]. The fits use adjusted heat-transfer parameters.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-002; C-006
- **Summary:** The cited 1D work reports this.

### A-05: He I and He II give similar propagation

**Check.** With the improved insulated tube, rise times at the eighth sensor were about 1500 ms (He I) and 1600 ms (He II) [C-003]. Part III describes a stronger slowing in He II at 150 kPa [C-002], which is modest but not negligible.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-002; C-003
- **Summary:** Differences reported are about 7 percent in one comparison.

### A-06: Generalized wall energy balance

**Check.** Per unit length, V/A_i = π(Do²−Di²)/4 / (π Di) = (Do²−Di²)/(4 Di), and A_o/A_i = Do/Di. Correct. The matrix form of Eq. (12) also follows from Eqs. (5)-(8).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Algebra checks.

### A-07: Experimental tube wall thickness

**Claim (verbatim).** "The wall thicknesses were 2.5 mm for our experimental copper tubes and 2.83 mm for the niobium cavity." (p. 11, Methods)

**Internal evidence.** No outer diameter is given in the main text; Table S1 was not supplied.

**Literature.** The apparatus the paper says it reuses (25.4 mm inner diameter, 5.75 m) is described as 2.8 cm outer diameter with 1.25 mm wall [C-002, C-004]; the 2024 review gives 1.25 mm for both tube and cavity walls [C-007]. 2.5 mm is twice that wall thickness (the quoted diameters differ by 2.6 mm), and doubles V_w/A_i in Eq. (8). The niobium value agrees with the 2.8 mm TESLA sheet [C-001].

**Alternatives.** A new, thicker tube might have been built; the paper says the uniform tube was previously characterized and the tube-cell is inserted in it, which argues against it, and no new tube is mentioned.

**Standard practice.** Dimensions that set the wall heat capacity (Eq. 8) should match the apparatus.

**Strongest reading.** The niobium thickness is right; the copper value conflicts with every description of this apparatus that was opened.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 3, p. 11; C-002; C-004; C-007
- **Would settle it:** The outer diameter used in the model (Table S1) and, if 2.5 mm was used, reruns of Figs. 1 and 2 with 1.25 mm and a refit of h.
- **Summary:** Apparatus papers give 1.25 mm; a factor-two error in wall heat capacity if used in the model.

### A-08: Grid convergence

**Check.** The only evidence is Fig. S4, which was not supplied and is not among arXiv ancillary files.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 11
- **Would settle it:** Fig. S4, plus t_trav, x_MD and D_MD on the three meshes.
- **Summary:** Evidence is in an unsupplied figure.

## Group A summary

- Verdicts: 5 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-02
- Registry changes made in this phase: none
