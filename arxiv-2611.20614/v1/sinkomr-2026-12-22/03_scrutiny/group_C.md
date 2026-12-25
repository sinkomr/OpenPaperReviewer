# Phase 3: Group C, Ab initio modelling

### C-01: O vacancies alone add electrons

**Check.** Charge counting gives Fe 2.50 and 2.59, matching Fig. S4. Checked against p. 6; Fig. S4; no alternative changes the reading.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Charge counting gives Fe 2.50 and 2.59, matching Fig. S4.

### C-02: Isolated cation vacancies do not expand c

**Check.** Fig. 4a shows 3.948 and 3.985 angstrom against 4.014 for the ideal cell. Checked against pp. 6-7; Fig. 4a; no alternative changes the reading.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 4a shows 3.948 and 3.985 angstrom against 4.014 for the ideal cell.

### C-03: DFT motif reproduces the expansion

**Claim (verbatim).** "Ab initio calculations identify a plausible charge-balanced extended defect configuration involving coupled oxygen and Fe vacancies with substitutional N incorporation, reproducing the experimentally observed lattice expansion while preserving the bulk-average Fe oxidation state." (Abstract; pp. 6-7; Fig. 4)

**Internal evidence.** At 2×2×8 the LaON model gives 3.0% (Fig. 4a), about twice the 1.6% measured; 2×2×12 gives 1.9%. Expansion scales with the density of the planar defect, so a match can be chosen by cell size; it is reached at 14-16 cells only by fit, at N/O 1.1-1.2%, above the measured 0.8%. The model N has no Fe neighbour, while the dominant 397 eV XPS component is assigned on p. 4 to Fe-N bonding. It needs La/Fe of 34/28 = 1.21 at 2×2×8 (about 1.1 at 16 cells). Planes of this kind every 3-6 nm should appear in HAADF; Fig. 3c and S2b show none. Configuration 5 (no N) gives 1.1% and configuration 6 (no N) 3.45%.

**Literature.** No literature report of such LaON planes is cited.

**Alternatives.** Random Fe and O vacancies (configuration 5), antisites or O-deficiency could explain the expansion; these are not explored at several concentrations.

**Standard practice.** Cell-size series for competing models; spin, U and relaxation settings (P-15). The paper itself calls the motif plausible and not unique.

**Strongest reading.** DFT finds a charge-balanced La-O-N planar model that keeps Fe3+ and expands c by an amount that depends on its assumed density. It does not show that this structure exists.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4a; paper: Fig. 4b; paper: Fig. 3c; paper: p. 7
- **Would settle it:** Atomic-resolution imaging that finds or excludes the planar layers, and concentration series for the N-free models.
- **Summary:** The match is only approached by extrapolating cell size, and the model conflicts with the N assignment and the images.

### C-04: Supercell series 3.4 to 1.9%

**Claim (verbatim).** "Increasing the supercell size progressively dilutes the defect concentration and reduces the calculated defect-induced c-axis expansion from ~3.4% to ~2.4% and ~1.9%, respectively." (p. 7; Fig. 4b)

**Internal evidence.** For the 2×2×8 LaON cell the text first says about 3% (p. 7) and Fig. 4a plots c = 4.136 Å against 4.014 Å: 3.0%. The same figure plots the N-free LaO2 model at 4.152 Å: 3.45%. Fig. 4b starts at 3.45%, and the text says 3.4% "retaining the same LaON-containing defect motif".

**Literature.** Not needed.

**Alternatives.** Different convergence settings between the two runs, or the wrong series plotted. The paper gives no explanation.

**Standard practice.** One value per model and cell (P-8).

**Authors' best reply.** Only the first value is wrong; p. 7 says the 10- and 12-cell runs keep the LaON motif. The numbers agree: a 3.0% start diluted as 1/cells gives 2.4% and 2.0%, close to the plotted 2.4% and 1.9%. The fall with cell size then stands, with the fitted crossing moving somewhat.

**Strongest reading.** The expansion falls with cell size from 3.0%; the plotted and quoted first value needs correction and the fits redoing.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4a; paper: Fig. 4b; paper: p. 7
- **Would settle it:** A table of relaxed c for LaON and LaO2 models at 8, 10 and 12 cells.
- **Summary:** The 3.4% start equals the N-free LaO2 value; the LaON value in Fig. 4a is 3.0%; the fall with size survives a correction.

### C-05: Extrapolation to the experimental value

**Claim (verbatim).** "predicts that the experimental expansion is reached at approximately x (supercell number) = 14, corresponding to an estimated N/O ratio of ~1.23%" (Fig. 4b caption)

**Internal evidence.** The N/O follows from the cell: 2/(12×14 − 6) = 1.23%. The caption gives crossings at 14 cells (unconstrained fit, N/O 1.23%) and 16 cells (constrained fit, 1.08%); the functional forms are not stated. Both use the 3.45% first point (C-04).

**Literature.** Not needed.

**Alternatives.** A different functional form moves the crossing.

**Standard practice.** State the fit functions, compute a larger cell (P-5).

**Strongest reading.** A density near 1 motif per 14-16 cells would be needed, at an N/O above the measured 0.8 ± 0.2%.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b
- **Would settle it:** A 16-cell calculation.
- **Summary:** Three points and unstated fit forms give a model-dependent crossing.

### C-06: N states near the band edge

**Check.** The projected DOS of the model shows N states above the O band. Checked against p. 7; Fig. 4d; Fig. S5; no alternative changes the reading.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The projected DOS of the model shows N states above the O band.

### C-07: Hybridization and DOS enhance OER

**Claim (verbatim).** "N incorporation in the presence of substantial anion/cation vacancies tunes the O/N 2p–Fe 3d hybridization and increases the density of states near the EF, thereby facilitating charge transfer" (pp. 8-9; introduced by "these electrochemical data suggest that")

**Internal evidence.** The paper says on p. 7 that the N states in the model "should not be interpreted as evidence for enhanced Fe–N hybridization". No surface, adsorbate or charge-transfer calculation or spectroscopy of O/N 2p-Fe 3d mixing is given.

**Literature.** Not needed.

**Alternatives.** Substrate or interface conduction, exsolved Fe and O vacancies can each raise the current.

**Standard practice.** O K-edge or valence-band spectra and adsorbate calculations.

**Severity.** Minor: the sentence is a hedged suggestion in the discussion; neither the abstract nor the Conclusions rest on hybridization, and p. 7 already warns against reading the model states that way.

**Strongest reading.** The model places N-derived states near the gap edge of a buried layer.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 7, "should not be interpreted as evidence for enhanced Fe-N hybridization"
- **Would settle it:** O K-edge XAS or valence-band XPS of S1-S4 and a surface calculation.
- **Summary:** The model has no Fe-N coordination and no surface or intermediate calculation exists.

## Group C summary

- Verdicts: 3 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03, C-06
- Registry changes made in this phase: none
