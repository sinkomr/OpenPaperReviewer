# Phase 5: Methods deep-dive

Eight topics. Benchmarks and sources are the citation ids of the citations table (06_synthesis.md and citations.json). Where a standard is general practice and not a source I opened, the text says so.

## Topic 1: Sample preparation and microstructure

**What the paper does.** Arc or RF melting of Cu with 3 to 20 wt % Nb, then an anneal at 1100 °C and a quench, with a cooling-rate estimate of about 2800 K/s (Sec. II.I, p. 4-6, Eqs 1-3, Table 1). Two samples carry the data (Cu10wt%Nb-10-01 and Cu20wt%Nb-11-02). Grain size and spacing are quoted from SEM of a different image set ("graph of Ref. [16]"); the images are not in v2.

**What standard practice requires.** A claim about a granular array needs the micrographs, a grain-size and spacing statistic for the pieces that were measured, the Nb content actually retained, and enough repeats to say how much samples differ (P-20, P-28). General practice; I did not open a source for it.

**Assessment.** Gap. The preparation steps are described in words and the quoted sample dimensions are given. But the annealing time (1-2 h on p. 6, 48 h on p. 33), the 1100 °C above the melting point of Cu, the mislabelled constants of the cooling estimate, and the impossible densities implied by Table 1 (22.5 and 26 g/cm³) show that the description cannot be taken at face value. The grain sizes (below 1 μm for sample 10-01; 1.0475 μm and above 2.2 μm for sample 11-02), the spacing (1.2 μm) and the grain density (1.785/μm²) cannot all hold (A-03, A-09). The v1 micrographs I could see show larger, irregularly spaced particles. The Nb actually retained after the "cocoon" migration is not measured.

**Claims affected.** A-01 to A-09, B-02, E-06, E-13.

**What would close it.** The micrographs with grain-size and nearest-neighbour histograms for the measured strips, the retained Nb content, and a repeat-batch comparison.

## Topic 2: dc magnetization and ac susceptibility

**What the paper does.** M(T) at 15 to 150 Oe on Cu10wt%Nb (Figs 1-2), χ'(T) at 1 to 5 Oe on Cu20wt%Nb (Figs 3-6), M(H) loops (Figs 9-13), and phase diagrams (Figs 7-8). Two transitions are labelled T_c(H) and T_cJ(H).

**What standard practice requires.** Axes with units and a stated scale (full shielding or the demagnetising-corrected value); the strip orientation in the field; ZFC and FC data; χ'' with its intergranular loss peak; fields known to better than the smallest field used (P-5, P-25). Two steps in M(T) are a known signature of granular superconductors and were benchmarked against a cuprate crystal study (C-003, abstract only).

**Assessment.** Partly sound. The raw curves are shown, with two features, and the lower one moves clearly with field. Gaps: χ axes have no units; the 3 Oe curve is the largest, contradicting the stated monotonic trend (B-04); the "intragranular" T_c moves 0.33 K in 4 Oe, a rate the cuprate benchmark does not show for a grain transition; the Cu10wt%Nb phase diagram (Figs 7-8) does not match the transitions of Figs 1-2 for the same sample; loop characteristic fields are given to five figures with no read-off rule; Fig. 12 is labelled Cu20 in the panel and Cu10 in the caption.

**Claims affected.** B-01 to B-08, C-03, C-04.

**What would close it.** Axis units and scale, χ'' curves, and the phase-diagram points marked on the raw M(T) curves.

## Topic 3: Field calibration

**What the paper does.** A micro-Hall sensor gives a residual field of 0.19 and 0.23 Oe (mean 0.21 Oe) for the transport magnet (p. 20); calibration data are said to be elsewhere or in the supplementary material.

**What standard practice requires.** A stated sensor resolution and calibration, the field history before the reading, and a correction applied to every low-field measurement, with the size of the correction against the smallest field used (P-3, P-5).

**Assessment.** Gap. The step is a good idea and the numbers are plausible in kind. The data are not supplied; the 1 to 5 Oe susceptibility runs (Figs 3-6) are on other platforms with no stated calibration; the Hall sensor is described as "connected in series" with the sample (p. 24), which is not explained.

**Claims affected.** D-01, B-02, E-02.

**What would close it.** The calibration data and the residual field of each platform used for fields below 10 Oe.

## Topic 4: Transport and critical-current measurement

**What the paper does.** R(T,H,θ) (Figs 14-15), I-V curves (Figs 16-18) with a voltage criterion of 1e-7 V, J_c from the criterion and the sample cross-section (p. 24).

**What standard practice requires.** A stated criterion (given), contact geometry and the voltage-tap spacing, a self-heating check, and J_c recomputable from the plotted I_c and the cross-section (P-29).

**Assessment.** Gap. The criterion is stated, which is good. But the J_c values do not follow from the plotted currents and the cross-section; Figs 17 and 18 show different I_c for the same sample and temperature; Figs 16-18 are all labelled Cu20wt%Nb although a Cu10wt%Nb J_c is quoted; the resistance curves do not show the double transition (the paper says they were not taken for that); the three angles are compared with different field sets and excitation control; the superconducting-state resistivity (1e-24 Ω cm) is a literature bound inserted in an equation with a geometry error.

**Claims affected.** D-02 to D-06, B-01, E-01, E-02.

**What would close it.** I-V curves for each sample with the cross-section and tap spacing, and an R(T) at several currents.

## Topic 5: The I_c(H) measurement and the oscillation claim

**What the paper does.** The central figure ("Ref. [XX]", "figure 26") is not in v2. In v1 it shows I_c/I_c0 at 4 K from 0 to 200 Oe in 5 Oe steps, one sweep, no error bars, with two model curves.

**What standard practice requires.** Several points per period over several periods, both field directions, error bars, a reproduction on a second cooldown or sample, and a test that the period follows a stated variable (P-10, P-21, P-30). General practice.

**Assessment.** Gap. In v1 the modulation is weak, begins after an unexplained drop from 0.29 to 0.02 in one step at 55 Oe, and is about 1.5 to 2 times the scatter seen at 150-200 Oe. No artefact control (magnet settling, heating) is described. The central peak and tail are shown and are the usual granular behaviour.

**Claims affected.** E-01 to E-04, E-12, E-14, F-01 indirectly.

**What would close it.** Repeat sweeps with error bars and a period fit.

## Topic 6: Model fit to I_c(H)

**What the paper does.** An expression from a Josephson-coupled random-orientation model (Eqs 38-46, cited to [23]) is used with H1 = 15 Oe from an M(H) inset and R/λ = 1.5 chosen; the exponent is changed from 1/2 to 2 to show the oscillations (Eqs 54-55); the period from the model curve is converted to an area (Eqs 57-62).

**What standard practice requires.** Parameters fixed independently or reported with uncertainty, a stated fit statistic, the formula used within its stated validity, and one explanation of the period (P-7, P-9, P-11, P-31, P-32).

**Assessment.** Gap. The formula is stated for H < H1 and applied up to 200 Oe with H1 = 15 Oe; the printed Eqs 54-55 as written do not give the plotted shape (zero at H = 0, rising with H); the period is set by the chosen inputs (23 Oe from H1 = 15 Oe and R/λ = 1.5, 97 Oe from the printed ζ, 155 Oe from H1 = 99.93 Oe); the same period is explained by sample size in the model and by a micrometre contact in Eqs 57-62; the area-to-diameter step uses a circle among geometries that give 8 to 18 Oe. The central peak is the part of the model that the cited abstract supports (C-001).

**Claims affected.** E-03, E-05 to E-09, E-11, E-13, F-02.

**What would close it.** A fit with free parameters and uncertainties, the printed expression checked against the plotted curve, and a test of the period against sample size and grain spacing.

## Topic 7: Derived quantities and benchmarks

**What the paper does.** BCS ξ0 (Eq. 6), GL ξ from H_c2 (Eq. 12), London λ (Eq. 15), κ (Eq. 18), an energy estimate (Eq. 5), E_J (Eqs 31-37), ρ (Eq. 20), Maxwell mixing (Eqs 21-26).

**What standard practice requires.** Inputs from the sample or from cited values for the same material, formulas used within their validity (clean or dirty limit), and results compared with established values for Nb (P-4, P-15, P-17, P-26). The benchmark used is the full text of Alekseevskii et al. (C-006) and the abstract of McFadden et al. (C-007).

**Assessment.** Gap. Several recomputations do not agree with the printed values: ξ0 169 nm against 122 nm; ξ 148 Å against 187.5 Å; Eq. 5 gives 2.0 eV, not 1.0 eV; the London λ is 532 Å, not 600 Å; the ρ geometry; "21 Å" for 210 Å. The Nb parameters used (v_F = 1e8 cm/s, ξ = 122 nm, κ = 2.86) are well away from the ultrapure Nb benchmark (ξ0 = 47 nm, v_F = 6.3e7 cm/s, κ0 = 0.70). The clean-limit formula for ξ0 is used for a sample the paper itself treats as dirty. The one result that recomputes (ξ_J, κ from λ/ξ, the 1.0475 μm from 8.6e-9 cm²) shows that the arithmetic is not the main problem; the inputs and the formulas' domains are.

**Claims affected.** C-01 to C-07, D-05, E-10.

**What would close it.** Inputs stated with their source and uncertainty, and values compared with measured λ and ξ of the sample.

## Topic 8: Consistency between figures, availability and version state

**What the paper does.** Figures and text refer to figures 19, 20, 21, 25, 26 and graphs 15, 25 that are not in v2; "Ref. [XX]" appears at least eight times; a section headed "SUPPLEMENTARY MATERIAL" contains a note to a co-author and no supplementary material; the text of v2 mixes in Portuguese labels in figures. There is no data or code statement.

**What standard practice requires.** A paper whose conclusions rest on a figure includes it, or says exactly where it is; the same quantity has the same value throughout (P-1, P-16, P-18).

**Assessment.** Gap. The v2 file is not in a state that allows the key result to be evaluated: the I_c(H) figure, the Cu20wt%Nb phase diagram, the SEM images and the grain statistics are absent. The earlier version contains some of them. Quantities that change between places: T_c (8.2 K onset; 7.31-7.64 K; about 6.2 K in Fig. 7), H_c1J (3.61, 15, 99.93 Oe), the grain size (three values), the annealing time, and the sample label of Fig. 12.

**Claims affected.** All claims that rely on the missing figures: A-03, A-05, A-06, A-09, E-01 to E-14.

**What would close it.** A complete version containing the figures, with one value per quantity and a data statement.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data behind results available | departs | Topic 8; A-01, A-05, A-08 |
| P-2 | Analysis repeatable from description | departs | Topics 4, 6; E-05 |
| P-3 | Uncertainty on each quantity | departs | Topics 2, 3, 5; B-05, B-06, D-03 |
| P-4 | Uncertainty carried into derived values | departs | Topic 7; C-03, C-05, E-10 |
| P-5 | Calibration described | departs | Topic 3; D-01 |
| P-6 | Control where effect should be absent | departs | Topic 5; D-02, E-02 |
| P-7 | Protection against expectation | departs | Topic 6; E-07, E-09 |
| P-8 | Ordinary alternatives tested | departs | Topics 1, 2; B-02, E-03, C-07 |
| P-9 | Processing steps described | departs | Topics 2, 6; E-07 to E-09 |
| P-10 | Unprocessed data shown | departs | Topic 5; E-01, E-02 |
| P-11 | Features survive processing choices | departs | Topic 6; E-05, E-09 |
| P-12 | Proportionate evidence for tier-3 claims | departs | Topics 5, 6; E-02, E-03, F-01 |
| P-13 | More than one line of evidence per headline claim | departs | Topic 4; B-01, E-06, F-01 |
| P-14 | Conclusions match results, no stronger | departs | F-01, F-02, E-14 |
| P-15 | Values beyond established limits | departs | Topic 7; B-05, C-01, C-06 |
| P-16 | Same value of same quantity throughout | departs | Topic 8; A-03, B-03, B-08 |
| P-17 | Derived numbers recomputable | departs | Topic 7; C-01 to C-07, D-05 |
| P-18 | Figures show what text says, labelled | departs | Topic 2; B-08, D-06 |
| P-19 | Separate measurements are separate data | departs | Topic 4; B-04, D-02 |
| P-20 | Number of independent samples stated | departs | Topic 1; A-01, A-08 |
| P-21 | Effect sizes with uncertainty | departs | Topic 5; E-02 |
| P-22 | Analysis choices disclosed | departs | Topic 2; B-05, B-06, E-12 |
| P-23 | Scatter consistent with measurement | not enough detail to tell | Topic 5; B-06, E-08 |
| P-24 | Different field shift rates for two transitions | departs | B-01, B-02 (C-003) |
| P-25 | ac susceptibility on stated scale | departs | Topic 2; B-04, B-07 |
| P-26 | Nb parameters consistent with pure Nb | departs | Topic 7; A-07, C-01, C-06 (C-006, C-007) |
| P-27 | Josephson coupling vs percolation or shell | departs | B-02, E-06 (C-002, C-008) |
| P-28 | Nb fraction and grain statistics for measured strips | departs | Topic 1; A-03, A-09 |
| P-29 | I_c criterion; J_c recomputable | departs | Topic 4; D-03 |
| P-30 | I_c(H) with several points per period, error bars, reproduced | departs | Topic 5; E-01, E-02 |
| P-31 | Cited model predicts oscillations; parameters fixed independently | departs | Topic 6; E-05, E-07 (C-001) |
| P-32 | Oscillation period converted to effective junction area; compared with same quantity | departs | Topic 6; E-03, E-13 |
| P-33 | Quantity sensitive to charging energy or quantum phase slips | departs | F-01 |

## Effect on verdicts

No verdict changed.
