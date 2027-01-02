# Group C: DFT and structural assignment

### C-01: DFT close-packed cell matches phase A

**Claim (verbatim).** "The optimized structure of Fe1DCA3 was calculated to have a unit cell vector of 17.95 Å, which closely matches the experimental value of 18.1 Å and the phase A orientation." (Results, p. 11; Fig. 5c)

**Internal evidence.** 17.95 against 18.1 Å is 0.8 % (calculation). Fig. 5c is labelled gas phase.

**Literature.** Comparable M(DCA)3 lattices are about 2.03 nm on NbSe2 [C-003], so the size of this motif depends on system.

**Alternatives.** Agreement of size alone does not fix composition.

**Standard practice.** Orientation test (P-10).

**Strongest reading.** A hydrogen-bonded Fe(DCA)3 lattice has a size close to phase A.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5c caption (gas phase)
- **Would settle it:** State how the orientation was obtained, with relative energies of rotated models on the slab.
- **Summary:** The size agrees within 1 %; a gas-phase cell has no orientation relative to the substrate, and no on-slab orientation test is reported.

### C-02: 300 meV gas-phase energy difference

**Claim (verbatim).** "The total energy of the calculated gas-phase model, which matches the experimental size of the phase A, is 300 meV per Fe1DCA3 formula unit higher than the gas-phase model expanded to match the unit cell of the phase B" (Results, p. 11)

**Internal evidence.** The A-sized cell is also the optimised one (17.95 Å, p. 11), so expanding it must cost energy. The sentence says the A-sized model is higher in energy than the expanded one, 'caused primarily due to the weakening of hydrogen bonds between the Fe1DCA3 units' on expansion. Weaker bonds raise the energy of the expanded model, and the paragraph concludes A is preferred.

**Literature.** None.

**Alternatives.** None other than a wording error.

**Standard practice.** Tabulate energies (P-4).

**Strongest reading.** The expanded model is presumably 300 meV higher.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 11, same sentence and the following conclusion
- **Would settle it:** Correct the direction and list total energies.
- **Summary:** The sign is inverted relative to the stated cause (weaker hydrogen bonds on expansion) and the conclusion that phase A is preferred.

### C-03: Adsorption favours the A cell

**Check.** A model result within the stated setup (one quintuple layer, no spin-orbit coupling, Gamma point); absolute energies are not listed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 11
- **Summary:** A model result within the stated setup (one quintuple layer, no spin-orbit coupling, Gamma point); absolute energies are not listed.

### C-04: Clover phase unstable in B cell

**Claim (verbatim).** "the clover phase is not stable in the unit cell of phase B without an additional stabilization mechanism" (Results, p. 11)

**Internal evidence.** A higher energy per formula unit does not show instability; no instability test is reported.

**Literature.** None.

**Alternatives.** Metastable, kinetically trapped structure.

**Standard practice.** Stability test.

**Strongest reading.** Fe1DCA3 in the B cell is computed to be less favourable than in the A cell.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 11
- **Would settle it:** Relaxation or finite-temperature test showing the B-cell structure collapses.
- **Summary:** The energies show it is less favourable, not that it is unstable.

### C-05: Adatom trials

**Claim (verbatim).** "Computational inclusion of Fe and Bi yielded the twisted MHK structure described below, whereas inclusion of Se showed low binding strength and led to a low-stability structure." (Results, p. 12)

**Internal evidence.** Nothing is shown. How added Bi yields an Fe2DCA3 network is not explained.

**Literature.** None.

**Alternatives.** Not applicable.

**Standard practice.** Report the trial structures (P-4).

**Strongest reading.** None can be judged.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 12: no structures or energies
- **Would settle it:** Structures and energies of the three adatom trials.
- **Summary:** No structures or energies are given for any trial.

### C-06: Twisted MHK has an 18.96 Å cell

**Check.** 18.96 Å equals sqrt(21) times 4.138 Å, so it fits the phase-B supercell.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5d
- **Summary:** 18.96 Å equals sqrt(21) times 4.138 Å, so it fits the phase-B supercell.

### C-07: Planar MHK not favoured on Bi2Se3

**Check.** A relaxation that twists the molecules supports the hedged statement within the model.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5d
- **Summary:** A relaxation that twists the molecules supports the hedged statement within the model.

### C-08: Metal adsorption site defines the MOF

**Claim (verbatim).** "DFT calculations thus show that the 2D MOF is defined by the position of the metal atom with respect to the substrate adsorption site (a position above the Se atom is preferred)" (Results, p. 12)

**Internal evidence.** One relaxation of a twisted network is described. No comparison of Fe sites and no energy is given. The model concerned is the twisted network that p. 13 rejects as phase B, and p. 15 words the site argument conditionally ('may require'). The same paper says substrate templating on Bi2Se3 is weak for molecules.

**Literature.** Phthalocyanine site preferences are not described in the paper's introduction (D-13).

**Alternatives.** The shrinkage could follow from the imposed periodic cell.

**Standard practice.** Site-energy comparison (P-10).

**Strongest reading.** In one calculated model the Fe atoms sit at equivalent sites.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 12: no adsorption-site energies
- **Would settle it:** Energies of the same structure with Fe on top, hollow and bridge sites, compared with the intermolecular energy scale.
- **Summary:** No site-resolved energies are reported, so neither the preference nor its dominance is shown.

### C-09: Fe-DCA does not form the MHK lattice

**Claim (verbatim).** "Our analysis indicates that Fe-DCA does not assemble into the MHK lattice under our experimental conditions" (Conclusion, p. 15; Results, p. 13)

**Internal evidence.** Planar free-standing MHK is 20.6 Å against 19.0 Å measured (8 %), a sound exclusion. The twisted model on Bi2Se3 is 18.96 Å and places all Fe at equivalent sites, which the Discussion argues makes a MOF stable (E-04). Its rejection rests on STM symmetry (B-07), a 'majority' of images (B-08), and comparisons with planar networks (B-09). No energy of the twisted model against other candidates and no simulated image is given. Both candidates have three DCA per cell, so STM lobes alone need not separate them.

**Literature.** Planar Fe2DCA3 on Au(111) has a about 20.5 Å [C-002].

**Alternatives.** Twisted Fe2DCA3 in the sqrt(21) cell.

**Standard practice.** Discriminate by simulated image or composition (P-7, P-9).

**Strongest reading.** Fe-DCA does not form the planar, unstrained MHK network in either phase.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-07
- **Basis:** paper: p. 13: phase B 19.0 Å matches twisted MHK 18.96 Å
- **Would settle it:** Simulated STM of twisted Fe2DCA3 on Bi2Se3 against high-resolution images, and an Fe:N ratio measurement of a phase-B-only film.
- **Summary:** The planar MHK is excluded by cell size; the twisted MHK, which matches the cell, is rejected only by visual comparison.

### C-10: Phase B is Fe1DCA3 with a larger cell

**Claim (verbatim).** "The experimental results suggest that phase B also has Fe1DCA3 clover-leaf structure, but with a larger unit cell than phase A." (Results, p. 13)

**Internal evidence.** The authors word this as a suggestion and state they found no stabilisation mechanism (p. 13); the Conclusion (p. 15) leaves phase B unassigned. Stoichiometry is not measured.

**Literature.** None.

**Alternatives.** Twisted Fe2DCA3; structure with an extra species at the two highlighted sites.

**Standard practice.** Composition and image simulation.

**Strongest reading.** Phase B shows three-lobed motifs; its stoichiometry is open.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-09
- **Basis:** paper: p. 11-13: DFT disfavours it; no composition data
- **Would settle it:** Composition of a phase-B-only film and simulated STM for competing models.
- **Summary:** STM appearance alone does not fix composition, and the paper's DFT finds no mechanism for this structure.

### C-11: Phase B matches no known or calculated system

**Claim (verbatim).** "the second phase exhibits a larger unit cell with no match to either known or DFT-calculated systems" (Abstract, p. 2; Conclusion, p. 15)

**Internal evidence.** The abstract and conclusion speak of the cell and of calculated structures. Page 13 says the measured 19.0 Å 'matches the calculated twisted MHK unit cell (18.96 Å)' (0.2 % difference).

**Literature.** Reported cells: 20.1 Å Cu-DCA on hBN [C-008], 2.03 nm Ni-DCA on NbSe2 [C-003].

**Alternatives.** Twisted MHK.

**Standard practice.** Abstract matched to results (P-3).

**Strongest reading.** The authors found no model that they judge to fit both the phase-B cell and its STM appearance.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-09
- **Basis:** paper: p. 13: 19.0 Å matches calculated twisted MHK 18.96 Å
- **Would settle it:** Either show the evidence that excludes the twisted MHK or restate the abstract.
- **Summary:** As to the unit cell the statement conflicts with the paper's own 18.96 Å model; only a match of both cell and STM appearance is lacking.

### C-12: Phase B has more complex bonding

**Claim (verbatim).** "indicating a more complex bonding environment" (Abstract, p. 2)

**Internal evidence.** The inference is from the absence of a fitting model. An untested candidate remains (C-09).

**Literature.** None.

**Alternatives.** Ordinary twisted two-metal network.

**Standard practice.** Direct bonding probe.

**Strongest reading.** The bonding in phase B has not been identified.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-11
- **Basis:** paper: p. 11-13
- **Would settle it:** A measurement of composition and bonding for phase-B-only films.
- **Summary:** What is shown is that phase B is unassigned; no measurement probes its bonding.

### C-13: Phase A is close-packed Fe1DCA3

**Claim (verbatim).** "The first phase corresponds to a close-packed Fe1DCA3 structure." (Abstract, p. 2; Conclusion, p. 15)

**Internal evidence.** 18.1 Å against 17.95 Å (DFT). No STM image is unambiguously phase A (B-05), and composition is not measured.

**Literature.** The 17.7 Å Cu1DCA3 value is cited to [47, 49]; not verified here (D-03).

**Alternatives.** A DCA-rich or metal-free close-packed phase with similar period.

**Standard practice.** Independent structural and chemical evidence (P-14).

**Strongest reading.** Phase A has a lattice consistent with a close-packed Fe1DCA3 model.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-06
- **Basis:** paper: Fig. 4b undecided between A-A and A-B; Fig. 5c
- **Would settle it:** STM on a phase-A-majority film with simulated images, and an Fe:N measurement.
- **Summary:** The cell size fits a close-packed Fe1DCA3 model; the motif and stoichiometry of phase A are not observed independently.

## Group C summary

- Verdicts: 3 Supported, 6 Partially Supported, 2 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-09, C-11, C-13
- Registry changes made in this phase: none
