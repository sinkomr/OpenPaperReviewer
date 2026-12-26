# Phase 5: Methods

## Topic 1: Energy scale, resolution and threshold

**What the paper does.** Photon lines at 25 µm (9 channels) and 55 µm (other housing); two-parameter resolution fit; salting for readout noise and efficiency; per-channel templates and noise spectra from science data.
**What standard practice requires.** A response calibrated across the region analysed, with per-channel factors and uncertainty (compare the calibration description in [C-001]).
**Assessment.** Gap. No point below 22.5 meV; energy-scale factors and calibration spectra not shown. Sound: two lines is more than one, the readout noise is measured by salting, and the Fano floor is used as a prior bound.
**Claims affected.** A-01, A-06, A-07, E-01.
**What would close it.** A sub-20 meV line; per-channel scale table; spectra.

## Topic 2: Optical coupling and efficiency

**What the paper does.** Product of absorber efficiency (FTS plus simulation), substrate and coating transmission at normal incidence, geometric filling, ηo from a pinhole calibration, and analysis efficiency.
**What standard practice requires.** Efficiency for the illumination actually used [C-001].
**Assessment.** Gap. No angular-acceptance term although dish light arrives up to 55.8° (B-01). The authors' notice also reports a numerical efficiency problem. Sound: each factor is plotted with a band, and energies outside FTS coverage are excluded.
**Claims affected.** B-01, B-02, B-03, D-03, D-04, D-05.
**What would close it.** Optical simulation or measurement against angle.

## Topic 3: Background model, blinding and selection

**What the paper does.** Coincidence veto, blinded on-focus pixels, median of 37 off-focus channels, two energy regimes split at 40 meV.
**What standard practice requires.** Equivalence of signal and sideband channels demonstrated [C-014].
**Assessment.** Sound design: simultaneous off-focus control and blinding of on-focus pixels. Gaps: unlensed pixels enter the model; common-mode time variation (F ≈ 12) against an independence assumption; a low-mass downward deviation not discussed; window and pulse-shape studies not shown.
**Claims affected.** C-02, C-03, D-02.
**What would close it.** Off-focus four-channel closure tests.

## Topic 4: Statistical inference

**What the paper does.** Extended unbinned PLR with nuisance constraints, toy-based intervals, PCL at −1σ, both constrained and unconstrained curves shown.
**What standard practice requires.** PCL at −1σ with the unconstrained limit shown [C-014].
**Assessment.** Sound for the hidden photon. The recoil limits' combination of counting and optimum-interval methods is not specified. It is also not stated whether Eq. 1's rate (whole dish) is taken per channel or for the four-channel sum (p.17 says "per channel").
**Claims affected.** D-04, D-07, E-05.
**What would close it.** Coverage plot; combination rule; wording of the per-channel normalization.

## Topic 5: Scattering model and overburden

**What the paper does.** DarkELF rates (Lindhard, long-wavelength plus incoherent phonons); ceilings at fixed plot limits.
**What standard practice requires.** A critical cross section for the site, mediator and threshold [C-007].
**Assessment.** Gap on attenuation. The rate model is a standard tool choice and the paper states its approximations.
**Claims affected.** E-03, E-04.
**What would close it.** Transport Monte Carlo.

## Topic 6: Internal consistency

Array counts (44 fabricated, 41 active, 37 + 4) are consistent. Eq. 1 prefactor does not recompute (B-06). Exposure is about 19% above the value from [C-001] (E-02). Stated dish area 5163 mm² against 2πR²(1 − cos 55.76°) = 5339 mm² for R = 44.08 mm; 5163 corresponds to 54.75° (3%, affects rate linearly). Methods Sec. 2.6 and Fig. 6 caption disagree on tuning (B-05). Refs. [21]/[25] and [22]/[26] are duplicates; [45] is not a limit paper.

## Topic 7: Availability

Code is cited with DOIs (not run here). Data are on request only.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code available | departs: data on request | Topic 7 |
| P-2 | uncertainties carried to limits | departs: acceptance, model form | Topics 1, 2 |
| P-3 | control and blinding | complies for hidden photon | C-04, Topic 3 |
| P-4 | processing described, robust | not enough detail to tell | A-10, C-05 |
| P-5 | evidence matches claim size | departs for record claims | D-03, D-06, F-01 |
| P-6 | values recompute | departs | B-06, E-02, F-03 |
| P-7 | samples, exclusions, scatter | not enough detail to tell | C-02, D-02 |
| P-8 | in-situ per-channel calibration | departs | Topic 1 |
| P-9 | efficiency for actual illumination | departs | Topic 2 |
| P-10 | sensitivity and PCL conventions | complies | Topic 4 |
| P-11 | attenuation computed | departs | Topic 5 |

## Effect on verdicts

No verdict changed.
