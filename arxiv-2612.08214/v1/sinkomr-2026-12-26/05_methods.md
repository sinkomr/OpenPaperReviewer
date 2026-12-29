# Phase 5: Methods deep-dive

## Topic 1: Optical path and system efficiency

**What the paper does.** Free-space focusing onto a grating coupler mistuned from 532 nm; flux measured before the cryostat window (pp. 2–3).

**What standard practice requires.** A reference port or calibration structure that fixes the guided power [C-008].

**Assessment.** Gap: no reference port, no spot or polarization map, no coupling estimate, no power uncertainty, source mode unstated.

**Claims affected.** A-02, C-04, C-05, C-06.

**What would close it.** Count rate mapped against spot position and polarization; a grating–waveguide–grating reference measured at 532 nm.

## Topic 2: Count and dark-count rates against bias

**What the paper does.** PCR and DCR in 0.2 µA steps; DCR 1 s per point; dark-corrected sigmoid fit (Fig. 2).

**What standard practice requires.** A plateau shown after dark subtraction, and linearity of count rate with power [C-008], [C-009].

**Assessment.** Sound for the plateau. Gap: counting threshold and linearity not stated; dark counts integrated briefly.

**Claims affected.** C-01, C-02, C-03.

**What would close it.** State the threshold; a power series; longer dark integrations.

## Topic 3: Pulse analysis

**What the paper does.** Selection at R² ≥ 0.9, alignment, eight outliers removed, mean-pulse fit, window test, synthetic-pulse test (p. 4).

**What standard practice requires.** Disclosed selection and window, and recovery measured where dead time is discussed [C-006].

**Assessment.** Sound for the decay constant, with selection and window disclosed and tested. Gap: no recovery measurement; readout reflections visible in Fig. 3 are not discussed; the outlier rule is in the missing supplement.

**Claims affected.** D-01 to D-04.

**What would close it.** Inter-arrival histogram; pulse shown with a matched readout.

## Topic 4: Inductance and material parameters

**What the paper does.** L from τ, L_k from R_n, sheet resistance from R_n/200 (p. 4).

**What standard practice requires.** The squares of the whole current path, or a film measurement; a length series to separate lead inductance [C-006], [C-007].

**Assessment.** Gap: the whole resistance is assigned to the wire for R_sq, while the text also invokes leads for the unexplained inductance.

**Claims affected.** D-05 to D-09, D-13.

**What would close it.** Lead geometry and squares; film R_sq; several wire lengths.

## Topic 5: Timing jitter

**What the paper does.** Photodiode-referenced histogram, 24-point probability series, quadrature removal of a 72 ps manufacturer pulse width (p. 5).

**What standard practice requires.** A pulse much shorter than the jitter, or a measured instrument response [C-010].

**Assessment.** The system value is sound and labelled as a bound. Gap: the deconvolution rests on an unmeasured pulse shape, and the expected first-photon narrowing at high probability is reported absent.

**Claims affected.** E-05, E-06, E-07.

**What would close it.** Short-pulse laser, or an autocorrelation or streak measurement of the diode pulse at the setting used.

## Topic 6: Uncertainty, replication and availability

**What the paper does.** Fit errors on several values; data on request; one device.

**What standard practice requires.** Uncertainties including calibration, and the number of devices and cool-downs.

**Assessment.** Gap: SDE has no uncertainty; the number of devices and cool-downs is not stated; the supplement is not posted with the preprint.

**Claims affected.** C-04; claims marked Cannot Evaluate (A-03, C-07, D-04).

**What would close it.** Post the supplement and data; state replication.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and supplement availability | departs | Topic 6 |
| P-2 | Uncertainties propagated | departs | Topics 1, 5, 6 |
| P-3 | Instrument calibration | departs | Topics 1, 5 |
| P-4 | Control for guided path | departs | claim A-02; Topic 1 |
| P-5 | Alternatives measured | departs | C-05, D-09, E-05 |
| P-6 | Selection and fit windows | complies | Topic 3 |
| P-7 | Independent lines of evidence | departs | D-09 |
| P-8 | Abstract within results | departs | C-05, D-09 |
| P-9 | Values agree and recompute | complies | B-02 (one exception), C-04, D-06 |
| P-10 | Replication and counting scatter | not enough detail to tell | Topic 6; C-03 |
| P-11 | Count rate linear in power | departs | Topic 2 |
| P-12 | Source mode and threshold stated | departs | Topic 2 |
| P-13 | Coupling separated from efficiency | departs | Topic 1 |
| P-14 | Recovery distinguished from decay | departs | D-02 |
| P-15 | Inductance assigned to conductor | departs | Topic 4 |
| P-16 | Instrument response measured | departs | Topic 5 |

## Effect on verdicts

No verdict changed in Phase 5. Phase 7 changes are logged in `07_verification.md`.
