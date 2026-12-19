# Phase 5: Methods deep-dive

## Topic 1: DFT with the generalized Bloch theorem

**What the paper does.** FLEUR FLAPW; generalized Bloch theorem for nonrelativistic spirals; spin texture on a 75×75×1 grid; SOC by projection (force theorem) (Methods p. 11). Results in Fig. 1.

**What standard practice requires.** The functional, Hubbard U on Fe (decisive for BFO's Fe-3d bands and gap), the magnetic moment and parent order, the structure and the q used, convergence of the splitting, and a check that the result has the right dependence on the noncollinearity (C-003; P-29, P-30). Benchmark records C-014 (U and functional for BFO) not opened.

**Assessment.** Gap. The numerical settings that are given (cut-offs, meshes) are sound for a FLAPW calculation, and the qualitative odd-parity result follows from symmetry. The inputs that fix magnitudes are missing, the quoted 100 meV does not match the plotted bands (A-04), only valence bands are shown, and no q-scaling is given.

**Claims affected.** A-03, A-04, A-05, A-06.

**What would close it.** List functional, U, moment, structure and q; give gap and maximum splitting over the zone; show splitting versus |q|; compare with the collinear (q → 0) parent.

## Topic 2: Scanning NV magnetometry

**What the paper does.** Commercial all-diamond single-NV tip, ambient; d = 47.7 ± 1.3 nm; 2 mT bias; NV angles given with uncertainties (Methods p. 12). Images in Figs. 2b, 3a.

**What standard practice requires.** Calibrated field units, a stated measurement protocol (full ESR, or Iso-B at a fixed MW frequency), noise level, a quantitative extraction of the modulation period, and a way to sense the quantity inferred (C-013 for imaging the BFO cycloid; not opened) (P-27, P-28).

**Assessment.** Gap, with sound parts. The tip, stand-off and NV axis are stated with uncertainties, which is good practice. The maps are not analysed (no wavelength, amplitude or noise), the colour bar is "Gauss" in Fig. 2b and dimensionless "Iso-B signal" in Fig. 3a, and handedness cannot be read from a scalar map.

**Claims affected.** C-02, C-03, C-04.

**What would close it.** Fourier or line-cut analysis; a stated acquisition protocol; a second NV axis or vector reconstruction; one consistent unit.

## Topic 3: Photocurrent and CPGE measurements

**What the paper does.** 405 nm laser at 2.412 mW, ×50 objective, chopper at 133 Hz, SR830/SR570, quarter-wave plate for circular light at 45°/135°; devices with 50 µm × 1.5 µm Pt electrode strips (Methods p. 12; Figs. 2c-e, 3b-d).

**What standard practice requires.** A fit that separates circular, linear and background terms (the NiI2 work fits C sin 2φ + L1 sin 4φ + L2 cos 4φ + D, C-001), contact and spot-position checks, power dependence, wavelength dependence, and a temperature or composition control that removes the magnetic order (P-24, P-25).

**Assessment.** Gap, with sound parts. The instrument chain and the two-point CPGE estimator (45° vs 135°) are standard and robust against the 4φ terms and offset under that model. The extraction is not stated, the amplitude differs between Figs. 2d and 2e, the θ range conflicts with the text, error bars are undefined and the number of devices is unstated. No power, wavelength or temperature dependence is shown, and "scanning CPGE microscopy" is mentioned without a map.

**Claims affected.** D-01, D-02, D-03, E-01, E-02.

**What would close it.** State the extraction and normalisation; give per-device sample numbers; add temperature, wavelength and power dependence and a map.

## Topic 4: Controls and alternative explanations

**What the paper does.** No control in which the cycloid is absent or changed: no temperature dependence (T_N ≈ 640 K), no film or material without the cycloid, no non-magnetic polar control, no variation of electrode material or spot position.

**What standard practice requires.** The NiI2 precedent shows the CPGE jump vanishing at the transition and a direction with a ≈ 100× weaker signal (C-001). In BFO the polarization exists without the cycloid, so a lattice response is expected to follow P (derivation, D-03). Related BFO work on the pristine cycloid reports a field-polarity-independent CPGE attributed to crystal-symmetry gyrotropy or canted moments (C-002).

**Assessment.** Gap. This is the central one: the paper's evidence for the magnetic origin of the CPGE is its direction and its sign reversal with P, both of which a polar lattice also gives.

**Claims affected.** D-03, D-04, E-02, E-04, F-01, F-03.

**What would close it.** CPGE on BFO with the cycloid suppressed or heated to the regime where it disappears; a non-magnetic polar control; a calculation of the CPGE tensor with and without the cycloid.

## Topic 5: Ferroelectric switching

**What the paper does.** Poling pulses of ±300 kV/cm in plane, SNVM before/after (Fig. 3a), CPGE vs field loop (Fig. 3d); PFM only for the as-grown state (Fig. 2a).

**What standard practice requires.** A polarization loop or PFM before/after poling, the coercive field, the electrode gap and field geometry, and a check on leakage and oxygen-vacancy drift (P-32).

**Assessment.** Gap. The hysteretic loop shows a reversible polarization-sensitive response, but P is not imaged after switching, no polarization loop or coercive field exists in the paper, and the electrode gap is not given, so the actual field in the film is not known.

**Claims affected.** C-04, C-05, E-01, E-03.

**What would close it.** PFM maps and a P-E/PUND loop on the same device, with the gap and a leakage current.

## Topic 6: Statistics, replication and reporting

**What the paper does.** One film, one device per figure as far as stated; error bars shown without definition; "data available on request" (p. 12).

**What standard practice requires.** The number of independent devices, films and regions behind each result, the definition of error bars, how the examples were chosen (P-20, P-22, P-23, P-1).

**Assessment.** Gap. The sign reversal of Fig. 3c,d is well outside the plotted bars for the one device shown, but replication is not reported, the I_linear scatter far exceeds its error bars (D-02), and the data are not deposited.

**Claims affected.** D-01, D-02, E-01.

**What would close it.** Report device counts and repeat loops; define error bars; deposit the raw photocurrent and SNVM data.

## Topic 7: Consistency between techniques

**What the paper does.** DFT (Fig. 1) gives a splitting of the valence bands; NV and PFM give domain geometry; CPGE gives a charge current.

**What standard practice requires.** A bridge between a computed band splitting and a photocurrent at 405 nm (3.06 eV), such as a calculated CPGE tensor, and agreement of the cycloid period seen in NV with the DFT q (P-31, P-33).

**Assessment.** Gap. No quantity is compared across techniques: the cycloid wavelength is not extracted from NV and compared with q (my conversion of the paper's q gives ≈ 63 nm, a value close to the established ≈ 62-64 nm of BFO), the photocurrent is not computed from the bands, and the optical excitation is not tied to the plotted top valence bands.

**Claims affected.** D-03, D-04, E-02, F-01.

**What would close it.** Wavelength from NV against q; a computed β(ω) at 405 nm.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 6 ("on request") |
| P-2 | Analysis repeatable (DFT inputs, I_CPGE) | departs | Topics 1, 3; A-03, D-01 |
| P-3 | Uncertainty on reported quantities | departs | A-04, D-01, Topic 6 |
| P-4 | Uncertainty carried (phase of peaks) | departs | D-03 |
| P-5 | Calibration, field in the film | departs | C-05, Topic 5 |
| P-6 | Control where effect is absent | departs | D-03, Topic 4 |
| P-7 | Blinding, fixed analysis | not enough detail to tell | Topic 3 |
| P-8 | Alternatives tested by measurement | departs | D-03, E-02, Topic 4 |
| P-9 | Processing steps described | departs | D-01, C-02 |
| P-10 | Raw beside processed data | complies in part | D-01 (I_total shown with I_CPGE in Fig. 2d,3c; SNVM raw only) |
| P-11 | Robustness to processing choices | not enough detail to tell | D-01 |
| P-12 | Evidence matched to tier-3 claims | departs | D-03, E-02, F-01 |
| P-13 | Independent lines of evidence | departs | D-03, F-01 (DFT plus one CPGE measurement) |
| P-14 | Conclusions matched to results | departs | E-04, F-01, F-03 |
| P-15 | Values beyond limits / expected size | complies in part | A-04 (order-of-magnitude estimate) |
| P-16 | Same values everywhere | departs | C-02 (Gauss vs dimensionless), D-01 (2d vs 2e) |
| P-17 | Recomputable numbers | complies in part | D-01 (I_CPGE from I_total), A-01 (q to wavelength) |
| P-18 | Figures show what text says | departs | A-04 (Fig. 1e), D-01 |
| P-19 | Separate measurements show different data | complies | no duplicated panels found; Fig. 2e θ = 0 and 360 are the same angle (D-02) |
| P-20 | Independent units behind results | departs | E-01, Topic 6 |
| P-21 | Effect sizes with uncertainties | complies in part | E-01 (Fig. 3d plotted bars) |
| P-22 | Analysis choices disclosed | not enough detail to tell | Topic 6 |
| P-23 | Scatter fits the stated uncertainty | departs | D-02 (I_linear), E-01 (points off curve) |
| P-24 | CPGE extraction by a stated fit | departs | D-01 |
| P-25 | CPGE shown to need the magnetic order | departs | D-03, Topic 4 |
| P-26 | CPGE direction derived from p-wave texture, lattice alternative written down | departs | D-03 |
| P-27 | SNVM quantitative | departs | C-02, Topic 2 |
| P-28 | Handedness measured, not assigned | departs | C-03 |
| P-29 | DFT inputs stated | departs | A-03, A-05, Topic 1 |
| P-30 | Splitting scales as the theory says | departs | A-04, A-07 |
| P-31 | Cycloid wavelength consistent with known | complies in part | A-01, Topic 7 (conversion of q; NV not analysed) |
| P-32 | Switching documented | departs | C-04, C-05, E-03, Topic 5 |
| P-33 | Link from bands to 405 nm optics | departs | D-04, Topic 7 |

## Effect on verdicts

No verdict changed in Phase 5; the topics repeat gaps recorded claim by claim in Phase 3.
