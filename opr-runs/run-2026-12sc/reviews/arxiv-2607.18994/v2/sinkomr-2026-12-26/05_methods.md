# Phase 5: Methods deep-dive

## Topic 1: Samples and structure

**What the paper does.** Sputtered films of 8, 20 and 150 nm; two annealing recipes for 20 nm and a longer one for 150 nm; XRD on A20 and N20-45min (Sec. II A-B).

**What standard practice requires.** Structure measured on the films that carry the transport data, with fitted positions and widths.

**Assessment.** Gap. Three different annealed films carry structure (N20-45min), Bc2 (N20-30min) and magnetotransport (N150). The quoted A20 peak position disagrees with Fig. 1a. Film recipes and the as-grown/annealed comparison are clearly described.

**Claims affected.** A-02, A-03, A-05, E-01, E-02.

**What would close it.** XRD and resistivity on every measured film.

## Topic 2: Upper critical field

**What the paper does.** 50% criterion, WHH with alpha = 0 and lambda_so = 0, GL interpolation (Sec. II D, Fig. 2).

**What standard practice requires.** Slope fit with stated range; extrapolations compared; multiband alternatives discussed [C-003, C-005].

**Assessment.** Mixed. The raw transitions and Bc2 points are shown down to t of 0.44-0.64 and the as-grown films are consistent with one-band WHH. The N20-30min limit claim depends on the extrapolation form; the drawn curve, the Table I slope and the data slope differ; the GL value does not reproduce.

**Claims affected.** B-05 to B-13.

**What would close it.** Data at lower temperature and higher field; one stated fit procedure with uncertainties.

## Topic 3: Weak-localization fitting

**What the paper does.** Fits normalized MC to 3D Kawabata with A_K, Bphi, Bso free (Sec. III B).

**What standard practice requires.** For 3D WL the normalized amplitude is rho e^2/(2 pi^2 hbar) sqrt(e/hbar) times an anisotropy factor of one for an isotropic film [C-007]. Near Tc, superconducting fluctuation terms are needed [C-006].

**Assessment.** Gap. The fitted functions reproduce the data, but the amplitude is far above the theoretical value for plausible resistivities, fluctuations are absent, resistivity and Tc of the 150 nm films are missing, and Bso is weakly constrained. A Nb film was measured for comparison, which is a useful step.

**Claims affected.** D-03 to D-08, E-01, E-02.

**What would close it.** Measure rho and Tc; fix A_K; add fluctuation terms; measure at higher T.

## Topic 4: Consistency of quoted numbers

**What the paper does.** Tables I and II, parameters in text.

**What standard practice requires.** Recomputable values.

**Assessment.** Table II lengths follow from the fields (12.83/sqrt(B)); Bp and most of Table I recompute. Gaps: alpha and beta of Eq. (2); Borb and D of N20-30min against its slope; A8 curve against Table I; A20 Tc between Fig. 1b and Table I.

**Claims affected.** B-01, B-05, B-06, C-01, C-02.

**What would close it.** A corrected table.

## Topic 5: Uncertainty, replication and availability

**What the paper does.** No uncertainties; one film per condition; data on request.

**What standard practice requires.** Uncertainties on derived values and a statement of replication.

**Assessment.** Gap. The vector figures allowed this review to re-read the points, but raw R(T,B) files and fit code are not provided.

**Claims affected.** A-04, D-04, D-06, E-03.

**What would close it.** Deposit data and fitting scripts; give covariances.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 5 |
| P-2 | Uncertainties stated and propagated | departs | Topic 5; D-04 |
| P-3 | Control film | not enough detail to tell | D-08 |
| P-4 | Alternatives tested | departs | D-03, B-10, E-01 |
| P-5 | Processing described and robust | departs | Topic 2; B-07, B-08 |
| P-6 | Evidence in proportion | departs | B-09, E-02 |
| P-7 | Consistency and recomputation | departs | Topic 4 |
| P-8 | Figures match text | departs | A-03, C-02, D-01 |
| P-9 | Replication | departs | E-03 |
| P-10 | Measured data support limit violation | departs | B-09 |
| P-11 | Multiband and disorder routes | departs | B-10, B-11 |
| P-12 | Universal WL amplitude | departs | D-03 |
| P-13 | Superconducting fluctuations | departs | D-03 |
| P-14 | Bso against field range | departs | D-04 |
| P-15 | Peak positions against lattice parameters | departs | A-03 |

## Effect on verdicts

No verdict changed. (Phase 7 later changed B-12 to Unsupported and A-03 to Minor; see 07_verification.md.)
