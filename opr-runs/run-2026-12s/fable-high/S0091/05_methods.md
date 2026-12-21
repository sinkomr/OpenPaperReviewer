# Phase 5: Methods deep-dive

## Topic 1: The films compared and their record

**What the paper does.** Films are grown by pulsed laser deposition under one stated set of conditions (p. 13). Three kinds of film, "strongly leaky, moderately leaky and ferroelectric", are distinguished by their capacitor yield (p. 5) and said to be processed "under identical optimized conditions". A fourth film is made after "optimization of the post-deposition cooling profile" (p. 12). Structural data are shown for a ferroelectric film (Fig. 1) and, as a θ–2θ scan only, for a leaky film (Fig. S1).

**What standard practice requires.** A comparison between nominally identical samples needs each sample listed with its conditions, thickness and count (core cards C-CONSISTENCY and C-STATISTICS). The work the paper builds on reports its cooling conditions explicitly [C-005].

**Assessment.** Gap. The only cooling condition in the Methods is the optimized one, so the conditions of the three earlier kinds of film are unknown. The YHO thickness is a range, 7–10 nm, with no value per film; at a fixed bias this changes the field by 40%. The number of films in each category is not given. The moderate and optimized films have no structural data at all. What is sound: the structural characterization of the film in Fig. 1 is thorough for its purpose (θ–2θ, pole figure with 2θ scans of all thirteen poles, AFM, STEM), and Fig. S1 does show the two θ–2θ scans to be alike.

**Claims affected.** A-08, E-05, F-02, F-05.

**What would close it.** A table of all films: growth date, YHO and LSMO thickness from reflectivity, cooling pressure and rate, and the device counts.

## Topic 2: Capacitor measurements and yield statistics

**What the paper does.** W electrodes of 30–150 µm diameter; P–E, I–E and PUND on a Radiant tester (pp. 13–14). Yields: 0 of 9, 4 of 9, 6 of 8 and, after optimization, 10 of 10 (Fig. 1G, Fig. 6F). One loop of each kind is shown (Figs. S2, S3, S5).

**What standard practice requires.** The unit of replication, the classification rule and the comparisons made should be stated (core card C-STATISTICS). Small counts carry wide intervals.

**Assessment.** Gap. The rule for calling a capacitor ferroelectric or leaky is not given, nor the electrode size of each device counted, the frequency, or the number of cycles. The two best-film devices that broke down are plotted as "Leakage". Reviewer's calculations: 10 of 10 has an exact 95% interval of 69–100%; 10 of 10 against 6 of 8 gives p = 0.18 and against 4 of 9 gives p = 0.011 (Fisher's exact test, two-sided). One film per condition cannot show reproducibility. Fig. S3 has non-monotonic axis labels and a current scale a thousand times that of Fig. S2; the coercive fields of Fig. S5B (about 6–8 MV/cm) are about twice those of Figs. S2B and S3 (about 3–4.5 MV/cm), without comment. Fields of up to 13 MV/cm are applied to capacitors in Fig. S5. What is sound: the counts are stated as counts, with denominators, and the percentages follow from them; PUND is used for the remanent polarization, which removes the leakage contribution.

**Claims affected.** A-09, A-10, A-11, F-04, F-05.

**What would close it.** Per-device tables with electrode size and classification rule; several films per condition.

## Topic 3: Biased-tip scanning and conductive AFM

**What the paper does.** An area beside an electrode of known behaviour is scanned repeatedly with a Pt-coated tip while a d.c. bias on the sample is stepped from scan to scan, up to ±9 V (leaky region, nine scans) or ±10 V (ferroelectric region, fourteen scans); RMS roughness, height and tip current are recorded (Figs. 2–4, S4; Methods p. 14).

**What standard practice requires.** For a tip-induced change at high field, the ordinary process to be excluded is electroforming: vacancy creation, O2 evolution at the anode and Joule heating [C-009, abstract]. That needs the field relative to breakdown, the polarity dependence, and thresholds over several regions (P-25). The paper's own reference [34] puts the breakdown of typical Hf0.5Zr0.5O2 at 4–5 MV/cm and of an LSMO-based stack at 10–18 MV/cm [C-003]. Irreversible bias-induced changes are detected by comparing topography before and after and by chemical imaging, cross-sectional STEM among the tools named [C-007].

**Assessment.** Mixed. Sound: the stepped-bias series with a roughness value per scan is a clear design; the strip experiment of Fig. 2I–K, in which a fresh strip is scanned inside an already-roughened area, is a good internal control for the coincidence of current and deformation; cross-sectional STEM of scanned regions is the kind of chemical and structural follow-up that [C-007] names, and it confirms that the two surface responses correspond to different interfacial changes. Gaps: one region of each kind is shown and the number scanned is not stated; the two bias sequences differ; scan rate, pixel count, contact force, humidity, tip radius and tip condition are not given, so neither the dose nor the charge passed can be computed; the applied field is 9–13 MV/cm, in the breakdown range of [C-003]; polarity is not analysed, although the onset falls on a negative-bias scan (B-01); the bias of the null current map (Fig. S4) is not stated; no current–voltage curve is taken on a roughened spot. Fig. 3I replots Fig. 3H against a different index and without its last three points (B-09). "Operando" describes a bare film under a tip, not a working device.

**Claims affected.** B-01, B-04, B-05, B-07, B-08, B-09, C-05, C-07, E-05, E-06, F-06.

**What would close it.** Scan settings; thresholds at each polarity on several regions of films of known thickness; point I–V curves before and after roughening; the same scans on the moderate and optimized films.

## Topic 4: PFM spectroscopy

**What the paper does.** Off-field amplitude and phase loops at one pristine and one bias-cycled location, with 0.65 V a.c. near 380 kHz and d.c. sweeps to about ±13 V (Fig. 4C–D; Methods p. 14).

**What standard practice requires.** Loops with phase reversal and a butterfly amplitude occur on non-ferroelectric oxides, including amorphous HfO2 [C-007]; charge injection and electrostatic forces produce them [C-008, abstract]. Separating the cases needs further measurements, such as the dependence on a.c. amplitude and read voltage, or written domains followed in time (P-23, P-24).

**Assessment.** Gap for the inference, sound for the observation. The contrast between the two locations is clear. None of the separating measurements is reported, and the bias-cycled location is one that the paper itself describes as electrochemically changed. The capacitor data (switching-current peaks, PUND) establish ferroelectricity of the films independently, which limits the damage: the PFM loop is not the only evidence that these films switch, only the only evidence that the raised area does.

**Claims affected.** C-03, C-04, C-05.

**What would close it.** Loops against a.c. amplitude and read voltage; a written-domain image and its retention; loops at several locations.

## Topic 5: STEM-EELS of the Mn L2,3 edge

**What the paper does.** Spectrum images at 300 kV without a monochromator; power-law background, Hartree–Slater cross-sections with plural-scattering correction, a window of about 80 eV, Gaussian fits for the L3 and L2 areas (p. 14). Ratios are plotted for nine regions (ferroelectric sample) or six (leaky sample), pristine and scanned (Fig. 5D, 5G).

**What standard practice requires.** Features of the Mn L2,3 edge vary linearly with Mn valence in bulk manganites and serve as a calibration [C-001, abstract]; a study applying that calibration gives an L3/L2 ratio of about 2.5 for Mn 3.3+ [C-011]; the ratio method resolves valence to about 0.3 at best [C-012]. A valence claim therefore needs a reference measured the same way, the extraction procedure tied to the calibration used, and control of thickness and beam effects (P-26).

**Assessment.** Mixed. Sound: the processing steps are named; several regions per condition are measured, which is what allows the spread to be discussed at all; pristine and scanned regions sit side by side in one lamella (Fig. S6), which controls for lamella-to-lamella differences in that comparison. Gaps: no spectrum is shown; a "region" and the error bars are not defined; no reference spectrum or calibration is applied, so no valence is ever stated; lamella preparation, thickness and dose are not described, and the text's pointer to the Methods for the sampling leads to nothing; each sample is represented by what appears to be one lamella; the depth of the spectra within the LSMO is not given, though a new layer forms at its top. The values in the text (3.45 ± 0.22, 2.91 ± 0.07) are not those of Fig. 5D (D-05). The full text of reference [37] could not be opened, so whether the procedure matches it was not checked.

**Claims affected.** D-05, D-06, D-07, D-09, D-10, D-12, E-02.

**What would close it.** Representative spectra; the ratio table with region positions and relative thickness; a stoichiometric LSMO reference; a second lamella per sample.

## Topic 6: Lattice-parameter mapping in STEM, against XRD

**What the paper does.** Maps and histograms of the out-of-plane lattice parameter of LSMO from atomic-resolution images of the two samples, with SDs of 0.03 and 0.067 Å about 3.92 Å (Fig. 5E–I). XRD gives the LSMO (001) peak at 23.04° (p. 3).

**What standard practice requires.** A lattice map needs a scale reference, normally the substrate in the same image, a stated precision, and a check that the spread is not scan distortion (P-27). The out-of-plane parameter of oxidized LSMO on SrTiO3 is 3.853 Å and is 2.1% larger in a strongly oxygen-deficient perovskite film [C-010].

**Assessment.** Gap. The XRD peak corresponds to 3.857 Å; the STEM mean is 1.6% higher, and the histogram of Fig. 5F is centred nearer 3.95 Å than the 3.92 Å stated. No calibration, precision or scan direction is given. The bands in Fig. 5H follow the image rows. The two histograms are binned differently. The comparison of two SDs from two images of two lamellae therefore does not yet separate the sample from the measurement. What is sound: the idea of using the lattice parameter as a second, independent indicator of oxygen content is a good one, and the paper's XRD angle scale is right (the substrate peak gives 3.904 Å).

**Claims affected.** D-08, D-11, D-12, E-02, E-03.

**What would close it.** The substrate's lattice map from the same images; the in-plane map; XRD of the LSMO peak for each film.

## Topic 7: Agreement between text, figures and captions

**What the paper does.** Quantities are quoted in the text and plotted in figures.

**What standard practice requires.** One value per quantity throughout (core card C-CONSISTENCY).

**Assessment.** Gap. Disagreements found, each larger than the reading uncertainty:

| Quantity | Text | Figure |
|---|---|---|
| Mn L3/L2, pristine and scanned (p. 10) | 3.45 ± 0.22; 2.91 ± 0.07 | Fig. 5D: 2.78 and 2.39 (means of nine) |
| Onset of roughening (p. 6) | scan 6, +9 V | Fig. 2E, 2H: scan 5, −9 V |
| Roughness of ferroelectric region at start (p. 6) | ~1.8 Å | Fig. 3H: 1.24 Å |
| Ferroelectric trace against scan number | Fig. 3H | Fig. 3I: scans 3–4 dropped, 12–14 omitted |
| Out-of-plane d(111) (p. 4) | 2.98 Å | from 29.80°: 3.00 Å |
| LSMO c | 3.92 Å (STEM, p. 10) | 3.857 Å from 23.04° (XRD, p. 3) |
| Height after scan 4 (p. 7) | "marginal increase" | Fig. 4B: +42% to scan 9 |
| Coercive field (Fig. S3 caption) | ~3.5 MV/cm | Fig. S3: −3.6 and +4.6 MV/cm |
| Remedy | cooling profile (p. 12, discussion) | "oxygen annealing treatment" (p. 12, conclusion) |

Smaller points: the text refers to "Figure 4A" for a bias sequence that is in Fig. 3A; Fig. 6 has no panel E; Fig. 1G labels two broken-down devices as leakage; a sentence on Fig. 4C lacks a verb; the abstract gives La0.67Sr0.33MnO3 and Fig. 6 La0.7Sr0.3MnO3; references [1]/[7], [16]/[32] and [28]/[29] are duplicates. No sign was found of the same data shown twice under different labels: Fig. 5C and Fig. S7A show what appears to be the same blistered area at two magnifications, and they are not presented as separate samples.

**Claims affected.** A-04, B-01, B-06, B-09, C-02, C-03, D-05, D-08, F-02.

**What would close it.** A pass through the text against the final figures.

## Topic 8: Availability of data and analysis detail

**What the paper does.** No data or code statement. Supplementary figures S1–S7 are included.

**What standard practice requires.** Data for the main results in a repository, or a reason they cannot be shared, and analysis described well enough to repeat (core card C-AVAILABILITY).

**Assessment.** Gap. The roughness, height, current, EELS and lattice-parameter analyses cannot be repeated from the description, and the raw scans, spectra and images are not offered. Several of the questions raised in this review (integrated charge, scan rate, spectra, region positions) could be answered from data the authors already hold.

**Claims affected.** None directly; it limits what a reader can check for B-04, D-05, D-08, D-11 and E-06.

**What would close it.** Deposit of the AFM/c-AFM frames with their metadata, the EELS spectrum images and the STEM images.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8 |
| P-2 | Code or analysis detail | departs | Topic 8; F-02 |
| P-3 | Uncertainties stated | departs | A-04, A-11, D-02, D-05, D-08; Topics 5, 6 |
| P-4 | Uncertainties propagated | departs | D-06; Topic 5 |
| P-5 | Calibration described | not enough detail to tell | C-01, D-08; Topics 3, 6 |
| P-6 | Control comparison shown | complies in part: ferroelectric against leaky and pristine against scanned are shown; no control for B-05, and none on the optimized film | B-07, B-08, C-05, D-12, F-03; Topic 3 |
| P-7 | Protection against expectation | departs | F-06; Topic 3 |
| P-8 | Alternatives tested by measurement | departs | B-05, C-04, C-05, D-03, D-11, D-12, E-03, E-04, E-05, E-06 |
| P-9 | Processing steps described | not enough detail to tell | D-05; Topics 5, 6 |
| P-10 | Unprocessed data shown | departs | B-04, D-05; Topic 5 |
| P-11 | Robust to processing choices | not enough detail to tell | Topic 5 |
| P-12 | Evidence for tier-3 claim | departs | E-06 |
| P-13 | Independent lines of evidence | complies in part: AFM and STEM agree on the height change; mechanism claims rest on one line each | D-02, C-05, D-12, E-03, E-05 |
| P-14 | Conclusions matched to results | departs | C-05, E-03, E-07, F-03, F-05, F-06, F-07 |
| P-15 | Values beyond established limits | departs: fields of 9–13 MV/cm in the scans are not set against breakdown fields | E-05, E-06; Topics 2, 3 |
| P-16 | Same values everywhere | departs | A-08, B-01, B-06, D-05, D-08, F-02; Topic 7 |
| P-17 | Numbers recomputable | complies for the yields; departs for d(111) | A-04, A-10 |
| P-18 | Figures show what the text says | departs | B-01, B-06, B-09, C-02, C-03, D-05, A-11; Topic 7 |
| P-19 | Separate measurements, separate data | complies, with Fig. 3I a re-indexed replot of Fig. 3H | B-09; Topic 7 |
| P-20 | Sample size and unit of replication | departs | A-08, B-02, B-08, D-07, D-09, D-12, E-04, F-05, F-06; Topics 1, 2, 3 |
| P-21 | Effect sizes; analysis choices disclosed | departs | A-09, A-10, B-09, F-02, F-04, F-05; Topic 2 |
| P-22 | Scatter fits the measurement | not enough detail to tell: region-to-region spread exceeds the plotted error bars, which are undefined | D-07, D-09 |
| P-23 | PFM loops separated from non-ferroelectric responses | departs | C-04; Topic 4 |
| P-24 | Irreversible electrochemistry characterized before reading PFM | complies in part: STEM of the scanned region is shown; the interfacial layer is not analysed | C-04, C-05, E-03; Topic 4 |
| P-25 | Electroforming or breakdown excluded | departs | B-05, D-03, D-04, E-05, E-06; Topic 3 |
| P-26 | L3/L2 calibration, precision, beam and thickness | departs | D-05, D-06, D-07, D-09, E-02; Topic 5 |
| P-27 | STEM lattice parameters against XRD; precision | departs | D-08, D-11, E-02, E-03; Topic 6 |
| P-28 | Rhombohedral against distorted orthorhombic | departs | A-05 |

## Effect on verdicts

No verdict changed. The topics collect, across claims, findings already recorded in the Phase 3 blocks.
