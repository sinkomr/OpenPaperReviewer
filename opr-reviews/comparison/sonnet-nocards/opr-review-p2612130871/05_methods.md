# Phase 5: Methods deep-dive

## Topic 1: THz emission measurement and detection

**What the paper does.** Transmission THz time-domain emission spectroscopy, split-coil magnet cryostat, 10 to 300 K, up to 7 T, 800 nm, 35 fs, 1 kHz, 0.25 mJ/cm2, normal incidence, EO sampling in a 2 mm (110) ZnTe, Si wafer to block the pump, wire-grid polarizers to resolve Ex and Ey, piezo rotation stage (pp. 1-2).

**What standard practice requires.** For a mechanism assignment: a fluence series, the pump-direction reversal and a thickness series [C-001]; for comparisons of two polarization channels: a statement of detection-polarization response and extinction (P-28, unverified judgement); for absolute or comparative amplitudes: calibration.

**Assessment.** Gap. The setup is clearly described and the field-odd signal is large against the bare-substrate control. All amplitudes are in arbitrary units; no calibration of the EO detection, the polarizer response or the cryostat windows is given; fluence, spot size and thickness are single values. The sign convention of Ex and Ey, the zero of φ and the alignment of crystal axes to the lab axes are not described.

**Claims affected.** B-09, D-01, D-05, D-06, A-04.

**What would close it.** Fluence and thickness dependence, pump-direction reversal, polarizer-extinction and ZnTe-response calibration, and a description of the sample alignment.

## Topic 2: Sample preparation and structural characterization

**What the paper does.** 30 nm sputtered Mn2.86Ga on MgO(110), ICP composition, MgO(2 nm)/W(1 nm) cap, room-temperature theta-2theta XRD (p. 2, Fig. 1b).

**What standard practice requires.** For epitaxial films: in-plane phi-scan, rocking curve and the epitaxial relation (P-27) [C-014 for the family]; composition with an uncertainty.

**Assessment.** Gap. The out-of-plane kagome orientation is a reasonable inference from Fig. 1b. In-plane epitaxy, single variant, mosaic spread, strain, the fraction of tilted grains and the ICP uncertainty are not given. The composition lies outside the range characterized in [43] [C-002].

**Claims affected.** A-01, A-02, D-01, D-03.

**What would close it.** Phi-scan and reciprocal-space map; a statement of composition uncertainty.

## Topic 3: Magnetic characterization of the film

**What the paper does.** None: no magnetometry, Hall, Nernst or neutron data on the film. Magnetic states are inferred from the THz emission itself (Fig. 2) and from cited work.

**What standard practice requires.** The state at the measuring temperature needs characterizing when the interpretation depends on the net moment and on the octupole (P-26) [C-002, C-011].

**Assessment.** Gap, and the largest one. The octupole interpretation of the hysteresis loop (C-03), the neglect of dipole emission (B-07), the "tiny net magnetization" premise, the canting argument (C-06) and the 190 K kink (E-06) all depend on the film's moment, which is not measured. The cited literature shows composition- and temperature-dependent transitions with an increase of net moment at low temperature.

**Claims affected.** A-05, B-07, B-09, C-03, C-06, D-05, E-06.

**What would close it.** M(T, H) and a dc Hall or Nernst loop of the same film at 10 K and 300 K.

## Topic 4: Controls and nulls

**What the paper does.** Bare MgO substrate at 7 T (Fig. 1c); pump-polarization series (Fig. 1e); field reversal (Fig. 1f); film-side versus substrate-side pumping (Fig. 1f); field-even component tracked (Fig. 2).

**What standard practice requires.** A null for each ordinary alternative; for the mechanism, the bidirectional-pump test [C-001]; for the ordinary Nernst effect, a nonmagnetic reference of the same stack [C-003] (P-6, P-7).

**Assessment.** Sound for what each tests: the bare-substrate control, the polarization series and the polarity-on-flip comparison are cleanly shown and exclude the windows, polarization-dependent optical processes and spin-current-plus-inverse-spin-Hall origins. Gap for the alternatives that carry the headline: demagnetization dipole emission (not excluded by any test done), ordinary Nernst effect at high field (excluded only at 0 T), the locked weak moment against the octupole (not separable).

**Claims affected.** B-01, B-04, B-06, B-07, B-09, C-06, D-05.

**What would close it.** The bidirectional-pump measurement, a nonmagnetic reference film, and fluence and thickness series.

## Topic 5: Data processing

**What the paper does.** Field-odd and field-even parts from opposite field branches, "peak amplitude" at t = 0 or 0.8 ps in Fig. 2, sinusoidal fits (Fig. 3a), reference curves (Fig. 3b), peak-to-peak amplitude (Fig. 4b) at one field sign.

**What standard practice requires.** Each step with its parameters; raw and processed data; robustness to the choice of peak time (P-9, P-10, P-11).

**Assessment.** Gap with some sound practice. The decomposition is defined by a formula and raw waveforms are shown for the key traces (Figs. 1c,e,f, 4a). It is not stated which time point defines "peak amplitude" in Fig. 3, whether Fig. 3 uses raw or field-odd data (the text implies raw), what the fit functions and parameters are, or how the zero-field state was prepared. Fig. 4b is not decomposed. Because the easy-plane and hard-axis waveforms differ by a 0.8 ps delay, a single time point mixes mechanisms in Fig. 3b.

**Claims affected.** D-01, D-03, D-04, E-02, E-05.

**What would close it.** Full waveforms versus angle, the field-odd part at 7 T, and a stated peak definition.

## Topic 6: Statistics, replication and uncertainty

**What the paper does.** One film, one fluence, no error bars, no repeats, quantities such as 0.4 T, 34%, 24%, 16% and 190 K are read from single traces; arbitrary units throughout.

**What standard practice requires.** Number of independent samples and repeat runs; uncertainties on headline quantities (P-3, P-4, P-12, P-13) [JCGM-type uncertainty practice is the benchmark of the core cards, not cited as a source here].

**Assessment.** Gap, mitigated by the size of the effects. The large hysteresis loop, the sign reversal on field reversal and the angular patterns are far above visible scatter, so qualitative conclusions do not depend on formal statistics; numbers quoted to two digits (34%, 24%, 16%) rest on one run each, and the 190 K kink is a slope change read by eye.

**Claims affected.** C-02, E-02, E-05.

**What would close it.** Repeat scans and a second film, with uncertainties on the quoted numbers.

## Topic 7: Consistency of numbers, figures and text

**What the paper does.** Quantities are repeated between text and figures.

**What standard practice requires.** The same value everywhere; numbers recomputable from plotted values (P-20 to P-23).

**Assessment.** Sound with minor points. The remanence ratio recomputed from Fig. 2c (33%) agrees with 34%; the amplitude ratios from Fig. 4b (24% and 17%) agree with 24% and 16%; the 0 T amplitude in Fig. 3a (about 1.6) against 7 T (about 5.1) gives about 31%, near the 34% of Fig. 2c; the substrate-side and film-side delay in Fig. 1f (about 2.4 ps) agrees with the estimate from the substrate thickness. The 90 degree phase difference at 0 T reads as about 100 degrees. The text says the minima in Fig. 3b differ while the drawn reference curves do not. No panel appears twice under different labels: Figs. 1c, 1e, 1f and 4a are visibly different traces (the 7 T easy-plane waveform of Fig. 1c reappears as the film-side +7 T trace of Fig. 1f and as the LP trace of Fig. 1e, which are all labelled as the same configuration).

**Claims affected.** C-02, D-01, D-04, E-02.

**What would close it.** Nothing further beyond the points under Topics 5 and 6.

## Topic 8: Availability of data and code

**What the paper does.** "available from the corresponding authors upon reasonable request" (p. 4). No code, no supplementary material.

**What standard practice requires.** A repository for the data behind the main results (P-1, P-2).

**Assessment.** Gap. Data on request only; the processing is simple but not fully specified (Topic 5).

**Claims affected.** All claims whose numbers were read from plots.

**What would close it.** Deposit of the waveforms behind Figs. 1-4.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8 |
| P-2 | Analysis repeatable | departs | Topic 5; D-01 |
| P-3 | Uncertainty on headline numbers | departs | Topic 6; C-02, E-02 |
| P-4 | Uncertainty carried through | not enough detail to tell | Topic 6; C-02 |
| P-5 | Calibration described | departs | Topic 1; A-04 |
| P-6 | Control in which effect absent | complies (substrate); departs (nonmagnetic reference) | Topic 4; A-03 |
| P-7 | Alternatives excluded by measurement | departs | Topic 4; B-07, B-09, C-06, D-05 |
| P-8 | Blinding, randomization | not applicable | Topic 4 |
| P-9 | Processing steps described | departs | Topic 5 |
| P-10 | Raw alongside processed | complies | Topic 5; C-01 |
| P-11 | Robustness to processing choices | departs | Topic 5; C-05, D-01 |
| P-12 | Sample number, unit of replication | departs | Topic 6; A-01 |
| P-13 | Effect sizes with uncertainties | departs | Topic 6 |
| P-14 | Disclosure of selection and preparation | departs | Topic 5; D-01 |
| P-15 | Scatter and marking of fits | departs | Topic 5; D-03 |
| P-16 | Evidence in proportion for exceptional claims | departs | D-05 |
| P-17 | Independent lines of evidence | departs | B-09, D-05 |
| P-18 | Conclusions matched to results | departs | D-05, D-06, F-05 |
| P-19 | Values beyond established limits | not applicable | none found |
| P-20 | Same value everywhere | complies | Topic 7 |
| P-21 | Numbers recomputable | complies | Topic 7; C-02, E-02 |
| P-22 | Figures show what the text says | complies (with Fig. 3b minima departing) | Topic 7; D-04 |
| P-23 | Separate panels show different data | complies | Topic 7 |
| P-24 | Pump-direction reversal as well as flipping | departs | Topic 4; B-09 |
| P-25 | Thickness series for a bulk gradient | departs | Topic 1; B-05 |
| P-26 | Magnetic state of the film characterized | departs | Topic 3; A-05 |
| P-27 | In-plane epitaxy shown | departs | Topic 2; A-02 |
| P-28 | Detection polarization calibrated (unverified judgement) | not enough detail to tell | Topic 1 |

## Effect on verdicts

No verdict changed.
