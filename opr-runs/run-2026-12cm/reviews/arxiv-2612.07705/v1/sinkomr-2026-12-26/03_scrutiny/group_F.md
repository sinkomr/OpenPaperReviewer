# Phase 3: Group F, defect calculations

### F-01: Low formation energies

**Claim (verbatim).** "defects such as Ni interstitials and Ni vacancies have relatively low formation energies, suggesting their favorable formation in single crystals" (Abstract; Sec. 3.3; Fig. 4)

**Internal evidence.** Fig. 4 shows the ordering clearly. Chemical potentials are elemental solids, one choice among those for Bi-flux growth. At 0.7 eV, exp(−E/kT) is 2×10⁻⁴ (923 K) to 4×10⁻³ (1423 K), so "favorable" means relative to other defects.

**Literature.** Consistent with the DyNiSb value of 0.62 eV [C-005], with interstitial-Ni results in other half-Heuslers [C-012] and with measured Ni-site deficiency in polycrystalline HoNiSb [C-017].

**Alternatives.** Other chemical-potential limits would shift the values.

**Standard practice.** Charge states and competing phases are not needed for a metallic host at this level of claim (P-28).

**Strongest reading.** Ni-site defects are the cheapest point defects in this model.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; C-005; C-012; C-017
- **Summary:** V_Ni (≈0.7 eV) and I_Ni (≈1.1 eV) are far below the other defects (≥2.9 eV).

### F-02: Antisites unlikely

**Claim (verbatim).** "a high concentration of antisite defects in HoNiSb is unlikely because the formation energies of these defects are relatively large" (Sec. 3.3, p. 12)

**Check.** Fig. 4: every antisite is at or above about 3 eV, against about 1 eV for Ni defects. Equilibrium estimate only.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4
- **Summary:** All antisites are at or above about 3 eV.

### F-03: Ideal semiconductor

**Claim (verbatim).** "the calculated band structure suggests semiconducting character of HoNiSb" (Sec. 3.3, p. 14; Fig. 5a)

**Check.** Fig. 5a,d show a gap near 0.23 eV; an independent GGA+U study gives 0.26 and 0.37 eV for the two spin channels of HoNiSb [C-018]. Ref. [50] treats Y and Lu analogues [C-013].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5a,d; C-013; C-018
- **Summary:** The ideal cell has a gap of about 0.23 eV, in line with other calculations.

### F-04: Vacancy gives metal

**Claim (verbatim).** "The presence of VNi in HoNiSb leads to clearly metallic character of this compound, as illustrated in Fig 5 (b). As expected, this effect is further enhanced in the presence of interstitial Ni ions" (Sec. 3.3, p. 14; Fig. 5b,c)

**Internal evidence.** Sec. 2: band structures "were obtained for conventional unit cells", which hold four formula units. One V_Ni is Ho4Ni3Sb4 (25% vacancies), one I_Ni is Ho4Ni5Sb4. EDS puts Ni/Ho at 0.98 (text) or 0.95 (Fig. 1b), a few percent from stoichiometry at most. The 96-atom supercells used for energies could hold one defect in 32 Ni sites (about 3%); their band structures are not shown.

**Literature.** The DyNiSb study used the same cells [C-005].

**Alternatives.** At dilute levels the defect states may form an impurity band, pin the Fermi level or localise; metallicity does not follow automatically.

**Standard practice.** Compute the DOS for the 96-atom cells, or scan concentration (P-28).

**Strongest reading.** At 25% Ni vacancy or excess the calculated compound is metallic.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. 2, p. 4; Fig. 5
- **Would settle it:** DOS at the Fermi level for 1/32 vacancy and interstitial supercells.
- **Summary:** Shown only for one defect per conventional cell, that is 25% Ni vacancies or excess.

### F-05: Defects modify properties

**Claim (verbatim).** "These point defects substantially modify the electronic structure, thereby affecting the physical properties of the material." (Abstract; Sec. 3.3; Sec. 4)

**Internal evidence.** Fig. 5 shows large changes at 25% defects. No measurement of defect content exists beyond EDS (Ni/Ho 0.95-0.98), and no property is compared across samples with different defect content.

**Literature.** Ni-site vacancies of up to 20% were refined in polycrystalline (Er,Ho)NiSb [C-017], and HoNiSb there had 92% Ni occupancy.

**Alternatives.** The metallic ρ could also come from extrinsic metallic phases (A-04, D-01) or a small impurity band.

**Standard practice.** Refine the Ni occupancy or compare crystals with different ρ (P-9).

**Strongest reading.** In the model, Ni-site defects at high concentration change the electronic structure; it is plausible, not shown, that dilute ones account for the measured metallicity.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 2, p. 4; Fig. 1b; Fig. 5; C-017
- **Would settle it:** Ni occupancy of the measured crystals from single-crystal XRD, and DFT at that concentration.
- **Summary:** The electronic effect is computed at 25% defects and the link to the measured crystals rests on no defect measurement.

### F-06: Pockets explain four-fold

**Claim (verbatim).** "The relatively small and numerous hole-like and electron like FS pockets found in these systems may account for the four-fold symmetry of the FS and the magnetic field-driven change in its topology." (Sec. 3.3, p. 14)

**Internal evidence.** No Fermi-surface plot or calculation in field is given; Ho 4f are core states, so exchange splitting is absent.

**Literature.** None cited.

**Alternatives.** Cubic anisotropy arises for any Fermi surface in a cubic crystal; defect cells at 25% need not represent the sample.

**Standard practice.** Fermi surfaces and a field or exchange-split calculation (P-27).

**Strongest reading.** The defective cells have pockets; nothing links them to the angular data.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. 2, p. 4; Sec. 3.3, p. 14
- **Would settle it:** Show the Fermi surfaces and compute conductivity anisotropy, with exchange splitting.
- **Summary:** No Fermi surface is shown, the calculation has no field, and cubic symmetry needs no special pockets.

### F-07: RENiSb weak metallicity

**Claim (verbatim).** "The weak metallic character observed experimentally in single-crystalline RENiSb may likewise be explained by high concentrations of VNi and INi ." (Sec. 3.3, p. 12)

**Internal evidence.** No defect concentration is measured; EDS gives Ni/Ho of 0.95-0.98.

**Literature.** Ref. [39] discusses interstitial defects narrowing gaps in Ni and Co half-Heuslers [C-012].

**Alternatives.** Impurity bands, extrinsic phases, or compensated dilute defects.

**Standard practice.** Quantify defects (P-9).

**Strongest reading.** A tentative and reasonable hypothesis.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b; Sec. 3.3; C-012
- **Would settle it:** Site occupancies on several RENiSb crystals against their resistivity.
- **Summary:** High defect concentrations are not measured; EDS is close to stoichiometry.

## Group F summary

- Verdicts: 3 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Registry changes made in this phase: none
