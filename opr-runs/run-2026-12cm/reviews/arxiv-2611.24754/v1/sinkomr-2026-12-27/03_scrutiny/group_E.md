# Group E: conclusions and significance

### E-01: which complexes have shallow states

**Claim (verbatim).** "we experimentally observe the existence of a shallow in-gap state for two vacancy clusters: the lateral nearest-neighbor dimer as well as the vacancy trimer in hollow-centered triangle configuration" (p. 3)

**Internal evidence.** Highest state (map bias): 1a dimer 1.09 V, hollow triangle 1.11 V. Other clusters in the paper: metal triangle 1.00 V (peak near 0.96 V), straight line 0.975 V, kinked line 0.97 V. Against the paper's edge of 1.01 V the two named states are 0.08 and 0.10 eV above it and the three unnamed ones 0.01-0.04 eV below. Against 1.05 V they are 0.04 and 0.06 above, and the others 0.05-0.08 below. The named states are the highest measured, 0.09-0.14 V above those of the other trimers, whatever the edge. But by the paper's own edge values they are above it, not in the gap. No experimental criterion for 'shallow' is stated. The choice follows the DFT, where the named states lie about 0.1 eV below the edge and the others deeper.

**Literature.** Schuler et al. find the monomer states 0.52 and 0.77 eV below the conduction band [C-002]; this paper's numbers give 0.27 and 0.54 eV. If its edge is about 0.25 V too low, the two named states would be below it and near the DFT value, with the other trimers about 0.1 eV deeper. The substrates differ, so this is an indication, not proof.

**Alternatives.** Resonances above the edge instead of bound states; tip-induced band bending that differs between setpoints (10 to 100 pA across the spectra).

**Defence.** Both states lie below the visible onset of the pristine spectra (about 1.15-1.2 V, Figs. 2a, 5b), and DFT puts them about 0.1 eV below the edge, the other trimers' highest states at least 0.25 eV below (Figs. 5f, S15, S16).

**Standard practice.** An edge determination with stated uncertainty under the same conditions, and a criterion for shallow (P-2, P-12).

**Strongest reading.** The named dimer and triangle have the highest measured states, at the onset of the conduction band, which DFT places just below it; experiment alone does not show them to be in the gap.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2c, 5d, 5g, S15, S16, S13, p. 37; C-002
- **Would settle it:** Edge and state energies for all trimers with one tip and setpoint, with the band-bending factor.
- **Summary:** The named states lie above the paper's own band edge; calling them shallow in-gap states rests on DFT and the edge definition.

### E-02: confirmation of predictions

**Claim (verbatim).** "thereby confirming theoretical predictions [18]." (p. 3)

**Internal evidence.** The sentence covers both the dimer and the hollow triangle.

**Literature.** Sun et al. predict, for a sulfur vacancy pair in immediate proximity, a shallowest state 0.11 eV below the conduction band with a strong transition from the valence band [C-001]. That covers the dimer. For clusters of three or more vacancies, including triangles, it computes multiple deep states that trap carriers and weak transitions (matrix elements below 10), the opposite of what is said to be confirmed for the trimer [C-001].

**Alternatives.** Agreement with the pair prediction also depends on the band edge (E-01).

**Standard practice.** The prediction compared should be named for each cluster.

**Defence.** The sentence might mean only the general expectation that complexes give shallow states (p. 2). It cites [18], which predicts that for adjacent pairs and not for triads.

**Strongest reading.** The dimer result is consistent with the pair calculation of [18]; [18] does not predict the trimer result and computes otherwise for triads.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-001; paper: pp. 2-3
- **Would settle it:** A cited prediction for the hollow triangle, or removing the trimer from the sentence.
- **Summary:** [18] supports the dimer prediction only; for three-vacancy clusters it computes deep states and weak transitions.

### E-03: bright emitter candidates

**Claim (verbatim).** "Among the realized sulfur vacancy complexes, we characterize two configurations that are candidates for bright single photon emitters." (abstract)

**Internal evidence.** No optical measurement is made. The basis is a near-edge state and independent-particle matrix elements (Figs. 2d, S17). The monolayer sits on graphene/Ir(111), and the calculation omits substrate and excitons. Table S1 gives the hollow triangle a binding energy of +226.6 meV, i.e. unfavourable against isolated vacancies, a point for forming it by any route other than the tip.

**Literature.** For the pair, Sun et al. report bright, stable cathodoluminescence in hBN-encapsulated WS2 and a matching calculation [C-001]. The same work sees blinking and bleaching with triads and computes deep states and weak transitions for three-vacancy clusters [C-001], which the paper does not mention; which lattice triangle it computed was not checked against its figure. It also reports g2(0) = 1, so single-photon emission was not shown for pairs either.

**Alternatives.** Non-radiative capture through the deep states below LUDO+3/+4 could quench emission even with a large matrix element; charge state could change under optical excitation.

**Standard practice.** Optical data, or at least excitonic calculations and a statement of the contrary report (P-7, P-15).

**Strongest reading.** The dimer is a reasonable candidate, supported by [18]; the trimer is a candidate on this paper's DFT only, with a published calculation and observation pointing the other way for triads. "Candidates" is hedged, but the contrary work is not addressed.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-01
- **Basis:** paper: Figs. 2d, S17, Table S1; C-001
- **Would settle it:** Photoluminescence or STM-induced luminescence with antibunching on identified complexes on a decoupling substrate.
- **Summary:** No optical data; the trimer candidacy rests on single-particle DFT and does not address a contrary calculation and observation.

### E-04: precise position relative to the band edge

**Claim (verbatim).** "we precisely measure the decisive requirement for light emission - the energetic position of hybridized in-gap states relative to the conduction band minimum." (p. 13)

**Internal evidence.** No separation between any state and the band edge is quoted anywhere. Two edge values appear: 1.01±0.02 V (Note 2) and 1.05 V from one spectrum (S13), gaps 2.42 and 2.35 eV. The edge is the crossing of a straight-line fit on a logarithmic plot with the noise floor, so it depends on noise level, tip height and fit window. On linear scale the onset is near 1.15-1.2 V (Figs. 2a, 5b). Tip-induced band bending is not estimated. The separations at issue are about 0.1 eV.

**Literature.** Schuler et al. correct their defect energies for an 11% voltage drop estimated from a charging peak, and place the monomer states 0.52 and 0.77 eV below the edge [C-002]; here the same numbers are 0.27 and 0.54 eV.

**Alternatives.** The offset may reflect the different substrate, band bending or the edge definition; the paper does not test any.

**Defence.** Peak positions and the Note 2 edge each carry about 0.02 V, so separations follow by subtraction. That error is scatter only, and the two edge values differ by twice it.

**Standard practice.** Edge procedure with systematic uncertainty, band-bending factor, same setpoint for reference and defect (P-3, P-12).

**Strongest reading.** Peak bias positions are resolved to about 0.02 V; their position relative to the band edge is known to about 0.1-0.25 eV and in sign is undetermined for the highest states.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 13, p. 37, S13, Figs. 2a, 5b; C-002
- **Would settle it:** Tip-height-dependent spectra or a field-emission or QPI-based edge, giving each separation with uncertainty.
- **Summary:** State peaks are sharp, but the edge reference is not precise enough for the stated quantity.

### E-05: method for engineering states

**Check.** Complexes with different measured level structures were built and reconfigured with the tip (Figs. 3, 4, 5). Control of which shape results is limited (A-02).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 3-5
- **Summary:** Different tip-made complexes show different in-gap spectra.

### E-06: geometry, symmetry and spin-orbit

**Check.** Spectra and maps change with geometry (Figs. 3, 5); degeneracies of the C3v triangles in scalar DFT split with spin-orbit coupling, matching paired maps.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 3, 5
- **Summary:** Data with DFT show these influences.

### E-07: complexes proposed as emitters

**Claim (verbatim).** "Recently, complexes comprising two or more chalcogen vacancies have been proposed as alternative SPE candidates [18, 20, 21]." (p. 2)

**Internal evidence.** Background statement.

**Literature.** [18] proposes vacancy pairs [C-001]. [20] studies the stability of a vertical divacancy, calls it optically unfavourable, and says that sulfur vacancies and related complexes are being considered for single-photon emission, citing [18] [C-003]. [21] was not opened.

**Alternatives.** Not applicable.

**Standard practice.** Citing [20] for the proposal is secondary; it is chiefly a stability study.

**Strongest reading.** The statement holds: the proposal is made in [18] and reported by [20].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-001; C-003
- **Summary:** [18] proposes vacancy pairs as emitters and [20] reports it; [21] was not opened.

### E-08: gap in experimental proof

**Check.** Searches in this review found no earlier spectroscopy of shallow states in identified lateral complexes; [20] reports spectroscopy bearing on a vertical divacancy [C-003].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Basis:** C-003; paper: p. 1
- **Summary:** No contrary prior measurement was found.

## Group E summary

- Verdicts: 4 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01, E-04
- Registry changes made in this phase: none
