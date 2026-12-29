# Phase 5: Methods

## Topic 1: Inelastic neutron scattering coverage and resolution

**What the paper does.** 1.7 g co-aligned deuterated mosaic on LET with three incident energies, full L integration (p.2; S1).

**What standard practice requires.** Stated resolution, integration widths and background treatment; line cuts where a linewidth is claimed (reviewer judgement).

**Assessment.** The measurement itself is strong: clear dispersions, L integration justified by a measured flat dispersion. Gap: no resolution, integration widths, cuts or fits.

**Claims affected.** B-03, B-04, B-10, C-01, C-03.

**What would close it.** Constant-Q cuts with calculated resolution and fitted widths; a list of integration ranges.

## Topic 2: Exchange couplings (DFT+U mapping)

**What the paper does.** 48 configurations, eight exchanges, bootstrap (Table I, Table S3, S4).

**What standard practice requires.** Tables that reproduce one another; a larger-set fit to justify truncation.

**Assessment.** Gap: Table I does not reproduce Table S3; residuals up to 1.84 K; S5 shows high sensitivity to structure.

**Claims affected.** A-03, A-04, A-05, D-01, D-03, E-01.

**What would close it.** Release of configurations, energies and the fitted values actually used.

## Topic 3: Spin-dynamics calculation

**What the paper does.** DMRG ground state, DDMRG spectra on 4-wide cylinders, rescaled energies in Fig. S8 (p.4-5; S6, S7).

**What standard practice requires.** Stated couplings and scale, convergence with size and bond dimension, comparison with harmonic theory [C-005].

**Assessment.** Sound: a quantum calculation of the 2D lattice is more than linear spin-wave theory. Gap: energy scale not traceable to Table I, broadening values inconsistent (0.22 meV caption, 0.2 meV in S6), no convergence study, no linear spin-wave or decay comparison.

**Claims affected.** D-01 to D-06, C-03, C-04.

**What would close it.** Stated input couplings, convergence series, spin-wave overlay.

## Topic 4: Controls on the interpretation

**What the paper does.** One temperature and zero field for the 4-meV feature; argument from width.

**What standard practice requires.** A discriminating measurement or calculation against magnon decay and overlapping modes [C-005].

**Assessment.** Gap.

**Claims affected.** C-03, C-04, C-05.

**What would close it.** Temperature or field dependence of width; decay calculation.

## Topic 5: Data and code

**What the paper does.** Cites an ISIS data DOI; no code.

**What standard practice requires.** Data and analysis inputs accessible.

**Assessment.** Data statement present (DOI not resolved by the reviewer); calculation inputs and code not provided.

**Claims affected.** none directly.

**What would close it.** Deposit reduced cuts and calculation inputs.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code available | departs | Topic 5 |
| P-2 | uncertainties and calibration | departs | B-06, B-10; Topic 1 |
| P-3 | comparison without broadening | complies | sharp low modes serve as internal comparison; C-01 |
| P-4 | processing described | departs | Topic 1 |
| P-5 | integration-width robustness | not enough detail to tell | B-12; Topic 1 |
| P-6 | ordinary alternatives tested | departs | C-03; Topic 4 |
| P-7 | abstract matches body | departs | A-02, B-08, E-01 |
| P-8 | consistent values | departs | D-03; T1 4.7 vs 4.8 K |
| P-9 | derived numbers reproducible | departs | A-03 |
| P-10 | linewidth versus resolution | departs | B-03, C-01 |
| P-11 | harmonic and decay comparison | departs | C-03, C-04 |
| P-12 | continuum versus H integration | complies | B-12; partly B-13 |
| P-13 | DDMRG size and broadening | departs | D-06; Topic 3 |

## Effect on verdicts

No verdict changed.
