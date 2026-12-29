# Phase 5: Methods deep-dive

## Topic 1: Sample preparation and characterisation

**What the paper does.** Sealed-tube solid-state synthesis; one crystal picked for XRD (p. 2).

**What standard practice requires.** Phase identification of the measured batch and reported conditions (unverified judgement).

**Assessment.** Gap: no powder pattern, temperatures, times, ratios, yield or refinement statistics.

**Claims affected.** A-01, A-02, C-03.

**What would close it.** Rietveld refinement of the measured powder; CIF deposition.

## Topic 2: Lattice subtraction in specific heat

**What the paper does.** Debye–Einstein fit for T ≥ 100 K with no magnetic term, extrapolated to 2 K (Supp. Sec. 4).

**What standard practice requires.** The extracted magnetic entropy stays within R ln 2 per S = 1/2 spin [C-001].

**Assessment.** Gap: the entropy is about 42 J mol⁻¹ K⁻¹ against 17.3. No entropy check is reported. The fit itself matches Cp above 100 K well.

**Claims affected.** B-04, E-05, E-06.

**What would close it.** A non-magnetic analogue, or a fit with low-energy Einstein terms tested against the entropy bound.

## Topic 3: Calculated curves against exact limits

**What the paper does.** Plots DMRG/MPS results for C, χ and M (Figs. 3, 4); states no unit conversion or normalisation.

**What standard practice requires.** Agreement with high-temperature and one-magnon limits (unverified judgement, textbook).

**Assessment.** Gap: C is 4.4–5 times (30–100 K), χ about 1.19 times, and field positions about 1/1.5 times what Table I gives. The gap (Fig. 5d), ground-state correlations and existence of plateaus reproduce, so the ground-state calculation appears to use Table I.

**Claims affected.** E-05, E-08, E-10, E-11, F-02.

**What would close it.** Publish numerical data, input couplings and the conversion factors; recompute the three curves.

The reviewer's check is a reproducible calculation: exact and Lanczos diagonalization of periodic chains. Unit cell of six sites in the order Ti1…Ti6; couplings (K) J4(4,6)=58.0, J5(1,4)=32.8, J10(1,6)=87.9, J8(2,5)=54.1, J11(2,3)=11.8, J12(3,5)=26.6, J3(1,3)=9.2, J7(2,4)=76.6 within a cell; J2 from Ti6 of cell c to Ti3 of cell c+1 = 59.4; J9 from Ti4 of cell c to Ti5 of cell c+1 = 81.1. g = 2, µB/kB = 0.67171 K/T. Per formula unit means per three Ti.

| T (K) | calc C/T, Table I, 12–24 sites (J mol⁻¹ K⁻²) | plotted (Fig. 3c) | calc χ (10⁻² emu/f.u.) | plotted (Fig. 3a) |
|---|---|---|---|---|
| 22 | 0.25–0.31 | 1.30 | 1.0–1.2 | not read |
| 30 | 0.25 | 1.18 | 1.08 | 1.29 |
| 50 | 0.13 | 0.64 | 0.98 | not read |
| 100 | 0.025 | 0.11 (103 K) | 0.73 | 0.87 |
| 300 | 0.001 | not read | 0.33 | 0.39 (295 K) |

| Feature (T = 0) | 12 sites | 18 sites | 24 sites | Fig. 4a |
|---|---|---|---|---|
| 1/3 plateau (T) | 37–74 | 38–73 | 46–71 | ≈34–46 |
| 2/3 plateau (T) | 81–124 | 79–126 | 81–124 | ≈55–81 |
| saturation (T) | 133 | 131 | 133 | ≈90 |

Phase 7 added an open-chain DMRG (48 sites): 1/3 at 51–71 T, 2/3 at 81–124 T, saturation 133 T, that is, the plotted positions times about 1.5.

## Topic 4: Pulsed-field magnetization

**What the paper does.** Induction method to 62 T, spline derivatives with stated tolerance, up and down sweeps (Fig. 4).

**What standard practice requires.** Stated calibration against an absolute measurement (unverified judgement).

**Assessment.** Sound in showing both sweeps and the smoothing tolerance, and features agree between sweeps. Gap: calibration and g not stated.

**Claims affected.** C-01, C-02 (no verdict change).

**What would close it.** State the calibration; measure g by ESR.

## Topic 5: Consistency of units and normalisation

**What the paper does.** Labels χ per Ti (Fig. 3a, Supp. Fig. 1), Cp per mole.

**What standard practice requires.** One stated normalisation.

**Assessment.** Gap: χ and C = 1.14 emu K are per formula unit, labelled per Ti. M(H) per Ti is consistent with the low-field χ read per formula unit.

**Claims affected.** B-01.

**What would close it.** Correct the labels.

## Topic 6: Availability

**What the paper does.** Data on request; no code.

**What standard practice requires.** Deposited data (card C-AVAILABILITY).

**Assessment.** Gap.

**Claims affected.** none directly.

**What would close it.** Deposit data, structure file and calculation inputs.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 6 |
| P-2 | Uncertainties and calibration | departs | Topics 3, 4; E-04 |
| P-3 | Controls, lattice reference | departs | Topics 1, 2 |
| P-4 | Processing stated and robust | departs | Topic 2 |
| P-5 | Evidence proportionate to headlines | departs | F-01, F-02, F-04 |
| P-6 | Internal consistency | departs | Topics 3, 5; E-04 |
| P-7 | Sample numbers and scatter | not enough detail to tell | Topic 1 |
| P-8 | Magnetic entropy bound | departs | Topic 2 |
| P-9 | Exact limits of calculations | departs | Topic 3 |
| P-10 | Phase purity | departs | Topic 1 |
| P-11 | M(H) calibration | not enough detail to tell | Topic 4 |

## Effect on verdicts

No verdict changed in Phase 5. Changes made in Phase 7 are logged in 07_verification.md.
