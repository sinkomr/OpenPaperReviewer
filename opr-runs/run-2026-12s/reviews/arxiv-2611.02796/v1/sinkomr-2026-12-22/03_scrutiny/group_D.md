# Group D: electronic structure

### D-01: valence band

**Check.** The three 2 keV spectra in Fig. 3a overlap. Cross-section weighting limits what 'occupied DOS' means, and normalisation is not stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a
- **Summary:** Spectra overlap within noise.

### D-02: O K pre-edge

**Claim (verbatim).** "O K-edge X-ray absorption spectroscopy reveals increased low-energy unoccupied states under tensile strain" (Abstract; p. 7; Fig. 3a)

**Internal evidence.** The pre-edge onset and maximum move down by about 0.2 eV from LAO to the tensile films; this is clear. From the digitised curves, intensity over 527.7-529 eV is about 1.3-1.4 times LAO in both tensile films. The total gain is smaller: peak height about 1.10-1.14 (LSAT) and 1.03-1.06 (STO), area over 527.7-531 eV about 1.10-1.15 and 1.04-1.09, depending on the baseline chosen. Above 529 eV the LAO curve is the highest. Normalisation is not stated; one spectrum per film.

**Literature.** Ref. 33 [C-012]: pre-edge position reflects unoccupied transition-metal d states, with higher oxidation state at lower energy.

**Alternatives.** Normalisation choice, energy calibration (not described), self-absorption if fluorescence yield is shown, and strain-induced orbital splitting or bandwidth change.

**Standard practice.** Stated normalisation, energy reference and integrated intensity with uncertainty (P-6).

**Strongest reading.** As claimed for low-energy states. The paper's further inference of an added contribution (p. 8) leans on the smaller total gain, which depends on the unstated normalisation.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a, S5
- **Would settle it:** Not needed for the claim; stated normalisation would fix the size of the total pre-edge gain.
- **Summary:** The pre-edge moves down about 0.2 eV, so intensity below 529 eV rises clearly; the total pre-edge gain is small and normalisation is unstated.

### D-03: beyond valence

**Claim (verbatim).** "This suggests that the O K pre-edge evolution cannot be explained solely by changes in Ni oxidation state and instead points to a strain-induced redistribution of low-energy unoccupied states." (p. 7)

**Internal evidence.** Ni reduction would by itself move the pre-edge up and weaken it; it moves down.

**Literature.** [C-012] supports the expected direction of the valence effect.

**Alternatives.** Strain-induced orbital splitting and bandwidth narrowing also redistribute states; so 'redistribution beyond valence' is reasonable, without identifying which states.

**Standard practice.** A simulated O K spectrum would identify them.

**Strongest reading.** As claimed, given the shift.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b, 3a; C-012
- **Summary:** The observed shift runs opposite to what valence change alone predicts.

### D-04: 4f shift in DFT

**Claim (verbatim).** "First-principles calculations suggest that tensile strain shifts RE 4f-derived states toward the Fermi level" (Abstract; pp. 7-8; Fig. 3b, S6, S7)

**Internal evidence.** The total f peak near 1.5 eV moves to about 1.2-1.25 eV (Fig. 3b, U = 2 eV), with no further change from LSAT to STO+1 %. Element-resolved shifts (Fig. S7) are about 0.23 eV (Pr) and 0.07-0.10 eV for the others. s, p and d curves in Fig. 3b do not move. The calculation assumes ferromagnetic order and one cation arrangement.

**Literature.** The paper's SI note states typical lanthanide U of about 5-6.5 eV; the values used (2-4 eV) lie below that. Not independently verified.

**Alternatives.** Position of partly filled 4f states in DFT+U depends strongly on U and on the occupation solution found; Fig. S6 shows EuNiO3 with no unoccupied f weight near 1.5 eV.

**Standard practice.** Show the trend at U typical of 4f states and for more than one arrangement (P-14).

**Strongest reading.** As claimed: the claim is that calculations suggest a shift. In this model at low U, low-lying 4f weight (mostly Pr) moves down by 0.1-0.3 eV. The paper calls the shifts modest (p. 12) and states that its U(4f) is below typical values (Fig. S9 caption).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b, S7, S9
- **Would settle it:** For a stronger, unhedged statement: the same strain series with U(4f) of 5-7 eV and several cation arrangements.
- **Summary:** The calculations show a modest downward shift (about 0.1-0.3 eV); the paper states that it is modest and obtained at low U.

### D-05: 4f/O/Ni hybridization

**Claim (verbatim).** "tensile strain shifts RE 4f-derived states toward the Fermi level, enhancing RE 4f/O 2p/Ni 3d hybridization" (Abstract; pp. 4, 8; Fig. 3)

**Internal evidence.** No figure or number measures hybridization: no orbital-overlap, bond-population, charge or O-projected analysis versus strain. In the perovskite model (Fig. 3b) the p and d curves show no strain shift while f moves. In the RP model (Fig. 3c) p and d features move up as f moves down, so the energies approach, which makes stronger coupling possible but does not measure it. In Fig. S6 the O-dominated p weight near the f peak stays small. Fig. 3d is a schematic. The O K pre-edge probes O 2p character, so the computed f shift has not been shown to produce the measured change.

**Literature.** Ref. 35 [C-018] concerns Ce single atoms on CoO, a different system.

**Alternatives.** The pre-edge change can arise from Ni 3d-O 2p changes with strain alone.

**Standard practice.** COHP or projected-overlap analysis, or a simulated O K spectrum.

**Strongest reading.** Calculations suggest that RE 4f states move toward E_F (D-04), which may change their coupling to Ni 3d/O 2p (the wording of p. 8). The abstract sentence survives in that form; enhanced hybridization is a hypothesis.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b-d, S6; C-018
- **Would settle it:** Strain-dependent COHP (RE-O, Ni-O) or a computed O K spectrum reproducing the 0.2 eV shift.
- **Summary:** The calculated 4f shift toward the Fermi level is shown; enhanced hybridization is inferred from it without any calculation or measurement of hybridization.

### D-06: size of shift

**Claim (verbatim).** "In the (5A)NiO3 perovskite, tensile strain shifts the unoccupied f-derived states near the Fermi level to lower energy by approximately 0.5 eV" (Fig. S6 caption)

**Internal evidence.** The same calculation in Fig. 3b shows the f peak moving from about 1.5 to 1.2 eV (±0.05), and no element in Fig. S7 moves by more than about 0.25 eV.

**Literature.** Not applicable.

**Alternatives.** Comparing features other than the guided maxima could give a larger number; none is identified.

**Standard practice.** One stated value and the feature it refers to.

**Strongest reading.** A shift of about 0.3 eV.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b, S7
- **Would settle it:** The numerical peak positions.
- **Summary:** The paper's own plots give about 0.3 eV or less.

### D-07: RP element-resolved shifts

**Claim (verbatim).** "Tensile strain shifts the unoccupied 4f states to lower energies for all rare-earth elements, with the strongest shifts observed for Eu and Sm." (Fig. S8 caption (RP); p. 8)

**Internal evidence.** In Fig. S8 the La guide lines sit at the same energy (about 4.2 eV) for 379.4 and 390.5 pm, so La does not shift. The Eu peak marked by a guide lies at about -0.6 eV, below E_F, so it is not an unoccupied state; the unoccupied Eu peak near 5.8 eV moves by about 0.15 eV.

**Literature.** Not applicable.

**Alternatives.** A La shift smaller than the plot can resolve (<0.05 eV) is possible, which would still not be a shift of note.

**Standard practice.** Table of centroids.

**Strongest reading.** Sm, Pr, Nd and Eu features move down slightly in the RP model.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S8
- **Would settle it:** Numerical centroids of unoccupied 4f weight per element.
- **Summary:** La shows no shift, and the Eu feature marked is occupied.

### D-08: U robustness

**Claim (verbatim).** "the strain-induced shift of the lowest-energy peak (indicated with dotted lines) is independent of U" (Fig. S9 caption)

**Internal evidence.** Dotted guides appear for U(RE) ≥ U(Ni). The three U(RE) < U(Ni) panels carry none, and in the (2,4) and (2,3) panels the low peak shows no clear systematic shift. The text restricts its statement to the other six; the caption's first sentence does too, then generalises.

**Literature.** None needed.

**Alternatives.** Peak overlap can hide a shift.

**Standard practice.** Report all cases tested.

**Strongest reading.** For U(RE) ≥ U(Ni) within 2-4 eV a downward shift persists.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S9
- **Would settle it:** Peak positions for all nine pairs.
- **Summary:** Shown for six of nine U pairs, all below typical 4f U.

## Group D summary

- Verdicts: 4 Supported, 2 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-04, D-05
- Registry changes made in this phase: none
