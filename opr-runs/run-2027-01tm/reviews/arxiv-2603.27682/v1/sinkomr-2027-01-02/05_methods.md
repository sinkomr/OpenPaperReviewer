# Phase 5: Methods deep-dive

## Topic 1: Crystals, composition and structure

**What the paper does.** Flux growth, EDS, single-crystal XRD at 220 K, (00l) scan (p. 8, Tables S1, Fig. S1).

**What standard practice requires.** A refined structure with residuals and composition, which is given; the number of crystals and batches behind each measurement, which is not.

**Assessment.** Sound for the average structure (also reproduced elsewhere [C-001] [C-002]). Gaps: large Te1 U33 not discussed; bond-table multiplicities wrong; no batch or crystal identification.

**Claims affected.** A-02, A-07.

**What would close it.** Split-site or superstructure test; corrected bond table; crystal list per figure.

## Topic 2: Magnetometry and Curie-Weiss analysis

**What the paper does.** chi(T) at 1 T, M(H) to 2 T, fits of chi0 + C/(T - theta) (Figs. 2a, S3, Table S2).

**What standard practice requires.** Stable fit parameters or a stated spread; consistent units; impurity and holder background treatment for percent-level features.

**Assessment.** Gap. theta_ab moves by a factor 1.9 with fit range; Fig. S3 and Fig. 2a differ by a factor of 3 in normalisation; the 1% maximum near 355 K has no background or reproducibility check; caption says fits use 50-140 K but the drawn curves span about 50-100 K.

**Claims affected.** B-04, B-06, B-07, B-09.

**What would close it.** Corrected units, ranges quoted as uncertainty, second crystal to 400 K.

## Topic 3: Transport (ambient)

**What the paper does.** Four-terminal resistivity, Hall, MR in a 9 T PPMS (Figs. 2b-f).

**What standard practice requires.** Stated contact geometry (especially for rho_c), symmetrisation of rho_xx and antisymmetrisation of rho_xy, consistent derived values.

**Assessment.** Gap. R_H in Fig. 2d is twice the slope of Fig. 2c; exponent labels contradict the text; an abrupt MR step between 130 and 140 K; symmetrisation and rho_c geometry not stated. Sound: linear rho_xy, a clear derivative peak at T_N.

**Claims affected.** C-04, C-06, C-09, C-10.

**What would close it.** Release raw rho(+H), rho(-H), dimensions; repeat MR across 100-180 K.

## Topic 4: Low-temperature specific heat

**What the paper does.** Linear C/T against T^2 fit over 2.8-4.5 K (Fig. 3b).

**What standard practice requires.** A fit window where the law holds, data or a model for deviations, field dependence for a claimed Schottky term.

**Assessment.** Gap. Data below 2.8 K sit well above the line; the nuclear explanation fails by magnitude; gamma is model dependent, as the independent Debye-Einstein fit (425) shows [C-001].

**Claims affected.** D-03, D-04, D-06, D-08.

**What would close it.** C(T,H) to 0.1 K.

## Topic 5: Pressure transport and power-law analysis

**What the paper does.** Piston cell below 2 GPa, cubic anvil above; rho = rho0 + A' T^alpha over 2-10 K (Fig. 4).

**What standard practice requires.** Exponents established over a wide range, local-exponent and rho0 treatment stated [C-009]; coefficients compared only at fixed exponent.

**Assessment.** Gap. Window under one decade; A' compared across different exponents (units change); two cells; pressure in the anvil cell from room-temperature calibration; anvil pressure medium not stated. Sound: a dense set of pressures up to 1.41 GPa with smooth evolution, and a clear null result for superconductivity to 2 K.

**Claims affected.** E-04 to E-11.

**What would close it.** Lower temperatures, resistivity-rise or fixed-exponent analysis, thermodynamic probe under pressure.

## Topic 6: Electronic-structure calculation

**What the paper does.** Nonmagnetic PBE bands; PBEsol-relaxed structure at 10 GPa; qualitative lattice-model comparison (p. 8, Fig. 5).

**What standard practice requires.** Statement on SOC; magnetic states where moments exist; same structural protocol at both pressures; topological analysis if bands are called topological [C-012].

**Assessment.** Gap. SOC not stated; nonmagnetic only (the paper says so); ambient structure called room-temperature while the refinement is at 220 K; protocols differ between pressures; no hopping fit or invariant. Magnetic-state calculations by others differ from one another and from this one near E_F [C-001] [C-002] [C-003].

**Claims affected.** D-08, F-03, F-04, F-05, F-06.

**What would close it.** Magnetic DFT or DMFT, Wannier fit, invariants, ARPES.

## Topic 7: Availability

**What the paper does.** No data or code statement; no CIF deposition number.

**What standard practice requires.** A deposited CIF and accessible data behind the main results.

**Assessment.** Gap.

**Claims affected.** C-06 (cannot be resolved without raw data).

**What would close it.** CCDC/ICSD deposition and data repository.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 7 |
| P-2 | Uncertainties carried through | departs | D-03, D-08, Topic 2 |
| P-3 | Calibration and pressure determination | not enough detail to tell | Topic 5 |
| P-4 | Controls and references | departs | B-04, C-09 |
| P-5 | Alternatives excluded | departs | B-02, E-06 |
| P-6 | Backgrounds, ranges, symmetrisation | departs | Topics 2-4 |
| P-7 | Conclusions match results | departs | E-05, F-05 |
| P-8 | Text, figures, tables agree | departs | C-04, E-11, A-07 |
| P-9 | Derived numbers recompute | departs | C-06, B-07; D-08 and F-08 recompute |
| P-10 | Crystal count, reproducibility | not enough detail to tell | Topic 1 |
| P-11 | Exponent over wide range | departs | C-05, E-03 |
| P-12 | KW from measured T^2 | departs | D-06 |
| P-13 | Criticality on common scale | departs | E-04, E-05 |
| P-14 | Frustration index threshold | departs | B-09 |
| P-15 | gamma where fit holds | departs | D-03 |
| P-16 | Topology and magnetic state | departs | F-03 |

## Effect on verdicts

No verdict changed.
