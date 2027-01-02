# 05 Methods

## Topic 1: 2D lattice indexing

**What the paper does.** Synchrotron SAXS on magnetically aligned samples; two parameters (rectangular) or three (oblique) fixed from chosen reflections, the rest used as tests (SI Note 1, Tables 2-10).

**What standard practice requires.** Every reflection indexed within the spacing precision, and the highest-symmetry cell consistent with the data unless intensities require lower symmetry; [C-001] rejects oblique cells by the (h,k)/(−h,k) test.

**Assessment.** Sound for n = 9-15: three test reflections agree, mostly to 0.5 %. For n = 16, 17 the metric is nearly rectangular; oblique symmetry follows for 16 from the intensities (D-01), which the paper does not argue. Gap: (31) of 16 misses by 2-4 % and (31̄) of 17 by 4-5 %. No peak-position uncertainties are given.

**Claims affected.** C-04, D-01, D-02

**What would close it.** A refit of 17 with all reflections; a stated intensity argument for oblique symmetry.

## Topic 2: Tilt, spacing and offset analysis

**What the paper does.** β is half the azimuthal angle between split spots; L_app = d/cos β; δ compares it with a single DFT length.

**What standard practice requires.** Uncertainty on β, d and L_mol, carried into δ.

**Assessment.** Sound for the large changes (steps of 5-10 points in δ). Gap for the sign of δ at a few percent.

**Claims affected.** B-06, C-01

**What would close it.** Error bars and a conformer range for L_mol.

## Topic 3: Polar characterization (PRC, BDS, SHG)

**What the paper does.** Triangular-wave current for 12, 13, 16; permittivity for all n; field SHG for 13.

**What standard practice requires.** Peaks on both ramps, integrated polarization, electrode area and frequency; [C-006] reports Ps values.

**Assessment.** Sound for the AFE character of the three compounds. Gap: no Ps, no electrode area in the Methods, "switching time" is a peak position, no traces for n ≤ 8.

**Claims affected.** C-05, C-06, D-04, B-10

**What would close it.** Ps(T) and traces for a short homolog and for 17.

## Topic 4: Molecular dynamics

**What the paper does.** GAFF/RESP; eight pre-built columns of set polarity; box angle 66° for 16; molecule number chosen to fit a, b.

**What standard practice requires.** A model tested against something it was not built from.

**Assessment.** Gap. The runs show the built structure is maintained; they do not select it. Densities and relaxed box angle are not reported. 100 ns, one run per start.

**Claims affected.** E-02, E-03, E-04, F-01

**What would close it.** Free-cell simulations from unmodulated starts; comparison of simulated diffraction with measurement.

## Topic 5: Internal consistency of tables, figures and labels

**What the paper does.** Values appear in text, figures and SI tables.

**What standard practice requires.** One value per quantity.

**Assessment.** Gaps: Fig. 7k plots d10 and d01 as a and b; SI Table 6 interchanges a and b relative to Fig. 6f; Fig. 7g labels two peaks (40); the oblique phase is SmC in Fig. 1c and SmA in SI Figs. 10, 61; SI Fig. 9 prints "−xx kJ/mol".

**Claims affected.** C-04, D-08, D-06

**What would close it.** Correct the figures and tables.

## Topic 6: Data availability and replication

**What the paper does.** Data "within the paper and its supplementary information files"; other information on request.

**What standard practice requires.** Data for main results in a repository; number of independent samples stated.

**Assessment.** Gap, optional for the conclusions: no raw patterns or traces deposited; replication not stated.

**Claims affected.** none

**What would close it.** Deposit 2D patterns, PRC traces and MD inputs.
## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data location | departs | Topic 6 |
| P-2 | analysis repeatable | complies | Topic 1 |
| P-3 | uncertainties stated | departs | Topics 1-2 |
| P-4 | uncertainty propagation | departs | claim B-06 |
| P-5 | calibration | complies | XRD calibrated with silver behenate |
| P-6 | null controls | not enough detail to tell | claim C-03; Topic 3 |
| P-7 | alternatives measured | departs | claims B-04, F-01 |
| P-8 | processing described | complies | Methods p. 19 |
| P-9 | raw patterns shown | complies | Figs. 2-7 |
| P-10 | robust to choices | departs | claim D-02 |
| P-11 | independent lines | complies | claims C-05, C-04 |
| P-12 | conclusions matched | departs | claim F-01 |
| P-13 | consistent samples | departs | claim A-07; Topic 5 |
| P-14 | numbers recompute | departs | claims D-08, E-05 |
| P-15 | figures match text | departs | Topic 5 |
| P-16 | replication stated | departs | Topic 6 |
| P-17 | oblique versus rectangular | departs | claim D-01 (shown by the data, not argued) |
| P-18 | surplus reflections fit | departs | claim D-02 (complies for n = 9-15) |
| P-19 | two peaks and Ps | departs | Topic 3 |
| P-20 | tilt tied to length with error | departs | claim B-06 |
| P-21 | MD tests model | departs | claim F-01 |
| P-22 | MD unused observable | departs | claim F-01 |

## Effect on verdicts

No verdict changed.
