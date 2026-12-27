# Phase 5: Methods deep-dive

## Topic 1: The NQR measurement as performed

**What the paper does.** Pulsed zero-field 139La NQR, frequency-stepped (0.1 MHz steps, 7.5–20 MHz; 0.05 MHz steps, 2.8–3.5 MHz at 100.4 K), spin-echo time signals Fourier transformed in a ±100 kHz window around each excitation frequency (Sec. III, pp. 2–3). Spectra at six temperatures, 4.2–100.4 K (Fig. 3).

**What standard practice requires.** Frequency-stepped spin-echo NQR needs the pulse sequence, pulse lengths and powers, repetition time and the correction of the intensity for the response of the probe at each frequency; peak positions are independent of these, intensities are not [C-003 reports its sequence and a Hahn echo as a function of irradiation frequency].

**Assessment.** Gap. Peak positions, which carry the main results (B-02, E-01), are measured adequately: step 0.1 MHz, apodization-induced broadening about 47 kHz FWHM (Gaussian σ = 8 µs gives σ_f = 1/(2π x 8 µs) = 19.9 kHz; my calculation), peak readings to about 0.07 MHz. The pulse sequence, tuning scheme, temperature measurement and uncertainty and the full-range versus windowed scans at each temperature are not stated (A-03). The scan has a gap between 3.5 and 7.5 MHz (A-04, B-05), and the La 1 low-frequency lines were not measured below TN (B-04).

**Claims affected.** A-03, A-04, B-04, B-05.

**What would close it.** A list of scan ranges per temperature, the sequence and the thermometer calibration, and scans in 3.5–7.5 MHz below TN.

## Topic 2: Data processing and intensities

**What the paper does.** Gaussian apodization centred on the echo, Fourier transform, windowing; Fig. 3 plots "I·T (arb. units)" with baselines offset by T (the baselines sit at the temperature values).

**What standard practice requires.** If line intensities are compared between lines or temperatures, they should be corrected for frequency-dependent excitation and detection efficiency and for the Curie-like T dependence; the offset and scaling should be stated (P-9, P-25).

**Assessment.** Gap for intensities, sound for positions. The statement that the La 1 line is "considerably reduced in intensity" (B-03) cannot be read from Fig. 3 because intensities at 9.45 and 16 MHz, and at different temperatures, are not stated to be corrected. The line positions are robust to the processing described.

**Claims affected.** B-03, C-03.

**What would close it.** Corrected, integrated line areas.

## Topic 3: The simulation

**What the paper does.** Exact diagonalisation of Eq. (1) for B ∥ Vzz and B ⊥ Vzz, νQ = 3.147 MHz, γ = 6.06 MHz/T, intensities from 2000 random excitation directions (Fig. 4).

**What standard practice requires.** The 139La gyromagnetic ratio is 6.0146 MHz/T in [C-001]; a quadrupole + Zeeman Hamiltonian for η = 0 with B ∥ Vzz gives an exact ladder kνQ ± γB.

**Assessment.** Sound for the quantities used; my own diagonalisation reproduces the line set (0.54, 2.61, 3.68, 6.83, 9.98, 13.12, 16.27 MHz at 1.127 T, γ = 6.06) and the limits of D-02 (3νQ shift 0.039 MHz and 2νQ splitting 0.27 MHz at 100 mT). The caption γ differs from [C-001]'s 6.0146 MHz/T by 0.75%, which corresponds to 0.008 T at 1.12 T (C-01). The inference of the 50 mT limit (D-03) from the simulation does not follow from its own premise.

**Claims affected.** C-01, D-02, D-03.

**What would close it.** State γ and which value was used to convert line shifts to field; state the resolution used for the bound.

## Topic 4: The model and its assumption

**What the paper does.** B_La(T) is taken proportional to the Fe hyperfine field from Mössbauer; two free parameters (B at T → 0 and νQ fixed by the 9.44 MHz line) (Sec. IV).

**What standard practice requires.** A model comparison should give residuals and show the parameters with uncertainty; an assumed proportionality should be tested or its consequences noted.

**Assessment.** Sound but visual. My recomputation agrees with five spectra within 0.04–0.13 MHz; deviations are all of one sign. The Hussain data lie 0.02–0.5 MHz above the model, the largest values near TN (88 K), where 1 K is 0.3 MHz. No residual or goodness-of-fit is given.

**Claims affected.** C-02, E-02.

**What would close it.** A table of observed and modelled positions, with the common sign of the deviations addressed (an offset in B0 or in temperature calibration).

## Topic 5: Sample characterisation

**What the paper does.** One synthesis route, one polycrystalline sample; XRD, SEM and EDX "checked" (Sec. II).

**What standard practice requires.** For the interpretation of a line as a second La site, phase purity should be shown, since a minority phase or an unordered fraction gives a line without shift.

**Assessment.** Gap. No result of the characterisation is given (A-02); the equal weight of the two populations, which would exclude a minority phase, comes from [C-001] and [C-003], not from these data (C-03).

**Claims affected.** A-02, C-03, E-03.

**What would close it.** Refined XRD and an intensity ratio.

## Topic 6: The Mössbauer data and fit

**What the paper does.** Fig. 5: points from [9] plus two points from the sample used here; fit of B0 (1 − (T/Tc)^α)^β.

**What standard practice requires.** Fit statistics and data range stated; α, β interpreted within the model's validity.

**Assessment.** Sound for its use (an interpolating function for the La field). The values agree with [C-001]'s earlier fit (β = 0.133). The text layer of the figure carries a reduced χ² of 4; the interpretation of α relative to a Bloch law is not supported for a gapped antiferromagnet (C-06). Two new points do check that the sample's field at 4 and 30 K is that of [9] (about 20.4 and 19.9 T).

**Claims affected.** C-04, C-05, C-06.

**What would close it.** Rescaled uncertainties and more points below 25 K.

## Topic 7: Consistency between techniques

**What the paper does.** Compares NQR with the NMR model [9] and with earlier NQR [17], and uses Mössbauer for the T dependence.

**Assessment.** The NQR numbers agree with NMR where they overlap: νQ 3.147 against 3.1 MHz; the high-field-site field 1.056 T (model) at 50 K against 1.040 T (NMR) (1.5%). The comparison of the field magnitude with what the structure of Fig. 2 predicts is not made: [C-001] find a dipolar field at site 2 four times too small, so the high field is mainly transferred, which the Fig. 2 caption ("dipolar") does not say (D-04). The conclusion on the structure (E-03) thus rests on the NMR/Mössbauer analysis of [9] and on the two-site count, not on a calculation of the NQR fields.

**Claims affected.** D-04, E-02, E-03.

**What would close it.** A calculation of the La fields for the candidate structures.

## Topic 8: Availability

**What the paper does.** No data or code statement; no supplementary data beyond Fig. 5.

**Assessment.** Gap (P-1, P-2). The spectra and the simulation are described in enough detail to repeat the simulation; the spectra are not available.

**Claims affected.** none.

**What would close it.** Deposit the spectra and the peak table.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8 |
| P-2 | Analysis repeatable | complies | Topics 3, 4; C-02 |
| P-3 | Uncertainties on headline values | departs | C-01, C-04; Topic 1 |
| P-4 | Uncertainty propagation | departs | C-01 (γ) |
| P-5 | Calibration | not enough detail to tell | Topic 1; B-06 |
| P-6 | Control without the effect | complies | B-01 (100.4 K) |
| P-7 | Protection against expectation | not applicable | dropped in Phase 1 |
| P-8 | Alternatives tested | departs | C-03; E-03; D-05 |
| P-9 | Processing steps described | complies | Topic 2 |
| P-10 | Unprocessed data | departs | A-02; Topic 2 |
| P-11 | Robustness to processing | not enough detail to tell | Topic 2 |
| P-12 | Tier-3 evidence | not applicable | no tier-3 claim |
| P-13 | Independent lines of evidence | complies | E-03; G-02 |
| P-14 | Conclusions match results | departs | B-05; E-03; G-01 |
| P-15 | Values beyond limits | complies | C-01; D-04 |
| P-16 | Same values everywhere | departs | A-04; B-04; B-05 |
| P-17 | Numbers recomputable | complies | C-01; C-02; D-02 |
| P-18 | Figures show what the text says | complies | B-02; C-02 |
| P-19 | Separate measurements, separate data | complies | B-02 (no repeated traces seen) |
| P-20 | Sample size | departs | A-01; Topic 5 |
| P-21 | Effect sizes with uncertainty | departs | B-02 |
| P-22 | Analysis choices disclosed | departs | A-03; A-04 |
| P-23 | Scatter fits measurement | complies | B-02 |
| P-24 | NQR line set and ladder | complies | D-01; D-05; B-02 |
| P-25 | Intensity corrected | departs | B-03; C-03; Topic 2 |
| P-26 | Frequency resolution used | complies | D-03; E-01 |
| P-27 | Candidate structures tested | departs | E-03; F-02; F-03 |
| P-28 | Order-parameter fit statistics | departs | C-04; C-06 |

## Effect on verdicts

No verdict changed.
