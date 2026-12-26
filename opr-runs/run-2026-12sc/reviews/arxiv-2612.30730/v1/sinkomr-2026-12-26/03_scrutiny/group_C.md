# Group C: Substitution site and calculations

### C-01: Defect density

**Claim (verbatim).** "Their density, 0.0055 to 0.0069 per surface Te atom, evaluated in three fields of view" (Sec. 2.3)

**Internal evidence.** Three fields of view; one shown. Spread about ±11%. Selection and detection criteria are not given; the paper notes the detection efficiency is unknown.

**Alternatives.** Native vacancies contribute (stated).

**Strongest reading.** A dark-defect density of this size in the fields examined.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.3; Fig. 3a
- **Summary:** Count stated with its limits.

### C-02: Density matches chain-only occupation

**Claim (verbatim).** "is close to the 0.0075 expected if the Se occupies only the chain sites" (Sec. 2.3)

**Internal evidence.** 0.015 Se per formula unit over two chain atoms is 0.0075. The same Se spread equally over all three Te sites would give 0.005 per site. The measured 0.0055 to 0.0069 lies between the two, so the count does not discriminate.

**Alternatives.** Random occupation; vacancies.

**Strongest reading.** The density is compatible with chain-site occupation and nearly as compatible with random occupation.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 2.3
- **Would settle it:** State the random-occupation expectation; identify species spectroscopically.
- **Summary:** The count cannot separate chain-only from random occupation.

### C-03: Calculated site energies

**Claim (verbatim).** "the energy is lowest for Se on Te2, 29 meV higher for Se on Te3 and 387 meV higher for Se on the apex site Te1" (Sec. 2.3; Fig. 3f)

**Internal evidence.** Fig. 3f shows these values. The apex cell used 260 k points against 39 for the chain cells, and the paper says the effect on the difference was not quantified; the difference is large compared with typical k-mesh errors. PBE+U with U on Te 5p.

**Alternatives.** Functional or U dependence not tested.

**Standard practice.** A convergence check with matched meshes is normal.

**Strongest reading.** DFT in this setup favours chain sites by several hundred meV.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3f; Experimental Section
- **Summary:** A plain calculation result with its caveat stated.

### C-04: Se distorts its own chain

**Claim (verbatim).** "Se shortens one interatomic distance of its chain by about 0.2 Å" (Sec. 2.3)

**Internal evidence.** 2.82 to 2.61 Å (0.21) and 2.79 to 2.61 Å (0.18). Chains without Se match the pristine cell within 0.01 Å despite a different U, which addresses that difference. Dense periodic cell, as stated.

**Strongest reading.** As written, in the calculated dense cell.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.3
- **Summary:** Numbers are consistent.

### C-05: Preferential substitution on the CDW chains

**Claim (verbatim).** "Atomic-scale imaging and first-principles calculations indicate preferential substitution on the chains hosting the charge-density wave" (Abstract)

**Internal evidence.** Imaging: dark defects on surface Te rows, whose species is not identified (vacancies give similar contrast, stated), with a count that does not separate chain-only from random occupation (C-02) and simulated depths 2 to 6 times the measured ones. Calculations: chain sites favoured by 0.36 to 0.39 eV.

**Literature.** The Te2/Te3 chains are the CDW-bearing sublattice [C-001, C-008].

**Alternatives.** Vacancies; kinetically trapped apex Se during growth at an unreported temperature. An apex substituent lies below the surface row and may be hard to see; its simulated contrast is stripe-like and faint in Fig. 3c.

**Standard practice.** Chemically specific identification (cross-sectional STEM, XAS or XPS site analysis) is the direct test.

**Strongest reading.** DFT predicts chain-site preference and the STM defects are compatible with it; imaging adds little independent support.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.3; Fig. 3
- **Would settle it:** A site-specific probe of Se (for example EXAFS or atomic-resolution spectroscopy).
- **Summary:** Preference rests mainly on DFT; STM does not identify Se.

### C-06: Quasi-1D sheets preserved

**Claim (verbatim).** "Chain-site substitution thus preserves the quasi-one-dimensional sheets" (Sec. 2.3; Fig. 3d,e)

**Internal evidence.** Fig. 3d,e show the sheets with the same geometry. The paper limits this to geometry at 100 to 200 meV broadening.

**Strongest reading.** Geometry of the sheets is preserved in the calculation.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d,e
- **Summary:** Visible in the maps, scope stated.

### C-07: Coherence length estimate

**Claim (verbatim).** "an indicative coherence length of about 17 nm, four times the areal spacing" (Sec. 2.3)

**Internal evidence.** Data and method are in the SI only.

**Alternatives.** A shielding-based Hc2 estimate is sensitive to weak links.

**Strongest reading.** Not judged.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.3
- **Would settle it:** The field-dependent data and the model used.
- **Summary:** Data in missing SI.

### C-08: No sign of Se-content spread

**Claim (verbatim).** "A spread of the Se content, with shielding in Se-rich regions and CDW signatures in Se-poor ones, finds no support in the STM images of three surface regions" (Sec. 2.7)

**Internal evidence.** Three nanometre-scale surface regions on a different crystal from the magnetization one; their counts include unidentified defects. The claim is worded about those images.

**Alternatives.** Inhomogeneity on micrometre scales, or between crystals, cannot be seen; the 1.1 K wide transition that has not saturated at 1.8 K allows it.

**Standard practice.** Bulk composition mapping on the magnetized crystal would test it.

**Strongest reading.** The three imaged regions show similar densities; bulk inhomogeneity is not constrained.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.7; Fig. 1e
- **Would settle it:** Composition mapping of the magnetization crystal.
- **Summary:** STM regions cannot bound bulk inhomogeneity.

## Group C summary

- Verdicts: 4 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-01, C-02, C-03, C-05
- Registry changes made in this phase: none
