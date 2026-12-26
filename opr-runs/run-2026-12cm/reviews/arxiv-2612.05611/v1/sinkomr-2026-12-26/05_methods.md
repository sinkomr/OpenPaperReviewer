# Phase 5: Methods deep-dive

## Topic 1: Samples and structure

**What the paper does.** One polycrystalline specimen of each compound by solid-state reaction; pXRD with Sm2O3 fractions of 1 and 2.5 % (pp. 2-3).

**What standard practice requires.** A stated refinement model; composition check is good to have.

**Assessment.** Sound for phase identification. Gap: Le Bail and Rietveld both named; Z printed as 3; no composition analysis.

**Claims affected.** A-02, A-03, A-04.

**What would close it.** State the refinement used for the fractions; EDS or ICP.

## Topic 2: Magnetometry and Curie temperatures

**What the paper does.** ZFC/FC at 0.1 and 1 T, loops to 5 T, Arrott isotherms to 2 T.

**What standard practice requires.** A zero-field criterion such as the Arrott construction [C-001] and consistency between temperature sweeps and isotherms.

**Assessment.** Sound in using several probes. Gap: for SmRh2 the 1 T M(T) curve and the isotherms differ by about 1 K (B-03); no uncertainty on TC; loop protocol not stated. For SmIr2 the two agree within a few per cent.

**Claims affected.** B-01, B-02, B-03, B-07.

**What would close it.** Slow-sweep M(T) on the same specimen; TC with uncertainties.

## Topic 3: Susceptibility fitting

**What the paper does.** Two-multiplet form with Delta fixed at 1495 K, and a conventional chi0 + Curie-Weiss form.

**What standard practice requires.** Stated fit range; free-ion comparisons using the same definition as the fitted coefficient; crystal-field effects considered [C-002].

**Assessment.** Fits are good to the eye; two forms agree on theta near TC. Gap: no fit range; wrong 7/2 free-ion value and no degeneracy factor; excited term carries only 4-8 % of chi at 300 K; Curie constant differs between text and Fig. S1.

**Claims affected.** C-01 to C-05.

**What would close it.** Fit-range study and a crystal-field fit.

## Topic 4: Heat capacity

**What the paper does.** Relaxation and large-pulse measurements; Debye plus gamma T background; S_mag.

**What standard practice requires.** A non-magnetic analogue or a background that keeps C_mag non-negative (unverified judgement).

**Assessment.** The anomalies are clear. Gap: S_mag falls with temperature; gamma undetermined; low-T upturn not fitted; one field per compound.

**Claims affected.** D-04 to D-08.

**What would close it.** La analogue; Cp to lower T in several fields.

## Topic 5: Photoemission and DFT+U

**What the paper does.** Mg K-alpha valence band at room temperature; WIEN2k PBE+U with SOC, U and J scanned.

**What standard practice requires.** Stated surface preparation, background treatment, matrix-element weighting, computational settings, and a parameter criterion (unverified judgement).

**Assessment.** The U, J scan is tabulated in full, which is a strength. Gap: no k-mesh, cutoff, sphere radii or magnetization direction; XPS specimen state unstated; promised carbon-tape spectra absent; agreement with experiment overstated in the abstract.

**Claims affected.** E-01 to E-08.

**What would close it.** Full settings, clean-surface or bulk-sensitive spectra, cross-section weighting.

## Topic 6: Availability

**What the paper does.** Data "from the authors upon reasonable request"; no code or input files.

**What standard practice requires.** Deposited data and calculation inputs.

**Assessment.** Gap. The vector figures allow points to be recovered, which is how B-03 was checked.

**Claims affected.** None.

**What would close it.** A data repository.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 6 |
| P-2 | Uncertainties on headline values | departs | B-02, C-03, D-07 |
| P-3 | Impurity and background controls | departs | D-05, D-06; Topic 5 |
| P-4 | Fitting and processing described | departs | Topic 3; B-07 |
| P-5 | Conclusions matched to results | departs | A-01, E-01, E-04 |
| P-6 | Consistency of values | departs | A-03, A-04, C-03, B-03 |
| P-7 | Number of specimens | not enough detail to tell | Topic 1 |
| P-8 | TC criterion and M(T)-M(H) agreement | departs | B-02, B-03 |
| P-9 | Sm moment analysis | departs | C-02, C-04 |
| P-10 | Magnetic entropy background | departs | D-08 |
| P-11 | XPS surface and background | not enough detail to tell | E-02 |
| P-12 | Independent DFT+U parameter criterion | departs | E-01, E-02 |

## Effect on verdicts

No verdict changed.
