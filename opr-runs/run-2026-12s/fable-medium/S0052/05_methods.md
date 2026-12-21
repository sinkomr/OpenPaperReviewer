# Phase 5: Methods deep-dive

## Topic 1: Time-gated SAW transmission and the device geometry

**What the paper does.** S21 of a delay line is measured with a vector network analyzer and a time gate "centered at 145 ns with a width of 45 ns" (p. 3). The device is described as: IDT finger width and spacing 4 μm, wavelength 16 μm, delay line 4.2 mm, Co film 4 × 4 mm² about 1 mm from each IDT (p. 3). The spectrum has peaks at odd multiples of 0.32 GHz (Fig. 1b).

**What standard practice requires.** The gate is placed at the acoustic delay, the delay-line length divided by the SAW velocity, so that crosstalk (at zero delay) and triple transit (at three times the delay) are removed [C-001]. The fundamental frequency equals the velocity divided by the wavelength; on this cut a 12 μm wavelength gives 325 MHz and 3912 m/s [C-004].

**Assessment.** Gap. The stated numbers do not fit together. The acoustic delay of 4.2 mm at 3912 m/s is 1.07 μs, seven times later than the gate (A-06). A 16 μm wavelength at 3912 m/s gives 245 MHz, not 0.32 GHz (A-03). A 4 mm film with 1 mm gaps does not fit in 4.2 mm (A-04). The gate values and the fundamental frequency are those reported in [C-004] for a device of 12 μm wavelength and 438 μm length. With the dimensions the paper states for its own device, the measured signal is not shown to be the surface wave. No time-domain response, no absolute insertion loss and no reference level for the dB axes are given (A-07). The use of gating as such, and of a harmonic comb to reach GHz frequencies, is sound practice.

**Claims affected.** A-03, A-04, A-06, A-07, C-07, C-08, C-09, D-05, E-01, E-02.

**What would close it.** The time-domain S21 with the gate marked; the measured fundamental frequency and velocity; a dimensioned drawing; the feature's presence in the gated acoustic echo.

## Topic 2: Conventional FMR and the Kittel fit

**What the paper does.** Broadband FMR on "the 60-nm-thick Co film"; one spectrum at 3.52 GHz (Fig. 2a); resonance fields at five frequencies from 3.5 to 8 GHz fitted with γ fixed at 2.8 GHz/kOe, giving 4πMeff = 6900 G (Fig. 2b, p. 5).

**What standard practice requires.** Uncertainties on the fitted parameter; the fitted magnetization compared with an independent value; the FMR taken on the film and in the field geometry used in the main experiment; a linewidth with its uncertainty [C-007 for scale in Co films].

**Assessment.** Sound in part. Characterizing the film independently, and fixing the resonance condition before the SAW experiment, is the right design, and the fit reproduces the five points (B-03). Gaps: no uncertainty; 4πMeff is about 40% of the Co value with no comment; no data below 3.5 GHz, although the conclusions about the 7th and 9th harmonics need the curve at 2.24 and 2.88 GHz; no linewidth value; the fit curve named in the caption of Fig. 2(a) is not drawn; the axis of Fig. 2(b) is mislabelled; and it is not said whether the film measured is the one on the device. The paper states that a damping analysis is outside its scope (p. 5).

**Claims affected.** B-01 to B-04, C-04, D-03, D-04, D-06.

**What would close it.** FMR at 2.24 and 2.88 GHz; uncertainties; Ms from magnetometry; the linewidth at 3.52 GHz.

## Topic 3: Controls and alternatives

**What the paper does.** One control: a bare LiNbO3 delay line measured "under identical experimental conditions" (Fig. 3b). One internal comparison: three harmonics (Fig. 4).

**What standard practice requires.** A comparison for each alternative explanation (card C-CONTROLS). For SAW-driven FMR the identifying tests are the dependence on in-plane field angle and the tracking of the feature along the Kittel curve with frequency [C-001, C-002, C-004].

**Assessment.** Gap. The bare-substrate control is a real control and does what it can: it excludes the substrate (C-05, C-06). It removes the film entirely, so it cannot separate magnetoelastic coupling from electromagnetic coupling to the film's FMR (C-07, C-09, E-05). The angle θ is not stated and not varied (A-05). The harmonic comparison, read with the paper's own Kittel fit, has the 7th and 9th harmonics on resonance inside their sweeps with no feature (D-04, D-06), so it does not support FMR-governed selectivity. There is no non-magnetic film control and no phase data.

**Claims affected.** A-05, C-07, C-09, D-04, D-05, D-06, E-01, E-02, E-05, E-06.

**What would close it.** Angle dependence; a non-magnetic metal film of the same size; each harmonic swept from 0 to 300 Oe with its predicted field marked; FMR at the lower frequencies.

## Topic 4: Data processing of the differential transmission

**What the paper does.** dB values are converted to linear, the reference is subtracted from the bilayer, and the difference is shown in dB "exclusively for visualization purposes" (p. 6).

**What standard practice requires.** The formula for each plotted quantity and the unprocessed traces beside the processed ones (card C-PROCESSING). Normalizing to an off-resonance field of the same device is the usual choice [C-001].

**Assessment.** Gap. The description does not produce the plots: a near-zero linear difference has no 0 dB baseline (C-01). The plotted ΔS21 is probably a ratio, but the paper does not say so, nor whether power or amplitude is meant. The reference is a different device, so any difference between the two devices enters ΔS21; normalizing the bilayer to its own off-resonance value would avoid that. Raw sweeps are not shown, and the 3D surfaces of Fig. 3 cannot be read quantitatively. Converting to linear units before comparing is itself sound.

**Claims affected.** C-01, C-08, D-03.

**What would close it.** The formula; the two raw sweeps; a 2D colour map.

## Topic 5: Replication, noise and uncertainty

**What the paper does.** Data are shown for one bilayer device, one bare device and one film. No number carries an uncertainty. No noise level is stated. Sweep direction and repeats are not mentioned.

**What standard practice requires.** The number of independent devices and sweeps, and an uncertainty on each headline quantity (cards C-STATISTICS, C-UNCERTAINTY).

**Assessment.** Gap. A single peak in a single sweep of a single device carries the headline. From Fig. 4 the noise is about ± 0.05 to 0.1 dB, so the 3.8 dB peak is well above noise; the question is reproducibility and origin, not signal-to-noise. The 11th-harmonic trace is quieter than the 7th and 9th, and its peak has sharp feet at 212 and 228 Oe with no tails (D-03).

**Claims affected.** C-03, C-05, C-06, D-01 to D-03.

**What would close it.** A second device; up and down sweeps; the peak height and position with uncertainties.

## Topic 6: Energy accounting for the claimed mechanism

**What the paper does.** It states that the magnetization "transfers energy back to the propagating acoustic wave" and that this is "efficient" (p. 7, abstract). No power, efficiency or model is given.

**What standard practice requires.** For a claim of energy transfer, the input and transmitted powers and a model of the coupled system; the theory of the back-action gives attenuation of the SAW [C-002, C-003], and a lineshape with peaks has been modelled as attenuation plus generation [C-004].

**Assessment.** Gap. A 3.8 dB rise is a factor 2.4 in power over the bare line. In a passive film driven only by the SAW, re-emission cannot exceed absorption, so the mechanism as described does not account for a net rise above the uncoupled transmission (E-04). No independent magnon pump is present, so "magnon pumping" has no separate source (E-03, E-06).

**Claims affected.** E-01, E-03, E-04, E-06, F-05.

**What would close it.** Calibrated powers; a model reproducing the lineshape; an experiment with the magnetization pumped independently.

## Topic 7: Use of the literature

**What the paper does.** Thirty references. The closest prior work, [12], is cited for spin pumping; [1] and [2] as general background.

**What standard practice requires.** A priority claim set against the closest prior work; each citation supporting its sentence.

**Assessment.** Gap. Refs [1], [2] and [12] report the kind of measurement the introduction says had not been made, and [12] reports transmission peaks near FMR (F-01, F-02). Refs [13] and [14] say the opposite of the sentence they support (F-03). The list has two duplicated entries ([16]/[17], [23]/[29]), and by their titles [16]–[24] and [26]–[30] do not concern the statements they are attached to. The records of the 22 references checked exist, with small errors in [8] and [25] [C-009, C-008; records only, unverified].

**Claims affected.** F-01 to F-04, B-03.

**What would close it.** A discussion of [1], [2] and [12], and a corrected reference list.

## Topic 8: Availability

**What the paper does.** "Data will be made available on reasonable request." No repository, no supplementary material.

**What standard practice requires.** Data for the main results in a repository, or a reason they cannot be shared (card C-AVAILABILITY).

**Assessment.** Gap. Several of the questions above (gate position, raw sweeps, definition of ΔS21) could be answered by a reader from the raw S21 files.

**Claims affected.** None directly.

**What would close it.** The gated and ungated S21 files for both devices, and the FMR spectra, deposited with an identifier.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8 |
| P-2 | Processing described repeatably | departs | C-01; Topic 4 |
| P-3 | Uncertainty on each quantity | departs | B-02, B-03, E-03; Topic 5 |
| P-4 | Uncertainty carried into predictions | departs | C-04; Topic 2 |
| P-5 | Calibration and dB reference | departs | A-07, C-02; Topic 1 |
| P-6 | Control where effect is absent | complies in part: bare substrate shown; harmonic control fails | C-05, C-06, D-04; Topic 3 |
| P-7 | Sweep order and selection disclosed | not enough detail to tell | Topic 5 |
| P-8 | Alternatives tested by measurement | departs | C-07, C-09, E-05; Topic 3 |
| P-9 | Raw traces beside processed | departs | C-01, C-08; Topic 4 |
| P-10 | Robustness to gate and reference | departs | A-06, C-09; Topic 1 |
| P-11 | Evidence strength for tier-3 claims | departs | C-07, D-05, E-01, E-03 |
| P-12 | Independent lines of evidence | departs | C-07, E-01, E-02 |
| P-13 | Conclusions matched to results | departs | D-04, E-03, F-01, F-05 |
| P-14 | Values beyond established limits | departs: neither the transmission gain nor the low 4πMeff is accounted for | B-03, E-01, E-04; Topic 6 |
| P-15 | Same dimensions and values throughout | departs | A-04, A-07, C-08, D-03; Topic 1 |
| P-16 | Derived numbers recomputable | departs for the gate, wavelength and harmonic fields; complies for the Kittel fit | A-03, A-04, A-06, B-03, D-04, D-06 |
| P-17 | Figures show what text says | departs in part | B-01, B-03, C-04, C-08 |
| P-18 | Separate measurements, separate data | not enough detail to tell: the 3D surfaces of Fig. 3 cannot be compared in fine detail | C-05; Topic 4 |
| P-19 | Number of devices and sweeps | not enough detail to tell | Topic 5 |
| P-20 | Effect size with uncertainty | departs | D-03; Topic 5 |
| P-21 | Scatter fits the measurement | not enough detail to tell: the 11th trace is quieter than the others and its peak has no tails | D-03; Topic 5 |
| P-22 | Gate at the acoustic delay | departs | A-06; Topic 1 |
| P-23 | Fundamental matches velocity and pitch | departs | A-03; Topic 1 |
| P-24 | Field-angle dependence | departs | A-05, E-02; Topic 3 |
| P-25 | Sign and size expected for magnetoelastic coupling | departs | E-01, E-04; Topic 6 |
| P-26 | Feature width against FMR linewidth | departs | C-04, D-03 |
| P-27 | Tracking along the Kittel curve | departs | D-04, D-05, D-06; Topic 3 |
| P-28 | 4πMeff against material value | departs | B-03, B-04; Topic 2 |
| P-29 | FMR on the same film and geometry | not enough detail to tell | B-04; Topic 2 |

## Effect on verdicts

No verdict changed.
