# Phase 5: Methods deep-dive

## Topic 1: Samples and measurement

**What the paper does.** Three devices from one Bridgman material (200 nm flake, 3.2 um and 70 um crystals), Hall geometry, field symmetrization, current density at most 10 uA/mm (p.2).

**What standard practice requires.** Several devices per condition and characterization of carriers independent of the fit (unverified judgement).

**Assessment.** Sound: measurement in both field signs with symmetrization, low current density, and a thickness range of more than two orders of magnitude. Gap: one device per thickness; no gating, tilt or oscillation data. rho_xx of the 70 um crystal is about 0.34 kOhm in Fig. S5d and 0.58 kOhm in Fig. 1c, unexplained.

**Claims affected.** B-09, B-10, C-01, E-02.

**What would close it.** Gate or tilted-field series; explain the resistivity difference.

## Topic 2: Multi-carrier fitting

**What the paper does.** Least squares on rho_xx and rho_xy/B in three field windows (pp.2-4).

**What standard practice requires.** Stated objective function, uncertainties, correlations and comparison of models on equal terms (unverified judgement; P-8).

**Assessment.** Sound: fitting over several windows and showing the misfit is informative, and the red and blue curves are reproducible from the plotted parameters. Gap: Eq. (2) is misprinted and B_r not given; no uncertainties; the three-carrier alternative is dismissed without a shown fit, and refits here contradict that dismissal (C-06). The 2.5-5 T parameters of Fig. 3 do not reproduce the corresponding curve of Fig. 2 (B-05).

**Claims affected.** B-03, B-05, C-04, C-06, D-01, E-01.

**What would close it.** Release raw data and code; report covariance; fit a mobility spectrum.

## Topic 3: The Zeeman and anomalous Hall model

**What the paper does.** Takes sigma_xx and sigma_xy from Chiba et al. [C-003], applies the Zeeman variation to one carrier's mobility, adds a Lorentz factor (p.4, App. C).

**What standard practice requires.** Use within the stated conditions and a check of fitted material constants against independent values.

**Assessment.** Sound: the algebraic substitution is consistent with Chiba Eqs. (25) and (27). Gaps: sign of sigma_xy differs between Eq. (4) and Eq. (S3); xi = alpha/sqrt(1+alpha^2 B^2) as printed in App. C is not dimensionless (it should carry B in the numerator); the Hamiltonian on p.4 is misprinted; one cone only is counted; the required g is well above any value cited for related compounds [C-004, C-005].

**Claims affected.** D-02, D-03, D-04, D-09.

**What would close it.** Derivation for an applied field including orbital motion, and an independent g.

## Topic 4: Consistency between figures, text and appendices

**What the paper does.** Reports parameters in Figs. 3, 4, S6, S7 and in the text.

**What standard practice requires.** One set of numbers per model and sample.

**Assessment.** Gap: Fig. 4c,d against Fig. S7a,b; Fig. 3 blue series against Fig. 2 green curve; "20,000 below 50 K" against Fig. 3b; alpha range against Fig. 4d; "400 Ohm/T" against Fig. 2f; colour names in the text against the Fig. 2 legend; appendix numbering S5-S8 against citations S1-S4; "Fig. 1c" for Fig. 3c.

**Claims affected.** B-01, B-05, B-06, D-05, D-07.

**What would close it.** Regenerate all figures from one analysis script.

## Topic 5: Carrier counting and quantum oscillations

**What the paper does.** Identifies the groups as Dirac and quantum-well states (pp.3-4); relates high-field mobility to oscillation onset (p.5).

**What standard practice requires.** Densities checked against band structure or oscillations [C-001]; quantum and transport lifetimes kept distinct.

**Assessment.** Gap: the large low-mobility density is hard to place in Dirac states (C-01); no oscillation data; the two lifetimes are equated (E-04).

**Claims affected.** C-01, C-03, C-04, E-04.

**What would close it.** Oscillations at higher field on the same devices.

## Topic 6: Availability

**What the paper does.** No data or code statement. Appendices are included in the PDF.

**What standard practice requires.** Access to raw rho_xx(B), rho_xy(B) for a fit-based claim.

**Assessment.** Gap: the reanalysis here had to digitize figures.

**Claims affected.** C-06, D-01.

**What would close it.** Deposit the raw curves and fit code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | Topic 6 |
| P-2 | Uncertainties on fit parameters | departs | Topic 2; B-04 |
| P-3 | Controls against alternatives | departs | E-02, C-02 |
| P-4 | Processing and weighting stated | departs | B-03, Topic 2 |
| P-5 | Evidence proportional to claims | departs | E-01, D-01 |
| P-6 | Internal consistency of values | departs | Topic 4 |
| P-7 | Replication and scatter | departs | Topic 1 |
| P-8 | Uniqueness of multi-carrier fit | departs | C-06, D-06 |
| P-9 | Oscillations and lifetime distinction | departs | E-04 |
| P-10 | Densities against Dirac cone | departs | C-01, C-04 |
| P-11 | Required g-factor | departs | D-03, D-04 |
| P-12 | Borrowed formulas within conditions | departs | Topic 3; D-02 |

## Effect on verdicts

No verdict changed in this phase. Phase 7 changes are logged in 07_verification.md.
