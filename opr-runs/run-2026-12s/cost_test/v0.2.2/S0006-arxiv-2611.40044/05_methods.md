# Phase 5: Methods deep-dive

The paper is an instrument-commissioning report. Its methods are the result. The topics below follow the chain from the electrical pulse to the plotted image.

## Topic 1: Time-resolved ptychography acquisition and reconstruction

**What the paper does.** Scanning ptychography with a 50 nm zone plate, a 2048 × 2048 CMOS camera (11 µm pixels), 1.5 × 1.5 µm² scans with 30–50 % overlap, PyNX reconstruction after subtracting a dark frame; left and right circular polarization images are aligned and combined into XMCD maps; energy about 1 eV below Fe L3 (Sec. 2.1, pp. 6–7). Excitation is locked to the ring frequency or its harmonics (full filling) or to the repetition rate of a low-filling mode (Sec. 2.3).

**What standard practice requires.** The frequency-locked scheme is the one available for ptychography with 2D detectors [C-001, C-002]. Reports state the scan geometry, exposure and reconstruction settings so the image can be reproduced, and give a resolution estimate for the mode claimed (P-2, P-9, P-23, P-24).

**Assessment.** Gap. The scheme itself is sound and matches the literature opened. The scan step, probe size, camera distance, exposure per position, number of positions and delays, reconstruction algorithm settings and image pixel size are not given; neither is the acquisition time per delay or the number of polarization repeats. The XMCD image is made from amplitude (optical density) while the cited pre-edge approach [C-011] relies on the phase signal; the paper does not say which channel the dynamic images use.

**Claims affected.** A-11, B-04, E-02, E-07.

**What would close it.** A table of acquisition and reconstruction parameters, and a statement of which signal (amplitude or phase) the XMCD maps use.

## Topic 2: Spatial resolution and contrast

**What the paper does.** Sec. 1.4 cites the literature for 10 nm resolution (B-01, B-03). Sec. 2.1 gives hardware but no resolution estimate; none of Figs. 1–6 carries one. Contrast is given as ±15 % (Figs. 3, 4) and ±0.06 or ±0.03 (Fig. 5); Fig. 6 has no scale. The X-ray incidence angle is not stated; at normal incidence the XMCD signal of a wire lying in the plane gives black-white contrast across the width for azimuthal magnetization (as seen) and none for axial magnetization.

**What standard practice requires.** A resolution estimate in the mode claimed, for instance Fourier ring correlation [C-022, unverified judgement], and the geometry and the component of magnetization seen [C-015, abstract only].

**Assessment.** Gap. The method's capability is established by the literature [C-002] but the achieved resolution is not shown. The finest measured feature of the dynamic images is about 50 nm FWHM (Fig. 4). This is the basis of the Major finding on B-04.

**Claims affected.** B-03 (not changed), B-04, E-07, C-06.

**What would close it.** A resolution estimate for the dynamic images and the incidence angle.

## Topic 3: Timing

**What the paper does.** The ring reference is delayed in 10 ps steps and used as trigger or clock; the bunch length is 47 ps (full filling), 89 ps (8-bunch), 98 ps (single bunch); the effective time resolution is stated as about 50 ps from the bunch width and a few ps pulse-to-pulse jitter (pp. 9–10).

**What standard practice requires.** The sources opened equate resolution with the bunch length [C-001]; a stronger report measures the electrical edge at the sample and defines time zero [C-005]. For locked excitation, bunch-to-bunch phase differences widen the effective pulse [C-002].

**Assessment.** Gap, partly. The probe-limited resolution is stated correctly for the modes used and sub-100 ps holds for them (A-05). Time zero, the edge at the sample (the generator is 'slightly below a nanosecond'), the generator's jitter against the ring clock and bunch-to-bunch phase offsets are not reported. Table 1 has a wrong full-filling frequency (252.202 MHz).

**Claims affected.** A-04, A-05, D-02, F-06.

**What would close it.** The measured current waveform at the sample next to a time-resolved series, and a stated definition of time zero.

## Topic 4: Electrical excitation, current calibration and heating

**What the paper does.** Pulses are generated with a 50 V pulse generator or an AWG, monitored on a 10 GHz oscilloscope by pick-off and transmitted signals; Eq. (1) gives the wire resistance from the plateau; current densities of 2.2×10^10 to 7×10^11 A/m² are quoted; the temperature rise 'allows to estimate' from the resistance (pp. 8–9).

**What standard practice requires.** Reports of current-driven time-resolved imaging give the pulse shape at the sample, the current at each frequency, and the Joule heating [C-005].

**Assessment.** Mixed. The ns-pulse monitoring is sound and Eq. (1) is consistent. Gaps: the 5 Ω sample of Fig. 2c is not one of the wires (resistivity and geometry give 64–260 Ω); the current above about 2 GHz 'could not be quantified', so the excitation amplitude behind Figs. 5 and 6 is unknown at the shown frequencies; no temperature values are given although an estimate is described. As an order of magnitude, the adiabatic heating is up to about 94 K for Fig. 3b's pulses and 15 K for Fig. 4's (assumed C_v of 3.9 MJ/m³K, ρ = 15 µΩ·cm, no heat loss), which makes the omission relevant to the dynamics.

**Claims affected.** A-07, A-08, F-01, G-01.

**What would close it.** Current versus frequency at the wire, a temperature value per condition, and the identity of the Fig. 2c sample.

## Topic 5: Samples and replication

**What the paper does.** Two series of electrodeposited wires, Fe20Ni80 with Fe70Ni30 modulations, diameters 245 and 135 nm (Sec. 2.2). Each figure shows one wire and one dataset. The paper says that physical results are in other papers (p. 11).

**What standard practice requires.** For a method demonstration, one well-chosen example per mode is acceptable, but the number of wires and runs behind the examples should be stated (P-20).

**Assessment.** Gap, minor for a demonstration. The number of wires measured, whether the images shown are typical, and the repeatability across runs are not stated. The Fig. 3 caption names the composition of the 245 nm wire as Fe70Ni30 whereas the text says Fe20Ni80 with Fe70Ni30 modulations.

**Claims affected.** D-02, D-03, E-01, F-03.

**What would close it.** The number of wires and datasets, and the selection rule for the frames shown.

## Topic 6: Processing and presentation of the images

**What the paper does.** XMCD maps from the left-right difference, same-polarization differences shifted by half a period (Fig. 5c), cross-sections averaged over 34 nm (Fig. 5d), dashed lines in Figs. 3 and 5d as 'guides to the eye'.

**What standard practice requires.** Processing steps described and raw or single-polarization images available for key results; objective extraction of positions and wavelengths with uncertainty (P-9–P-11, P-22).

**Assessment.** Gap. The guides are drawn by the authors and no extraction is described. My readings (Phase 7) from the embedded images and the vector guide lines in the PDF are about 560 m/s ± 100 m/s for the largest two-frame average speed of the DW (the authors' own guide curve implies about 340 m/s) and 170 nm ± 30 nm for the spin wave (guide lines: about 190 nm on the left of the DW and 155 nm on the right). These are of the order of the paper's 640 m/s and 170 nm, but the numbers carry no uncertainty and no stated extraction rule in the paper.

**Claims affected.** C-02, E-02.

**What would close it.** A stated procedure and uncertainty for each extracted number.

## Topic 7: Simulations

**What the paper does.** TetraX results are mentioned for the spin-wave band gap (Sec. 3.4) and the 3.7 GHz mode (Sec. 3.5); no inputs or outputs are shown.

**What standard practice requires.** Parameters (A, Ms, geometry, mesh) and the computed dispersion for any simulation result used to interpret data [C-023, the TetraX method paper].

**Assessment.** Gap. The claims that rest on it are limited by the paper's scope statement (Sec. 3.1, p. 11).

**Claims affected.** E-04, E-05, F-05.

**What would close it.** The simulation inputs and dispersion plot, or the cited companion paper once available.

## Topic 8: Internal consistency and recomputation

**What the paper does.** Quotes numbers that can be recomputed.

**Assessment.** Mostly sound. Recomputed and agreeing: Oersted fields (0.93 mT, F-02), the 30 : 1 advantage (D-05), the S/N factor (G-02), the data rate (G-07), the SOLEIL II bunch-length conversion (G-05), the dipolar exchange length (B-03), the 3rd harmonic (1056.606 MHz) and the 8th (2817.616 MHz). Disagreeing: the eleventh harmonic (3874.222 against 3885.222 MHz, F-04), the table's 252.202 MHz (A-03), 18 ps RMS against 47 ps FWHM (A-03, 10 %), 7.7 Gbit/s against 7.7 GB/s (G-08), Table 1's single-bunch row (0.8476 MHz, 1179.8 ns) against its 8-bunch row (0.8466 MHz, 1181.1 ns; found in Phase 7), 1056.61 against 1056,51 MHz in the figure (Cosmetic), the label 'RF period' where the excitation period is meant (Fig. 5 caption), the Fig. 3 composition (above), and the reference-list items listed in Phase 1.

**Claims affected.** A-03, F-04, G-08.

**What would close it.** Correct each number.

## Topic 9: Data and code availability

**What the paper does.** 'Data supporting the results can be made available by the authors upon reasonable request.' PyNX and TetraX are named. No supplementary material.

**What standard practice requires.** A repository holding the data for the main results, or a stated reason why they cannot be shared (the benchmarks named on the core card were not opened in this run).

**Assessment.** Gap (P-1, P-2). A method paper with diffraction data that are large would normally point to an archive of at least one dataset.

**Claims affected.** none directly.

**What would close it.** A deposit of one delay series with the reconstruction settings.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available and stated | departs | Topic 9 |
| P-2 | Analysis repeatable | departs | claims A-11, C-02, E-02; Topics 1, 6 |
| P-3 | Uncertainty on headline quantities | departs | claims A-04, C-02, E-02, B-04; Topic 6 |
| P-4 | Uncertainty carried into derived numbers | departs | claim C-02; Topic 4 |
| P-5 | Calibrations described | departs | claims A-07, A-04, D-01; Topics 3, 4 |
| P-6 | Control where effect absent | departs | claims A-01, D-02, E-01; Topic 5 |
| P-7 | How examples were chosen | departs | claims C-03, F-03; Topic 6 |
| P-8 | Alternatives tested by measurement | departs | claims C-04, D-03, E-04; Topics 3, 6 |
| P-9 | Processing steps described | departs | Topic 1; claim A-11 |
| P-10 | Unprocessed data shown | departs | Topics 1, 6 |
| P-11 | Robustness to processing | not enough detail to tell | claim E-02; Topic 6 |
| P-12 | Evidence matches an exceptional claim | not applicable | no tier-3 claim; claims E-04, E-05 |
| P-13 | Independent lines of evidence | departs | claims A-12, E-01, E-04 |
| P-14 | Conclusions matched to results | departs | claims F-01, B-04, G-10 |
| P-15 | Values beyond limits | complies | claims B-01, C-04; the 640 m/s equals earlier reports [C-006] |
| P-16 | Same samples and values everywhere | departs | claims A-02, A-03; Topics 5, 8 |
| P-17 | Numbers recomputable | complies | Topic 8; claims D-05, F-02, G-07 (three errors: F-04, G-08, A-03 typo) |
| P-18 | Figures show what text says | departs | claims C-03, F-03; Fig. 6 has no scale |
| P-19 | Separate measurements, separate data | complies | Figs. 3a, 3b, 5, 6 show different wires and settings; no duplicated panel found |
| P-20 | Number of wires and runs stated | departs | Topic 5 |
| P-21 | Effect sizes with uncertainties | departs | claims F-01, E-02 |
| P-22 | Scatter fits measurement | not enough detail to tell | claims C-02, E-02 |
| P-23 | Achieved resolution quantified | departs | claim B-04; Topic 2 |
| P-24 | Overlap and reconstruction detail | departs | claim A-11; Topic 1 |
| P-25 | Time zero, edge, jitter | departs | claims A-04, A-05, D-02; Topic 3 |
| P-26 | Reproducibility from pulse to pulse | departs | claims C-02, D-03; Topic 3 |
| P-27 | Geometry and XMCD contrast stated | departs | Topic 2; claim A-09 |
| P-28 | Current at wire and heating | departs | claims A-07, A-08, G-01; Topic 4 |
| P-29 | Wavelength with uncertainty, direction | departs | claims E-02, E-04 |
| P-30 | Both directions before non-reciprocity | departs | claims E-04, E-05 |
| P-31 | Simulation inputs and output | departs | claims E-05, F-05; Topic 7 |

## Effect on verdicts

No verdict changed in this phase. (Phase 7 later changed G-04 from Cannot Evaluate to Supported after reading the Borland 2014 abstract; see 07_verification.md.)
