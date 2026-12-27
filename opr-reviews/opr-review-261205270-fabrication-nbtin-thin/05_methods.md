# 05 Methods deep-dive

## Topic 1: Deposition design and what "pressure" changes

**What the paper does.** A single series of six films. Total pressure is varied from 5 × 10⁻³ to 1.8 × 10⁻² mbar at fixed power (400 W), N₂ fraction (9%), bias (50 V) and temperature (~290 °C) (§2 p. 3). One film per pressure is implied.

**What standard practice requires.** A one-parameter series reports everything needed to repeat the growth (deposition time, rate, gas flows, target–substrate distance, discharge voltage) and measures the composition of every film, because stoichiometry transfer cannot be assumed in reactive sputtering (T-THIN-FILM-GROWTH items 1, 4). Ref. [24] shows how sensitive NbTiN stoichiometry and Tc are to the N supply [C-003].

**Assessment.** Gap. The fixed N₂ fraction means that the N₂ partial pressure rises about 3.6-fold with total pressure, so the series is not a pure pressure series at fixed reactive conditions. No composition is measured. The deposition time is not given, so the thicknesses (B-03) cannot be turned into rates. The bias polarity, and whether the 290 °C is a set or measured value, are not stated. The design is otherwise clean and systematic, and holding the other set points fixed is a sound choice.

**Claims affected.** A-01, B-03, C-04, E-03, F-01.

**What would close it.** Discharge voltage and deposition time for each run, and quantitative N/(Nb+Ti), Ti/Nb and O for each film (RBS/ERDA, calibrated WDX or XPS depth profile).

## Topic 2: Positron annihilation analysis (VE-PALS and DBS)

**What the paper does.** Depth-resolved τav and S (Fig. 4), and τ1, τ2, I1, I2, S, W at 6 keV (Fig. 5). Multi-component PALSfit analysis restricted to two components. Defect-size thresholds V1…V15 come from [12] (§2 p. 4, Fig. 5 caption).

**What standard practice requires.** The positron literature identifies defects by combining experimental and theoretical methods [C-007]; in practice that means a bulk reference, calculated values for candidate defects and a trapping model (reviewer's summary of standard practice; the review's full text was not read). A same-defect-type conclusion from DBS rests on a linear S–W trajectory through the bulk point [C-002].

**Assessment.** Sound in its core use: two observables from two separate beamlines, measured on the same films, rise together and far beyond their error bars, and the comparison depth is well inside the films (D-01, D-02, D-07, A-05). The analysis behind the finer claims is not presented: there is no bulk lifetime for NbTiN, no trapping-model analysis, no fit χ², time resolution, source correction, counts or component correlations, and no S–W plot. These are deferred to [12], whose full text could not be reached in this run [C-001]. The finer claims (D-03, D-04, D-08, E-05) therefore rest on analysis a reader of this paper cannot check.

**Claims affected.** D-03, D-04, D-06, D-08, E-05.

**What would close it.** A short methods appendix: bulk lifetime and its source, the trapping model, fit statistics and correlations of τ1/τ2/I2, time resolution, S and W windows, and an S–W plot with a bulk reference.

## Topic 3: XRD analysis of texture, lattice parameter, stress and crystallite size

**What the paper does.** A symmetric θ–2θ scan over 20–95°, shown only over 34–43.5° (Fig. 3). Texture from relative intensities; lattice parameter and stress from peak positions; Scherrer sizes (Eq. 1).

**What standard practice requires.** T-XRD items 3–5 and 8: texture beyond a symmetric scan if it is to be quantified; angle calibration and displacement correction for small shifts; instrumental broadening removed and size separated from microstrain; and, for stress, sin²ψ or curvature (T-THIN-FILM-GROWTH item 5).

**Assessment.** Sound for the texture direction and the lattice-parameter values, which I recomputed from the figure and which agree with the text (C-01, C-02, C-03). Gap for stress, which is inferred only from peak position without composition (C-04). Gap for crystallite size, where size and strain are not separated, although the higher-order reflections needed to separate them were measured but not shown (C-05).

**Claims affected.** C-04, C-05, D-06, E-04.

**What would close it.** sin²ψ measurement; Williamson–Hall analysis on (111)/(222) or (200)/(400); the full 20–95° pattern.

## Topic 4: Tc measurement and what it represents

**What the paper does.** Inductive two-coil Tc at INFN-LNL, midpoint criterion, 90–10% width "evaluated" but not reported (§2 p. 4; Fig. 5(h)).

**What standard practice requires.** The criterion stated, transition curves or widths shown, and the uncertainty explained (CL-SUPERCONDUCTIVITY item 4; core uncertainty card). For an inductive measurement on an ~0.9 µm film, the screening signal is dominated by the best-connected path through the film thickness, whereas PAS at 6 keV samples about the top 100 nm.

**Assessment.** Partly sound: a standard contactless method with a stated criterion and a clear trend (E-01). Gap: no widths, no curves, no error definition, and no resistivity or RRR to test the "connectivity" argument (E-04). The depth probed by PAS and the volume that sets the inductive Tc differ. The flat τav and S plateaus in Fig. 4 out to ~300 nm suggest that the near-surface defect state is representative of the upper third of the film, which partly mitigates this.

**Claims affected.** A-06, E-01, E-03, E-04.

**What would close it.** Tc curves and ΔTc for all films; normal-state resistivity and RRR.

## Topic 5: Replication, statistics and uncertainty

**What the paper does.** One film per pressure; no replicate depositions; error bars on PAS and Tc with no stated origin; Sq ± with no stated origin; thickness, lattice parameter and crystallite size without uncertainties.

**What standard practice requires.** The number of independent samples per condition stated, and run-to-run variation assessed, especially for a claim of reproducibility (C-STATISTICS item 1; T-REPRODUCIBILITY items 1–3).

**Assessment.** Gap. The trends are large compared with plausible measurement error, so the observational claims stand. The "reproducible" claim (F-01) and the causal reading (E-03) need replication and control samples that the paper does not have.

**Claims affected.** E-03, F-01, B-03.

**What would close it.** At least one repeat deposition at the lowest and highest pressures, with all measurements repeated.

## Topic 6: Consistency and availability

**What the paper does.** Text and figures largely agree. The values I recomputed (lattice parameter, τav from components, Scherrer order of magnitude) are consistent. Small inconsistencies: AFM scan area (2.5 µm in the text vs 2 µm on the image axes); depth labels on Fig. 4(a) vs 4(b); "average size" vs "concentration" in successive sentences of the Conclusion. Data "will be made available on request"; no code statement.

**What standard practice requires.** One value per quantity (C-CONSISTENCY item 1); data in a repository (C-AVAILABILITY item 1).

**Assessment.** Sound for the main numbers; minor labelling gaps; data not openly available.

**Claims affected.** B-05, A-05, D-08, E-05.

**What would close it.** Correct the scan area and depth axes; deposit the PAS spectra, XRD patterns and Tc curves in a repository.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 6 |
| P-2 | PAS analysis repeatable | not enough detail to tell | Topic 2; D-04 |
| P-3 | One value per quantity | departs | B-05; A-05; Topic 6 |
| P-4 | Derived numbers recomputable | complies | C-03; C-05; D-01 |
| P-5 | Figures show text | complies | B-01; B-02; D-01 |
| P-6 | Panels independent | complies | Figs. 1, 2, 4 inspected; no duplication seen |
| P-7 | Control comparison | departs | E-03 |
| P-8 | Randomization or blinding | departs | Topic 5 (not stated) |
| P-9 | Alternatives tested | departs | A-01; C-04; E-03 |
| P-10 | Evidence proportional to claims | departs | E-03; F-01 |
| P-11 | Independent lines of evidence | complies | D-07 (for open volume) |
| P-12 | Conclusions match results | departs | D-08; E-05; F-02 |
| P-13 | Values within established limits | complies | E-01 |
| P-14 | Processing steps described | departs | D-02; D-03; Topic 2 |
| P-15 | Unprocessed data shown | departs | A-06; Topic 2 |
| P-16 | Robustness of fitted components | not enough detail to tell | D-04 |
| P-17 | Independent films per pressure | departs | E-01; Topic 5 |
| P-18 | Effect sizes with uncertainties | departs | E-02 |
| P-19 | Choice of shown pressures | not enough detail to tell | B-02 |
| P-20 | Scatter vs error bars | complies | D-01 |
| P-21 | Uncertainties stated with origin | departs | A-06; B-05; C-03 |
| P-22 | Uncertainty propagation | not enough detail to tell | Topic 5 |
| P-23 | Instrument calibration | not enough detail to tell | A-06; Topic 4 |
| P-24 | Growth conditions complete | departs | A-01; B-03; Topic 1 |
| P-25 | Thickness of each film | departs | B-03 |
| P-26 | Film composition measured | departs | A-01; A-03; C-04; E-03 |
| P-27 | Stress measured directly | departs | C-04 |
| P-28 | Signal from film, not substrate | complies | A-05 |
| P-29 | All peaks assigned | not enough detail to tell | A-02 (only 34–43.5° shown) |
| P-30 | Texture beyond symmetric scan | departs | C-01 (optional for the qualitative claim) |
| P-31 | Angle calibration for shifts | not enough detail to tell | C-02 |
| P-32 | Instrumental broadening and strain | departs | C-05 |
| P-33 | SEM regions examined | not enough detail to tell | B-01; B-02 |
| P-34 | SEM conditions and charging | complies | B-02 (voltage and detector stated) |
| P-35 | AFM conditions for Sq | not enough detail to tell | B-05 |
| P-36 | EDX overlaps and contamination | departs | A-03; A-04 |
| P-37 | Tc criterion and widths | departs | A-06 (criterion stated, widths not reported) |
| P-38 | Number of lifetime components | not enough detail to tell | D-04; Topic 2 |
| P-39 | Fit parameter correlations | departs | D-04 |
| P-40 | Fit residuals and χ² | departs | Topic 2 |
| P-41 | Fit uncertainty origin | not enough detail to tell | Topic 2 |
| P-42 | Instrument time resolution | not enough detail to tell | Topic 2 |
| P-43 | Films made and shown | departs | F-01; Topic 5 |
| P-44 | Independent replicate depositions | departs | F-01 |
| P-45 | Tc variation related to properties | departs | E-03; E-04 |
| P-46 | Storage and ageing between measurements | not enough detail to tell | A-04 |
| P-47 | Comparison with earlier study | departs | F-01 |
| AH-1 | Bulk lifetime and trapping model | departs | D-04; D-08 |
| AH-2 | S–W linearity | departs | D-03 |
| AH-3 | Defect-size lifetime calculations | not enough detail to tell | D-04 (deferred to [12]) |
| AH-4 | PAS depth vs Tc volume | complies | A-05; Topic 4 (plateaus to ~300 nm; Tc volume larger) |
| AH-5 | Fit quality, counts, resolution | departs | Topic 2 |

## Effect on verdicts

No verdict changed.
