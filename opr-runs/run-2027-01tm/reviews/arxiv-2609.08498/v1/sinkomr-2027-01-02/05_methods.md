# Methods deep-dive

## Topic 1: Field source and its calibration

**What the paper does.** Coil of Table I, Hall-sensor profile and current sweep against finite-element analysis (Sec. II, Fig. 1).

**What standard practice requires.** A measured field at the sample, agreement with the model, and the geometry needed to rebuild it.

**Assessment.** Sound for the field itself: a loop-sum Biot-Savart calculation from Table I reproduces Fig. 1(d,e) when the sample is 3.0 mm above the coil centre (10.6 mT at 0.2 A; 7.8 mT at z = 1.35 mm). Gap: the sample height is not stated. The first focal field moves from 4.5 to 5.5 mT (0 V) as that height goes from 1.5 to 3.0 mm.

**Claims affected.** A-01, A-04, B-04.

**What would close it.** State the sample height and its tolerance.

## Topic 2: Trajectory model

**What the paper does.** Runge-Kutta integration in the FEA field plus a uniform bias field (Sec. III); Ekin between 0.7 and 1.7 eV; θf scaled to the zero-field data (Sec. IV).

**What standard practice requires.** With bias ARPES the accelerating voltage includes the sample-analyzer work-function difference, and kinetic energy at the sample differs from that at the detector [C-002].

**Assessment.** Gap. The paper gives 6 eV photons and a sample work function of about 5.5 eV, so an electron at EF leaves the surface with about 0.5 eV, yet the simulations use 1.7 eV (the value referred to an analyzer work function of about 4.3 eV). The text does not say how the 1.2 V difference is treated. In a test with the whole difference placed in the uniform field (0.5 eV initial, +1.2 V; sample 2.3 mm above coil centre) the first focal field falls from 6.5 to 4.7 mT at 20 V and from 9.0 to 7.3 mT at 80 V. That is an upper bound on the effect: if the contact field is confined close to the sample the change is much smaller, and the measured points agree with the 1.7 eV curves of Fig. 5. Separately, Fig. 2(e) and Fig. 5(a,g) do not use the same focal fields (B-04).

**Claims affected.** B-04, C-02, D-01.

**What would close it.** State the energy reference, work-function treatment, sample height, angle definition (velocity or position) and scale factor, and use one set for all figures.

## Topic 3: Angle-correction processing

**What the paper does.** Correction matrices on a grid of (θi, Ekin, B), linear interpolation, resampling of the whole cube (Eqs. (4), (5), Sec. IV). Raw and corrected data are shown side by side (Fig. 5).

**What standard practice requires.** A repeatable description, treatment of the intensity Jacobian, centring, and an error estimate.

**Assessment.** Showing raw beside corrected data is sound. Gap: the scale factor, pattern centring, φ zero and any intensity Jacobian are not described; there is no data or code statement.

**Claims affected.** D-01, D-02, D-03, D-04, E-02.

**What would close it.** Release of cubes and code, or those parameters in text.

## Topic 4: Broadening and resolution

**What the paper does.** Δθ = (ΔθB² − Δθ0²)^0.5 at kF, compared with a simulated curve (Fig. 5(b,h)); a 1.2° convolution control (Fig. 6).

**What standard practice requires.** The same width measure for data and model, uncertainties with their origin, and an instrument resolution measurement.

**Assessment.** The convolution control is sound. Gaps: the simulated width's definition is not given; the 20 V curve does not match the −4.3 and −5.4 mT points; error bars are unexplained; the quoted 1 meV and 0.001 Å−1 are not shown.

**Claims affected.** A-02, A-03, D-06, D-07, D-08, D-09.

**What would close it.** Defined widths, a spot-size measurement, a gold-edge and sharp-feature test.

## Topic 5: Samples and replication

**What the paper does.** Two samples, one per bias and polarisation (Sec. IV).

**What standard practice requires.** For an instrument demonstration, a few settings and samples are usual; the conditions should be separable.

**Assessment.** Sound for the demonstration. Bias, sample and polarisation change together, so differences between the two series cannot be assigned to bias alone; repeats at one field (including sign reversal on one sample) are not shown.

**Claims affected.** C-03, D-03.

**What would close it.** Both field signs on one sample.

## Topic 6: Circular dichroism

**What the paper does.** Left minus right circular intensity on corrected cubes at 0, 3.6, 6.7 mT (Fig. 7).

**What standard practice requires.** Separation of geometric and final-state contributions before a spin or orbital reading [C-003].

**Assessment.** Sound as a qualitative consistency test of the correction; gap for any statement about spin or field coupling, since a single photon energy and geometry are used and the expected Zeeman scale is about 10 µeV [C-004].

**Claims affected.** E-01, E-02, E-03.

**What would close it.** A difference map between fields; a system with a resolvable field effect.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 3 |
| P-2 | Analysis repeatable | departs | Topics 2, 3 |
| P-3 | Uncertainties on headline values | departs | D-01, D-06 |
| P-4 | Uncertainties propagated | not enough detail to tell | D-08; Topic 4 |
| P-5 | Calibrations described | departs | A-02, A-03; Topic 4 |
| P-6 | Null comparison | complies | D-10, E-02 |
| P-7 | Alternatives measured | departs | D-04, D-09 |
| P-8 | Processing steps described | departs | Topic 3 |
| P-9 | Raw beside processed | complies | Fig. 5; D-01 |
| P-10 | Robust to processing choices | not enough detail to tell | Topic 3 |
| P-11 | Independent support | departs | C-04, F-01 |
| P-12 | Conclusions match results | departs | D-07, E-03, F-03 |
| P-13 | Values beyond limits | complies | no such value found; A-02 unverified |
| P-14 | Same values everywhere | departs | B-04, D-02, D-03 |
| P-15 | Numbers recompute | complies | A-01, A-04, A-05, B-02, B-05 |
| P-16 | Figures show what text says | departs | B-06; Fig. 5(k) label |
| P-17 | Separate panels, separate data | complies | no repeated data seen in Figs. 5-7 |
| P-18 | Number of samples and repeats | complies | Topic 5 |
| P-19 | Effect sizes with uncertainties | departs | E-02, D-02 |
| P-20 | Selection disclosed | not enough detail to tell | Topic 5 |
| P-21 | Scatter fits method | complies | C-02; D-08 for the curve mismatch |
| P-22 | Work-function difference in bias model | not enough detail to tell | Topic 2 |
| P-23 | Artefacts separated from intrinsic changes | complies | D-10 |
| P-24 | Effect size against resolution | departs | D-11, E-03 |
| P-25 | CD separated from final-state effects | departs | Topic 6 |
| P-26 | Model tested beyond normalisation | complies | C-02 (field dependence); D-08 fails at 20 V |

## Effect on verdicts

No verdict changed.
