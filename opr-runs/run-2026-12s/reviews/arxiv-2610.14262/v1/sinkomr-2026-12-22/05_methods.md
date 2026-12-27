# Phase 5: Methods deep-dive

## Topic 1: EPR intensities and spin counting
**What the paper does.** X band, 0.05-31.6 mW, DPPH reference, double-integrated low-field Cr line and Mn sextet (Sec. V.d, Fig. 7, Table S4).
**What standard practice requires.** Absolute spins per gram against a standard, with filling and saturation checked, and the hidden fraction of S = 3/2 powder intensity estimated (unverified judgement).
**Assessment.** Measuring several powers is sound. Gap: only arbitrary units; Cr intensity rises 1.47x for 8x Cr; a Mn sextet is visible in the Mn-free 0.32 %Cr sample (Fig. 7a) and is not discussed, although Fig. 7c plots zero there.
**Claims affected.** D-01, D-07, E-01, E-02, E-11.
**What would close it.** Tabulated spins per gram for both ions, including Mn-free blanks.

## Topic 2: Dopant contents and concentration basis
**What the paper does.** Nominal contents; Cr of Al sites, Mn of Zn sites (Sec. V.A). EDS does not resolve them (Table S2).
**What standard practice requires.** Elemental analysis at these levels, for example ICP (unverified judgement).
**Assessment.** Gap. The text of Sec. III counts Mn and Cr on a common basis, which the methods statement contradicts.
**Claims affected.** E-12, E-02, E-03, A-06.
**What would close it.** Measured contents and one stated basis.

## Topic 3: Luminescence intensities
**What the paper does.** Integrated emission of equal-mass powders (Sec. V.e); arbitrary units.
**What standard practice requires.** Replicates or quantum yield; stated integration windows; lifetimes for transfer questions.
**Assessment.** Equal masses and two excitation types are good practice. Gap: no replicate statistics while Fig. S3 reports up to sevenfold repeat variation; the 380/450 nm instrument and integration windows are not described (the methods name a 365 nm LED); no decay measurements.
**Claims affected.** B-01, B-02, B-07, C-05, C-06.
**What would close it.** Quantum yields, decays, replicate batches.

## Topic 4: PLE decomposition and crystal-field parameters
**What the paper does.** Gaussian decomposition (Figs. S7, S8), Eqs. S1-S5.
**Assessment.** The fits shown follow the data. Gap: two B values do not follow from the tabulated energies, the 0 %Mn rows of both series are identical, no fit uncertainties, and the Fig. 6c legend does not match Fig. 6a.
**Claims affected.** C-01, C-02, C-03, C-04.
**What would close it.** Corrected table with uncertainties.

## Topic 5: Statistics
**What the paper does.** Spearman correlations with permutation p-values, multiplicity corrections, PCA, pattern test (Sec. V.g).
**Assessment.** Reporting the corrections and calling unadjusted values descriptive is sound. Gap: the model-level test partly averages correlations between two measures of one ion; correlations across single powders cannot replace replication.
**Claims affected.** F-01, F-02.
**What would close it.** A test on predictions unique to association.

## Topic 6: Availability
**What the paper does.** No data or code statement.
**Assessment.** Gap: integrated values behind Figs. 5 and 7c are not tabulated.
**Claims affected.** D-06 and all intensity claims.
**What would close it.** A deposited data set.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data availability | departs | Topic 6 |
| P-2 | uncertainties propagated | departs | Topics 1, 3, 4; E-03 |
| P-3 | instrument description, calibration | departs | Topic 3 |
| P-4 | controls | not enough detail to tell | B-06, B-07 |
| P-5 | alternatives excluded | departs | E-01, C-05, E-08 |
| P-6 | processing described | departs | Topic 3; B-09 |
| P-7 | evidence proportional | departs | E-01, C-06, E-08 |
| P-8 | conclusions match results | departs | E-08, F-03, F-05 |
| P-9 | consistent samples and values | departs | B-05, C-01, E-09, E-12 |
| P-10 | recomputable numbers | departs | C-02, E-02, E-12, D-06 |
| P-11 | figures match text | departs | B-12, C-04, B-09 |
| P-12 | replication and scatter | departs | B-01, B-07 |
| P-13 | EPR spin counting | departs | Topic 1 |
| P-14 | pair silencing | departs | D-07 |
| P-15 | lifetimes and yields | departs | C-05 |
| P-16 | constant Kd | departs | E-02 |
| P-17 | dopant contents verified | departs | Topic 2 |

## Effect on verdicts
No verdict changed.
