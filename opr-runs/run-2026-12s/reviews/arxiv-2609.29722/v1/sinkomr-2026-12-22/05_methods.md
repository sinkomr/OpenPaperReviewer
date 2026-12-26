# Methods deep-dive

## Topic 1: FEM anticrossing extraction

**What the paper does.** Eigenfrequencies of an 11a coupled supercell at fixed k_x, symmetry labels, cubic-spline branches (s = 0), minimum separation (Secs. II.B, II.C; App. A, C).

**What standard practice requires.** Verification of discretization error, by refinement and error estimation [C-006]; a statement of how a finite-cell splitting relates to the coupling (judgement, no source).

**Assessment.** Gap. The procedure is clearly described and Fig. 3 shows clean crossings. No mesh or tolerance study is reported, although quoted splittings reach a few 1e-5 MHz near 3 GHz. 2g scales as 1/sqrt(N) with supercell length, which is not stated. Elastic constants, crystal orientation and piezoelectricity are not given.

**Claims affected.** A-01, B-01, D-01.

**What would close it.** A convergence table for the largest and smallest splittings at two N and two meshes; the material constants.

## Topic 2: Overlap metric and correlation analysis

**What the paper does.** η over two islands, energy-normalized fields, multiplied by √m_eff; Pearson r per σz class; ASA excluded (Sec. III.B, Fig. 4).

**What standard practice requires.** Show sensitivity to exclusions and metric choices, and test a fitted rule on data not used to build it (judgement).

**Assessment.** Gap. The exclusion is disclosed and the printed r values reproduce. Sensitivity is not shown: r = 0.11 over all 16 entries; η has no first-principles link to the splitting; V_OR is not varied.

**Claims affected.** B-05, B-06, F-01, C-07.

**What would close it.** The strain–stiffness perturbation integral for all crossings, plus an out-of-sample test.

## Topic 3: Distance-dependence fits

**What the paper does.** Two-parameter exponential over three separations (Sec. III.D, Table II).

**What standard practice requires.** Fit quality judged on the scale of the data, here logarithmic, with residuals (judgement).

**Assessment.** Gap. AAS at M3 misses its curve by about 70 times; A is an extrapolation to d = 0. The paper does caution that three points give a compact description only.

**Claims affected.** D-01, D-02.

**What would close it.** Log-space fits, more separations, tabulated 2g(M2, M3).

## Topic 4: QD read-out and line analysis

**What the paper does.** Time-integrated µPL on a single QD per position under 2 µs SAW pulses; ΔE from a 'Lorentzian profile' fit; Lorentzian fit of ΔE(f) (App. E).

**What standard practice requires.** A sinusoidally modulated Lorentzian, so ΔE is an amplitude [C-003], [C-004]; a linewidth not limited by the drive spectrum (Fourier limit, calculation).

**Assessment.** Gap in description, sound in principle. The local probe is well suited and the resonance is clear. Not stated: line-shape model, fixed intrinsic width, laser–pulse synchronization (the duty cycle is 10%), uncertainty on f and Q.

**Claims affected.** E-04, E-05.

**What would close it.** State the model and timing; show spectra on and off resonance with fits; vary pulse length.

## Topic 5: Controls for cavity–waveguide coupling

**What the paper does.** QD reference points on the PhC and on the waveguide (App. F); one cavity–waveguide separation; cavity scan 390–405 MHz at 27 dBm, others at 25 dBm.

**What standard practice requires.** A measurement that changes with the coupling, such as loaded Q against separation [C-002].

**Assessment.** Gap. The two reference points are useful and show the gap works at one PhC location. They do not separate drive through the guide from leakage through the barrier. The FEM coupling implies a waveguide-loading width of order 1–2 kHz (claim E-10), far below what is measured.

**Claims affected.** E-10, E-11, E-12.

**What would close it.** A separation series or an interrupted-waveguide device; a wider cavity scan.

## Topic 6: Transfer between simulation and device

**What the paper does.** Scaling analysis on a GHz design; experiment on a sub-GHz design with different proportions (d/a 0.055 against 0.29 in Ref. 43 [C-001]).

**What standard practice requires.** Simulate the fabricated geometry for every quantity compared with it (judgement).

**Assessment.** Gap. Waveguide bands and one cavity mode are computed for the device; its cavity spectrum, overlaps and tolerances are not. The experiment does not test the overlap rule.

**Claims affected.** E-11, E-12, F-01.

**What would close it.** The full L2 mode list and crossings for the measured dimensions.

## Topic 7: Availability and consistency

**What the paper does.** No data or code statement. Some internal mismatches.

**What standard practice requires.** Data or a reason why not; consistent numbers.

**Assessment.** Gap: L1 count (13 vs 14), Fig. 5 k values, the 104° phase, Fig. 8 caption cut off, Fig. 10 labels d/2 against caption h/2.

**Claims affected.** A-02, C-04.

**What would close it.** Corrections and deposited mesh files and eigenfrequencies.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code available | departs | Topic 7 |
| P-2 | analysis reproducible | departs | Topics 1, 4 |
| P-3 | uncertainties stated | departs | E-05, E-12 |
| P-4 | uncertainties in comparisons | departs | E-06, E-12 |
| P-5 | coupling-absent control | departs | E-10 |
| P-6 | alternatives measured | departs | E-02, E-10 |
| P-7 | processing described | not enough detail to tell | Topic 4; D-01 |
| P-8 | robustness to choices | departs | B-05, D-01 |
| P-9 | conclusions match results | departs | B-06, F-01 |
| P-10 | second line of evidence | departs | E-10 |
| P-11 | values beyond limits | complies | none found |
| P-12 | counts and captions agree | departs | A-02, C-06 |
| P-13 | numbers recompute | departs | B-05 reproduces; C-04 does not |
| P-14 | figures show what text says | departs | D-01, E-08 |
| P-15 | number of devices and QDs | departs | E-04 |
| P-16 | exclusion rules | departs | B-04 |
| P-17 | FEM convergence | departs | Topic 1 |
| P-18 | supercell normalization | departs | A-01 |
| P-19 | modulated line-shape model | not enough detail to tell | Topic 4 |
| P-20 | separation or linewidth evidence of coupling | departs | Topic 5 |
| P-21 | pulse bandwidth | departs | E-05 |

## Effect on verdicts

No verdict changed.
