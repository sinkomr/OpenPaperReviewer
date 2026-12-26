# Phase 5: Methods

## Topic 1: Weighing record and calibration–holdout protocol
**What the paper does.** Secs. 2.4, 3.2; one scale record, one parameter fitted on 0–40 h.
**What standard practice requires.** Residual inspection and a model-form range before extrapolation; heat paths bounded [C-006].
**Assessment.** Sound: a chronological holdout is a real test and the model beats a naive exponential. Gap: residual drift is not shown; no scale calibration, ambient or pressure log.
**Claims affected.** B-02, B-04, B-07.
**What would close it.** Residual plot, repeat run to endpoint.

## Topic 2: Thermal model and constraint set
**What the paper does.** Eqs. 1–11; Fig. 1b.
**What standard practice requires.** All inputs of constraints given.
**Assessment.** Sound: equations are explicit and reproduce the plotted contours; the corner optimum is robust. Gap: G10 dimensions for M_model; NIST source not cited [C-007]; no statement of probe load.
**Claims affected.** A-04, E-01, E-02.
**What would close it.** Dimension table or code.

## Topic 3: Junction transport processing
**What the paper does.** Branch-wise RSJ fits; each sweep shifted so maximum Ic is at zero field; half-sweeps of opposite direction stitched; A–H fit of the foot.
**What standard practice requires.** Offsets quoted, unstitched sweeps shown, all fit parameters given.
**Assessment.** Sound: the processing is disclosed. Gap: offsets, raw sweeps, temperature, device identity, R_N.
**Claims affected.** C-02, C-03, C-04.
**What would close it.** Raw sweeps at a stated temperature.

## Topic 4: SQUID noise measurement and data provenance
**What the paper does.** Sec. 2.6; one spectrum; Aeff = 0.35 mm².
**What standard practice requires.** Bias mode, shield, readout, averaging, Aeff calibration [C-002, C-004]; reused data marked as such.
**Assessment.** Gap: none of these is stated, and the spectrum matches Ref. 26, Fig. 4d, S1 ac bias [C-001].
**Claims affected.** D-03, D-05, E-02, E-03.
**What would close it.** Full measurement description and provenance statement.

## Topic 5: Replication and controls
**What the paper does.** One vessel, one run, one junction curve, one SQUID.
**What standard practice requires.** A baseline for any "no penalty" statement.
**Assessment.** Gap for comparative statements; adequate for single-device demonstrations. The single-vessel limit on the thermal fit is stated by the paper.
**Claims affected.** D-05, E-03, E-04.
**What would close it.** Paired cryostat measurement; second geometry.

## Topic 6: Availability
**What the paper does.** Data and code on request.
**What standard practice requires.** Deposited data for the main results.
**Assessment.** Gap.
**Claims affected.** E-01.
**What would close it.** Repository with weighing record, model code, spectra.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | Topic 6 |
| P-2 | Uncertainties on headline values | departs | B-04, C-04 |
| P-3 | Calibrations described | departs | Topics 1, 4 |
| P-4 | Baseline for claimed effects | departs | D-05, E-03 |
| P-5 | Alternatives tested by measurement | departs | B-02, E-03 |
| P-6 | Processing steps described | departs | Topics 3, 4; C-05 |
| P-7 | Conclusions no stronger than results | departs | E-01 to E-04 |
| P-8 | Internal agreement of values | departs | A-06, C-02, C-04 |
| P-9 | Separate measurements, separate data | departs | D-03 |
| P-10 | Number of vessels and devices | complies for thermal fit; departs otherwise | Topic 5 |
| P-11 | Scatter fits the measurement | not enough detail to tell | Fig. 2a points and Fig. 4b are very smooth; B-02, D-03 |
| P-12 | Heat paths accounted or bounded | departs | B-07 |
| P-13 | Residual trend examined | departs | B-02 |
| P-14 | Bias scheme stated | departs | D-03 |
| P-15 | Shielding stated | departs | D-03 |
| P-16 | All A–H parameters given | departs | C-03 |

## Effect on verdicts

No verdict changed.
