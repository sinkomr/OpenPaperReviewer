# Phase 5: Methods deep-dive

## Topic 1: Crystal growth and structure

**What the paper does.** Slow cooling from a Pt-crucible melt at 750 °C, 2 °C h-1 to 600 °C (Sec. II.A, p. 2); powder XRD with FullProf Rietveld refinement of a published triclinic model (Sec. II.B, III.A; Fig. 1d); Laue orientation (Fig. S1); XPS for the Co valence (Fig. 1c). Cell parameters carry uncertainties. Table S1 lists 12 sites.

**What standard practice requires.** Composition and phase identity of the measured crystals, agreement factors, and a structure table that reproduces the described coordination. For this review's own checks: the geometry computed from the stated cell and Table S1 (calculation from the stated cell and the Table S1 fractional coordinates, distances from the metric tensor, inversion images included) gives 1.63 g cm-3 and no CoO6 or PO4 polyhedra (A-03). No outside source was opened for the practice itself (P-26: unverified judgement).

**Assessment.** Gap. The synthesis and orientation are described in useful detail, and the XPS assignment is sound (A-05). The refinement lacks agreement factors, the supplied structure table does not reproduce the structure described, the group label ("P1", with "2i" sites) is inconsistent, and the phase purity of the measured crystals is not shown.

**Claims affected.** A-01, A-02, A-03, A-04, F-02.

**What would close it.** The CIF, R-factors, a diffraction pattern of a crushed measured crystal, and EDS or ICP composition.

## Topic 2: Magnetometry and Curie–Weiss analysis

**What the paper does.** PPMS-VSM on oriented crystals; χ(T) at 0.1–9 T between 2 and 20 K, 0.1 T up to 300 K; M(H) to ±9 T at 2 K; Curie–Weiss fits over 100–300 K (Sec. II.C; Fig. 2).

**What standard practice requires.** Correct normalization (sample mass), a temperature-independent term, window sensitivity, and the caveat that for Co2+ with strong spin–orbit coupling the high-temperature window includes excited crystal-field levels [C-002: fit 100–300 K with χ0, deviation below 100 K attributed to the splitting of the crystal-field ground state].

**Assessment.** Gap. The measurements cover three orientations and a wide field range, and the Curie–Weiss values reproduce the plotted curves. Masses, χ0, window dependence and orientation accuracy are not given. The fitted moments (6.45, 5.15, 5.93 µB; orientation average 5.87 µB) are above 5.20 µB, the value for completely unquenched L = 3 and S = 3/2 at g = 2, and the Curie constants are 1.4–2.0 times the values that the low-temperature saturation moments imply for a doublet (B-04). The 0.1 T maxima sit 0.4–1 K above the lowest temperature (B-08).

**Claims affected.** B-03, B-04, B-05, B-06, B-08, B-09, D-05.

**What would close it.** Masses and demagnetization factors, fits with χ0 over several windows, and a low-temperature extension.

## Topic 3: Heat capacity and entropy

**What the paper does.** Two-tau PPMS relaxation; zero field 2–200 K; 2–10 K in fields to 4.5 T for H∥c; a two-component Debye lattice fitted over 30–200 K and subtracted; Cmag/T integrated from about 2 K without extrapolation (Sec. II.C, III.C; Eq. 1; Fig. 3).

**What standard practice requires.** A lattice reference (an isostructural nonmagnetic compound) or a low-temperature fit, an extrapolation or bound for the part below the lowest temperature, and a total compared with R ln 2 [C-003: nonmagnetic isostructural reference crystal; entropy 2–40 K compared with the expected total].

**Assessment.** Sound in part, gap in part. The Debye subtraction contributes only 0.17 J mol-1 K-1 to the entropy between 2 and 9.57 K (C-01), the entropy value is stated with its integration limits, and the paper correctly calls it a lower bound. The gap is the region below 2 K: Cmag/T is 2.85 J mol-1 K-2 at the lowest temperature, and any power-law extrapolation with an exponent below about 6 takes the total to or above R ln 2 (C-03). Heat capacity was measured only for H∥c, and the field effect is then discussed together with susceptibility for other orientations.

**Claims affected.** C-01, C-02, C-03, C-04, C-05, D-02, D-04.

**What would close it.** Heat capacity to 0.1 K, sample mass, and a nonmagnetic reference.

## Topic 4: Dielectric measurements

**What the paper does.** Capacitance with Au wires and Ag epoxy, Quadtech 7600 LCR meter, 1 V ac at 44 kHz, in a PPMS (Sec. II.C); three listed configurations (the paper presents also E∥c, H∥c); Fig. 4 and S2 present Δε(H)/ε(0) and ε(T)/ε(15 K); Fig. S2 data are smoothed with a 20-point average.

**What standard practice requires.** Loss tangent, more than one frequency, geometry (area, thickness), contact checks and a field-dependent-resistance control, because magnetocapacitance can arise without magnetoelectric coupling (P-25: unverified judgement, no source opened). A change of 0.1 % is within the range where such artefacts matter.

**Assessment.** Gap. The measurement is described briefly; no loss, frequency dependence, geometry or contact check is given; the sweep direction and temperature of some traces are not stated; the Methods list and the figures differ in configuration (E∥c, H∥c appears in Fig. 4a but not in Sec. II.C), and the text cites a nonexistent Fig. S3. The off-diagonal comparison omits the larger diagonal response in Fig. S2c (E-05).

**Claims affected.** E-01, E-02, E-03, E-04, E-05, E-06, E-07.

**What would close it.** Loss tangent and frequency dependence, a table of all configurations at one temperature, and a second crystal.

## Topic 5: Data processing and presentation

**What the paper does.** Numerical derivative for dM/dH (Fig. 2b); lattice subtraction and integration (Fig. 3); 20-point adjacent averaging for Fig. S2 (the caption of Fig. 4 does not say whether Fig. 4 is smoothed).

**What standard practice requires.** Each step stated, and robustness of the features to the choices (P-8, P-10).

**Assessment.** Gap, minor. The processing is mostly stated; smoothing in Fig. 4 and the effect of the window on the S2 conclusions are not. The y-axis label of Fig. 3b lacks the −1 exponent and the inset of Fig. 3a runs to −3 J mol-1 K-1 (cosmetic).

**Claims affected.** B-07, E-04, E-05.

**What would close it.** Stating which data are smoothed and showing the unsmoothed S2 data.

## Topic 6: Consistency between techniques

**What the paper does.** Takes a correlation scale of "about 4 K" from the susceptibility and heat capacity (Abstract; Sec. III.E).

**What standard practice requires.** Quantities that are said to coincide should be read from the figures with their uncertainty.

**Assessment.** Gap. The χ maxima are at 2.4–3.0 K and the heat-capacity maximum at 2.2 K; the 4 K scale is the crossing temperature of the Cmag/T curves and the temperature below which the dielectric curves separate (D-01, D-03). The effective-moment values from the Curie constant and from saturation are mutually consistent only if excited crystal-field levels contribute at 100–300 K (B-04). Entropy accounting is incomplete below 2 K (C-03).

**Claims affected.** D-01, D-03, D-05, E-06.

**What would close it.** Marking each field's maximum on Fig. 2 and giving a single, defined T*.

## Topic 7: Statistics, uncertainty and replication

**What the paper does.** Fit uncertainties for θCW, μeff and Debye parameters (without uncertainties for the latter); no uncertainty on the entropy, Δε or the characteristic temperatures; no statement on the number of crystals.

**What standard practice requires.** Stated number of independent samples and uncertainty components (sample mass, normalization, fit windows) for headline numbers [JCGM 100 is the benchmark of the core card; not opened in this run].

**Assessment.** Gap, minor. For bulk-property papers on a single growth the main risk is normalization and orientation error, and neither is quantified. The label "−21.2(14) K" in Fig. 2c and "−21.22(14) K" in the text differ (B-03).

**Claims affected.** B-03, B-04, C-02, E-03.

**What would close it.** An uncertainty budget and a second crystal.

## Topic 8: Availability of data and code

**What the paper does.** Provides no data or code statement; a Supplemental Material with a table of coordinates (inconsistent, A-03) and one additional figure; references a missing Fig. S3.

**What standard practice requires.** A deposit of the data behind Figs. 2–4 and S2, and the CIF.

**Assessment.** Gap. Nothing is available beyond the figures.

**Claims affected.** all (reanalysis not possible).

**What would close it.** A data deposit and a CIF.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8 |
| P-2 | Analysis repeatable | departs | Topics 2, 3; B-03, C-02 |
| P-3 | Uncertainties stated | departs | Topic 7; B-03, C-02 |
| P-4 | Uncertainties carried through | departs | Topic 2; B-04 |
| P-5 | Calibration, sample normalization | departs | Topic 2; A-01, B-04 |
| P-6 | Control where effect absent | departs | Topic 4; E-02, E-05 |
| P-7 | Alternatives tested | departs | D-02, D-05, E-02, E-06 |
| P-8 | Processing steps described | complies in part | Topic 5 |
| P-9 | Raw data shown or available | departs | Topics 5, 8; E-04 |
| P-10 | Robustness to processing | departs | Topics 2, 5; B-03 |
| P-11 | Independent lines of evidence | departs | D-01, D-05, E-01 |
| P-12 | Conclusions matched to results | departs | F-01, C-05 |
| P-13 | Values beyond limits | departs | Topic 2; B-04, C-03 |
| P-14 | Same values everywhere | departs | D-03, A-04, B-03 |
| P-15 | Numbers recomputable | complies in part | C-02 (arithmetic holds); A-03 (table does not) |
| P-16 | Figures show what text says | departs | D-03, B-08, E-01 |
| P-17 | Separate panels, separate data | complies | Figs. 2–4 and S2 show different traces; no duplication seen |
| P-18 | Number of independent samples | not enough detail to tell | Topic 7 |
| P-19 | Effect sizes with uncertainty | departs | E-02, C-04 |
| P-20 | Analysis choices disclosed | departs | Topic 5; E-04 |
| P-21 | Scatter fits the measurement | not enough detail to tell | Fig. S2c noise; E-05 |
| P-22 | Curie–Weiss window and CEF caveat | departs | B-03, B-04, D-05 |
| P-23 | Order excluded by a suitable probe | departs | D-01, D-02 |
| P-24 | Entropy: lattice, sub-2 K, total | complies in part | C-01 (lattice sound); C-03 (below 2 K missing) |
| P-25 | Magnetodielectric controls | departs | E-02, E-06 |
| P-26 | Rietveld and structure consistency | departs | A-02, A-03, A-04 |

## Effect on verdicts

No verdict changed.
