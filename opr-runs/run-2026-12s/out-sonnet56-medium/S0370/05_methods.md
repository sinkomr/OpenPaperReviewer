# Methods deep-dive

## Topic 1: Structure and composition

**What the paper does.** PXRD with Rietveld refinement, simulated B2 patterns, one EDX spectrum (Sec. III A, Fig. 1).

**What standard practice requires.** Refined occupancies and fit statistics; composition from several points (reviewer judgement).

**Assessment.** Gap. Simulating patterns for trial disorder levels is a sound step; occupancies, R factors and a superlattice detection limit are missing, and EDX shows a Mn excess and Fe deficit.

**Claims affected.** A-03, A-04, A-05, A-07, F-02.

**What would close it.** Occupancy refinement (ideally neutron), multi-point EDX or ICP.

## Topic 2: DFT and exchange mapping

**What the paper does.** PBE, 600 eV, 16^3 k-mesh, TB2J J_ij, 16-atom swap supercells (Sec. II, SI Sec. 2).

**What standard practice requires.** TB2J couplings from Wannier or LCAO Hamiltonians [C-005]; equivalent pairs should agree and random disorder is usually sampled (reviewer judgement).

**Assessment.** Gap. Total energies of three orderings and DOS for several swaps are sound. J spread at fixed distance in the ordered cell, unstated Wannier setup, one configuration per disorder level and no use of J for T_C or spin dynamics are gaps.

**Claims affected.** B-05, B-06, B-07, B-09.

**What would close it.** Shell-resolved J tables, Monte Carlo, several disorder configurations.

## Topic 3: dc magnetometry, units and consistency

**What the paper does.** M(T) at 0.1 and 1 T, M(H) at 2-200 K, Arrott plot (Figs. 4, 7).

**What standard practice requires.** Consistent units and one value per quantity across plots (reviewer judgement).

**Assessment.** Gap. The data span the needed range and fields. M(H) axis (emu/g) disagrees with chi(T) and Table I by about 53x; M(1 T) from chi exceeds the quoted 5 T value; an offset in Fig. 4(c) is unstated; T_C differs between methods (161 against about 180 K).

**Claims affected.** C-04, C-05, E-02, E-04, E-06.

**What would close it.** Replot from raw data with mass stated.

## Topic 4: ac susceptibility and dynamic fits

**What the paper does.** Six frequencies over 97-6771 Hz, power-law and Vogel-Fulcher fits (Sec. III D, Fig. 5).

**What standard practice requires.** Vogel-Fulcher form tau = tau0 exp(E/kB(T-T0)) [C-004]; report Tg or T0 determination and sensitivity [C-003].

**Assessment.** Gap, decisive. Reporting chi' and chi'' at several frequencies and testing Arrhenius are sound. The Vogel-Fulcher plot uses the wrong abscissa, the power law uses a Tg other than stated, tau is defined two ways, chi' has no peak.

**Claims affected.** D-02, D-04, D-05, D-06, D-07, D-09.

**What would close it.** Refit with stated nu0 and Tg, wider frequency range.

## Topic 5: Relaxation

**What the paper does.** M(t) at 10 and 40 K, stretched exponential (Fig. 6).

**What standard practice requires.** A stated protocol matching the data, for example ZFC M(t) rising after a field step [C-001]; wait-time dependence (reviewer judgement).

**Assessment.** Gap. Fits follow the data; direction and magnitude of M conflict with the protocol.

**Claims affected.** D-10, D-11.

**What would close it.** Raw M(t), protocol, several wait times.

## Topic 6: Heat capacity

**What the paper does.** Zero-field Cp with a Debye fit (Fig. 4(d), SI Sec. 3).

**What standard practice requires.** A fit whose parameters reproduce the curve; magnetic entropy from a lattice reference (textbook Debye law; unverified judgement).

**Assessment.** Gap. The data cover 2-300 K; the quoted Theta_D cannot give the plotted curve, and no magnetic part is extracted.

**Claims affected.** C-10, C-11, C-12.

**What would close it.** Full fit function, low-T plot, in-field Cp.

## Topic 7: Availability, uncertainty and replication

**What the paper does.** No data or code statement; one specimen; uncertainties on fit parameters only.

**What standard practice requires.** Deposited data or a statement; stated replication (reviewer judgement).

**Assessment.** Gap.

**Claims affected.** F-06.

**What would close it.** Deposit raw magnetometry and input files.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 7 |
| P-2 | Uncertainties on headline values | departs | C-05, C-08; Topic 7 |
| P-3 | Units and calibration | departs | E-02; Topic 3 |
| P-4 | Alternatives tested by measurement | departs | C-03, D-02, D-09 |
| P-5 | Processing choices described | departs | D-04, C-07 |
| P-6 | Independent lines of evidence | departs | C-05, F-06 |
| P-7 | Conclusions match results | departs | E-04, F-03 |
| P-8 | One value per quantity | departs | C-05, C-12, E-02 |
| P-9 | Recomputable numbers | departs | D-07, C-11; Topic 4 |
| P-10 | Figures match text | departs | D-05, B-06 |
| P-11 | Replication stated | departs | Topic 7 |
| P-12 | XRD occupancies and detection limit | departs | A-04; Topic 1 |
| P-13 | Symmetry-consistent, documented J | departs | B-05; Topic 2 |
| P-14 | Dynamic fits and sensitivity | departs | D-04, D-05; Topic 4 |
| P-15 | Relaxation protocol | departs | D-10; Topic 5 |
| P-16 | Cp fit consistency | departs | C-11; Topic 6 |

## Effect on verdicts

No verdict changed in Phase 5. Phase 7 changes are logged in 07_verification.md.
