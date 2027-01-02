# Methods deep-dive

## Topic 1: Crystal growth and sample accounting
**What the paper does.** Horizontal flux transport in four batches; RRR and MR for about thirty crystals (SI7).
**What standard practice requires.** A table linking batch, conditions, sample and result [unverified practice].
**Assessment.** Large set of crystals and all traces shown in Fig. S7.1, which is sound. Counts (30 or 32), a duplicated label pair, batch temperatures and plot colours disagree.
**Claims affected.** A-03, B-10.
**What would close it.** A sample table and raw files.

## Topic 2: Bulk magnetotransport and record comparison
**What the paper does.** rho(B) to 13 T at 0.1 K; mobility from MR = (mu B)^2; two-band fit on one crystal.
**What standard practice requires.** Records compared at matched B and T [C-001] [C-002].
**Assessment.** RRR and quadratic MR are well shown. The plotted rho(13 T), quoted rho0, fit parameter and S7.1 values do not close to better than about 10-50%. No geometry-factor uncertainty (it cancels in MR).
**Claims affected.** B-02, B-03, B-05, B-11.
**What would close it.** Numerical values per crystal and a matched-field comparison.

## Topic 3: STM defect counting
**What the paper does.** Counts 172 defects over 115185 nm2 on one crystal.
**What standard practice requires.** Same counting on a reference crystal [unverified judgement].
**Assessment.** Counting and Poisson error are sound; no conventional crystal is counted, the counted batch has no transport, and the per-cell conversion is inconsistent.
**Claims affected.** C-01, C-03.
**What would close it.** STM and transport on the same HFT and self-flux crystals.

## Topic 4: Gate calibration, D and density
**What the paper does.** Density from the Landau fan assuming degeneracy; D = C_bg V_bg - C_tg V_tg.
**What standard practice requires.** An independent capacitance and D = (D_bg - D_tg)/2 [C-003] [C-010].
**Assessment.** The density scale is consistent with 4 nm hBN (this review's estimate, C/area = 6.4 fF/um2 gives a dielectric constant near 2.9). D is a factor 2 larger than the usual definition, so the splitting per unit of conventional D is twice the value per plotted unit.
**Claims affected.** D-05, D-06, D-09, D-10.
**What would close it.** Published two-gate fit, hBN thicknesses and the D convention.

## Topic 5: Quantum-oscillation analysis
**What the paper does.** Fans at fixed D, LK analysis and FFT in bulk; comb periods in the monolayer.
**What standard practice requires.** Temperature dependence for mass and quantum mobility; Dingle analysis [unverified practice].
**Assessment.** Monolayer periods are clear. No monolayer LK analysis; splitting read from drawn dotted lines without fit or error.
**Claims affected.** D-01, D-04, D-09.
**What would close it.** FFT or fits against D and B.

## Topic 6: Superconducting transport and thresholds
**What the paper does.** R(T), R(ne), Bc, Ic in one device; Tc(ne) compared with three earlier devices.
**What standard practice requires.** Stated Tc and n_c criteria and matched comparison [C-007] [C-009].
**Assessment.** Superconductivity and the Tc increase are shown by several independent observables. Criterion for n_c conflicts with the traces; the maximum Tc is quoted above the plotted value; one device.
**Claims affected.** E-02, E-04, E-06, E-07.
**What would close it.** Several HFT and self-flux devices made side by side.

## Topic 7: Availability and uncertainty
**What the paper does.** No data or code statement; few error bars.
**What standard practice requires.** Data availability and uncertainties [unverified practice].
**Assessment.** Quoted splitting, Tc maximum and mobility carry no uncertainty.
**Claims affected.** B-05, D-09, E-04.
**What would close it.** Deposited data and error estimates.

## Checklist close-out
| Item | Answer | Where |
|---|---|---|
| P-1 | No data statement; data not available | Topic 7 |
| P-2 | Partly; D-09 reading and xi fit not repeatable | Topics 5, 6 |
| P-3 | No: several values differ between places | B-05, B-10, C-01 |
| P-4 | Partly: mfp and xi fail | D-03, E-09 |
| P-5 | No for E-02 and B-02 | E-02, B-02 |
| P-6 | One duplicated label pair | B-10 |
| P-7 | No control sample for disorder | C-03, E-07 |
| P-8 | Partly | E-06, E-14 |
| P-9 | No for the two priority claims | B-03, D-01 |
| P-10 | Yes for superconductivity; no for splitting value | E-03, D-09 |
| P-11 | Partly | F-01, E-16 |
| P-12 | Partly; Wang 2021 and WP2 not discussed | B-03, D-01 |
| P-13 | FFT filtering mentioned, raw bulk traces shown | SI7 |
| P-14 | Crystals counted; one monolayer device | E-07 |
| P-15 | Best device selection stated | Methods p.5 |
| P-16 | Mostly missing | Topic 7 |
| P-17 | Partly | D-06 |
| P-18 | Not done in paper | B-03 |
| P-19 | Review's geometric check passes | D-05 |
| P-20 | D lacks factor 1/2 | D-09 |
| P-21 | Criterion not stated | E-02, E-04 |
| P-22 | Not matched | C-03 |

## Effect on verdicts
No verdict changed.
