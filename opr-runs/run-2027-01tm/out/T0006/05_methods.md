# Phase 5: Methods deep-dive

## Topic 1: Samples

**What the paper does.** One polycrystalline batch made by arc melting with 5 % Sb excess and weight loss below 0.1 % (p. 2); XRD refinement with about 2.2 % Nd5Sb3 (Fig. S1). Number of specimens, their dimensions, and whether one piece served for magnetization and transport are not stated.

**What standard practice requires.** Identify the specimens used for each measurement and give their dimensions (logic; no outside source used).

**Assessment.** Gap. The refinement is sound practice and the lattice parameter carries an uncertainty. The secondary phase is in a caption only, and specimen identity and shape are missing, which matters for the Hall decomposition (Topic 3).

**Claims affected.** A-01, G-07, G-09.

**What would close it.** A specimen table with shapes, dimensions and field orientation.

## Topic 2: Magnetometry, susceptibility and heat capacity

**What the paper does.** VSM magnetization, ac susceptibility at 97-9717 Hz and relaxation heat capacity (p. 2; Figs. 2, S2, S3). No uncertainties; no non-magnetic reference for the lattice heat capacity.

**What standard practice requires.** Several independent probes of a transition; a lattice reference for entropy (unverified judgement).

**Assessment.** Sound for the existence of TC: three probes agree and the Cp peak shifts with field. Gap for the quantities derived from them: the effective moment, magnetic entropy and density of states do not follow cleanly from the plotted data, and no probe determines moment directions.

**Claims affected.** A-02 to A-10.

**What would close it.** Fit ranges and uncertainties; neutron powder diffraction; a non-magnetic analogue.

## Topic 3: Hall processing and demagnetization

**What the paper does.** Symmetrized ρxy; R0 and ρA from a linear fit above 4 T; topological term = ρxy - R0H - RS M with RS = SH ρxx^2, M from a separate VSM measurement (pp. 5-7; Figs. 4, 6). No demagnetization correction, shapes or orientation are stated.

**What standard practice requires.** Bring M and ρxy to the same internal field before subtracting. Both comparison studies the paper cites state such a correction [C-001] [C-002].

**Assessment.** Gap, and the most consequential one. Reviewer calculation on values digitized from Fig. 6a (50 K): shifting the M-based curve to H - ΔN µ0M with ΔN = 0.41 reproduces ρxy from 0.05 to 1 T with r.m.s. 0.2 and maximum 0.4 µΩ cm, against a residual of up to 3.9. ΔN is one fitted number and was not measured; digitization error near the steep region is of order 0.5 µΩ cm. The test shows that the residual can arise this way, not that it must.

**Claims affected.** G-09, G-10, G-11, D-06, F-01.

**What would close it.** M measured on the Hall bar with the same field direction, or both quantities corrected to internal field; the residual then recomputed with uncertainty.

## Topic 4: Scaling and carrier analysis

**What the paper does.** Log-log and TYJ fits of six ρA points; single-band n from R0 (pp. 5-7; Figs. 4, 5).

**What standard practice requires.** Scaling with one variable cannot separate intrinsic from side-jump terms [C-011]; state fit windows and uncertainties.

**Assessment.** Gap. A least-squares refit of the plotted points reproduces 990 S/cm (about 988), so the arithmetic is sound. The value depends on the window (about 900 to 1350 S/cm on subsets), the points curve about the line, and single-band densities span 3.9×10^21 to 2.5×10^22 cm^-3.

**Claims affected.** G-01 to G-06, E-06.

**What would close it.** Fit window, residuals and uncertainties; a two-band analysis; samples of different residual resistivity.

## Topic 5: DFT energetics, chirality and exchange

**What the paper does.** PBE+U (U = 6 eV on Nd), 6×6×6 k mesh, 10^-6 convergence; FM and canted trial states; TB2J exchange and Monte Carlo (pp. 2-3, 8-12). No occupation-matrix control, U scan or moment-vector table is reported.

**What standard practice requires.** Symmetry-equivalent states must come out degenerate; this follows from the space group the paper states.

**Assessment.** Gap. The three cube axes differ by 3.3-4.9 meV/f.u., comparable to the margins used to rank canted states (13-19 meV). The drawn canted state shows two moment directions. Reporting the trial-state energies and saying they are close is sound practice.

**Claims affected.** D-01 to D-09.

**What would close it.** Occupation-matrix control, several U values, tabulated converged moments, Monte Carlo size scaling.

## Topic 6: Weyl points and anomalous Hall calculation

**What the paper does.** Wannier model; node search; Berry-curvature integration with a rigid chemical-potential shift chosen from the measured density (pp. 12-16; Figs. 9-11; Tables S-II, S-III). Search settings and integration mesh are not given.

**What standard practice requires.** Node sets closed under the magnetic symmetry; a filling fixed independently of the quantity compared (unverified judgement).

**Assessment.** Gap. Reviewer check of the 84 FM entries: chirality sums to zero, but 16 lack a two-fold partner within 0.006 Å^-1 and 3 meV (8 within 0.025 Å^-1 and 20 meV). Configuration-2 nodes are not tabulated. Showing σ against µ (Fig. 11) is sound and lets the dependence be seen.

**Claims affected.** E-01 to E-08.

**What would close it.** Symmetrized Wannier model, node table for both states, mesh convergence, powder-averaged tensor.

## Topic 7: Uncertainty and data availability

**What the paper does.** Transport, carrier density and conductivities are given without uncertainties; there is no data or code statement.

**What standard practice requires.** Report uncertainties and make the data behind central figures available (unverified judgement).

**Assessment.** Gap. The Hall decomposition cannot be repeated from the paper except by digitizing figures.

**Claims affected.** G-05, G-07, G-09, E-06.

**What would close it.** Deposit M(H), ρxy(H), ρxx(H) and specimen geometry.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 7 |
| P-2 | Analysis repeatable from description | departs | Topic 7; Topics 5, 6 |
| P-3 | Uncertainties on headline values | departs | Topic 7; claim G-05 |
| P-4 | Uncertainty propagation | departs | claims G-05, G-09 |
| P-5 | Instrument and geometry calibration | not enough detail to tell | Topic 1; claim G-07 |
| P-6 | Null control for effect | departs | claim G-09 |
| P-7 | Protection against expectation | departs | claim E-06; Topic 6 |
| P-8 | Ordinary alternatives tested | departs | claims B-02, G-09, E-06 |
| P-9 | Processing steps described | departs | Topic 3 |
| P-10 | Unprocessed data shown | complies | Figs. 4, 6a; Topic 3 |
| P-11 | Robustness to processing choices | departs | claims G-05, G-09 |
| P-12 | Evidence proportional to claims | departs | claims G-09, D-06 |
| P-13 | Independent second line | departs | Topic 2; claims A-04, E-01 |
| P-14 | Conclusions match results | departs | claims G-10, F-01, A-09 |
| P-15 | Values beyond benchmarks explained | not enough detail to tell | claims G-09, G-11 |
| P-16 | Values consistent throughout | departs | claims G-12, D-03 |
| P-17 | Numbers recomputable | departs | claims A-05, A-09; Topic 4 |
| P-18 | Figures match text | departs | claims A-09, G-10, G-12, D-05 |
| P-19 | Separate data are separate | complies | no repeated data noticed in the figures read |
| P-20 | Number of samples stated | departs | Topic 1 |
| P-21 | Effect sizes with uncertainty | departs | claims A-07, E-08; Topic 7 |
| P-22 | Analysis choices disclosed | departs | Topics 4, 6 |
| P-23 | Scatter consistent with measurement | not enough detail to tell | no uncertainties to compare scatter with |
| P-24 | Common internal field for M, ρxy | not enough detail to tell | Topic 3; claim G-09 |
| P-25 | Other Hall terms modelled | departs | claims G-01, G-02, G-09 |
| P-26 | Scaling separates mechanisms | departs | claims G-03, G-06 |
| P-27 | Symmetry of computed results | departs | claims D-01, E-02 |
| P-28 | Independent chemical potential | departs | claims E-06, E-07 |

## Effect on verdicts

No verdict changed.
