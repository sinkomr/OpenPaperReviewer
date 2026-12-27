# Phase 5: Methods deep-dive

## Topic 1: Sample growth and characterisation

**What the paper does.** Bi-flux single crystals, cleaved in situ at about 10 K; characterisation referred to [37] (p. 2).

**What standard practice requires.** Composition and structure check of the crystals measured, and evidence of surface quality after cleaving (LEED or sharp core levels).

**Assessment.** Gap. Nothing in the main text shows composition, lattice parameters or surface quality, and Bi-flux inclusions and flux residue on cleaved surfaces are an ordinary concern for ARPES.

**Claims affected.** A-01, A-02.

**What would close it.** XRD and composition for the measured crystals, and core-level or LEED data after cleaving.

## Topic 2: ARPES measurement conditions

**What the paper does.** Scienta DA30 at three beamlines, vacuum below 6 × 10⁻¹¹ mbar, cleave at about 10 K, photon energies 54, 85, 88, 114, 121 eV (pp. 2–4).

**What standard practice requires.** Energy and angular resolution, polarisation, spot size, and the number of samples and cleaves per figure [C-002].

**Assessment.** Gap. The vacuum and detector are stated and the instrument is standard; none of the resolution, polarisation, spot size, cleave count or beamline-per-figure information is given. Energy resolution is needed to judge near-E_F features within tens of meV of each other (C-02, C-07, D-03).

**Claims affected.** A-03, B-02, C-02, C-07, D-03.

**What would close it.** A table of figure, beamline, photon energy, polarisation, resolution and sample/cleave number.

## Topic 3: Termination assignment from calculation

**What the paper does.** Two measured FS maps are compared with two calculated FS images with Ce 4f in the core and termination-specific rigid energy offsets (Fig. 1; p. 2).

**What standard practice requires.** An independent identification of the surface layer (core-level or photon-energy-dependent intensity ratios, STM or LEED) [P-26; ref. [16] unverified], and stated offsets.

**Assessment.** Gap. The comparison is qualitative, the offsets are free and unstated, and calculated maps were not evaluated at the measured photon energies' k_z. The paper's own description is "self-consistent basis".

**Claims affected.** A-03, B-03, C-05, D-04, D-05.

**What would close it.** An independent termination probe and offsets with the contour comparison done quantitatively.

## Topic 4: Identification of a topological surface state

**What the paper does.** Fig. 2(c,d,f): measured branch overlaid with a surface-projected calculation; bulk index from a core-4f calculation; k_z evidence in Figs. S2–S3.

**What standard practice requires.** Spin texture, an odd number of E_F crossings between time-reversal-invariant momenta, and demonstration that the state lies outside the bulk continuum [C-001].

**Assessment.** Gap. None of these is shown in the main text, the bulk calculation is metallic along Γ–X (Fig. 2a), and the topology was computed without the 4f states the paper later says hybridize with the branch.

**Claims affected.** B-02, B-03, C-07, D-04.

**What would close it.** Spin-resolved ARPES, an E_F crossing count on the measured Fermi surface, and a calculation including the 4f.

## Topic 5: Resonant photoemission

**What the paper does.** 114 eV (off) and 121 eV (on) spectra on both classes (Fig. 3a–d), and EDCs at four photon energies (Fig. 3e).

**What standard practice requires.** Matched k-windows and normalisation, with the on-resonance enhancement of the 4f feature compared with other orbitals [C-003].

**Assessment.** Sound for the main identification: the near-E_F weight appears at 121 eV and not at 114 eV on the CeAs2-class surface, with a spin–orbit-partner band near −0.25 eV in both classes. The EDC panel (Fig. 3e) does not state termination or k-window, and the CEF assignment relies on Fig. S4.

**Claims affected.** C-01 (sound), C-02, C-04, C-05.

**What would close it.** Normalisation details and the CEF comparison with a bulk probe.

## Topic 6: Temperature-dependent ROI analysis

**What the paper does.** Ten temperatures, three ROIs, normalised to 180 K (Fig. 4).

**What standard practice requires.** Division by the resolution-convoluted Fermi function for features near E_F, stated ROI boundaries and normalisation, a temperature series on the control surface, and a matched reference [C-002, C-003].

**Assessment.** Gap, with a quantified bound. Fermi-edge broadening alone can raise a ROI of the drawn size by about 1.1–1.2× against the observed 3.2×, so the near-E_F growth is not an edge artefact; the neighbouring Dirac ROI can be explained by 4f-tail leakage (D-03 gives 1 + 2.2x), and the reference ROI is away from Γ′ and E_F. The series covers only the CeAs2-class surface.

**Claims affected.** D-01 (sound as an observation), D-02, D-03, D-04.

**What would close it.** The As1-class series, Fermi-function division, ROI-size sensitivity, and stated resolution.

## Topic 7: Data processing

**What the paper does.** A second-derivative image (Fig. 2d), a ΔI map (Fig. 4b) and an intensity scaling "×8" and "×2" in Figs. 3a and 2b.

**What standard practice requires.** The smoothing and derivative parameters, and the raw spectrum shown next to the processed one [C-002].

**Assessment.** Partly sound: the raw spectrum (Fig. 2c, inset) is shown next to the derivative image. The derivative parameters are not given and the ΔI colour scale has no values.

**Claims affected.** B-02, B-04.

**What would close it.** Derivative parameters and a colour-scale value for ΔI.

## Topic 8: Uncertainty, replication and statistics

**What the paper does.** Error bars on Fig. 4(d) with no stated origin; E_D with no uncertainty; "multiple cleaves and samples" without a count.

**What standard practice requires.** An uncertainty on each quantity with its origin and the number of independent samples.

**Assessment.** Gap. The ROI ratios are plotted with error bars of about ±0.07, but the replicates behind them are unknown; the series is a single cleave.

**Claims affected.** A-02, B-02, D-01, D-02.

**What would close it.** The number of samples and cleaves per figure and the source of the error bars.

## Topic 9: Availability

**What the paper does.** No data or code statement; the Supplemental Material was not supplied.

**What standard practice requires.** Data in a repository or a stated reason [FAIR/open-science practice per C-checklist].

**Assessment.** Gap for the headline measurements; calculation inputs are in [37] only.

**Claims affected.** all.

**What would close it.** A deposited dataset for Figs. 1–4 and the calculation inputs.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 9 |
| P-2 | Analysis repeatable | departs | A-04; Topic 2 |
| P-3 | Uncertainties stated | departs | B-02, D-02; Topic 8 |
| P-4 | Uncertainty propagation | not enough detail to tell | D-01; Topic 8 |
| P-5 | Calibration, resolution | departs | Topic 2; A-01 |
| P-6 | Control comparison | departs | D-03, D-04; Topic 6 |
| P-7 | Order and blinding | not enough detail to tell | D-03 |
| P-8 | Alternatives tested | departs | A-03, B-03, D-03 |
| P-9 | Processing steps | complies in part | B-02; Topic 7 |
| P-10 | Raw next to processed | complies | B-02; Topic 7 |
| P-11 | Robustness to processing | not enough detail to tell | B-02, B-04; Topic 7 |
| P-12 | Evidence vs tier | departs | D-04 |
| P-13 | Independent lines of evidence | departs | B-03, D-04 |
| P-14 | Conclusions match results | departs | D-05, D-06 |
| P-15 | Same samples and values | not enough detail to tell | A-02; Topic 2 |
| P-16 | Recomputable numbers | complies | D-01 (values read), D-03 (recomputed) |
| P-17 | Figures show what text says | complies | C-01, C-06 |
| P-18 | Separate measurements, separate data | complies | C-04 (panels distinct) |
| P-19 | Sample count | departs | A-02; Topic 8 |
| P-20 | Effect sizes with uncertainties | departs | D-02 |
| P-21 | Analysis choices disclosed | departs | D-01, D-03 |
| P-22 | Scatter fits the measurement | not enough detail to tell | Topic 8; Fig. 4(d) curves are smooth for ten points of about ±0.07 error |
| P-23 | Fermi–Dirac and resolution treatment | departs | D-03; Topic 6 |
| P-24 | Hybridization signature shown | departs | C-07, D-04 |
| P-25 | Topological signature shown | departs | B-03; Topic 4 |
| P-26 | Termination independently identified | departs | A-03; Topic 3 (benchmark unverified) |
| P-27 | Matched resonance comparison | complies in part | C-01; Topic 5 |

## Effect on verdicts

No verdict changed.
