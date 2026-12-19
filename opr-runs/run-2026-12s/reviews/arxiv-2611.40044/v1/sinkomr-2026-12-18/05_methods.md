# Phase 5: Methods deep-dive

## Topic 1: Ptychographic acquisition, reconstruction and image resolution

**What the paper does.** Fresnel zone plate with 50 nm outermost zones, a 2048 × 2048 CMOS camera of 11 µm pixels, scans of 1.5 × 1.5 µm² with 30–50% overlap, background subtraction, PyNX reconstruction, amplitude converted to optical density, alignment of images taken at different polarizations, XMCD maps from left/right circular polarization, energy 1 eV below Fe L3 (Sec. 2.1, pp. 6–7).

**What standard practice requires.** A ptychography report states the detector distance (hence real-space pixel size), the exposure and number of positions, the probe, the algorithm and iteration count, and a measured resolution (FRC or PRTF) [C-001, abstract read; unverified judgement for details].

**Assessment.** Gap. The equipment is well described and the technique (pre-edge XMCD ptychography) is established [C-005]. The values needed to judge or repeat the images are missing: sample-to-detector distance, dwell time, algorithm and iterations, measured resolution. No image in the paper is accompanied by a resolution figure, so "10 nm" is a property of the technique elsewhere [C-001], not shown for these data.

**Claims affected.** A-04, A-05, B-06, F-08.

**What would close it.** A table of acquisition parameters and an FRC/PRTF resolution for one time-resolved data set.

## Topic 2: Timing, time origin and time resolution

**What the paper does.** The ring RF signal from the Timbel card (delay in 10 ps steps) triggers the pulse generator or clocks the AWG; bunch FWHM 47, 89 and 98 ps (Table 1); X-ray jitter "a few ps RMS" (Sec. 2.3, pp. 9–10).

**What standard practice requires.** The time origin between the electrical waveform at the sample and the X-ray bunch, the total jitter and the instrument response are stated or measured [C-003, abstract consistent; unverified judgement].

**Assessment.** Gap. The probe duration is stated for each mode, which supports the "sub-100 ps" convention. Missing: the time zero in Figs. 3b and 4 (a grey bar on a schematic only), the electrical jitter, any measured response. The 8-bunch value (89 ps) leaves little margin to 100 ps.

**Claims affected.** A-02, A-03, C-02.

**What would close it.** The delay of the current edge at the sample relative to the bunch, and a measured response to a known fast event.

## Topic 3: Electrical excitation, current calibration and heating

**What the paper does.** Pulse generator and AWG, 50 Ω lines, a pick-off tee and oscilloscope; the transmitted voltage gives the current through Eq. (1); the wire resistance is checked against its dc value; losses "a few percent at most"; the temperature is "estimated" from the resistance change (Sec. 2.3, pp. 8–9). The Œrsted-field estimate (1 mT at 2.2×10^10 A/m²) is correct (E-03).

**What standard practice requires.** A current density with its uncertainty at the frequency of the experiment, a time-resolved current waveform at the sample, and a temperature estimate for high current densities (P-3, P-4, P-27).

**Assessment.** Sound in design (the current is monitored with a calibrated 50 Ω chain and checked against dc), with a gap in reporting: the current drops about 30% at 2 GHz and "could not be quantified at higher frequencies", J values carry no uncertainty, and no temperature rise is given although J reaches 7×10^11 A/m² for 5 ns (an adiabatic upper bound of about 100 K, F-01).

**Claims affected.** E-01, E-02, F-01, C-04.

**What would close it.** J at the sample against frequency (oscilloscope with sufficient bandwidth or a calibrated probe) and the temperature rise for the pulse experiments.

## Topic 4: Samples and their description

**What the paper does.** Two series of Fe20Ni80 wires with Fe70Ni30 modulations, diameters 245 and 135 nm, contacted, capped with ALD alumina; Fig. 3b's wire also has a 100 nm Al layer on the back (pp. 7–8, 13).

**What standard practice requires.** One list of the wires measured, with composition, diameter, modulation, and which figure shows which wire; the number of wires (P-16, P-20).

**Assessment.** Gap. The composition in Fig. 3's caption (Fe70Ni30) does not match series 1 (B-07); the number of wires is not stated; whether Figs. 3a and 3b are one wire cannot be told (the caption of Fig. 3 gives details for (b) only); the 100 nm Al layer is not in Sec. 2.2.

**Claims affected.** B-07, B-04, B-01, B-03.

**What would close it.** A sample table.

## Topic 5: Reproducibility and the stroboscopic assumption

**What the paper does.** Images are built from a repeated process "billions of times"; the initial state must be the same for every measurement (Sec. 1.3); in the DW experiments a reset pulse sequence is used; some grey regions may reflect "non-reproducibility of the magnetization process" (p. 12).

**What standard practice requires.** Evidence that the process is reproducible: repeated scans of the same delay, comparison of the first and the last scan, the state before and after (P-25) [C-002, abstract read; unverified judgement on its practice].

**Assessment.** Gap. Each image is made of many separate exposures at successive scan positions (and two polarizations), each at the same delay, so the reconstruction assumes the same object in every exposure. The paper mentions the possibility of non-reproducibility but shows no check. The shape of the DW contrast in Fig. 3a and the smooth switching signature in Fig. 4 are consistent with reproducibility, which they would not be with large variations, but they are not a test.

**Claims affected.** B-01, C-01, C-02, C-03.

**What would close it.** Repeated scans at one delay with the difference between them, and the before/after static state.

## Topic 6: Difference imaging and guide lines (Fig. 5)

**What the paper does.** Fig. 5b is the difference of two images of opposite polarization; Fig. 5c is the difference of two same-polarization images shifted by half a period; Fig. 5d averages over 34 nm and draws guide lines on the maxima (p. 27).

**What standard practice requires.** A noise floor for a difference image, the same analysis for a null (excitation off or off-harmonic), a fit instead of drawn lines, and the sensitivity of the result to the averaging width (P-11, P-23, P-28).

**Assessment.** Gap. Differencing two frames half a period apart is a sound way to reject static contrast. It also keeps anything that changes with the drive at that frequency (DW oscillation, drift locked to the ring or the camera) and doubles the noise. The oscillations in Fig. 5d are about 1% with a similar amplitude of unstructured texture in Fig. 5c.

**Claims affected.** D-01, D-02.

**What would close it.** An excitation-off dataset processed identically, and a multi-frequency series.

## Topic 7: Controls and alternatives for the spin-wave and resonance claims

**What the paper does.** One frequency of spin waves is shown (of an applied range of 352 MHz to 4.93 GHz); two of eleven frequencies of the driven response; the TetraX simulations are described but not shown; neighbouring DWs are outside the field of view (pp. 16–18).

**What standard practice requires.** A frequency series for a dispersion, mode identification with a simulation, and drive amplitude known at each frequency [C-004, abstract read].

**Assessment.** Gap. The measurements are demonstrations of time-resolved imaging at several settings, not tests of an interpretation. The interpretation that is offered (waves from neighbouring DWs, a one-sided gap, a resonance near 3.7 GHz) rests on material not shown or not available.

**Claims affected.** D-01, D-03, D-04, D-05, E-01, E-04.

**What would close it.** The frequency series for λ(f), the simulated dispersion, and amplitude and phase of the driven response against frequency at constant drive.

## Topic 8: Consistency of numbers, tables and figures

**What the paper does.** Numbers across the text, Table 1 and captions (pp. 9–10, 13, 27).

**What standard practice requires.** One value per quantity (P-16, P-17).

**Assessment.** Mostly sound, with typing errors. I recomputed T_RF (2.839 ns), the Œrsted field (0.93 mT against 1 mT), 67 Gbit/s, S/N (2.24), 30:1, the dipolar exchange length, the 12 frames × 236 ps = one period, and the SW wavelength against the cross-section peaks (mean 171 nm, Phase 7 measurement on the vector curves of Fig. 5d): all agree. Phase 7 also found that the eleventh harmonic of 352.202 MHz is 3874.222 MHz, not the 3885.222 MHz printed in Sec. 3.5. Departures: Table 1 gives 252.202 MHz (text: 352.202 MHz); the single-bunch entry (0.8476 MHz, 1179.8 ns) differs by 0.1% from 352.202/416 = 0.8466 MHz (1181.1 ns); bunch FWHM and rms differ by 11% for a Gaussian (A-09); Fig. 5's panel label reads 1056,51 MHz against 1056.61 MHz in the caption; Fig. 3's wire composition (B-07). None changes a conclusion, except that B-03's value cannot be reproduced from Fig. 3a.

**Claims affected.** A-08, A-09, B-03, B-07.

**What would close it.** Correction of the table and labels.

## Topic 9: Statistics and replication

**What the paper does.** No uncertainty is stated on any quantity; no repeat measurements are reported; "results are shown here for only one value of each" (p. 16).

**What standard practice requires.** An uncertainty on each quoted quantity; the number of independent wires; how examples were chosen (P-3, P-20, P-22).

**Assessment.** Gap, but proportionate for a commissioning paper that says it "is not the purpose … to analyze in-depth" (Sec. 3.1). Each demonstration is one data set from an unspecified number of wires.

**Claims affected.** B-03, C-04, D-01, E-01.

**What would close it.** The number of wires and repeats per demonstration; v, λ and the threshold with uncertainties.

## Topic 10: Availability of data, code and supplementary material

**What the paper does.** "Data supporting the results can be made available by the authors upon reasonable request"; PyNX is named; no supplementary material (p. 22).

**What standard practice requires.** A repository with an identifier, or a stated reason [FAIR principles and Munafò et al. 2017, listed in the card; not opened here].

**Assessment.** Gap: data on request only, no reconstruction parameters, and several results deferred to papers that are not yet available (Gómez-Cruz 2026, 2027a, 2027b, Curci 2027).

**Claims affected.** C-04, D-05, E-04.

**What would close it.** A deposit of the reconstructed images and acquisition parameters for Figs. 3–6.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 10 |
| P-2 | Code or analysis detail | departs | Topics 1, 10; D-05 |
| P-3 | Uncertainty on each quantity | departs | Topic 9; B-03, C-04 |
| P-4 | Uncertainty propagated | departs | Topic 3 |
| P-5 | Calibration described | departs | Topics 2, 3; E-01 |
| P-6 | Control where effect should be absent | departs | Topic 7; D-01, E-01 |
| P-7 | Protection against expectation | not enough detail to tell | Topic 6 |
| P-8 | Alternatives tested | departs | Topic 7; C-03, D-03 |
| P-9 | Processing steps described | complies in part; parameters missing | Topic 1; A-01 |
| P-10 | Unprocessed data | departs | Topics 1, 10 |
| P-11 | Robustness to processing | departs | Topic 6; D-02 |
| P-12 | Evidence against tier | not applicable (no tier-3 claim) | Phase 2 |
| P-13 | Independent lines of evidence | departs | Topic 7; D-01, E-01 |
| P-14 | Conclusions match results | departs | D-01, E-01 |
| P-15 | Values beyond limits | complies (640 m/s is high but not beyond the literature; see B-03) | B-03 |
| P-16 | Same samples and values | departs | Topics 4, 8; B-07 |
| P-17 | Recomputable numbers | complies | Topic 8 |
| P-18 | Figures show what text says | departs (no time origin, scale or contrast scale in places) | Topic 8; C-01 |
| P-19 | Separate panels show different data | complies (no duplicated data found) | Phase 3 |
| P-20 | Number of independent samples | departs | Topics 4, 9 |
| P-21 | Effect sizes with uncertainty | departs | Topic 9 |
| P-22 | Disclosure of analysis choices | departs | Topic 9; E-02 |
| P-23 | Scatter fits the measurement | not enough detail to tell | D-02 |
| P-24 | Quantified spatial resolution | departs | Topic 1; A-05 |
| P-25 | Reproducibility of the repeated process | departs | Topic 5 |
| P-26 | Time origin, jitter, response | departs | Topic 2 |
| P-27 | Drive amplitude at each frequency | departs | Topic 3; E-01 |
| P-28 | Spin-wave identification | departs | Topic 7; D-01 |

## Effect on verdicts

No verdict changed.
