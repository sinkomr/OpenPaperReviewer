# Phase 5: Methods deep-dive

## Topic 1: REXS measurement
**What the paper does.** Transmission small-angle REXS at Fe L2,3, LCP/RCP, room temperature (Sec. III, Figs. 2, 4).
**What standard practice requires.** A stated polarization degree and handedness calibration, as in [C-004]; full polarization analysis is an extra, used in [C-003].
**Assessment.** Sound in its core: the ±Q sign reversal is a strong internal control, and the sum spectra match. Gap: no lamella thickness, polarization degree, energy resolution, normalization, background treatment, beamline per data set, sample identity, repeats or uncertainties. The Fig. 2 images are labelled 709 eV, where Fig. 4 has intensity near background (≈0.1e3 of a 1.85e3 peak) and near-zero dichroism, yet Fig. 2(c) shows strong dichroism; an energy-scale offset between data sets is one possibility.
**Claims affected.** B-02 to B-05.
**What would close it.** A methods table with these items and the energy calibration of each data set.

## Topic 2: Spectral calculation
**What the paper does.** Single-ion EDRIXS with point-charge crystal field, adjustable molecular field, four cycloid phases (App. C); a separate one-electron model for the pictures (S2).
**What standard practice requires.** Comparison over both edges, stated fit criterion, sensitivity to adjusted parameters.
**Assessment.** Sound: parameters are listed, scattering factors per phase are shown (Fig. 8b), and the algebra of (A1)-(A5) checks. A digitization of Fig. 8(b) reproduces the signs of the calculated ΔI. Gap: the L2 dichroism disagrees with experiment; "best agreement" for 5 meV is asserted without a scan; four phases cannot represent the third harmonic of t_z; the relative scale of spin canting and t_z is left to the single-ion model and is not compared with the measured canting; at sin2theta = 0.028 and max|f_z|/max|f_y| = 0.028 (digitized) the z-channel carries about three times the integrated intensity of the y-channel, so in this model the satellites are mostly from the z component, which the paper does not say.
**Claims affected.** D-06, E-01 to E-04, G-02.
**What would close it.** Operator decomposition, parameter scan, many-phase sampling.

## Topic 3: Internal consistency of the calculated panels
**What the paper does.** Fig. 6 compares model structures; Fig. S3 varies strain.
**What standard practice requires.** Panels consistent with each other and with the stated structure.
**Assessment.** Gap. Fig. 6(e), "only spin moments", peaks at 711.9 eV with L2 about 0.85 of L3. That matches |f_z|^2 of Fig. 8(b) (L2/L3 0.96, peaks 711.8 and 724.0) and not |f_y|^2 (L2/L3 0.08, peak 710.5), although the canted spin is along y. The absence of dichroism for a single component does not depend on this. Fig. 6(d) gives zero intensity for the AF cycloid, which with rotated octahedra should carry t_z.
**Claims affected.** C-01, C-02 (note), C-03, E-03.
**What would close it.** State the input of each panel and correct 6(e) or 6(d) as needed.

## Topic 4: Lamella preparation and domain selection
**What the paper does.** Ga FIB with low-kV finish; rigid and soft mounts (App. B); MuMax3.
**What standard practice requires.** Sample identity per figure; simulation parameters matched to the material with length scales.
**Assessment.** Sound: a mounting comparison is shown. Gap: one sample each, strain not measured, unphysical-looking micromagnetic parameters, no scale bar.
**Claims affected.** F-01, F-03 to F-05.
**What would close it.** Strain estimate, q scales, parameter justification.

## Topic 5: Data and code availability
**What the paper does.** No statement.
**What standard practice requires.** A repository or a statement.
**Assessment.** Gap.
**Claims affected.** none.
**What would close it.** Deposit spectra, images and EDRIXS inputs.

## Checklist close-out
| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 5 |
| P-2 | Uncertainties and calibration | departs | Topic 1 |
| P-3 | Controls and nulls | complies (±Q); no off-resonance image | B-02, B-03; Topic 1 |
| P-4 | Data processing described | departs | Topic 1 |
| P-5 | Evidence proportionate to AMD attribution | departs | G-02 |
| P-6 | Text, figures, supplement agree | departs | Topic 3; B-05, F-05 |
| P-7 | Repeats and sample numbers | not enough detail to tell | Topic 1 |
| P-8 | Circular polarization established | not enough detail to tell | Topic 1 |
| P-9 | Scattered polarization analysis | departs (optional) | G-02 |
| P-10 | Comparison over both edges, sensitivity | departs | E-02, F-05 |
| P-11 | T_z separated from other dipoles | departs | D-05, G-02 |
| P-12 | Simulation parameters and scale | departs | F-03 |

## Effect on verdicts
No verdict changed.
