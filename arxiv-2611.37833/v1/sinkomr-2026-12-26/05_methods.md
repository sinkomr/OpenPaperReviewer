# Phase 5: Methods deep-dive

## Topic 1: What the Fourier-plane homodyne signal measures

**What the paper does.** Subtracts reference from interference images, azimuthally averages, divides by N and the probe field, and reads the peak-to-dip half-difference C as a structure-factor measure (Eqs. 1–4).

**What standard practice requires.** Separate the coherent (mean-density) field, which a homodyne signal detects, from incoherent scattering, which carries fluctuations and Bose stimulation [C-001] [C-005].

**Assessment.** Gap. The detection itself is a sound dispersive measurement with a passive annular reference. The interpretation assigns it to the wrong part of the scattered light.

**Claims affected.** A-04, B-02, B-04, C-07, E-01, E-02, F-02.

**What would close it.** Forward-model C from the measured density alone; or detect the fluctuating light (variance, or intensity outside the coherent diffraction pattern).

## Topic 2: Normalization and intensity calibration

**What the paper does.** Monitor-spot ratio corrects probe power between sequential shots; A is normalised by N and probe intensity (Eq. 3).

**What standard practice requires.** The normalised observable is independent of probe power and exposure; corrections are shown with units.

**Assessment.** The monitor-spot correction is demonstrated on atom-free pairs (RMS 1.43 → 0.06). Gaps: Fig. S3 shows C² growing with exposure time, against the definition; the Fig. 2 inset has temperature-ordered offsets far from the ring; how peaks and dips are located (triangles) is not described; the RMS values have no units.

**Claims affected.** A-07, B-03, C-02.

**What would close it.** Define C as plotted in Fig. S3; show exposure and intensity independence; show raw and calibrated profiles with atoms.

## Topic 3: Sample characterization and atom number

**What the paper does.** Varies trap depth; T/Tc from a Gaussian fit (thermal) or (1 − N0/N)^{1/3} (condensed).

**What standard practice requires.** N, T, trap frequencies and Tc for every point, with uncertainties carried into derived quantities.

**Assessment.** Gap. Only one N (1.6×10⁵ at 100 nK) is given, although N divides A and the inset abscissa; inverting that abscissa suggests N changes by a factor of about 3.4 across it. Horizontal bars exclude Tc calibration uncertainty, as the paper states. The ideal-gas relation for T/Tc ignores interaction and finite-size shifts.

**Claims affected.** C-06, C-07, B-06.

**What would close it.** A table of N, T, N0/N and trap frequencies per point.

## Topic 4: Simulation and fitting

**What the paper does.** Hartree-Fock densities, g(2) after [27], a density term scaled to the hottest point, then a fitted structure-factor term (Supp. III).

**What standard practice requires.** A prediction with at most one overall calibration, compared with an ideal-gas and a no-statistics case [C-003].

**Assessment.** Gap. Two adjusted scales, one unreported; the dashed curve of Fig. 3 matches the uniform-beam curve although the probe is annular. The paper does usefully show the density-only curve (Fig. S6), which lets a reader see how large that term is, and shows that the two probe geometries differ little.

**Claims affected.** C-05, C-04.

**What would close it.** Absolute prediction from measured N, T and trap; residuals.

## Topic 5: Effective optical depth and controls

**What the paper does.** Disc-integrated transmission (Eq. 5), minus a 1 µK sample, per atom.

**What standard practice requires.** Lensing modelled for a finite aperture [C-002]; a control separating refraction and absorption.

**Assessment.** Gap. An estimated phase shift of about 3 rad for the coldest cloud makes refraction out of the disc a live explanation. The hot-gas subtraction is a sensible baseline but does not address density-dependent effects.

**Claims affected.** D-03, E-01.

**What would close it.** Paraxial propagation through each density profile; detuning scan.

## Topic 6: Probe perturbation

**What the paper does.** 10 µs pulses at I/Isat = 9, 750 MHz detuning.

**What standard practice requires.** Few scattered photons per atom relative to the sample's energy scale, stated [C-003].

**Assessment.** Gap. About 3 photons per atom at peak intensity (with Γ = 2π × 29.1 MHz [C-008]), about 2 µK of recoil energy per atom against 100 nK. The density distribution barely moves in 10 µs, but the momentum distribution changes.

**Claims affected.** A-07, E-01.

**What would close it.** Time-of-flight temperature after the pulse; signal against intensity.

## Topic 7: Statistics and availability

**What the paper does.** 50 repetitions per point (20 in Figs. S2, S3), standard-deviation bars; data "available on the Peking University Open Research Data Platform".

**What standard practice requires.** Sample size and error-bar meaning stated; data findable by identifier; analysis described or shared.

**Assessment.** Repetitions and error bars are clearly defined and the scatter looks in keeping with them. Gap: no data identifier or link, no code.

**Claims affected.** none.

**What would close it.** A DOI for the data and the simulation and analysis code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code retrievable | departs | Topic 7 |
| P-2 | Uncertainties carried through | departs | Topics 3, 4; C-06 |
| P-3 | Control without the effect | departs | E-01, E-02 |
| P-4 | Ordinary alternatives excluded | departs | E-01, D-03 |
| P-5 | Processing steps described | not enough detail to tell | Topic 2 |
| P-6 | Second independent line | departs (OD shares the density dependence) | D-01, D-03 |
| P-7 | Conclusions matched to results | departs | E-01, E-02, F-02 |
| P-8 | Consistent definitions and numbers | departs (Dtot, Fig. S3, Eq. S3 vs Fig. S5, inset abscissa) | A-07, B-06, C-06 |
| P-9 | Sample sizes and error bars | complies | Topic 7 |
| P-10 | Coherent and incoherent separated | departs | Topic 1 |
| P-11 | Probe perturbation small | departs | Topic 6 |
| P-12 | Signal independent of exposure | departs | A-07 |
| P-13 | Ideal and interacting predictions | departs | Topic 4 |
| P-14 | Lensing modelled for OD | departs | Topic 5 |

## Effect on verdicts

No verdict changed.
