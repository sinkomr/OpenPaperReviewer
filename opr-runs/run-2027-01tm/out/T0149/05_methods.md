# Phase 5: Methods

## Topic 1: magnetic structure from powder neutron diffraction

**What the paper does.** Rietveld refinement of POWGEN data at 10 and 120 K with k = (1/3, 1/3, 0), one magnetic model shown (p. 4, Figs. 1d, S1).

**What standard practice requires.** Comparison of symmetry-allowed models and a statement of what powder data cannot fix; for single-spin-axis hexagonal cases only the angle to the unique axis is fixed [C-013].

**Assessment.** Sound for the propagation vector and for the existence of long-range order. Gap for the spin arrangement: no competing model, magnetic R factor, moment uncertainty or canting bound. A common in-plane rotation of the moments does not change the intensities of this structure, so the data do not select P-62′m′ among the rotated variants, and the paper does not say so.

**Claims affected.** B-07, B-08, B-09, B-12, and through the space group C-01 and D.

**What would close it.** A model comparison table; single-crystal neutron diffraction.

## Topic 2: magnetometry and Curie-Weiss analysis

**What the paper does.** ZFC/FC at 0.5 T on stacked crystals (H//c scaled by 1.12) and powder; Curie-Weiss fit over 300-390 K with χ0 free.

**What standard practice requires.** A justified fit range and a χ0 consistent with its origin [C-014].

**Assessment.** The two-axis anisotropy at 220 K is a clear result. Gaps: three data sets differ by up to a factor of about 1.6 at 300 K; the sample of Fig. S3 is not identified; χ0 = 2.3×10⁻³ emu/mol is large; the reason for the 1.12 factor is given only as misalignment; no M(H).

**Claims affected.** B-04, B-05, B-08, B-11.

**What would close it.** Fit to higher temperature on one weighed sample; M(H) loops.

## Topic 3: samples and composition

**What the paper does.** Powder for neutrons, Sn-flux crystals for magnetometry and transport, one crystal for SXRD (Cr6.90(10)Se8). PDF shows local vacancy order.

**What standard practice requires.** Composition of each sample type, since Cr-Se properties depend strongly on Cr content [C-003].

**Assessment.** SXRD is a sound check of one crystal. Gap: powder TN is 200 K against 220 K in crystals and the low-temperature features differ (80 against 50 K); neutron occupancies and an independent crystal composition are not given.

**Claims affected.** A-01, B-01, B-10.

**What would close it.** EDS or ICP on both; refined neutron occupancies.

## Topic 4: first-principles setup

**What the paper does.** PBE, constrained moments, stoichiometric CrSe, 12×12×8 (p. 13). Lattice and positions are said to come from room-temperature neutron diffraction of "CrSe", although the neutron data in the paper are on Cr7Se8.

**What standard practice requires.** The SOC procedure, moment size, any on-site U, and the sensitivity of band crossings to them.

**Assessment.** The plane-wave settings are stated. Gaps: SOC method not described; constrained and resulting moments not given; no U test for Cr 3d; the structure used is ambiguous; vacancies absent.

**Claims affected.** C-02, D-01 to D-09, F-02.

**What would close it.** Input files, and crossing energies against U and doping.

## Topic 5: symmetry analysis and band projections

**What the paper does.** Names P-62′m′, argues PT and τT breaking, projects Sx, Sy, Sz, argues mirror protection.

**What standard practice requires.** Unitary and antiunitary operations kept apart; eigenvalues of crossing bands; projections averaged over degenerate states [C-004], [C-005].

**Assessment.** The PT and τT argument and the choice of Mz are sound. Gaps: vertical mirrors not written as antiunitary; SOC outcome described as points although Mz survives; Sx, Sy of degenerate states plotted without saying that they are basis dependent.

**Claims affected.** D-07 to D-10; presentation of C-03.

**What would close it.** A little-group table and a gap map in kz = 0 with SOC.

## Topic 6: availability

**What the paper does.** No data or code statement; SXRD deposition code "TBD".

**What standard practice requires.** Deposited structures and accessible data for the main results.

**Assessment.** Gap.

**Claims affected.** None changes verdict for this alone.

**What would close it.** Deposit CIF and mCIF files, diffraction data and DFT inputs.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 6 |
| P-2 | Repeatable description | departs | Topic 4; A-03 |
| P-3 | Same values everywhere | departs | titles and abstracts differ; 10 K against 3 K; TN 220 and 200 K |
| P-4 | Numbers recompute | departs | B-04; D-04 and B-06 agree |
| P-5 | Figures show the text | departs | D-06, E-04 |
| P-6 | Null comparison | departs | D-06, E-02 |
| P-7 | Alternatives tested | departs | B-07, B-10 |
| P-8 | Evidence matches claim | departs | F-01 |
| P-9 | Conclusions match results | departs | D-09, F-01 |
| P-10 | Processing described | not enough detail to tell | Topics 1, 2 |
| P-11 | Uncertainties | departs | B-07, B-09 |
| P-12 | Sample numbers | not enough detail to tell | Topic 3 |
| P-13 | Calibration | not enough detail to tell | Topics 1, 2 |
| P-14 | Powder ambiguity stated | departs | B-07 |
| P-15 | Alternative magnetic models | departs | B-07 |
| P-16 | Curie-Weiss range and χ0 | departs | B-11 |
| P-17 | Eigenvalues and loop tracing | departs | D-07, D-09 |
| P-18 | Spin-space-group constraints | complies | C-03 |

## Effect on verdicts

No verdict changed.
