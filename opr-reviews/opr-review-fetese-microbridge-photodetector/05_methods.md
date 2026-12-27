# Phase 5: Methods deep-dive

## Topic 1: RF readout and the reset-time measurement

**What the paper does.** CPW electrodes designed for 50 Ω (p. 3, Fig. 1c), bias tee, amplifier(s), oscilloscope; τ30 from single-shot traces and averages (Fig. 2). It estimates the intrinsic L/R time at 1–9 ps and states that readout response, parasitics and electrothermal relaxation cannot be separated (p. 5) and that bandwidth and packaging may limit the reported times (p. 9).

**What standard practice requires.** Calibrated gain and stated bandwidth of the chain; reset tested as recovery of detection probability after an event, not only from output-pulse decay [C-003, C-001]; for sub-ns signals, line delays and reflections matter, which lumped models neglect [C-001].

**Assessment.** Gap. The CPW design and the explicit L/R estimate are sound and candid. Missing: oscilloscope and amplifier bandwidth, gain, passband and sampling rate for Fig. 2 (in SI S1 at best); the impulse response of the chain; the number of pulses averaged; and a direct recovery measurement. The ≈2.2 GHz ringing (≈0.5–1 mV) reaches the 30% threshold (≈1 mV), so τ30 depends on the ringing phase. As a result the measured τ30 cannot be attributed to the device.

**Claims affected.** B-03, B-04, B-05, E-04.

**What would close it.** The measured impulse response of the readout chain; double-pulse switching probability versus delay; τ30 at several threshold levels.

## Topic 2: Timing-jitter measurement and analysis

**What the paper does.** Start–stop timing against the laser sync, 10 ps bins, two-stage amplifier chain limited to ≈1 GHz, FWHM by linear interpolation, instrument contribution ≈54 ps not deconvolved (p. 5–6). It lists electrical noise, latency variation and instrument jitter as the three contributions.

**What standard practice requires.** Report the pulse SNR and edge slope, because system jitter of SNSPDs follows the SNR, which is proportional to absolute bias current [C-009]; constant-fraction or amplitude-corrected timing when amplitudes vary; counts per histogram and an uncertainty on each FWHM.

**Assessment.** Gap. The method is described clearly and the decision not to deconvolve is reasonable and correctly argued (C-03). But the electrical-noise contribution, which the paper names first, is never quantified; the optical power used for Fig. 3 is not stated; amplitude walk is not addressed; and no uncertainties are shown. These gaps matter because they leave the bias and temperature trends of the jitter open to a readout explanation (C-05, C-08).

**Claims affected.** C-01, C-02 (meaning, not value), C-05, C-08.

**What would close it.** σ_noise and maximum slope of the rising edge at each (T, Ib) point; jitter versus SNR at fixed bias (as in [C-009]); amplitude-sorted histograms.

## Topic 3: Optical power, illuminated area and photon numbers

**What the paper does.** 531 nm, 68 ps pulses, 2.5 MHz; power quoted as incident on the cryostat; absorbed photon numbers from SI S1 (p. 4, p. 8).

**What standard practice requires.** Power at the sample plane from a calibrated reference, spot size compared with the active area, and absorptance of the stack, with uncertainties (P-21, P-30).

**Assessment.** Not enough detail to tell. The incident numbers recompute; the absorbed numbers (≈21% of incident light absorbed in a 1 × 8 µm bridge) depend entirely on the missing SI. The paper's own earlier optical-constants work [41] is a plausible source but is not cited for this.

**Claims affected.** D-04, D-05, E-07.

**What would close it.** Spot size, calibration route and absorptance in the main text, with uncertainties.

## Topic 4: Two-probe transport and contact resistance

**What the paper does.** Two-probe I–V and R(T) on Device 1; Rc ≈ 0.4 kΩ taken from the residual below Tc; four-probe zero resistance on a different flake (SI S3).

**What standard practice requires.** Four-probe measurement on the device used, or a demonstration that contacts are ohmic up to the currents used (P-32, P-48).

**Assessment.** Gap, acknowledged by the paper as a main limitation. Fig. 1d's curved low-voltage branch (≈0.6–0.8 kΩ average at Ic, A-04) suggests that the series resistance at the operating current is not the 0.4 kΩ used in R□, Lk, L/R and diversion estimates. These estimates are order-of-magnitude arguments and survive a factor-of-two change; none of the headline values depend on Rc.

**Claims affected.** A-04, A-05 (magnitude only), B-06, E-02.

**What would close it.** Four-probe or transmission-line contact characterization on Device 1.

## Topic 5: Model fitting (jitter model, Ic(T), amplitude)

**What the paper does.** Two-parameter fit of eq 3 with Tc fixed; empirical Ic(T) fit with free exponent; saturating exponential for amplitude vs power (described as empirical, with the onset declared non-intrinsic).

**What standard practice requires.** Physical justification of the functional form, parameter uncertainties, residuals, and a test of whether a competing model fits as well (P-35–P-38).

**Assessment.** Gap for eq 3, sound for the others. The paper is explicit that eq 3's bias factor is empirical and that the fit does not exclude other models, which is correct; but no uncertainties or residuals are given, the temperature scaling is derived only in the missing SI, and the fit misses the T-independence below 7 K (C-08). The Ic(T) and amplitude fits are presented as empirical and used only descriptively, which is appropriate.

**Claims affected.** C-06, C-07, C-08.

**What would close it.** SI S5; parameter uncertainties; residual plots; comparison with a noise-limited model.

## Topic 6: Single-photon versus threshold regime

**What the paper does.** Infers an energy threshold from switching probability at 50 nW and amplitude growth with power (Fig. 4).

**What standard practice requires.** Detection probability versus attenuated power over at least a decade, with the log–log slope giving the photon-number order; [C-005] calls this "a standard test for single-photon-detector candidates" and multi-photon operation at low bias is a known SNSPD regime [C-008].

**Assessment.** Gap. The paper's evidence shows the device is not an efficient single-photon detector, but the test that distinguishes a threshold from a weak single-photon response is missing, and the amplitude argument relies on Rs ≫ Rload, which the paper's own circuit does not satisfy (D-04).

**Claims affected.** D-04, E-07.

**What would close it.** Switching probability versus mean photon number on a log–log plot at fixed bias and temperature.

## Topic 7: Devices, preparation and reproducibility

**What the paper does.** One device fully characterized (Device 1); a second independently fabricated device summarized with values (SI S6, S7); fabrication in an N2 glovebox with in situ hBN capping (p. 3).

**What standard practice requires.** Number of devices made and measured, whether the reported device is typical, and the same analysis applied to each (P-43, P-44).

**Assessment.** Gap in reporting; sound in preparation. The inert-atmosphere transfer and hBN capping are appropriate for an air-sensitive chalcogenide. Device 2 is independently fabricated, which is the right kind of replicate, but its data and the device yield are not available, and its jitter was extracted by a different method.

**Claims affected.** E-03; all headline claims rest on Device 1.

**What would close it.** Device yield and Device 2 data analysed with the same methods.

## Topic 8: Availability of data, code and supplementary material

**What the paper does.** Data and code "available from the corresponding author upon request"; Supporting Information S1–S8 and Tables S1–S2 cited but not attached to the arXiv record.

**What standard practice requires.** Data for the main figures in a repository with an identifier, or a reason they cannot be shared (P-1, P-2).

**Assessment.** Gap. Five claims in this review are Cannot Evaluate because their evidence is only in the missing SI (A-01, C-06, C-09, D-05, E-03).

**Claims affected.** A-01, C-06, C-09, D-05, E-03.

**What would close it.** Posting the SI with the preprint and depositing the waveform and time-tag data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8 |
| P-2 | Code or analysis detail | departs | Topic 8; Topic 5 |
| P-3 | Same values everywhere | complies | B-03 (206 vs ≈204 in plot, within reading); C-01; A-06 |
| P-4 | Derived numbers recompute | complies | A-05, A-08, B-06, C-03, C-07, D-05, D-07, E-02, E-07 |
| P-5 | Figures show what text says | complies | B-07, C-01, C-02, D-01, D-06 |
| P-6 | Separate panels show different data | complies | Fig. 2a/b same traces at two zooms, as stated; Fig. 3a (data) and 3b (model) differ |
| P-7 | Control with effect absent | not enough detail to tell | Fig. 4d low-bias counts near zero (D-06); no laser-blocked or above-Tc control shown in main text |
| P-8 | Alternatives tested by measurement | departs | B-01, B-04, C-05, C-08, D-04, E-02 |
| P-9 | Independent lines of evidence | complies | B-09 (traces, histograms, count rates) |
| P-10 | Conclusions matched to results | departs | B-04 (title), D-04 |
| P-11 | Values beyond established limits | complies | B-06: τ30 ≫ L/R estimate, stated by the paper |
| P-12 | Processing steps described | not enough detail to tell | Topic 1 (averaging), Topic 2 (FWHM described) |
| P-13 | Unprocessed data shown | complies | Fig. 2a,b and 4a,b single-shot records |
| P-14 | Robust to processing choices | departs | B-03 (30% threshold inside ringing) |
| P-15 | Sample size stated | departs | B-03 (pulses), C-01 (counts), Topic 7 (devices) |
| P-16 | Scatter fits measurement | not enough detail to tell | B-07; jitter points lack error bars |
| P-17 | Uncertainties stated | departs | jitter, Rc, photon numbers, J0, r without uncertainties |
| P-18 | Uncertainties propagated | departs | A-05, D-05 |
| P-19 | Instrument calibration | departs | Topic 1 (gain), Topic 3 (power) |
| P-20 | Representative choices disclosed | complies | Fig. 2b labelled representative, averages given in Fig. 2c |
| P-21 | Power and illuminated area | not enough detail to tell | Topic 3 |
| P-22 | Mechanism of photoresponse | departs | B-01 |
| P-23 | Response vs power over range | complies | Fig. 4c (D-02) |
| P-24 | Noise measured | complies | Fig. 4c noise floor; Fig. 2a baseline |
| P-25 | Response-time method and bandwidth | departs | B-04, Topic 1 |
| P-26 | One operating point | departs | Fig. 2 at 150 nW (one chain), Fig. 3 power unstated (two-stage chain), Fig. 4 at 50–170 nW |
| P-27 | Dark counts | not enough detail to tell | C-09 (SI S4) |
| P-28 | Timing resolution and artefacts | complies | C-03 (54 ps stated and handled) |
| P-29 | Counting chain linear | complies | D-06/D-07 rates ≤1.2 Mcps, well below repetition rate |
| P-30 | Photon number determined | not enough detail to tell | D-05, Topic 3 |
| P-31 | Correlated false counts | not enough detail to tell | D-07 |
| P-32 | Terminals and ohmic contacts | departs | A-04, Topic 4 |
| P-33 | Conversion to sheet resistance | complies | A-05 |
| P-34 | Excitation and self-heating | not enough detail to tell | A-03 (R(T) current not stated) |
| P-35 | Model form justified | departs | C-06, C-08 (empirical bias factor declared) |
| P-36 | Residuals and goodness of fit | departs | C-07 |
| P-37 | Fixed parameters | complies | Tc fixed at measured 13.1 K, stated (C-07) |
| P-38 | Instrument response in fits | departs | C-08 (electrical noise not removed); τ30 not compared with impulse response |
| P-39 | Bandwidth and impedance of chain | departs | Topic 1 (≈1 GHz stated for time-tagger chain only) |
| P-40 | Noise floor stated | complies | Fig. 4c; B-02 |
| P-41 | Gain chain calibrated | departs | B-01 |
| P-42 | Sampling rate and filters | not enough detail to tell | Fig. 2b traces |
| P-43 | Device yield, best vs typical | departs | E-03, Topic 7 |
| P-44 | Independent preparations | complies | E-03 states Device 2 independently fabricated |
| P-45 | Device history and ageing | not enough detail to tell | Topic 7 |
| P-46 | Thickness determination | not enough detail to tell | A-01 (SI S2) |
| P-47 | Channel images and width | not enough detail to tell | A-02 (no scale bar) |
| P-48 | Contacts separated from channel | departs | A-04 |
| P-49 | Sample temperature under illumination | not enough detail to tell | B-09 (thermometry not described) |
| P-50 | Four-probe zero resistance | not enough detail to tell | separate flake, SI S3 |
| P-51 | Tc criterion and agreement | complies | A-03, A-07 |
| P-52 | Ic criterion | complies | A-06 (switch in I–V) |
| P-53 | Single- vs multi-photon test | departs | D-04, Topic 6 |
| P-54 | Reset as recovery, not pulse decay | departs | B-04, Topic 1 |
| P-55 | Electrical-noise jitter quantified | departs | C-08, Topic 2 |
| P-56 | Latching criterion | not enough detail to tell | E-01 |

## Effect on verdicts

No verdict changed.
