# Phase 5: Methods deep-dive

## Topic 1: Thermometry and film temperature under illumination

**What the paper does.** Temperature is read by the PPMS (a "thermocouple" is mentioned, p.6) while a laser of 5.9 mm spot radius illuminates the sample at up to 833.0 mW cm-2 (about 0.91 W if the spot is uniform; A-08). A ramp-rate control is said to remove thermometer inaccuracy (Fig. S5, not supplied). The paper later states that heating "cannot be quantitatively excluded" (p.11).

**What standard practice requires.** A film-temperature calibration under illumination (a second sensor on the film or substrate, or a dark control at the same Rn or temperature) and, for steady-state CW light, a demonstration that the shift is not bolometric [C-003 shows self-heating as a source of hysteretic thin-film I-V behaviour].

**Assessment.** Gap. Rn at 90 K rises with power (Figs. 2f, 3d) and I-V loops are attributed to hot spots. A ramp-rate test only addresses sensor lag.

**Claims affected.** B-01, C-07, C-11, E-04, E-01, F-01.

**What would close it.** A thermometer on the film or substrate; a dark control heated to the same temperature; pulsed illumination.

## Topic 2: Reproducibility, baselines and run design

**What the paper does.** One 300 nm and one 15 nm film are shown. The dark baselines of the same film differ between figures: 300 nm Tc onset 86.57 K (Fig. 1g), 86.1 K (text) and about 87.1 K (Fig. 2d); Tc zero 81.34, about 84.5 and about 85.3 K; Rn(90 K) about 0.61 ohm (Fig. 2c) and 1.4 ohm (Fig. 2f). The 15 nm film is about 37.5 ohm at 90 K in Fig. 3d but about 150-200 ohm in Fig. 1f-g, and Tc zero is 67.75 K against about 73 K. The order of power steps, dwell times, cooldown count, measuring current and error bars are not stated.

**What standard practice requires.** Repeat runs, a dark reference in the same cooldown, randomized order, error bars.

**Assessment.** Gap. The first 'dome' amplitude (0.4-1 K) is smaller than the unexplained baseline differences, and the second dome rests on single runs.

**Claims affected.** C-01, C-04, C-07, C-08, B-02.

**What would close it.** Repeated randomized-order series in several cooldowns, with error bars.

## Topic 3: Sample characterization

**What the paper does.** XRD on the 300 nm film (Fig. 1e) shows strong (00l) peaks, weak a-axis peaks and Y2O3; TEM gives thickness (Figs. 1b-c); R-T gives Tc onset and zero and a linear normal state to 130 K down to T*.

**What standard practice requires.** Rocking curves, in-plane epitaxy, oxygen content, Jc.

**Assessment.** Sound for orientation (A-02, A-06). Gap for the 99.95% fraction, strain and optimal-doping statements (A-03, A-05, A-01), whose details are in missing supplementary material or not given. The 15 nm film is of lower quality (Tc zero 67.75 K).

**Claims affected.** A-01, A-03, A-04, A-05, A-07.

**What would close it.** Supplementary Note 1 and Fig. S4; reciprocal-space maps; oxygen content.

## Topic 4: Optical coupling and calibration

**What the paper does.** Wavelength series at "constant power" (value not given); 532 nm power series; calibration in Fig. S2 (not supplied). Penetration depth 70-80 nm from ref. 21.

**What standard practice requires.** Absorbed power or photon flux held constant across wavelengths; reflectance and absorption at each wavelength; beam profile and sample overlap.

**Assessment.** Gap. Absorbed power at each wavelength is unknown; ref. 21's abstract does not state the depth (D-04).

**Claims affected.** B-02, B-04, B-06, D-04, D-05, A-08.

**What would close it.** Reflectance and transmittance of the films at all wavelengths; equal-flux wavelength series.

## Topic 5: Data processing and figures

**What the paper does.** Tc onset, half-Rn and zero are read off R-T curves; dR/dT is plotted for Fig. 4; Fig. 5 is a smooth drawn curve. The 833.0 mW cm-2 curve of Fig. 2e is not represented in Fig. 2g or Fig. 5. The text states Tc onset minimum 71.2 K (Fig. 2g shows about 74 K). The Fig. S6 citation for the 9 T data appears to be a mix-up with S7.

**What standard practice requires.** Stated extraction procedure and derivative smoothing; all data shown or the exclusion rule given; text matching figures.

**Assessment.** Gap (C-02, C-08, D-02). The Tc definitions themselves are clear and consistent with the figures.

**Claims affected.** C-02, C-08, D-02.

**What would close it.** A table of Tc values per run; raw dR/dT with smoothing widths.

## Topic 6: Magnetic-field experiment

**What the paper does.** 9 T at one power (172.9 mW cm-2); R-T and dR/dT for both films; no dark 9 T curves; field orientation not stated.

**What standard practice requires.** Dark control at the same field; several fields; orientation.

**Assessment.** Gap for the explanation (D-05, E-06, E-07); sound as an observation of field broadening (D-01, D-03).

**Claims affected.** D-02, D-05, E-06, E-07.

**What would close it.** Dark and illuminated field series.

## Topic 7: Availability and statistics

**What the paper does.** Data "available from the corresponding authors upon reasonable request"; no code; no repository; no uncertainties anywhere; sample count not stated.

**What standard practice requires.** Data in an archive or a stated reason; uncertainties and sample counts.

**Assessment.** Gap. Supplementary figures S1-S7 and Note 1 were also not available for this review.

**Claims affected.** All numerical claims; A-03, A-04, A-08, B-01 specifically.

**What would close it.** Deposit R-T raw data for every run with metadata.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 7 |
| P-2 | Analysis repeatable | departs | Topic 5; A-08 |
| P-3 | Uncertainty on quantities | departs | B-02, C-01, C-04; Topic 2 |
| P-4 | Uncertainty carried through | not enough detail to tell | A-03, A-05 |
| P-5 | Calibration described | not enough detail to tell | A-08, B-01; Topic 4 |
| P-6 | Control comparison | departs | C-06, D-05, E-04; Topic 1 |
| P-7 | Ordering, blinding | not enough detail to tell | C-03, C-07; Topic 2 |
| P-8 | Alternatives tested | departs | B-04, E-01, E-04; Topic 1 |
| P-9 | Processing steps described | departs | Topic 5; D-02 |
| P-10 | Raw data shown | departs | Topic 7; C-10 |
| P-11 | Robustness to processing | not enough detail to tell | D-02 |
| P-12 | Evidence for tier-3 claims | departs | E-01, E-04, F-01 |
| P-13 | Independent lines of evidence | departs | E-01, E-06 |
| P-14 | Conclusions matched | departs | F-01, F-02, E-01 |
| P-15 | Values beyond limits | complies | A-01 (Tc below 92 K) |
| P-16 | Same value everywhere | departs | C-01, C-02, C-04; Topic 2 |
| P-17 | Numbers recomputable | complies | D-04 (75/300), B-06 (1.38 eV), E-10 |
| P-18 | Figures show what text says | departs | C-02, C-08 |
| P-19 | Separate data are separate | complies | Figs. 2b/2e, 3b |
| P-20 | Sample size stated | departs | C-05, C-07, C-12 |
| P-21 | Effect sizes with uncertainty | departs | B-02, C-01, C-04 |
| P-22 | Analysis choices disclosed | departs | C-07, C-08 |
| P-23 | Scatter fits measurement | not enough detail to tell | C-08 (Fig. 5 is a drawn curve) |
| P-24 | Film temperature / bolometric control (ad hoc) | departs | B-01, E-04; Topic 1 |
| P-25 | Persistence and history checks (ad hoc) | departs | C-01, E-02 |
| P-26 | Absorption and penetration source checked (ad hoc, unverified benchmark) | departs | B-06, D-04, E-10 |

## Effect on verdicts

No verdict changed.
