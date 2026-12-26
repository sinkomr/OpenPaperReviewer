# Methods deep-dive

## Topic 1: GB segmentation and tracking

**What the paper does.** U-Net trained on 1,000 synthetic images; association by proximity, overlap, geometry and junction connectivity; ambiguous matches rejected (Sec. 2.2, 2.4, S1). Validation on one Al-200 transient video.

**What standard practice requires.** Accuracy against hand tracing for the kind of image analysed [C-016].

**Assessment.** Sound: temporal association and displacement are checked against manual work, with numbers. Gap: nothing for Ni or Al-100; no segmentation metrics or association thresholds.

**Claims affected.** A-04 to A-07, A-11.

**What would close it.** Manual validation per material; thresholds and their effect.

## Topic 2: Registration and strain

**What the paper does.** RANSAC affine fit to tracked features; boundaries mapped to the reference frame; strain from the same transform (Eqs. 1–5).

**What standard practice requires.** A residual on a sample where nothing should move.

**Assessment.** Sound in design: separating global motion from migration is done explicitly. Gap: no residual velocity from the unloaded video (Fig. S3a); image-derived strain not compared with the gauge on the page.

**Claims affected.** A-08, A-09.

**What would close it.** Unloaded-video velocity distribution; both strain histories.

## Topic 3: From displacement to velocity

**What the paper does.** |net normal displacement|/interval, population mean, sliding window (S1); distance as its integral (S2).

**What standard practice requires.** The window stated and the zero-motion bias quantified; this is algebra (unverified judgement, no benchmark).

**Assessment.** Gap: window length, its overlap and per-set calibration are unstated. Sliding windows also make successive points dependent, which affects the Spearman values.

**Claims affected.** A-10, B-01 to B-04. The effect on the reported contrasts appears small (Fig. 3d stationary boundaries; Ni minimum in Fig. 5a).

**What would close it.** Δt per data set, velocity versus Δt, still-boundary control.

## Topic 4: Specimens and design

**What the paper does.** One film each of Ni, Al-100 and Al-200 as far as stated; thickness 100, 100, 200 nm; stresses estimated from earlier curves.

**What standard practice requires.** Replicates and one variable changed at a time.

**Assessment.** Gap: element, grain size, thickness and stress vary together.

**Claims affected.** B-05, B-06, C-06, C-07, E-01.

**What would close it.** Matched-thickness and matched-grain-size films, replicated.

## Topic 5: Geometry and junction analysis

**What the paper does.** Curvature with a Savitzky–Golay window of one fifth of segment length; opening-angle changes; u_n against projected junction travel T, with bootstrap intervals.

**What standard practice requires.** Processing that does not depend on the variable being correlated; dimensionless comparison across scales; errors-in-variables caveat [C-015].

**Assessment.** Sound: bootstrap intervals in Fig. 7b,c3. Gap: angle measurement length and number of junctions unstated; curvature window scales with L.

**Claims affected.** C-03, D-03 to D-07, D-09.

**What would close it.** State arm lengths; fixed curvature window; noise-corrected slopes.

## Topic 6: Availability

**What the paper does.** No data or code statement; Videos S1–S3 referenced but not supplied.

**What standard practice requires.** Deposited data and code or an explanation.

**Assessment.** Gap.

**Claims affected.** A-04, A-11.

**What would close it.** Deposit videos, tracks and code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | Topic 6 |
| P-2 | Videos and SI supplied | departs | Topic 6 |
| P-3 | Uncertainties on derived values | departs | B-03, C-05, D-02 |
| P-4 | Calibration per data set | departs | Topic 3 |
| P-5 | Null measurement velocity | departs | A-10 |
| P-6 | Independent, blinded validation | not enough detail to tell | A-06 |
| P-7 | Alternatives tested | departs | Topic 4 |
| P-8 | Processing windows given | departs | Topic 3 |
| P-9 | Robustness to windows | departs | A-10, C-03 |
| P-10 | Evidence proportionate | departs | C-07, E-01 |
| P-11 | Text, figures, captions agree | departs | D-04, A-07 |
| P-12 | Numbers recomputable | complies | A-07, A-12, B-03 |
| P-13 | Independent specimens stated | departs | Topic 4 |
| P-14 | Effect sizes and dependence | departs | B-02 |
| P-15 | Rectification bias | departs | A-10 |
| P-16 | Selection bias from subset | departs | A-05, A-11 |
| P-17 | Noise in predictor | departs | D-05 |
| P-18 | Projection through thickness | departs | A-11 |

## Effect on verdicts

No verdict changed.
