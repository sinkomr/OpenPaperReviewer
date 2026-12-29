# Methods

## Topic 1: DIC measurement and reduction

**What the paper does.** DICe on a reference and a driven image; unreliable points removed; centre fitted by Eq. (12); polar components; 50 annuli (Sec. 3.2, 4).

**What standard practice requires.** A static-pair noise floor, pixel scale and correlation settings (unverified judgement, P-11, P-12).

**Assessment.** Sound: full-field data with all points and annular scatter shown (Fig. 5), and a centre fit that makes axisymmetry testable. Gap: no noise floor, pixel scale, subset or step; units are left in pixels, although ro = 30 mm and re0 = 14 mm imply about 0.062 mm per pixel.

**Claims affected.** B-03, B-04, B-05, D-03.

**What would close it.** A 0 V to 0 V pair and the DIC settings.

## Topic 2: Specimen, electrodes and lead

**What the paper does.** Acrylic marker speckle; hydrogel discs on both faces; frame with 60 mm opening (Sec. 3.1).

**What standard practice requires.** Loading from electrodes and connections shown to be negligible (unverified judgement, P-14).

**Assessment.** Gap: Fig. 2 shows a wide black strip with a copper end lying from near the centre to the frame, not mentioned in the text. It can load the membrane, breaks axisymmetry and hides speckle; the straight-edged patches in Figs. 3-4 may be related (hypothesis). Electrode thickness and stiffness are not given. The interior field is nevertheless close to radial.

**Claims affected.** B-03, B-04, D-02.

**What would close it.** Describe the lead, mask its area, and give the electrode thickness.

## Topic 3: Loading protocol and replication

**What the paper does.** Voltage raised in 1000 V steps to 7000 V; one image after the voltage is applied (Sec. 3.2, 4).

**What standard practice requires.** Hold time and history for a viscoelastic film, and replicate specimens (P-13, P-10) [C-007].

**Assessment.** Gap: no hold time, time since prestretch, temperature or specimen count. Table 1 and the figures give one data set per voltage.

**Claims affected.** D-02, D-03, D-05.

**What would close it.** State the protocol; repeat on several specimens; record creep at fixed voltage.

## Topic 4: Stretch extraction and uncertainty

**What the paper does.** Slope for r0 < 2/3 re0; no uncertainties anywhere.

**What standard practice requires.** A stated fit and propagated uncertainty (P-2, P-6).

**Assessment.** Gap: the fit choice moves λe−1 between about 0.124 and 0.135 at 7 kV (review's fit to annular means). The bound scales as H0^-2 and about λo^2.3 near the quoted values; H0 is nominal and λo is taken from frame and sheet sizes.

**Claims affected.** B-05, D-02, D-03.

**What would close it.** Fit with intercept and uncertainty; measure thickness and prestretch from marks.

## Topic 5: Model comparison

**What the paper does.** λe from the disk, then Eqs. (10)-(11) in the annulus with no further parameter.

**What standard practice requires.** A comparison that can tell the model from alternatives.

**Assessment.** Sound as a kinematic check: no parameter is fitted to annulus data. It cannot separate constitutive laws, since Eq. (10) is the small-strain Lamé form (A-07), and no residuals or exact-solution comparison are shown.

**Claims affected.** A-07, C-01, C-03.

**What would close it.** Residual plot; compare the fixed μ/εr prediction of λe with voltage.

## Topic 6: Availability

**What the paper does.** No data or code statement.

**What standard practice requires.** Data for the main results, or a reason (P-1).

**Assessment.** Gap: the DIC fields are not available. Eqs. (10), (12) and (14) are explicit enough to re-implement.

**Claims affected.** none.

**What would close it.** Deposit images and DIC output.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 6 |
| P-2 | Uncertainties on headline values | departs | Topic 4; D-02 |
| P-3 | Calibration described | not enough detail to tell | Topics 1, 4 |
| P-4 | Zero-effect comparison | not enough detail to tell | Topic 1; B-01 |
| P-5 | Alternatives tested | departs | Topic 5; C-03 |
| P-6 | Processing described and robust | departs | Topic 4; B-05, B-07 |
| P-7 | Internal consistency | departs | B-06, B-08 |
| P-8 | Derived numbers recompute | departs | A-03, D-04; Table 1 complies (D-03) |
| P-9 | Conclusions match results | complies | D-02, C-03 |
| P-10 | Specimen count stated | departs | Topic 3 |
| P-11 | DIC noise floor | departs | Topic 1 |
| P-12 | DIC settings | departs | Topic 1 |
| P-13 | Loading protocol and hold time | departs | Topic 3 |
| P-14 | Electrode and lead stiffness | departs | Topic 2 |

## Effect on verdicts

No verdict changed.
