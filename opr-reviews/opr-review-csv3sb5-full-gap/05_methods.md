# Phase 5: Methods deep-dive

## Topic 1: Tunneling spectroscopy of the gap

**What the paper does.** Point spectra at 5 mK base temperature, setpoint −1 mV / 100 pA, Vrms = 5 µV, tungsten tips (Fig. 2 caption; End Matter). Peak and shoulder energies read from the spectra without a gap-model fit; ZBC normalized to dI/dV at −1 mV (End Matter p. 7).

**What standard practice requires.** Stated temperature and modulation, a demonstrated energy resolution, a normal-state or high-bias reference for normalization, tip-independence, and, for statements about gap structure, fits of candidate gap functions with their broadening (T-STM-STS items 2, 5, 7; card benchmarks).

**Assessment.** Sound in acquisition: the 5 µV modulation and the setpoint are given, and the flat bottom and steep edges of Fig. 2(d) are well resolved. Gaps: (a) the stated resolution (< 20 µeV) has no calibration (B-01); (b) normalization at −1 mV, where the high-RRR spectrum is still sloped, is not a normal-state reference; (c) no fit distinguishes an anisotropic full gap from a nodal gap with scattering, so the minimum gap (≈ 0.1 meV by inspection) is not quantified; (d) tip-independence is not documented although several tips were used (B-06, D-03).

**Claims affected.** B-01, B-02, B-03, B-06, D-03, D-05, D-10.

**What would close it.** A reference-superconductor or Fermi-edge fit of the effective temperature; a spectrum above Tc or Hc2 for normalization; Dynes-broadened fits of isotropic, anisotropic and nodal gaps to Fig. 2(d,e); spectra of both batches with a common tip.

## Topic 2: Samples, batches and their characterization

**What the paper does.** Two self-flux recipes produce two batches (End Matter p. 7). RRR measured on one crystal per batch (Fig. 5). STM on two high-RRR and three lower-RRR samples. Defect densities from one 45 × 45 nm² field per batch (Fig. 2(a,b)).

**What standard practice requires.** Growth details, measured composition, homogeneity within the batch, and identification of which specimen each data set comes from (T-CRYSTAL-GROWTH 1, 5, 6, 8); relating the spread between samples to measured properties (T-REPRODUCIBILITY 3).

**Assessment.** Growth routes are reported in useful detail and the RRR curves are shown with ratios at four reference temperatures, which is good practice. Gaps: composition was not measured; the RRR was not measured on the STM specimens; the batches differ in recipe as well as in disorder; the lower-RRR crystal shows no zero resistance down to 2 K (A-03), which the paper reports but does not discuss as a possible source of the extra low-energy weight. Which specimen each panel of Fig. 2 comes from is not stated.

**Claims affected.** A-01, A-03, A-06, D-03, D-06, D-10.

**What would close it.** Composition (e.g. EDS or WDS) for both batches; RRR or Tc measured on the STM specimens or on several crystals per batch; a statement of the specimen behind each panel.

## Topic 3: Defect identification and local spectroscopy

**What the paper does.** Assigns dark depressions to Sb1-site vacancies by lattice registry (Fig. 1(d)) and the pz tunneling argument; takes 11 spectra between two vacancies (Fig. 2(c,f)); compares Cs-rich and Cs-free regions (not shown).

**What standard practice requires.** The defect and the lattice in one atomically resolved image; spectral line cuts with enough sampling to resolve the length scale claimed; shown data for each comparison (C-CONTROLS 1, C-PROCESSING 2).

**Assessment.** The line cut through two vacancies is clear and shows the gap unchanged (C-01). Gaps: the overlay in Fig. 1(d) shows no isolated defect (A-05); 0.75 nm spacing does not resolve a ≈ 1 nm extent (C-03); shoulder amplitudes vs position are not plotted (C-03); the Cs comparison is not shown (C-06).

**Claims affected.** A-05, C-03, C-06, C-07.

**What would close it.** An overlay on an image containing a defect; a denser line cut with the extracted shoulder amplitude plotted; the Cs-rich vs Cs-free spectra.

## Topic 4: Conductance mapping and the PDW null test

**What the paper does.** One 60 × 60 nm² field, 400 × 400 pixels, topograph plus dI/dV maps at ±0.15 mV with setpoint −10 mV / 1 nA and Vrms = 100 µV (Fig. 3 caption; End Matter). Plane subtraction, line flattening, Hann window, Fourier transform; real-space single-sinusoid fits at the test wave vectors; noise from 300 random q at the same |q| (99th percentile) with exclusions around superlattice peaks and the 4a0 streak; detection thresholds by injecting sinusoids at 20 random q with random phase, 19/20 criterion; normalization to the 2×2 CDW amplitude.

**What standard practice requires.** Processing steps stated and shown not to create or remove features; setpoint conditions stated with awareness of setpoint artifacts in Fourier-transformed maps [C-017]; modulation small compared with the energy scale mapped; detection limits by injection; more than one field of view (T-IMAGE-ANALYSIS 1, 4, 5, 7; T-STM-STS 4, 5, 8).

**Assessment.** The detection-limit procedure is careful and fully described, and is better than what is common in STM PDW searches: it states a quantitative sensitivity instead of only a visual absence. The conclusion is worded to match (E-08). Gaps: (a) the 100 µV rms modulation makes the "in-gap" maps integrate up to the coherence-peak energy (E-03); (b) one field of view on one sample; (c) per-case thresholds are not tabulated (E-06); (d) the 1/4 QBragg amplitudes in both conductance maps sit just below their noise levels, near an isotropic ring in the Fourier image, which the paper does not comment on (E-05); (e) the observable used in [C-002] (gap and coherence-peak modulation) is not analysed (E-09). Setpoint effects [C-017] would add contrast at wave vectors present in the integrated LDOS (e.g. 2×2, 4a0), not remove a modulation, so they do not threaten the null result.

**Claims affected.** E-03, E-05, E-06, E-07, E-09.

**What would close it.** Maps with small modulation at several energies through the gap edge, gap maps Δ(r), a second field of view, and a table of thresholds.

## Topic 5: Quantities, uncertainties and processing transparency

**What the paper does.** Reports ZBC (4.5%, 17%), peak energies (0.29, 0.26–0.30 meV), shoulder amplitudes (≈ 3%, 2–4%, < 1%), defect densities (0.3%, 3.2%), RRR, CDW amplitude (0.7–0.8%, 10%) and thresholds (0.3–0.6), all without uncertainties. Processing for the shoulder (smoothing not specified) and maps is described in words.

**What standard practice requires.** Uncertainties on reported quantities and their propagation (C-UNCERTAINTY 1, 2); processing parameters complete enough to repeat (C-PROCESSING 1, 3).

**Assessment.** Gap. No quantity has an uncertainty; spreads over positions, regions and samples are not reported. The processing descriptions are otherwise unusually explicit for a letter (End Matter), which makes the analysis reproducible in outline. Internal consistency is good: every value checked agrees between abstract, text, captions and End Matter (Topic 6).

**Claims affected.** B-02, B-05, B-06, C-02, C-03, A-06, E-04, E-06.

**What would close it.** Uncertainties or spreads for the headline quantities (ZBC per batch, peak energy, thresholds).

## Topic 6: Internal consistency

**What the paper does.** Repeats key numbers in abstract, text, captions, End Matter and the Significance box.

**What standard practice requires.** One value per quantity throughout (C-CONSISTENCY 1–3).

**Assessment.** Sound. ZBC 4.5% and 17%, peak 0.29 meV, shoulder 0.47 meV, defect densities 0.3% and 3.2%, RRR 323 and 43, TCDW 95 and 93 K, thresholds 0.3–0.6 and the 2×2 normalization agree everywhere they appear. RRR values recomputed from Fig. 5 (≈ 330 and ≈ 41) and ZBC values read from Fig. 2 agree. The only mild tension is TCDW ≈ 94 K in the introduction vs 95 K and 93 K for the two crystals, which is within the stated "one measurement step". Fig. 2(d) and 2(f) show independent traces.

**Claims affected.** None.

**What would close it.** Nothing needed.

## Topic 7: Availability of data and code

**What the paper does.** No data or code availability statement; no supplementary material.

**What standard practice requires.** Data behind the main figures in a repository, or a stated reason (C-AVAILABILITY 1, 2).

**Assessment.** Gap. Several data sets described in the text are not shown (00_extraction.md §6), and no data are deposited.

**Claims affected.** B-06, C-06, E-06.

**What would close it.** Deposit the spectra, maps and analysis scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 7 |
| P-2 | Code or analysis detail | not enough detail to tell | Topic 4, 7; E-06 |
| P-3 | Uncertainty on quantities | departs | Topic 5 |
| P-4 | Uncertainty propagation | departs | Topic 5; E-06 |
| P-5 | Calibration of energy and scanner | departs | B-01; Topic 1 |
| P-6 | Control comparison | departs | B-02 (no normal-state spectrum); C-06 |
| P-7 | Protection against expectation | not enough detail to tell | B-06; Topic 1 |
| P-8 | Alternatives tested by measurement | departs | B-03, D-03, D-06, A-05 |
| P-9 | Processing steps described | complies | Topic 4, 5; B-05 |
| P-10 | Unprocessed data shown | not enough detail to tell | Topic 3 (C-06 not shown) |
| P-11 | Robustness to processing choices | not enough detail to tell | C-03, E-05 |
| P-12 | Evidence proportionate to claims | complies | D-05, E-07 |
| P-13 | Independent lines of evidence | departs | D-05 (STM only, bulk via literature); E-07 |
| P-14 | Conclusions matched to results | departs | D-06, D-10 |
| P-15 | Values beyond established limits | departs | B-01 (resolution uncalibrated); A-01 (RRR unusually high, not commented) |
| P-16 | Same value throughout | complies | Topic 6 |
| P-17 | Numbers recomputable | complies | A-01, A-06, E-02, D-04 |
| P-18 | Figures show what text says | departs | A-05 (Fig. 1(d) overlay shows no defect) |
| P-19 | Separate measurements, separate data | complies | B-02; Topic 6 |
| P-20 | Number of independent samples stated | departs | B-06 |
| P-21 | Effect sizes with uncertainties | departs | E-05, E-06 |
| P-22 | Analysis choices disclosed | departs | B-02, B-06 (representative spectra) |
| P-23 | Scatter fits measurement | complies | C-01, E-05 |
| P-24 | Signal justified as LDOS | complies | B-03, C-05 (matrix-element argument given) |
| P-25 | Tip independence | departs | B-06, D-03 |
| P-26 | Surface identified; bulk relevance | departs | A-04 (complies), B-03, D-05 (bulk relevance via literature only) |
| P-27 | Setpoints stated; setpoint independence | departs | Figs. 1–4 captions (stated); no setpoint variation shown |
| P-28 | Resolution adequate for features | departs | B-01, E-03 |
| P-29 | Gap extraction method and uncertainty | departs | Topic 1; B-03 |
| P-30 | Scanner calibration and processing | not enough detail to tell | Topic 4 (no calibration stated) |
| P-31 | Zero resistance | departs | A-02 (complies), A-03 (lower-RRR not zero) |
| P-32 | Tc criterion | complies | A-02 ("reaches zero below 2.9 K") |
| P-33 | Contact configuration | not enough detail to tell | A-01 |
| P-34 | Conversion to resistivity | not enough detail to tell | A-01 |
| P-35 | Growth route reported | complies | Topic 2 |
| P-36 | Composition measured | departs | Topic 2 |
| P-37 | Homogeneity within batch | departs | Topic 2 |
| P-38 | Specimen identified per data set | departs | Topic 2 |
| P-39 | Background correction | complies | Topic 4 |
| P-40 | Drift and scan-line effects | not enough detail to tell | Topic 4 |
| P-41 | Processing does not create features | complies | Topic 4 (injection tests) |
| P-42 | Segmentation rule | complies | A-06 |
| P-43 | Choice and number of fields | departs | A-06, E-07 |
| P-44 | Thermometer calibration | not enough detail to tell | B-01 |
| P-45 | Sample at thermometer temperature | not enough detail to tell | B-01 |
| P-46 | Electron temperature measured | departs | B-01 |
| P-47 | Best vs typical specimen | departs | B-02, B-06 |
| P-48 | Independent preparations | complies | Topic 2 (two batches; but one per condition) |
| P-49 | Spread related to measured properties | departs | D-03, D-06 |
| P-50 | Preparation details reported | complies | Topic 2 |
| P-51 | Comparison with other laboratories | departs | D-06 (tip-effect explanation of [30] not addressed) |

## Effect on verdicts

No verdict changed.
