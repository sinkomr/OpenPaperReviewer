# Group F: MnBi2Te4/Bi2Te3

### F-01: 150 meV gap in MBT/BT

**Check.** Fig. S18 fits a conduction-side peak near -0.31 eV and a weak valence-side peak near -0.46 eV on a sloping background, 152 meV apart, at different momenta as a hybridization gap allows. The valence peak is a small shoulder, so the value carries more uncertainty than the 1 meV of F-02.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fitted peaks in Fig. S18 are 152 meV apart.

### F-02: Gap error bars of about 1 meV

**Check.** No method for the error is given. In Fig. S18 the MBT/BT valence peak is a weak shoulder some tens of meV wide, and 18 meV is taken from two strongly overlapping Gaussians; background and model choice would move these by more than 1 meV. The STS and STEM values carry far larger errors. The conclusions do not turn on this precision.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4g caption; paper: SI Fig. S18
- **Would settle it:** Uncertainty from repeated spectra and from varying background and fit window.
- **Summary:** No derivation of 1 meV is given and the fitted peaks are broad.

### F-03: Charge transfer and coupling as the gap mechanism

**Check.** Ref. 35 [C-009] computes electron transfer from the MBT to the BT layer and interfacial hybridization in this bilayer. The mechanism is imported from theory rather than measured. The same source gives an inverted gap near 75 meV for its ferromagnetic case, half the measured separation; the paper does not discuss this.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-009
- **Summary:** Follows the cited calculation, which finds interfacial charge transfer and hybridization.

### F-04: Gap persists above and below T_c

**Claim (verbatim).** "This gap persists at temperatures both below and above the ferromagnetic critical temperature of ~20 K" (p. 11)

**Internal evidence.** ARPES was at 13 K 'unless otherwise stated' (Methods), which is below the quoted T_c. The only temperature series is Fig. S21, on MBT/(BT)5, about a Dirac-point feature, not the MBT/BT gap. RMCD (Fig. S20) gives 15-20 K for MBT/(BT)3, ex situ after 5 minutes in air. Neither the text nor the SI shows the 150 meV gap at a second temperature.

The authors' best reply is Note 4: temperature-dependent ARPES on MBT/(BT)5 shows no change across T_c and the authors report no magnetically induced gap in MBT/(BT)n. That series follows a Dirac-point feature of a thick film; for n = 1-3 their own calculation (Fig. S24) gives a ferromagnetic gap of about 0.1 eV, comparable to the 150 meV, so the n = 1 case still needs its own spectrum above T_c.

**Literature.** On MBT on 6 QL BT, an exchange gap of 35 meV opens below T_c and closes above it [C-010], so temperature dependence in this family is measurable and relevant; SI Note 4 disputes a magnetic-gap result of that study and attributes such features to misalignment.

**Alternatives.** The gap at 13 K could include a magnetic contribution in the ordered state; without a spectrum above T_c this is not excluded by measurement. It is likely small compared with 150 meV, which is why the severity is not higher.

**Standard practice.** Data at both temperatures (P-15). Needed, because the topological argument is made for the paramagnetic phase.

**Strongest reading.** The 150 meV separation is observed at 13 K.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: SI Figs. S20, S21; paper: Methods, ARPES
- **Would settle it:** ARPES of the MBT/BT gap at, say, 10 K and 40 K, and T_c measured on the MBT/BT sample itself.
- **Summary:** No spectrum of the MBT/BT gap above T_c is shown anywhere.

### F-05: Dichroism shows MBT/BT is an inverted 2D TI

**Claim (verbatim).** "The photon energy dependent ARPES dichroism (Figure 4i) agrees with our first-principles calculation of the orbital characters (Figure 4h), elucidating that the MBT/BT bilayer heterostructure in the paramagnetic (PM) phase has an inverted bandgap" (p. 11)

**Internal evidence.** Fig. 4i combines 6 eV and 21.2 eV. For 2 QL BT, Note 1 says 21.2 eV intensity near Γ 'does not reflect intrinsic orbital characters' because of final-state effects. No argument is given that the same energy is free of them in MBT/BT, whose 40.8 eV signal is also dominated by final states (Fig. S17) and whose 6 eV intensity near the gap is weak (S17 caption). The 6 eV cross sections are outside the tabulated range (C-02). Spectra were taken at 13 K, while the calculation is paramagnetic. The map in Fig. 4i is faint in the gap region.

**Literature.** A calculation of the ferromagnetic bilayer finds a time-reversal-broken quantum spin Hall state with inverted gap [C-009]; that is theory, and supports the plausibility of inversion, not its observation.

**Alternatives.** Matrix-element and final-state differences between the two energies; magnetic order at 13 K. Neither is excluded.

**Standard practice.** As for C-02 (P-20). Needed.

**Strongest reading.** The measured contrast does not conflict with an inverted orbital texture calculated for the paramagnetic bilayer.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: SI Note 1; paper: SI Figs. S10, S17; paper: Methods
- **Would settle it:** Matrix-element calculations, or more photon energies, above T_c; and a computed Z2 invariant for the paramagnetic slab.
- **Summary:** The 6/21.2 eV contrast is not shown to measure orbital character, and data are at 13 K.

### F-06: MBT/BT validated as a robust 2D TI

**Claim (verbatim).** "Thickness- and photon-energy-dependent photoemission further validates MnBi2Te4/Bi2Te3 as a robust 2D topological insulator." (Abstract)

**Internal evidence.** The thickness series (Fig. 4g) shows the separation falling from 152 to 42 and 18 meV as BT layers are added, which is good evidence that it is a top-bottom hybridization gap. A hybridization gap can be trivial or inverted; the sign comes from the calculation and the dichroism (F-05). No edge states are measured (Fig. S25 is a calculation). 'Robust' has no temperature, field or air-exposure test, and Note 3 says the MBT layer 'is susceptible to oxidation' during the 5-minute air exposure of the RMCD sample, 'potentially affecting its magnetic characteristics' (ferromagnetism was still seen).

**Literature.** Theory for this bilayer predicts a quantum spin Hall state [C-009].

**Alternatives.** A trivial hybridization gap of the same size. Only theory distinguishes it.

**Standard practice.** A 2D TI demonstration normally includes edge evidence or a measured inversion (P-12). Needed for 'validates'.

**Strongest reading.** MBT/BT shows a thickness-dependent hybridization gap of about 150 meV in the region where calculations predict an inverted, quantum spin Hall gap.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; paper: SI Note 3; paper: SI Fig. S25
- **Would settle it:** Edge spectroscopy or transport on MBT/BT, gap against temperature and air exposure.
- **Summary:** A hybridization gap matching theory is shown; topology and robustness are not tested.

## Group F summary

- Verdicts: 2 Supported, 1 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-01
- Registry changes made in this phase: none
