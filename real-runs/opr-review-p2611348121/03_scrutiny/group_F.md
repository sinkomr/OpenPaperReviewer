# Group F: Prior work, significance and scope

### F-01: A triangulation method for individual fluctuators in three dimensions

**Claim (verbatim).** "In this work, we demonstrate a spatial triangulation method for locating individual charge fluctuators in three dimensions in semiconductor spin qubit devices." (Introduction; Abstract)

**Internal evidence.** What is demonstrated: a procedure that, given the six inputs and a model, returns the set of consistent configurations, run on one TLF in one device and on five synthetic ones. Strengths: the procedure is explicit; the synthetic runs recover the true location; the paper states why chemical-potential data alone are insufficient (C-01) and says the method localizes vertical dipoles better (E-03, E-06). What is not demonstrated: accuracy on a real defect (no independent check of any position; the Conclusion says "Additional measurements ... could provide further validation"); localization of horizontal dipoles (Fig. 7 shows tens of nm); generality to a device other than the one measured.

**Literature.** [3] (C-002) locates TLFs only qualitatively and with fitted couplings (not a single signature); [16] (C-003) locates nothing; [14] (C-004) triangulates a single implanted Sb donor; so, in the references read, there is no prior method of this kind, which supports the novelty. [15] (C-001) provides the data.

**Strongest reading.** A computational triangulation procedure for individual fluctuators, shown in self-generated cases, strongest for vertical dipoles, applied to one real TLF without independent validation.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-01
- **Basis:** paper: pp. 4 to 5, Figs. 3, 7, Conclusion; C-001; C-002; C-003; C-004
- **Would settle it:** an experimental test of a position inferred by the method, such as a second TLF or a defect placed at a known location
- **Summary:** the procedure is demonstrated in self-generated cases; accuracy on a real defect and generality to horizontal dipoles are not shown

### F-02: Measurements "readily accessible in existing architectures"

**Claim (verbatim).** "We have developed a methodology for spatially localizing individual charge fluctuators in semiconductor quantum dot devices using measurements readily accessible in existing architectures." (Conclusion)

**Check.** The chemical-potential shift is routine for a charge sensor. The lever arms in [15] (C-001) needed 34 minute traces at many settings for each of five gates, a model for local heating fitted per dataset, data pooled across months, and a TLF that switches at measurable rates; the authors of [15] say local heating "complicates" the procedure, and the full rate fit is "poor". These are accessible in a device with a well-isolated TLF; "readily" is stronger than that.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Conclusion; C-001
- **Summary:** the measurements are standard in kind but demanding, needing a slow isolated TLF and a heating model

### F-03: A route to determining which materials and interfaces host fluctuators

**Claim (verbatim).** "This approach provides a route to determining which materials and interfaces host active charge fluctuators in semiconductor spin qubit devices." (Abstract)

**Check.** The single application puts one TLF in the oxide in the nominal model (D-04). The search skips the planes at the layer boundaries and the quantum well but samples the planes 1 nm either side, so a boundary host would appear at a neighbouring plane in an exact model; what limits the route is that the z accuracy of the model is unquantified (D-02, B-03), that no defect at a known interface was tried, that z < 0 (gate metal) is outside the search, and that the one application is not independently validated. A prospective statement: it names a route, and this paper supplies a first step on it. The route is narrower than stated: shown for a vertical dipole, near the P gate, in a nominal model.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-04
- **Basis:** paper: p. 2 (search domain), Figs. 2, 7; Abstract
- **Would settle it:** a test on a defect placed at a known interface or in a known layer, with the model's z sensitivity (B-03) and z < 0 included
- **Summary:** a model-based route, shown once and not validated; it separates a layer from its interfaces only if the model's z accuracy, untested, is a few nm or better

### F-04: Noise correlations give constraints that depend on dipole assumptions

**Check.** [3] (C-002, full text) states that extracted positions are sensitive to modelling assumptions including charge versus dipole, distance to the 2DEG and screening metal, and dipole size and orientation, and that absolute localization "remains elusive" without them. This is the statement as written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** [3] says the extracted positions depend on dipole and screening assumptions

### F-05: Electrostatic triangulation has located donors in silicon

**Check.** [14] (C-004, full text) compares ratios of four gate-to-donor couplings with electrostatic simulations to locate a single Sb donor in silicon: as stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** [14] triangulates a donor from gate couplings with electrostatic simulation

### F-06: Earlier attempts focused on correlations or on chemical-potential changes

**Check.** [3] (C-002) is a correlation-based attempt to locate TLFs; [16] (C-003) compares simulated TLF ensembles with measured spectra through the shift of the dot's own energy (not using the term chemical potential) and makes no attempt to locate any TLF. The sentence's "or" structure covers both.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** [3] uses correlations and [16] a dot-energy shift, as the sentence groups them

### F-07: A framework for using quantum dots as local probes

**Check.** A forward model plus a consistency search is a framework in outline. "Establish" rests on D-01 and E-06, with no independent validation; the statement is a significance claim. 

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Summary:** a framework in outline; "establish" outruns one unvalidated application

### F-08: Charge noise dominated by a few nearby TLFs, distinct per qubit, partly correlated

**Check.** [3] (C-002) reports two dominant TLFs for a two-qubit device, differing spectra per qubit and cross-correlation above 50 %. [2] (C-007, full text) supports a distinct ensemble per dot and a few TLSs as "plausible", but its one correlation test gave ρ = −0.006 ± 0.032, i.e. no correlation. [4] (C-010) was read at abstract level only in Phase 3; in Phase 7 its arXiv v1 full text was read: it is a SiMOS device (isotopically enriched 28Si with SiO2 and an Al/AlOx gate stack), not Si/SiGe, and says only that a Fourier spectrum deviating from 1/f indicates "a single, strongly coupled two-level fluctuator, or a more complex interplay of single and ensembles"; it does not address a distinct ensemble per qubit or spatial correlation. [4] therefore supports the "few TLFs" clause in part, in a different system, and none of the other clauses. Together, [3] (Si/SiGe) carries the statement.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** [3] supports few TLFs, distinct per qubit and correlated; [2] supports part of it; [4] is a SiMOS device and supports only the few-TLFs clause in part

### F-09: Thinner dielectrics, better interfaces and thinner wells reduce charge noise

**Check.** [2] (C-007) reports noise rising with Al2O3 thickness (0.84, 0.94, 1.77 µeV/√Hz for 0, 15, 46 nm) in three devices, one per thickness. [9] (C-009, abstract) links charge noise to interface and 2DEG disorder in 5 nm quantum wells. The erratum to [2] does not affect this; the Author Correction on [9] was not read.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** [2] shows noise rising with dielectric thickness and [9] links thin wells and interface quality to lower noise

### F-10: Charge noise is a central obstacle

**Check.** [1] (C-008, abstract) reports that free-evolution dephasing is caused by charge noise in a Si spin qubit, with gate fidelities above 99.9 %: the statement is a standard one and the source supports it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** [1] reports charge-noise-limited coherence in a spin qubit

## Group F summary

- Verdicts: 6 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-01
- Registry changes made in this phase: none
