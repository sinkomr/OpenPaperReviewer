# Phase 5: Methods deep-dive

## Topic 1: Power calibration

**What the paper does.** Single-tone power from room-temperature attenuation and line calibration, ±3 dB (Sec. III A, App. A); probe attenuation "approximately 100 dB" (Sec. III B); pump power inferred by fitting (App. C).

**What standard practice requires.** An uncertainty carried into derived values (review judgement).

**Assessment.** Partly sound: the uncertainty is stated for K and P1dB. Gap: the K range does not follow from ±3 dB; the pump power has no uncertainty; no attenuation budget is itemised.

**Claims affected.** B-02, C-03, C-05.

**What would close it.** An itemised budget, or an in-situ calibration (for example from the AC Stark shift of a qubit, or a cryogenic power reference).

## Topic 2: Gain modelling and fits

**What the paper does.** Joint fit of five spectra with fixed ωr, Qi, Qc, K and Δ, shared φ and imbalance, free pump powers (App. C).

**What standard practice requires.** State fixed and fitted parameters, with values (review judgement).

**Assessment.** Sound for the fixed values and φ. Gap: imbalance, Ω0 and the single-tone data of the later cooldown are not given. The equations were rederived and agree. The review's check finds the stated K, Δ and pump power mutually consistent for Ω0 = 90.856 GHz.

**Claims affected.** C-02, C-03, C-04.

**What would close it.** A table of fitted parameters with uncertainties.

## Topic 3: Phase-sensitive measurement

**What the paper does.** Probe offset by 25 mHz from the pump centre, VNA in CW mode, fit of Eq. (D7) with free envelopes and phase (Sec. III B, App. D).

**What standard practice requires.** Data and fit with stated parameters and residuals (review judgement; C-005 shows the method).

**Assessment.** The idea is sound and the extremes agree with the model. Gap: the plotted curve does not follow the data between extremes, spacings alternate, and carrier leakage at Ω0 is not reported.

**Claims affected.** C-06, D-02, D-04, D-05.

**What would close it.** Stepped-phase measurement, leakage spectrum, and the fitted time series.

## Topic 4: Noise

**What the paper does.** ΔSNR against gain on a spectrum analyser (Fig. 4), and states that the added noise is not determined.

**What standard practice requires.** A calibrated input noise source for a noise figure in quanta (unverified judgement).

**Assessment.** Sound for what is claimed: the noise floor rises about 0.5 dB at 17 dB gain. No figure in quanta is possible.

**Claims affected.** E-01, E-02, G-07.

**What would close it.** A variable-temperature load or shot-noise source.

## Topic 5: Controls

**What the paper does.** Retuning with temperature (Fig. 7), single-pump operation (Fig. 8), pump-off noise traces (Fig. 4a).

**What standard practice requires.** Pump-off and probe-off traces for gain and interference measurements (unverified judgement).

**Assessment.** The retuning test is a good control. Gap: no probe-off trace and no pump-off gain trace.

**Claims affected.** C-06, D-05 (F-01 stands on the retuning data).

**What would close it.** Output spectra with probe off.

## Topic 6: Samples, repetition and availability

**What the paper does.** One device; cooldown dependence noted (170 MHz shift); no data or code statement.

**What standard practice requires.** Number of devices and repeats stated; data available (review judgement).

**Assessment.** Gap. It does not overturn an existence claim for one device.

**Claims affected.** A-03, G-06.

**What would close it.** A data deposit and a statement of cooldowns and devices.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 6 |
| P-2 | Uncertainties on headline values | departs | Topic 1; B-02, C-04 |
| P-3 | Power calibration described | departs | Topic 1 |
| P-4 | Pump-off and probe-off nulls | departs | Topic 5 |
| P-5 | Alternatives tested | departs | D-05, F-01 |
| P-6 | Fit parameters stated | departs | Topics 2, 3 |
| P-7 | Evidence proportionate | complies | G-06, G-07 |
| P-8 | Internal consistency | departs | B-02, D-02, F-02 |
| P-9 | Devices and repeats stated | departs | Topic 6 |
| P-10 | Calibrated added noise | departs | Topic 4; the paper says so |
| P-11 | Gain baseline stated | not enough detail to tell | C-01 |
| P-12 | PSA follows interference law | departs | D-02 |
| P-13 | LO leakage measured | departs | C-06 |

## Effect on verdicts

No verdict changed.
