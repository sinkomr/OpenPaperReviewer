# Phase 5: Methods deep-dive

## Topic 1: TrARPES experiment and sample

**What the paper does.** 21.7 eV, 66 fs probe; 490/600 meV pump near normal incidence; 80 K; one epitaxial monolayer graphene sample (pp.20–21).

**What standard practice requires.** Stated resolutions, time zero, beam sizes and repeatability [C-013].

**Assessment.** Gap: momentum resolution, beam sizes and the number of repeat runs or samples are not given. The choice of sample and drive is sound: the drive is below the direct interband threshold and the near-normal geometry removes the out-of-plane field.

**Claims affected.** A-01, E-01, B-08.

**What would close it.** A statement of repeats, beam profiles and resolutions.

## Topic 2: EDC fitting

**What the paper does.** Four Lorentzians plus linear background (p.21).

**What standard practice requires.** All constraints stated; model comparison; limits where a feature is said to be absent [C-010].

**Assessment.** Sound in part: the splitting survives a free refit of Figs. 2h and 3g. Gap: plotted outer peaks have identical widths (0.441 eV in Figs. 2h and 3g, 0.560 eV in Fig. 4e) and the Fermi cutoff and resolution treatment in the pumped fits is not described; at 0° and for s polarization fewer components are fitted and no limit is given.

**Claims affected.** B-03, B-04, D-02, D-05.

**What would close it.** One stated model for all spectra, with profile-likelihood limits.

## Topic 3: angular dependence

**What the paper does.** Δ(φ) at 24 angles (Fig. 4f).

**What standard practice requires.** Say which points are independent; compare with the prediction including the equilibrium gap [C-001].

**Assessment.** Gap: values at φ and φ+180° coincide to within 3 meV, much less than the error bars; they appear to be mirrored, which is not stated. The points at 15–45° lie above the massless |sin φ| law (χ² = 10.7 for six folded angles, against 1.3 with a 0.26 eV equilibrium gap; half-bars read from the figure and taken as 1σ). This is a preference, not a rejection of the massless law (p ≈ 0.1).

**Claims affected.** D-01, D-02, D-03.

**What would close it.** Independent points only, Δ(0°) with a bound, and both theory curves.

## Topic 4: pump field and model

**What the paper does.** Fluence, field, Fresnel factor and β (p.22); three-sideband massless Floquet Hamiltonian (p.23).

**What standard practice requires.** Boundary conditions for the actual stack and the measured equilibrium bands.

**Assessment.** Gap: substrate index not used (E-02); beam-area definition ambiguous (E-01); model has no Dirac-point gap (D-03). The relation Δ = eE v_F/ω is correct for a massless cone.

**Claims affected.** E-01, E-02, E-03, D-03.

**What would close it.** A thin-film field calculation and a massive-Dirac Floquet model.

## Topic 5: origin controls

**What the paper does.** Delay, fluence, photon-energy and polarization dependence.

**What standard practice requires.** Separation of Floquet and Volkov contributions to sidebands [C-016, C-002].

**Assessment.** Sound for the gap: four independent dependences. Gap for the sidebands: not separated.

**Claims affected.** C-02, C-04, A-05.

**What would close it.** Sideband intensity against polarization angle.

## Topic 6: internal consistency and availability

**What the paper does.** "Data … available within the article" (p.23).

**What standard practice requires.** Raw data in a repository; consistent values.

**Assessment.** Gap: no repository or code. ED Fig. 4 gives 6.4 mJ/cm² for 600 meV, ED Table 1 gives 6.0. ED Fig. 1 labels kinetic energy (16–18 eV) as binding energy. ED Fig. 5's title says photon energies but shows polarizations. The heading "Evidence for Floquet origin of the gap" is printed twice (p.8).

**Claims affected.** none.

**What would close it.** Deposit of spectra and fit scripts; corrected labels.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data availability | departs | Topic 6 |
| P-2 | analysis reproducible | departs | Topic 2 |
| P-3 | uncertainties stated | departs | B-04, C-06, D-02 |
| P-4 | propagated to derived values | departs | E-03 |
| P-5 | calibrations described | departs | Topic 1; E-01 |
| P-6 | null shown with limit | departs | D-02, D-05 |
| P-7 | fixed fit model | departs | Topic 2 |
| P-8 | alternatives measured | departs | C-02, C-04 |
| P-9 | fit steps described | departs | Topic 2 |
| P-10 | unprocessed data shown | complies | Figs. 2–4 images and EDCs |
| P-11 | robust to fit choices | departs | B-04, D-02 |
| P-12 | evidence for tier-3 claim | departs | D-02, D-03 |
| P-13 | independent lines of evidence | complies | B-08 |
| P-14 | conclusions match results | departs | D-02, F-04 |
| P-15 | values beyond limits | not applicable | none found |
| P-16 | consistent values | departs | Topic 6 |
| P-17 | numbers recompute | complies | E-01, C-03, ED Table 1 ratios |
| P-18 | figures match text | complies | apart from Topic 6 labels |
| P-19 | separate data | departs | Topic 3 (mirrored angles, unstated) |
| P-20 | replication stated | departs | Topic 1 |
| P-21 | effect sizes with uncertainty | complies | C-05 |
| P-22 | analysis choices disclosed | departs | Topic 2 |
| P-23 | scatter fits noise | not enough detail to tell | Topic 3 |
| P-24 | peak count and lineshape tested | departs | B-02, D-02 |
| P-25 | Volkov separation | departs | A-05, C-02 |
| P-26 | field boundary conditions | departs | E-02 |
| P-27 | model includes equilibrium gap | departs | D-03 |
| P-28 | splitting alternatives excluded | complies | B-01, B-08 |

## Effect on verdicts

No verdict changed.
