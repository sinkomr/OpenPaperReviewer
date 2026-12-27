# Phase 5: Methods deep-dive

## Topic 1: HPHT growth and phase identification

**What the paper does.** Sol-gel precursors (La:Ni 6:5 for n = 4, 7:6 for n = 5), multi-anvil growth at 7 GPa (also 5 GPa), 1600 °C, slow cooling, quench (Methods p. 7). Phase identity from single-crystal XRD maps, a single-crystal refinement (Table 1) and PXRD Rietveld fits of crushed crystals (Fig. 1e, 2h, SM5).

**What standard practice requires.** Full growth conditions, checks for competing phases, and a refinement report with statistics for a new structure (T-CRYSTAL-GROWTH 1, 3; T-XRD 6).

**Assessment.** Sound for growth conditions and phase identification by lattice parameters; the n = 4 and n = 5 cells differ by the expected 3.8 Å per block. Gap: no refinement statistics or CIF, and the space group is given inconsistently (P2/c in Table 1, P21/c in SM5; n = 5 "same space group" in text but P21/c vs P2/c in Table 1). The precursor-homogeneity conclusion is drawn from a comparison that also changes La:Ni.

**Claims affected.** A-05, A-08.

**What would close it.** Deposit the CIFs with refinement statistics; one sol-gel 5:4 growth.

## Topic 2: Topotactic reduction and oxygen content

**What the paper does.** CaH2 in sealed ampoules, 300 °C, 100 or 130 h, direct or vapour contact (Methods). Oxygen content from TGA (Fig. 2j; O9.605), SEM-EDX (O9.5(17)), and the c-axis trend (Fig. 2c).

**What standard practice requires.** Oxygen content measured on the samples whose properties are reported, by a method of adequate precision, with uncertainty (T-COMPOSITION-ANALYSIS 1, 5); for CaH2 reductions, an assessment of hydrogen incorporation [C-006].

**Assessment.** Gap. TGA atmosphere, mass and uncertainty are not stated; the result (9.6) is below nominal without comment; EDX oxygen is too imprecise to discriminate; the c-axis trend uses an inconsistent n = 5 value. Which batch the TGA was done on, relative to the crystals in Fig. 3-4, is not stated. No H check. The paper's own data (130 h over-reduction, 44 % non-SC volume, two Cp components) indicate that oxygen content varies between and within crystals, which no measurement here resolves. This is the single methodological issue that touches most conclusions: the composition label, the doping placement in Fig. 4f, the "fully reduced" claim and the platform claim.

**Claims affected.** B-03, B-04, B-07, C-02, G-04, G-06.

**What would close it.** TGA in a stated atmosphere with error bars on the measured batch; neutron or single-crystal oxygen occupancy; a hydrogen measurement (e.g. thermal desorption or NMR).

## Topic 3: Magnetometry and volume normalisation

**What the paper does.** MPMS3 DC ZFC/FC at 10-1000 Oe; crystals of 0.009-0.041 mg mounted with grease on quartz; field in-plane; background from over-reduced crystals subtracted; 4πM/H from mass/ρ, no demagnetisation correction (p. 4; Fig. 3a-c; SM8).

**What standard practice requires.** Stated sample volume with uncertainty, demagnetising correction with its source, known field at the sample, FC alongside ZFC (CL-SUPERCONDUCTIVITY 2; T-MAGNETOMETRY 5, 6); cuboid demagnetising factors are available in closed form [C-005].

**Assessment.** Gap. Strengths: many crystals measured across three reduction conditions, with masses listed, over-reduced controls, and both ZFC and FC. Weaknesses: N for the stated geometry is 0.17-0.39, not "minimal"; stated masses and dimensions disagree by a factor of 1.4-5.6; balance precision for ~0.01 mg is not given; Fig. 3a's magnitude seems an order of magnitude below what ~60 % shielding implies; the strong 10-50 Oe field dependence is not discussed; SM8b is at 100 Oe while SM8a is at 50 Oe. The Fig. 3 caption reuses "d,e,f" for two sets of panels and the text cites "Fig. 3d" for magnetisation.

**Claims affected.** C-03, C-04, C-05, C-08, C-10, D-10.

**What would close it.** Measured dimensions and masses per crystal with precision; demagnetisation-corrected fractions; checked units for Fig. 3a; all comparisons at one field.

## Topic 4: Specific heat and its modelling

**What the paper does.** PPMS relaxation, several crystals on Apiezon N, addenda subtracted, two-τ analysis, zero field 1.8-300 K (Methods). Normal state from one Debye plus two Einstein terms with N = 19 and an entropy-conservation constraint, fitted simultaneously over 19.5-80 K and below 4 K (SM Eq. 4-5); α-model fits with one or two gaps or two components (SM Eq. 6-8); sensitivity to fitting ranges (SM10h).

**What standard practice requires.** Sample mass and its share of the signal, addenda treatment, background determination with sensitivity tests, and an entropy check (T-SPECIFIC-HEAT 1, 2, 7, 8); model comparison by a stated criterion (T-MODEL-FITTING 1, 5).

**Assessment.** Largely sound. The entropy balance, residuals, fit-range sensitivity and the comparison with the parent compound are what a careful analysis shows, and the volume fraction is a mass-independent ratio. Gaps: sample mass and number of crystals not given (affects molar γn but not fSC); phonon-fit parameters given without uncertainties; preference for the two-component model judged by reduced χ2 between models with different numbers of parameters; no Cp in field, which would test both the superconducting origin and the two-component vs two-gap question; the parent-compound "independent check" compares compounds with different atom counts and an electronic term.

**Claims affected.** D-03, D-08 (Partially Supported); D-01, D-04 supported with Medium confidence.

**What would close it.** Cp(T) at several fields; sample mass; parameter uncertainties; an information criterion for the model comparison.

## Topic 5: Transport, contacts and resistive criteria

**What the paper does.** PPMS four-probe "van der Pauw", silver epoxy cured at 350 °C in Ar for 10 min (Methods); one paint-contacted sample mentioned in text and Fig. 4b; R(T) in 0-14 T both orientations; Hc2 from 90/50/10 % Rn after subtracting a linear normal-state fit and the base-temperature residual (SM Eq. 1).

**What standard practice requires.** Contact configuration, ohmic contacts, excitation, geometry for resistivity, zero resistance within stated resolution (T-TRANSPORT 1, 2, 6; CL-SUPERCONDUCTIVITY 1).

**Assessment.** Gap. Reduced crystals are reported only as resistance (no resistivity), contact configurations and excitation are not stated, the contact method per sample is labelled inconsistently between Fig. 4a and 4b captions, and the paint method is missing from Methods. The 350 °C epoxy cure exceeds the 300 °C reduction temperature and could alter the oxygen content near the contacts; the paper's observation that contact method changes the residual is consistent with this. For the parent phases (Fig. 1h), resistivities differ by four orders of magnitude between configurations without explanation. Strengths: Hc2 criteria and normalisation are fully described, three criteria are compared, and uncertainties (criterion spread, Tc offset between runs, misalignment) are discussed openly in the SM.

**Claims affected.** A-11, A-12, E-03, E-05.

**What would close it.** Contact layouts and geometry factors for each sample; paint vs epoxy on the same crystal; stated noise floor.

## Topic 6: Consistency of reported numbers across the paper

**What the paper does.** Quotes Tc, anomaly temperature, space groups, lattice parameters and shielding values in several places.

**What standard practice requires.** The same value wherever a quantity appears (C-CONSISTENCY 1, 2).

**Assessment.** Gap, mostly cosmetic but numerous: Tc^onset 18.7 K (abstract) vs 18 K (p. 4, 6) vs 17.2 K (p. 5); anomaly "near 90 K" (abstract, p. 7) vs "near 98 K" (p. 5); space group P2/c vs P21/c; c_red(n = 4) 32.80 Å (Fig. 2c) vs 32.752 Å (Table 1); c_ox(n = 5) = 2a rather than 2a sinβ in Fig. 2c; mass vs dimensions (C-10); shielding "−0.65" vs −0.55 to −0.63 in SM8a; "Fig. 3d" for a magnetisation panel; Discussion's "gapped insulating state with finite gamma" vs SM's "ungapped quasiparticles"; supplementary figures start at SM5. Individually small, together they lower confidence in the bookkeeping.

**Claims affected.** A-05, B-03, C-05, C-10, D-08, E-02, E-06.

**What would close it.** A consistency pass on the manuscript.

## Topic 7: Replication and sample selection

**What the paper does.** Multiple crystals per ampoule in SM8 (4-5 each, masses listed); four transport crystals; one Cp specimen of several crystals; one crystal for Hc2 anisotropy; three n = 4 growth batches.

**What standard practice requires.** Yield, best vs typical, independent preparations (T-REPRODUCIBILITY 1, 2, 5).

**Assessment.** Sound for shielding (the spread is shown, not only the best crystal) and for the existence of SC across crystals. Gaps: headline shielding is the best crystal at the lowest field; Cp, Hc2 and TGA each from one specimen without stating the batch; no statement of how long after reduction or how samples were stored, despite invoking air sensitivity.

**Claims affected.** C-04, C-06, G-05, E-05.

**What would close it.** A table of all crystals measured with batch, ampoule, mass, probe and result; storage history.

## Topic 8: Data and code availability

**What the paper does.** No data or code availability statement; the SM gives model equations and fitting choices.

**What standard practice requires.** Location and form of the data behind the main results (C-AVAILABILITY 1, 2).

**Assessment.** Gap for data; the analysis (Hc2 normalisation, Cp model, α-models) is described in enough detail to rewrite.

**Claims affected.** none directly.

**What would close it.** Deposit raw R(T), M(T), M(H), Cp(T) and diffraction data with the CIFs.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Tier-3 evidence strength | not applicable | no tier-3 claims; tiers confirmed in Phase 3 |
| P-2 | Independent lines of evidence | complies | D-09, E-01 |
| P-3 | Conclusions matched to results | departs | E-09, G-01, G-06, D-10 |
| P-4 | Values beyond established limits | complies | F-06 |
| P-5 | Control where effect absent | complies | D-06, C-09 (parent and over-reduced crystals) |
| P-6 | Alternatives tested by measurement | departs | E-08, E-09, C-02, D-03 |
| P-7 | Sample size and unit stated | not enough detail to tell | Topic 7 |
| P-8 | Analysis choices disclosed | complies | SM8, SM9 criteria, SM10h |
| P-9 | Uncertainty stated | departs | B-06, B-07, C-04, E-02 |
| P-10 | Uncertainty propagated | departs | B-07, C-04, C-10 |
| P-11 | Processing steps described | complies | C-09, SM Eq. 1-8 |
| P-12 | Robustness to processing | complies | D-07, F-02 (criteria) |
| P-13 | Same value everywhere | departs | Topic 6 |
| P-14 | Derived numbers recomputable | departs | C-10, B-03; complies for A-09, B-06, D-05, F-04 |
| P-15 | Figures show what text says | departs | C-03 (Fig. 3a), E-03 (Fig. 4b) |
| P-16 | Data and code available | departs | Topic 8 |
| P-17 | Zero resistance with residual | departs | E-03 |
| P-18 | Shielding with volume and demag | departs | C-04, C-08 |
| P-19 | Thermodynamic signature sized | complies | D-01, D-04, D-05 |
| P-20 | Tc criteria and agreement | complies | D-09, E-02 (criterion for 18.7 K unstated) |
| P-21 | Field response, Hc2 criteria | complies | F-01, F-02; no thermodynamic Hc2 |
| P-22 | Which phase superconducts | complies | E-01 |
| P-23 | Dimensions, orientation, mounting | departs | C-08, C-10 |
| P-24 | Holder and Ni background | complies | C-09 |
| P-25 | Normalisation and its uncertainty | departs | C-10, C-04 |
| P-26 | Cp sample mass | departs | D-01, Topic 4 |
| P-27 | Addenda subtraction | complies | Methods; D-01 |
| P-28 | Lattice/Schottky background | complies | D-04, D-06, D-07 (Schottky not considered, D-03) |
| P-29 | Contacts and excitation | departs | E-03, Topic 5 |
| P-30 | Geometry and resistivity | departs | A-11, A-12 |
| P-31 | Growth conditions reported | complies | A-01, Topic 1 |
| P-32 | Competing phases checked | complies | A-01, A-08 |
| P-33 | Measured vs nominal composition | departs | B-07, G-06 |
| P-34 | Homogeneity | not enough detail to tell | B-02, B-04 |
| P-35 | Single grain for anisotropy | complies | B-01, F-02 |
| P-36 | Which specimen per measurement | departs | D-09, D-10, Topic 7 |
| P-37 | Detection limit for purity | departs | A-06, B-04 |
| P-38 | Refinement quality shown | departs | A-05, Topic 1 |
| P-39 | EDX quantification | departs | B-05 |
| P-40 | Density-wave evidence | departs | E-08, E-09 |
| P-41 | Order in main phase | not enough detail to tell | E-08 |
| P-42 | Model choice and comparison | departs | D-08 |
| P-43 | Residuals shown | complies | SM10c,g |
| P-44 | Best vs typical | complies | C-04 (best quoted, spread shown in SM8) |
| P-45 | Independent preparations | complies | three growth batches, three ampoules |
| P-46 | Ageing and air exposure | departs | E-05, G-05 |
| P-47 | Comparison across conditions | departs | G-04 |
| P-48 | Hydrogen incorporation | departs | B-07, Topic 2 |

## Effect on verdicts

No verdict changed.
