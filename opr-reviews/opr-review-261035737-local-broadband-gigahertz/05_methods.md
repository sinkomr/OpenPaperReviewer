# Phase 5: Methods deep-dive

## Topic 1: Shapiro-step readout and the RSJ conversion

**What the paper does.** Current-biased Nb/Cu SNS SQUID, dV/dI by 123 Hz lock-in (dI = 48 nA), IV obtained by integrating dV/dI (SI 7.2, Fig. 6). Step voltages compared with nΦ0f (Fig. 1c); Ic suppression compared with a noise-free, sinusoidal current-phase RSJ (Fig. 1d, SI 7.4) to infer Iµw. For imaging, a PID holds V = V1/2 and the bias current is taken as a proxy for Ic (Sec. 2).

**What standard practice requires.** Step-voltage checks against the ac Josephson relation [C-013] are routine; quantitative drive-amplitude extraction normally states the model parameters, the mapping between experimental and model drive units, and uncertainties. SNS junctions can need a non-sinusoidal current–phase relation in the RSJ [C-004].

**Assessment.** Sound for frequency (step voltages at two frequencies). Gap for amplitude: the scale factor between √P and iµw, the handling of the threshold offset, and the 4.1 GHz simulation are not shown; no uncertainties. The PID proxy is not Ic and its offset from Ic depends on step shape.

**Claims affected.** B-08, B-09, B-05.

**What would close it.** Publish the RSJ parameters and fitted mapping with uncertainties; show the 4.1 GHz simulation; quantify PID-proxy vs Ic.

## Topic 2: Coupling mechanism (current drive vs flux drive; electric vs magnetic)

**What the paper does.** Argues current drive from odd steps (Sec. 2, SI 7.4) and lead pickup from flux-model comparisons (Secs. 4–5). States that the λ/4 geometry allows E/H discrimination (Sec. 3) but maps only the shorted end and the bend.

**What standard practice requires.** The flux-drive models cited show step order depends on DC flux [C-005, C-006]; a mechanism discrimination should state ΦDC and asymmetry, and the electric/magnetic test should be run where the fields separate.

**Assessment.** Sound for current drive at ΦDC ≈ 0 (Fig. 1b maximum within ~1 mT of zero, plus linear Ic suppression). Gap for magnetic vs electric pickup: the decisive open-end measurement is missing.

**Claims affected.** B-02, B-03, B-04, D-02, E-05.

**What would close it.** Open-end map; odd/even step weights vs By.

## Topic 3: Power and field calibration

**What the paper does.** Psamp = Pin − 5 dB (cable, "estimated" from transmission) − 18 dB (attenuators); Bµw from a perfect-conductor Sonnet field at 100 nm scaled by √P (SI 7.6, Table 1). Diode transmission baseline fluctuates strongly (SI Fig. 7a).

**What standard practice requires.** Power at the device with an uncertainty; ideally in-situ calibration (T-CIRCUIT-QED 3, C-UNCERTAINTY 3).

**Assessment.** Gap. Arithmetic is consistent, but inputs carry unquantified uncertainties of probably several dB; height (300 vs 100 nm) and frequency (2.873 GHz feedline vs 4.8 GHz simulation) differ. The paper calls the values "lower estimates". Fig. 2c's "S21 · Pin" scale is inconsistent with the stated powers (C-08).

**Claims affected.** A-04, B-05, B-08, C-08.

**What would close it.** In-situ power calibration and stated uncertainty; definition of the S21 quantity.

## Topic 4: Electromagnetic modelling of the probe PSF

**What the paper does.** Sonnet current distribution (perfect conductor, 4.8 GHz), FFT Biot–Savart to a 3D field, flux integrated over a 2D probe surface without the SQUID, tip 100 nm (SI 7.5); compared visually and normalised with ΔIc maps (Figs. 3d,e, 4, 11).

**What standard practice requires.** A PSF model is validated by quantitative comparison with a known source and a sensitivity analysis to height and geometry [C-003].

**Assessment.** Sound in approach and qualitatively informative: it explains a broadening that a local-field model cannot. Gap: no residuals, signed flux compared with unsigned ΔIc, acknowledged sign failure at position 1, unstated simulation power in Fig. 11 (scale ~100× smaller than Fig. 4b), no arm-resolved current model.

**Claims affected.** E-01, E-02, E-03, E-04, E-05, E-06.

**What would close it.** Circuit model of induced current through the SQUID; quantitative fit; measured-height simulation; second probe geometry.

## Topic 5: Static-field imaging and topography under microwave drive

**What the paper does.** dV/dI at the PID set point used as a DC-flux channel; Meissner and vortex features identified by appearance (Fig. 3c,f); AFM topography simultaneously (Fig. 3a).

**What standard practice requires.** Identification of vortices and screening currents by their field dependence; separation of signal from topography (T-MAGNETIC-IMAGING 7, T-SCANNING-PROBE 3).

**Assessment.** Capability shown; identification gap. The channel mixes DC flux and microwave amplitude; the 66° tilt makes a vortex bipolar in B·n, which the text's counting does not address; no field-cooling control; topography is noisy but adequate to register the structure.

**Claims affected.** D-03, D-05, D-06, F-04.

**What would close it.** Microwaves-off dV/dI maps; field-cooling series.

## Topic 6: Probe back-action and thermal conditions

**What the paper does.** Probe at 2.9 K, sample at 870 mK (Sec. 2); thermometer locations not given; no statement on whether S21 was taken with the tip engaged.

**What standard practice requires.** Show that the probe does not perturb the device measured (T-MAGNETIC-IMAGING 7) and that sample temperature is known under operation (T-CRYOGENICS-THERMOMETRY 2).

**Assessment.** Gap. Fig. 2d's resonance sits 0.2–0.6 MHz below Fig. 2c's at every power, unexplained, consistent with probe back-action or drift. Microwave heating of the probe as a contributor to ΔIc is not tested. The claim that sensitivity is temperature-limited has no temperature series.

**Claims affected.** C-04 (confidence), B-06, F-01, B-08.

**What would close it.** S21 with tip engaged vs retracted at the imaging position; threshold vs probe temperature.

## Topic 7: Replication, statistics and availability

**What the paper does.** One probe, one resonator, single traces and maps; no error bars; no data or code statement.

**What standard practice requires.** Number of devices and repeats stated; data in a repository.

**Assessment.** Gap, ordinary for a first instrument demonstration but limiting for quantitative claims (detection threshold, Iµw, resolution).

**Claims affected.** B-05, B-09, E-05, F-04.

**What would close it.** Repeat on a second probe and resonator; deposit data and RSJ/flux-model code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 7 |
| P-2 | Code or reimplementable analysis | not enough detail to tell | Topics 1, 4, 7 |
| P-3 | Same value everywhere | departs | B-09, C-08, D-08; Topic 3 |
| P-4 | Derived numbers recomputable | complies | A-01, A-02, A-04, A-05 |
| P-5 | Figures show what text says | departs | C-08, D-08, D-06 |
| P-6 | Control where effect absent | complies | C-03, C-07, Fig. 1b |
| P-7 | Alternatives tested by measurement | departs | B-04, B-06, C-06, D-02, D-05; Topics 2, 6 |
| P-8 | Independent lines of evidence | complies (frequency, spectroscopy); departs (PSF, static features) | C-04, E-05, D-03 |
| P-9 | Conclusions matched to results | departs | A-03, C-05, E-05, F-01, F-04 |
| P-10 | Processing steps described | not enough detail to tell | Topics 1, 4 |
| P-11 | Sample size and representativeness | departs | Topic 7 |
| P-12 | Uncertainties stated | departs | A-04, B-05, B-09; Topic 3 |
| P-13 | Power calibration described | departs | A-04; Topic 3 |
| P-14 | Sensor height stated and consistent | departs | A-04, E-01 (300 vs 100 nm) |
| P-15 | Sensed component and calibration | not enough detail to tell | D-02, D-07; Topic 2 |
| P-16 | Probe perturbs the state measured | not enough detail to tell | C-04, D-06; Topic 6 |
| P-17 | Signal distinct from topography | not enough detail to tell | D-03, D-05 |
| P-18 | Excitation and heating in IV | not enough detail to tell | B-06, B-08 |
| P-19 | Which Q, how fitted | departs (loaded Q only, no fit model) | C-01 |
| P-20 | Bifurcation mechanism support | complies | C-02; ref_56 |
| P-21 | Lock-in/PID settings, noise floor | departs | B-05; Topic 1 |
| P-22 | RSJ parameters and mapping | departs | B-07, B-09; Topic 1 |
| P-23 | Model agreement beyond visual | departs | E-01, E-02, E-05; Topic 4 |
| P-24 | Thermometry; temperature-limit test | departs | B-06, F-01; Topic 6 |
| P-25 | RF filtering and probe heating | not enough detail to tell | Topic 6 |
| P-26 | Steps vs nΦ0f at several frequencies | complies | B-01 |
| P-27 | Frequency-dependent coupling calibrated | departs | A-03, C-05, C-06, B-08 |
| P-28 | Flux-drive even-step condition | departs | B-02 |

## Effect on verdicts

No verdict changed.
