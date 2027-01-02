# Group C: Strain and topology

### C-01: Major defects compress the lattice

**Check.** Fig. 3a shows compression along a or b for Zr_i1, Zr_Tez, Te_i1 and V_Tez (V_Ted is near zero; c is not shown). Calculations for HfTe5 report vacancy-induced compression along a [C-016]. "Generally" is borne out; the axis differs between defects.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 3a shows compression for four of the five defects.

### C-02: Gap is most sensitive to a-axis strain

**Check.** The evidence is Fig. S5, which is not available.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 5; SI not supplied
- **Would settle it:** Fig. S5.
- **Summary:** The evidence is in unavailable supplementary material.

### C-03: PBE compression enlarges the STI gap

**Check.** Fig. 3b (top) shows the PBE gap rising from 0.046 eV at zero strain to about 0.128 eV at -1 %.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Read directly from Fig. 3b.

### C-04: HSE gives ideal ZrTe5 as a weak TI

**Claim (verbatim).** "our HSE calculations reconcile this discrepancy: ideal ZrTe5 is found to be a WTI" (p. 5)

**Internal evidence.** Fig. 3b (bottom) shows an HSE gap of about 0.058 eV at zero strain with the region labelled WTI. No Z2 invariants, parities or bands are shown in the main text (P-22), and the relaxed lattice constants, spin-orbit treatment and k-mesh are not given. The same figure shows that PBE gives the opposite class for the ideal crystal: the two gap minima sit near +0.6 % and -0.5 % strain, about 1.1 % apart.

**Literature.** The classification is disputed in experiment: STI from magneto-infrared [C-010], ARPES [C-021] and magneto-transport [C-022]; WTI or non-STI from ARPES [C-009, C-013]. Strain can move ZrTe5 across the transition [C-017]. Z2 invariants are the accepted criterion [C-002].

**Alternatives.** The WTI result may reflect the chosen lattice constants or exchange fraction. The paper does not test either (P-23).

**Standard practice.** Invariants at each side of the gap closure, and dependence on lattice parameters and functional.

**Strongest reading.** For the unstated structure used, HSE gives a WTI, and topology is sensitive to strain at the 1 % level. Which functional is right for ZrTe5 is not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b; C-010; C-021
- **Would settle it:** Z2 invariants with PBE and HSE at the experimental and relaxed structures.
- **Summary:** An HSE result is shown, but without invariants or structure, and PBE gives the opposite phase.

### C-05: V_Tez most strongly drives the transition

**Check.** Fig. 3a,c shows V_Tez2- with the largest a-axis compression (0.60 %) and as the only defect assigned STI, at one supercell size. The invariants and charged-cell treatment are not shown (P-21, P-22); the claim is read as a statement about this calculation.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Among the five defects in Fig. 3c only V_Tez2- is STI.

### C-06: Higher vacancy density drives an STI phase

**Claim (verbatim).** "We found that increasing the defect density drives ZrTe5 into an STI phase [Figure 3(d)]." (p. 5)

**Internal evidence.** Fig. 3d has three supercells. a-axis compression grows with density (0.40, 0.56, 0.59 %), though not in proportion: scaling the 3x1x1 value by density would give 0.44 % and 0.36 % for 4x1x1 and 5x1x1. The densest cell (3x1x1) matches the V_Tez2- point of Fig. 3c (0.60 % compression, gap 0.018 eV, STI), which the text places in a 3x1x1 supercell, and the ideal cell is WTI (Fig. 3b), so the two end points of the claim are shown within the model. The threshold is less secure: the boundary is drawn at -0.50 %, the lowest sampled point of the HSE curve, where the gap is still 0.010 eV, and straight-line extrapolation of the two branches of Fig. 3b puts the closure anywhere from about -0.47 % to -0.8 %. No invariants are shown for any cell, and the 4x1x1 assignment has no gap or invariant of its own.

**Literature.** Vacancy-driven compression and an STI-WTI change are reported for HfTe5 [C-016].

**Alternatives.** Doping and local defect states, not only a-axis strain, can change the gap.

**Standard practice.** Invariants computed for each defective cell; size convergence (P-21, P-22).

**Strongest reading.** In this model the densest V_Tez cell is STI and the ideal cell WTI; where between them the change happens is not located.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b,c,d
- **Would settle it:** Z2 invariants of each defective supercell and a finer strain grid near gap closure.
- **Summary:** The densest vacancy cell is STI in the model; the threshold density is not located.

### C-07: Defect density determines the topological phase of samples

**Claim (verbatim).** "variations in defect density determine the topological phases of the samples." (Abstract)

**Internal evidence.** Fig. 3 calculations only. No sample's defect density or topology is measured (P-10). The densities in Fig. 3d are 2.5 to 4.2e-4 per Å^3. With a cell volume near 800 Å^3 (DFT lattice constants 4.03 × 14.79 × 13.64 Å [C-019]) and four formula units per cell, the three densities are about 0.2, 0.25 and 0.33 vacancies per cell; the two assigned STI are the upper two. Reported values depend on the sample and probe. STM counts 5e-3 per cell for one vacancy type in the top surface chains of flux and CVT samples, 50 to 65 times below the STI densities [C-003]. X-ray refinement finds about 3-4 % vacancies on each of the Te2 and Te3 sites in CVT crystals (0.2-0.3 per cell per site, comparable to the calculated densities) and below 1 % per site in flux crystals (about 0.04-0.06 per cell) [C-004].

**Literature.** STI and WTI reports exist, and strain tunes the phase [C-017]. None ties phase to a measured defect density.

**Alternatives.** Temperature, strain from substrates or mounting, and lattice-constant differences between growth methods can change the phase.

**Standard practice.** Measured composition and topology on the same samples.

**Strongest reading.** In this HSE model, V_Tez densities of order 3e-4 Å^-3 would compress the lattice enough to approach or cross the transition. Such densities are reported in bulk for Te-deficient CVT crystals but not for flux crystals; that they determine real samples' phases is a hypothesis.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d; C-003; C-004; C-019
- **Would settle it:** measured vacancy density and a topology probe on the same crystals.
- **Summary:** A model possibility; no sample's density and topology are measured together, and reported flux-crystal densities are lower.

### C-08: Phase (ii): electron-doped STI from Zr interstitials at high density

**Claim (verbatim).** "Phase (ii), an electron-doped STI, appears when the defect density is high and interstitial Zr remains the dominant charged defect." (pp. 5-6)

**Internal evidence.** The paper's route to STI is a-axis compression. Fig. 3a gives Zr_i1+ no a-axis compression (-eps_a about -0.02 %, a slight expansion; its compression is along b), and Fig. 3c assigns the Zr_i1+ cell as WTI with a 0.024 eV gap. No calculation with Zr_i as the dominant charged defect gives STI. The claim allows a high total density made up partly of other defects (Fig. 3a shows that neutral Te_i1 and Zr_Tez compress a), so these results do not exclude it, but no mixed-defect or higher-density cell is calculated.

**Literature.** None cited.

**Alternatives.** Electron-doped STI samples could arise from Zr interstitials coexisting with many compressive defects; this is not calculated.

**Standard practice.** A density series for Zr_i, alone and mixed, like Fig. 3d (P-14).

**Strongest reading.** A hypothesis; the only Zr_i result shown points to WTI.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a,c
- **Would settle it:** topology and strain for Zr_i cells at several densities, alone and with V_Tez.
- **Summary:** No calculation gives an STI with Zr interstitials dominant; the one Zr interstitial cell is WTI.

### C-09: Unified explanation of all four phases

**Claim (verbatim).** "our results provide a unified explanation for the emergence of all four distinct phases reported in ZrTe5." (p. 5)

**Internal evidence.** The scheme combines carrier sign (from B-02) with density-set topology (from C-07). Phase (ii) is not shown (C-08); no concentrations or Fermi levels are computed for any of the four combinations.

**Literature.** Reported phases also depend on temperature and strain [C-017, C-023].

**Alternatives.** Strain, temperature-driven Lifshitz shift [C-023], impurities [C-005].

**Standard practice.** Predicted phase versus growth chemical potential, checked against samples.

**Strongest reading.** A qualitative hypothesis that two defect types could set carrier sign and density could set topology.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: pp. 5-6; Fig. 3c
- **Would settle it:** a computed phase map (carrier sign, topology) against chemical potentials and density.
- **Summary:** A qualitative scheme; no concentrations or Fermi levels are computed, and the electron-doped STI case has no supporting calculation.

### C-10: Finite defect density lowers the gap

**Check.** In Fig. 3c all five defective cells have gaps (0.018-0.057 eV) below the ideal HSE 0.058 eV; for V_Ted the difference is negligible.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** All plotted defective gaps lie below the ideal value.

### C-11: Experimental gaps are much smaller than ideal predictions

**Check.** The sentence on p. 6 follows the statement on p. 5 that "the measured bulk gap is substantially smaller than theoretical predictions". Bulk values of 18-29 meV [C-009], about 10 meV [C-011] and 15 meV [C-010] are well below the ideal HSE 58 meV and PBE 46 meV. The roughly 100 meV gap of [C-012] is for the surface monolayer, not the bulk. The paper quotes no values, which a table with temperature and probe would add.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Bulk gaps reported in opened sources are well below the calculated ideal values.

## Group C summary

- Verdicts: 5 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-04
- Registry changes made in this phase: none
