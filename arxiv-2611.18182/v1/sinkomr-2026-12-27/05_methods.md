# Methods deep-dive

## Topic 1: Half-polarized diffraction and the domain fraction

**What the paper does.** Flipping ratio at (2,2,1) with incident polarization along +Y and -Y, converted to f with P = 0.89 and kappa = 0.81 (Fig. 7, App. B, Eq. (B3)); a 100 K run as a null.

**What standard practice requires.** Interference of nuclear and magnetic amplitudes is the standard way to weigh time-reversed domains [C-003]; errors in R, P and kappa should be carried to f, and extinction considered for a large crystal.

**Assessment.** Sound in design, with gaps. The 100 K run shows no instrumental asymmetry above about 0.12 in R. Reviewer calculation: Eq. (B3) gives f = 0.629, and the error from R = 1.58 +/- 0.15 is about +0.024/-0.027, not the quoted +/-0.06. No f can be assigned at 100 K. No zero-field-cooled value is given.

**Claims affected.** A-01, A-03, A-04

**What would close it.** Error propagation written out, an extinction estimate, and a field-nulled cooling run.

## Topic 2: Half-polarized inelastic scattering and line-shape fitting

**What the paper does.** Sum and difference of +Q and -Q intensities, fitted with two asymmetric peaks to get a splitting below the 0.15 meV resolution (Figs. 2, 14; Eqs. (3), (4), (E4)-(E7)).

**What standard practice requires.** For degenerate chiral modes the difference vanishes [C-003]; to leading order its amplitude fixes the product (1 - 2f) x splitting, so f and the splitting need separate constraints and the fit correlations should be reported.

**Assessment.** Sound for the existence and sign of the splitting; a gap for its size. Reviewer refit of points digitized by eye from Fig. 14(a,b): 0.074 +/- 0.007 meV with the paper's line shape and 0.064 +/- 0.007 meV with a split pseudo-Voigt, with correlation -0.66 between f and the splitting. The 0.05 meV sensitivity is not demonstrated.

**Claims affected.** A-05, B-02, B-03, B-04

**What would close it.** A joint fit with covariance, f constrained by diffraction for both cooling fields, and a synthetic-data test at 0.05 meV.

## Topic 3: Controls on the chiral signal

**What the paper does.** The cooling field is reversed and the difference signal is compared between the two states (Figs. 4, 14).

**What standard practice requires.** A polarization-dependent signal should be shown to follow the sample state and not the instrument.

**Assessment.** Sound, and the strongest part of the design: the difference signal along (H,H,1.5) inverts with cooling history. The second domain state is not shown at (0.5,0.5,1), where the reversal is claimed, and each field direction was cooled once on one crystal.

**Claims affected.** A-02, A-06, B-01, C-01

**What would close it.** The (0.5,0.5,1) cuts after cooling in the opposite field.

## Topic 4: Spin Hamiltonian, anisotropy and dipoles

**What the paper does.** Linear spin-wave fit with J1, J2, J4, J6, J7a, J7b, D, a transverse term E, long-range dipoles scaled by an effective permeability, and an anisotropic g-tensor tied to D and E (Sec. IV; App. C, D).

**What standard practice requires.** Compare with the earlier analysis of the same crystal [C-001]; consider every symmetry-allowed anisotropic coupling, which first-principles work on this family computes [C-005]; state one convention for anisotropy constants [C-002].

**Assessment.** Mostly sound. A reviewer two-sublattice calculation reproduces the energies, the splitting of 0.14 meV at (0.5,0.5,1), the reversal at E = -0.14 meV and the reversed width of 0.135 r.l.u. Gaps: symmetric anisotropic exchange is not discussed (a J2-bond test is largely absorbed into the effective permeability, leaving E unchanged); the error on E leaves out J7a - J7b (about +/-0.06 meV in total); the earlier splitting of 0.035 meV is not quoted; in the conventional form E(Sx^2 - Sy^2) the fitted value is 0.28 meV against 0.087 meV reported for dilute Fe2+ in ZnF2.

**Claims affected.** B-03, B-06, C-03, C-04, C-06, C-07, D-02, D-06, D-07

**What would close it.** A joint fit with E, J7a - J7b and anisotropic exchange free, with covariance, and both anisotropy conventions stated.

## Topic 5: Uncertainties and fit quality

**What the paper does.** Table I gives parameter errors; App. D lists fit ranges (Table II); Fig. 13 compares fits with and without J6.

**What standard practice requires.** State how each error was obtained, propagate it into derived quantities, and give a goodness of fit for model choices.

**Assessment.** Gap. The method behind the Table I errors is not stated; several fractional errors equal those Ref. [14] gives as estimates [C-001]; symmetrized +/-H points appear in the fit ranges twice; no chi-square or covariance is given; gxy is quoted as +/-0.010 where the quoted error on E alone gives +/-0.018.

**Claims affected.** C-04, C-08, D-03, D-04

**What would close it.** Uncertainty method, covariance matrix and chi-square, with each data point used once.

## Topic 6: Data, code and processing disclosure

**What the paper does.** Data are symmetrized and integrated over stated ranges; phonon-hybridized regions are excluded (App. D). No data or code availability statement was found.

**What standard practice requires.** Deposit reduced data and the modelling scripts, and state integration ranges and how features were measured from maps.

**Assessment.** Gap. The H integration of Fig. 2(d,e), the way the reversed width of 0.135 r.l.u. was read, and the presence of a guide field during the zero-field runs need fuller statement or discussion (App. A). Hybridized regions are excluded openly, which matters given the published challenge on magnon-phonon coupling [C-009].

**Claims affected.** A-01, C-04, C-05

**What would close it.** Data and code deposit and a short account of each processing step.

## Topic 7: Calibration of beam polarization and moment

**What the paper does.** Flipping ratio of the polarizer from nuclear reflections (Fig. 5); ordered moment from kappa and a FullProf calculation (Fig. 6, App. B2).

**What standard practice requires.** Measure the polarization on the instrument used and fold it into the model.

**Assessment.** Sound. Reviewer calculation: the weighted mean of the two flipping ratios is 16.8 +/- 1.5 and P = 0.887 +/- 0.009, as stated; the moment 4.07 +/- 0.50 Bohr magnetons is within its error of the value expected for high-spin Fe2+.

**Claims affected.** D-08, D-09

**What would close it.** Nothing required.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability for main results | departs | Topic 6 |
| P-2 | Analysis code available or described | departs | Topic 6 |
| P-3 | Uncertainty with origin per quantity | departs | Topic 5; A-09, D-04 |
| P-4 | Propagation into derived quantities | departs | Topics 1, 4; A-03, C-04, C-08 |
| P-5 | Calibration described | complies | Topic 7; D-09 |
| P-6 | Control with effect absent | complies | Topic 3; A-04 (no zero-field run, A-01) |
| P-7 | Ordinary alternatives tested by measurement | not enough detail to tell | Topic 3; A-07, A-08, C-01 |
| P-8 | Independent lines per headline claim | complies | Topics 1-3; A-02 |
| P-9 | Conclusions no stronger than results | departs | A-08, C-06, C-07 |
| P-10 | Values within established limits | complies | D-08 |
| P-11 | Same value everywhere | complies | D-05, D-09 |
| P-12 | Derived numbers recomputable | departs | A-03, C-08 (D-09 reproduces) |
| P-13 | Figures show what text says | complies | B-01, B-05, C-01 |
| P-14 | Separate measurements show different data | complies | Topic 3; A-06 |
| P-15 | Every processing step described | departs | Topic 6; C-04, D-04 |
| P-16 | Unprocessed data shown | complies | Figs. 2, 4; B-01 |
| P-17 | Features survive other processing | not enough detail to tell | Topic 2; B-03 |
| P-18 | Number of independent units stated | not enough detail to tell | Topic 3; A-02 |
| P-19 | Effect sizes with uncertainty | departs | Topic 5; D-03 |
| P-20 | Analysis choices disclosed | complies | App. D exclusions; Topic 6 |
| P-21 | Scatter in keeping with errors | complies | Figs. 2, 3, 14; C-01 |
| P-22 | Polarization and domain fraction consistent | complies | Topic 2; A-05 |
| P-23 | Sub-resolution splitting separable in fit | departs | Topic 2; B-03, B-04 |
| P-24 | Anisotropic exchange considered | departs | Topic 4; C-03, D-02 |
| P-25 | Parameters compared with earlier analysis | departs | Topic 4; B-03, B-06 |
| P-26 | Anisotropy constants in one convention | departs | Topic 4; D-06 |

## Effect on verdicts

No verdict changed.
