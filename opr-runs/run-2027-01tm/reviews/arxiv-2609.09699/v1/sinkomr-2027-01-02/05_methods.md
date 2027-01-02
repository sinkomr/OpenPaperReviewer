# Methods deep-dive

## Topic 1: Hall transport and alignment

**What the paper does.** Three Hall geometries at 300 K, temperature series in the xy geometry, in-plane angle check (Figs. 2, 6d–f, S2).

**What standard practice requires.** For a symmetry-forbidden Hall component: a quantified bound on crystal, contact and field misalignment, tilt-angle dependence, and reversed or swapped contacts (unverified judgement, P-19, P-20). The projection of a Hall pseudovector on a tilted contact plane is elementary geometry.

**Assessment.** Gap. Loops are clear and reproducible across two temperatures, but no alignment tolerance, tilt series, crystal count, contact geometry or symmetrization procedure is given. Contacts inclined by roughly 6–17° to the kagome plane, with a field 7–10° from c, would account for the xy signal (B-02), and Fig. S2b,c show a loop in the xy contacts with in-plane field. Noise in Fig. 6d,e is comparable to the 300 K signals.

**Claims affected.** B-02, B-06, B-11, E-04, E-05, E-06.

**What would close it.** Field-tilt series about two axes on two or more re-cut and re-contacted crystals; stated alignment error; raw and antisymmetrized traces.

## Topic 2: Magnetometry and consistency with transport

**What the paper does.** M/H at 200 Oe and M(H) loops (Figs. 1e, 6a–c).

**What standard practice requires.** Consistent units and in-plane behaviour across panels.

**Assessment.** Sound for the presence and absence of loops. Gaps: the Fig. 6 axis unit (×10^-2 emu mol^-1) is inconsistent with the mμB per formula unit scale of Fig. 2c by about four orders of magnitude; χx and χy differ by about three below TN2 while the 250 K loops look alike. The absence of a c-axis moment bears directly on E-04.

**Claims affected.** A-11, E-04.

**What would close it.** Correct the axis; explain the x–y difference; a low-noise M∥c loop with an upper bound on the remanence.

## Topic 3: Diffraction and sample characterization

**What the paper does.** WDS, single-crystal XRD, powder and single-crystal neutron diffraction (Tables S1–S4, Figs. 1, 5, S3).

**What standard practice requires.** One set of lattice constants per temperature or an explained offset; composition of every sample used.

**Assessment.** The refinements are detailed and have low residuals. Gaps: 295 K lattice constants disagree with Fig. 1f (A-10); the WDS weight totals reach 106%; the composition of the powder used for total scattering is not given.

**Claims affected.** A-01, A-03, A-10.

**What would close it.** Recalibrated lattice constants; composition of each specimen.

## Topic 4: Total scattering, RMC and mPDF

**What the paper does.** Neutron RMC at 500 K, x-ray small-box fits at 200–500 K, mPDF fit at 300 K with MCMC (Figs. 4, 7, S4, S5).

**What standard practice requires.** Average-structure model compared on the same data with fit statistics; independent RMC runs; null magnetic model shown; nuisance parameters sampled (unverified judgement, P-21, P-22).

**Assessment.** The data extend to Q = 28 Å^-1 and the Bayesian sampling reports chain diagnostics. Gaps: no hexagonal or coplanar comparison; one damping length for the whole moment; conditional posteriors; RMC and small-box distances differ by a factor of about three in disproportionation.

**Claims affected.** D-01 to D-06, E-03.

**What would close it.** The comparisons listed in those claim blocks.

## Topic 5: DFT anomalous Hall conductivity

**What the paper does.** VASP/Wannier AHC for the average and a distorted, canted cell (Figs. 3a, 4f).

**What standard practice requires.** State the cell and moments; separate the effects; compare magnitude with experiment (unverified judgement, P-23).

**Assessment.** The average-structure result agrees with published work. Gaps: the distorted cell is not specified, σyz is not shown, and the computed σyx of order 100 Ω^-1 cm^-1 is not compared with the measured 12.

**Claims affected.** E-01, E-02, C-03.

**What would close it.** Structure file; canting-only and distortion-only calculations.

## Topic 6: Data and code availability

**What the paper does.** Names a Zenodo repository with a placeholder URL; SM URL also a placeholder.

**What standard practice requires.** A working identifier.

**Assessment.** Gap: no data or code can be obtained at this version.

**Claims affected.** none.

**What would close it.** Deposit with a DOI, including raw Hall traces, PDF data and the DFT structures.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data deposited | departs | Topic 6 |
| P-2 | Analysis repeatable | departs | Topics 1, 4, 5 |
| P-3 | Same samples and values | departs | A-10; Topic 3 |
| P-4 | Numbers recompute | departs | B-03 |
| P-5 | Figures readable and matching | departs | Topics 2, 5; B-07 |
| P-6 | Control for claimed effect | departs | B-02, D-01 |
| P-7 | Alternatives tested | departs | B-02 |
| P-8 | Evidence for tier 3 | departs | E-04, E-06 |
| P-9 | Independent support | not enough detail to tell | B-01, D-06 |
| P-10 | Conclusions matched | departs | E-04 to E-07 |
| P-11 | Values against previous best | departs | B-04, B-13 |
| P-12 | Processing described | departs | Topic 1 |
| P-13 | Unprocessed data shown | complies | Figs. 2b, S2 |
| P-14 | Robust to processing | not enough detail to tell | D-04 |
| P-15 | Number of samples | departs | Topic 1 |
| P-16 | Effect sizes with uncertainty | departs | Topic 1 |
| P-17 | Uncertainty propagated | departs | D-06 |
| P-18 | Calibration and alignment | departs | A-01, A-10 |
| P-19 | Misalignment quantified | departs | B-02 |
| P-20 | Reciprocity and antisymmetrization | not enough detail to tell | Topic 1 |
| P-21 | Average-model comparison | departs | D-01, D-02 |
| P-22 | Joint mPDF fit and null | departs | D-04 to D-06 |
| P-23 | DFT cell and magnitude | departs | E-01 |

## Effect on verdicts

No verdict changed.
