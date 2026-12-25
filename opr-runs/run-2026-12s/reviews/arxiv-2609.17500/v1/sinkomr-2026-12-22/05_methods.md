# Methods deep-dive

## Topic 1: Double-helicity CD-ARPES as a Berry-curvature probe
**What the paper does.** D = difference of probe CD for two pump helicities, symmetrized in kx (Methods; SM I).
**What standard practice requires.** A stated model or test of matrix-element and final-state effects, since circular dichroism depends on photon energy and final state [C-008], [C-004].
**Assessment.** Sound: the four-term decomposition, the two-band algebra, the linear-pump null. Gap: matrix elements, occupation, dE weighting and Floquet-Volkov interference are not quantified; one probe photon energy.
**Claims affected.** A-04, E-02. **What would close it.** A one-step or Floquet-Volkov photoemission calculation of D; a second probe energy.

## Topic 2: Floquet calculation
**What the paper does.** Dirac model, Peierls drive, Kubo Berry curvature weighted by harmonic weight, Gaussian broadened (SM II).
**What standard practice requires.** Parameters that reproduce the figures, and a comparison of the simulated observable with data.
**Assessment.** The equations are correct as written. Gap: Fig. 3D is not reproduced at the stated drive. Test by this review: eigenvectors of Eq. 23 with 15 harmonics at ky = 0 on a 0.001 1/A grid; Eq. 24; two physical states per k (one quasienergy zone), Eq. 26; Gaussian broadening sigma_E 6-40 meV and sigma_k 0.003-0.01 1/A scanned. Cosine similarity with pixel values of the published panels: Fig. 3D 0.56 at beta 0.26, 0.93 at beta 0.60; Fig. 3C 0.96 at beta 0.29, 0.94 at 0.13. A second implementation in Phase 7 gave 0.54 and 0.87 for Fig. 3D, and 0.88 and 0.87 for Fig. 3C. Truncation and broadening are not stated; the Dirac-gap formula, 18 meV at beta 0.26, is independent of both. No occupation or dE weighting; no quantitative comparison with D.
**Claims affected.** C-04, C-05, C-02. **What would close it.** Release the code; simulate Eq. 14 and apply the same boxes.

## Topic 3: Acquisition, normalization and processing of D
**What the paper does.** Four helicity combinations; symmetrization; smooth-looking D maps; 2D curvature.
**What standard practice requires.** Stated normalization, order of acquisition, smoothing parameters, noise level and raw data (core cards C-PROCESSING, C-UNCERTAINTY).
**Assessment.** Gap: none of these is stated. D is a double difference, so a flux or position difference between pump helicities multiplies the probe dichroism into D. D is one-signed above E_F, which may be such a background or may be real; the paper does not discuss it.
**Claims affected.** A-07, B-01, B-02, D-04. **What would close it.** Negative-delay D, unsymmetrized maps, repeat scans.

## Topic 4: ROI ratios and peak fits
**What the paper does.** Fixed boxes (Figs. 3, 4, at different positions); one- or two-Lorentzian fits.
**What standard practice requires.** Sensitivity to box and model choice; fit criterion; uncertainties.
**Assessment.** Gap: ratios without error bars; boxes that do not follow moving features; no criterion for one versus two peaks; Fig. 4 fluence unstated.
**Claims affected.** C-01, C-02, D-01, D-02, D-04, D-08. **What would close it.** Feature-following integrals with uncertainties and upper limits on the splitting.

## Topic 5: Samples, calibration and consistency
**What the paper does.** Bi2Se3 (37:63 growth), in-situ cleaved, 10.5 K, resolution better than 15 meV.
**Assessment.** Sound: instrument description and field estimate. Gap: the Dirac point sits near -0.215 (Fig. 2), about -0.25 (Fig. 3, from D lobes and model), -0.21 (Fig. 4) and -0.37 eV (Fig. S1) with no statement of which cleave or sample each is; no number of repeats; spot size and time zero not described.
**Claims affected.** A-08, C-01. **What would close it.** A table of data sets with sample, fluence and Dirac-point energy.

## Topic 6: Availability
**Assessment.** A data deposit is named without identifier; no code. **Claims affected.** E-04, C-04.

## Checklist close-out
| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data with identifier | departs | E-04 |
| P-2 | code or full detail | departs | C-04; Topic 2 |
| P-3 | uncertainties | departs | C-01, D-02; Topic 4 |
| P-4 | fluence and time zero calibration | not enough detail to tell | C-03; Topic 5 |
| P-5 | null control | complies | A-08 |
| P-6 | alternatives measured | departs | A-04, E-01 |
| P-7 | processing and raw data | departs | A-07; Topic 3 |
| P-8 | robustness to choices | departs | C-02, D-01 |
| P-9 | evidence for tier 3 | departs | A-04, E-02 |
| P-10 | conclusions match results | departs | D-03, E-02 |
| P-11 | same samples and values | departs | Topic 5 |
| P-12 | numbers recompute | departs | C-04; B-02 |
| P-13 | figures show what text says | departs | D-09, B-01 |
| P-14 | separate data separate | complies | Figs. 2, 4, S1 show visibly different noise; no duplication noticed |
| P-15 | repeats and scatter | not enough detail to tell | Topic 5 |
| P-16 | analysis choices disclosed | departs | Topic 4 |
| P-17 | final-state dependence | departs | A-04; Topic 1 |
| P-18 | Floquet-Volkov interference | departs | A-04, A-05 |
| P-19 | calculation reproducible and compared | departs | C-04, C-05 |
| P-20 | gap versus predicted gap | departs | D-01 |

## Effect on verdicts
No verdict changed.
