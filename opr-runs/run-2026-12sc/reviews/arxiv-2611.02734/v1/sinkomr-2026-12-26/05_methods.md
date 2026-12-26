# Phase 5: Methods deep-dive

## Topic 1: Signal normalization and DPDM polarization

**What the paper does.** Eq. (1) with α = 1/3, "assuming randomly oriented DPDM polarization" (Sect. 1). Location, date and antenna azimuth are recorded (Sect. 4) but not used in the limit.

**What standard practice requires.** Caputo et al. treat random and fixed polarization as bounding cases; for fixed polarization the conversion factor depends on duration, latitude and orientation [C-001].

**Assessment.** Gap. Calculation of this review: antenna axis a(t) horizontal at azimuth 97°, latitude 35.03°, rotating with the Earth over 53 min; q = time average of (e·a)² for a fixed unit vector e; 400,000 isotropic draws of e. Solve mean over e of Φ(−q P0/σ) = 0.05 [C-001, Eq. (33)]. Result: P0/σ gives an effective α = −Φ⁻¹(0.05)/(P0/σ) = 0.031, against 0.333 for random polarization. The χ bound scales by the square root of the ratio of the required P0: 3.3. Check: the same code at zero duration gives α = 0.024, against the source's 0.025. At one day it would be 0.20 (factor 1.3). The result does not depend on the start time, since e is isotropic. It assumes Gaussian noise and continuous data.

**Claims affected.** D-01, D-02.

**What would close it.** A second limit curve for fixed polarization.

## Topic 2: Calibration and optical path

**What the paper does.** Hot/cold loads before and after; HFSS beam checked by VNA measurement (Sect. 3).

**What standard practice requires.** Loads placed so that the calibration covers the path to the conversion surface, or the path's loss and reflections measured [unverified judgement, P-17].

**Assessment.** Sound for gain, noise temperature and beam shape. Gap: load positions are unstated; window, insulation and plate–horn reflections are not in Table 1. Estimate (assumption: amplitude reflection r of horn plus window 0.05–0.15, plate ≈1): a narrow line's received power varies by about ±2r with frequency and distance, period c/(2 × 0.21 m) = 0.71 GHz, giving ±r, 5–15%, in χ. It scales linearly with the assumed r. A plate-distance scan would show it.

**Claims affected.** C-05.

**What would close it.** State load positions; vary the plate distance or bound r.

## Topic 3: Noise budget and sensitivity

**What the paper does.** Errors from residuals in side windows; T_rx ≈ 140 K.

**Assessment.** Sound. P_in = 7.25e-17 W per 20 kHz (Fig. 5) is k_B T Δν with T = 263 K, so T_sys ≈ 403 K, which the paper does not state (Ref. [19] reports about 290 K loading in the earlier setup [C-014]). Per-bin noise: k_B × 403 K × √(2e4 Hz / 3160 s) = 1.40e-20 W. Least-squares variance with the paper's 50-bin template and cubic gives σ = 1.24e-19 W. The quoted limits imply about 1.7e-19 W (from χ = 1.7e-9 and 1.89σ), 1.4 times larger, plausible for spectrometer windowing and duty cycle, which the review did not model. The result supports the measured limit's scale. The projection does not follow: with T_sys = 180 K, 86,400 s and A = 70,686 mm², σ = 1.06e-20 W, P95 = 2.0e-20 W and χ = 1e-9 × √(2.0e-20 / (1.1e-19 × 70686/18)) = 6.8e-12, against 3.9e-12.

**Claims affected.** E-02, E-04, E-01.

**What would close it.** The projection formula with its inputs.

## Topic 4: Baseline, template and nulls

**What the paper does.** Signal plus cubic over 1 MHz; 1,247,410 pairwise-difference nulls; 1.89σ bound.

**Assessment.** Sound for noise statistics. The differences cancel stationary structure, so the null set does not test whether a cubic describes the averaged baseline; the flat p-values and Fig. 5 show no sign that it fails. An injection-recovery test and a variation of fit range would be useful but are not required by any claim's wording.

**Claims affected.** C-03, C-04, C-07; no change.

**What would close it.** Injection into the averaged spectrum and fit-range variations.

## Topic 5: Data availability and selection

**What the paper does.** Uses 1580 of 1800 spectra on a stability criterion; no data or code statement.

**Assessment.** Gap, minor: criterion not stated; data not available.

**Claims affected.** C-01 (no verdict change).

**What would close it.** State the cut; deposit the averaged spectrum.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 5 |
| P-2 | Uncertainties stated and evaluated | complies | C-05 |
| P-3 | Assumptions carried into χ | departs | D-01; Topic 1 |
| P-4 | Calibration described | not enough detail to tell | B-06; Topic 2 |
| P-5 | Signal-free null | complies | C-03; Topic 4 |
| P-6 | Protection against expectation | not enough detail to tell | C-01 |
| P-7 | Processing steps described | complies | C-07; Topic 4 |
| P-8 | Robustness to processing | not enough detail to tell | Topic 4 |
| P-9 | Conclusions matched to results | departs | D-01 to D-03 |
| P-10 | Values beyond established limits | complies | D-02 |
| P-11 | Numbers recompute | complies | A-02, A-05, B-01, B-05 |
| P-12 | Data amount, exclusions, scatter | complies | C-01, C-04 |
| P-13 | Fixed and random polarization | departs | Topic 1 |
| P-14 | Conversion normalization | complies | A-05 |
| P-15 | Noise reproduces sensitivity | departs | Topic 3 (measured limit complies; projection does not) |
| P-16 | Line shape | complies | A-04, C-02 |
| P-17 | Optical losses and reflections | not enough detail to tell | Topic 2 |

## Effect on verdicts

No verdict changed.
