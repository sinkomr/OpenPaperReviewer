# Group B: Defect energetics

### B-01: Systematic calculation of all intrinsic point defects

**Check.** The main text lists the configurations (p. 3), but the method, charge states and results for most of them are in the Supporting Information and Figs. S1-S4, which are not available (P-2).

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 3; SI not supplied
- **Would settle it:** the Supporting Information with settings, chemical-potential bounds and all formation energies.
- **Summary:** The calculation's settings and most results are in unavailable supplementary material.

### B-02: Zr interstitials and Te vacancies govern the Fermi level

**Claim (verbatim).** "We show that the competition between two dominant charged defects, donor-like Zr interstitials and acceptor-like Te vacancies, governs the Fermi-level position." (Abstract)

**Internal evidence.** Figs. 2d and 4a show formation energies of Zr_i1+ and V_Tez2-. The main text shows no charge-neutrality calculation, no defect concentrations and no resulting Fermi level (P-20). A charged defect's formation energy depends on the Fermi level, E(q, E_F) = E(q, 0) + q·E_F; Fig. 4a evaluates at the valence-band maximum, and Fig. 2d states no E_F. "Dominance" over the other defects rests on Fig. S4, which is unavailable. In Fig. 4a neutral Te_i1 and V_Tea lie within about 0.15 eV of V_Tez2-.

**Literature.** Scanning tunneling microscopy found intercalated Zr only in CVT samples and Te vacancies in both CVT and flux samples, at (4.5±0.4)e-3 and (5.2±0.4)e-3 per cell; the vacancy it identifies sits in the top surface ZrTe3 chain, not on the zigzag site. The same work attributes the extra electron doping of CVT samples to the intercalated Zr, which supports the donor half of the claim [C-003]. X-ray refinement of Te-deficient CVT crystals places vacancies on both Te2 and Te3 sites [C-004]. Transport on Te-deficient CVT crystals treats Te vacancies as n-type dopants [C-004], and a calculation of neutral vacancies associates them with n-type low-temperature conduction as well as possible hole doping [C-019]. These do not refute a charged zigzag-site acceptor, which STM at the top surface may miss, but the acceptor identification is not the usual one.

**Alternatives.** Impurities from source materials can set the carrier density [C-005]; surface band bending and other site vacancies can shift the Fermi level. Nothing in the paper excludes these.

**Standard practice.** A Fermi-level statement normally comes from solving neutrality with all charged defects and carriers, with corrections for charged supercells and with chemical potentials bounded by competing phases (P-19, P-20, P-21); the formation-energy formalism and supercell extrapolation are reviewed in [C-001].

**Strongest reading.** In the calculation, Zr_i1+ is a donor and V_Tez2- an acceptor whose formation energies move in opposite directions between Zr-rich and Te-rich limits.

- **Headline:** yes
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2d, 4a; C-001; C-003
- **Would settle it:** the full formation-energy diagram and a self-consistent E_F and concentrations versus chemical potential.
- **Summary:** The evidence for dominance and Fermi-level control is in unavailable SI; no neutrality calculation is shown.

### B-03: Zigzag-site vacancy acts as an acceptor through p-orbital filling

**Claim (verbatim).** "When two of the three Te p orbitals lie above the Fermi level, a Te atom donates two electrons to the lattice…" (p. 4)

**Internal evidence.** Fig. 2b shows that Te_z carries more unoccupied p weight than Te_d. This is a qualitative trend; the step to "two of three orbitals empty" (a Te2+ state) is not obtained from any occupation number or charge integration.

**Literature.** Published work more often describes Te vacancies in ZrTe5 as electron donors [C-004].

**Alternatives.** Partial p-p hybridisation puts weight on both sides of E_F without a formal two-electron transfer.

**Standard practice.** Integrated orbital occupations or Bader charges per site.

**Strongest reading.** Te_z states have substantial unoccupied character, consistent with an acceptor-like vacancy.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a,b; C-004
- **Would settle it:** per-site electron counts for pristine and defective cells.
- **Summary:** Orbital weight suggests the trend; the formal two-electron picture is not quantified.

### B-04: Charge-density difference shows Te_z loses electrons

**Claim (verbatim).** "This indicates that the Tez atom primarily loses electronic charge, thereby tending to form VTe2−z defect." (p. 4)

**Internal evidence.** Fig. 2c shows interleaved accumulation and depletion lobes around the site and between atoms. An isosurface plot has no integrated charge, states no isovalue, and shows redistribution on bonding relative to a neutral free atom.

**Literature.** None cited.

**Alternatives.** The same pattern is expected from ordinary covalent bond formation.

**Standard practice.** A Bader or similar charge, and a planar-integrated difference with isovalue stated.

**Strongest reading.** Charge is redistributed into bonds on adding Te_z.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c
- **Would settle it:** the Bader charge of the Te_z atom compared with other Te sites.
- **Summary:** An isosurface plot does not show a net electron loss.

### B-05: Zr-rich and Te-rich ordering of formation energies

**Check.** Fig. 2d shows Zr_i1+ at about -0.25 eV against 0.33 eV for V_Tez2- (Zr-rich) and 2.45 against 0.86 eV (Te-rich), as stated. The two shifts (2.7 eV and 0.53 eV, ratio about 5) are consistent with Δμ_Zr = -5Δμ_Te. The negative Zr-rich value, not discussed, means the assumed Zr-rich limit lies outside the range where stoichiometric ZrTe5 is stable at that E_F (P-19).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 2d shows the stated ordering, within the calculation.

### B-06: Colour key of Fig. 1b

**Check.** The caption gives blue = Te_z and orange = Te_a. In Fig. 1b the orange atoms link neighbouring chains along c (the zigzag site as defined on p. 3), Fig. 1d labels a missing orange atom V_Tez, and Fig. 2c labels an orange atom Te_z. There are two orange and one blue Te per Zr, as for the two zigzag and one apical Te in ZrTe5.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Figs. 1b, 1d, 2c
- **Would settle it:** exchanging "Tez" and "Tea" in the caption.
- **Summary:** The caption swaps the colours of the apical and zigzag Te.

## Group B summary

- Verdicts: 1 Supported, 1 Partially Supported, 1 Unsupported, 1 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: B-02, B-05
- Registry changes made in this phase: none
