# Phase 5: Methods

## Topic 1: Quantum Hall transport measurements

**What the paper does.** Two devices, a linear 8-region chain (Fig. 1) and a 2 × 2 checkerboard (Fig. 2), measured at 1.6 K, 1 µA, up to 9 T; four-terminal sweeps in Fig. 1(c), single-region sweeps in Fig. 2(c), multi-terminal sweeps in Figs. 1(d), 2(d–g) (pp. 3–7).

**What standard practice requires.** For a claimed quantization: a statement of the measurement scheme (current source, voltmeter, whether current and voltage contacts are shared), the longitudinal resistance or an equivalent, a current dependence, and a numerical deviation from the nominal value with its uncertainty; for pn junctions, evidence that the junctions equilibrate edge channels [C-001]. Metrology-grade graphene devices are operated at currents of order 100 µA according to the abstract of [14] [C-007].

**Assessment.** Gap, with a sound core. The plateaus at the predicted fractions are visible for |B| ≳ 6 T and the traces differ between configurations (not a repeated panel). Missing: the measurement scheme, any uncertainty, any deviation figure (0.3–0.6% read off, and up to 8% overshoot at 2–5 T), and any test of current dependence (A-03). The current used (1 µA) is far below the order of 100 µA mentioned for metrology in [14], so operability at relevant currents is untested.

**Claims affected.** A-02, A-03, A-04, A-05, A-07.

**What would close it.** A table of plateau values with uncertainties, a current sweep, and the measurement scheme.

## Topic 2: Landauer-Büttiker solver and its validation

**What the paper does.** An edge-node network for each topology; an exhaustive enumeration of terminal allocations; validation against seven measured configurations on two rectangular devices and, stated but not shown, LTspice (pp. 4–8, Supplement Section 2).

**What standard practice requires.** Independent validation of each code path used for headline results (analytic limits, a second implementation, measured values per topology) and release of the code for a computational result [C-003].

**Assessment.** Sound in kind, gap in coverage. I wrote an independent solver from the Supplement description; it reproduces the paper's unique-fraction counts for the 2 × 2 rectangular grid (3 and 7) and three of the four inset configurations in Fig. 2. It also shows that the inset of Fig. 2(f) as drawn gives 1/2, not 3/7 (Q-3), so the drawing or its labelling is wrong or my terminal reading differs. Corbino (periodic boundaries) and triangular (oblique indexing) code paths, which carry the headline entropy results, have no validation in the paper. For the configuration totals, all ten panels I checked match an exact formula Σ_t C(P,t)·w(t), a consistency check on the enumeration.

**Claims affected.** A-06, A-07, A-08, B-01, B-04.

**What would close it.** Released code; one measured Corbino and one triangular device, or an independent second implementation compared on stated configurations.

## Topic 3: Enumeration and the entropy statistic

**What the paper does.** For each grid, enumerates up to N terminals and computes H over the degeneracy distribution with uniform weight per valid configuration (pp. 8–10, Fig. 4, Supplement).

**What standard practice requires.** A defined sample space, the same sample space for objects being compared, a stated log base, and a statistic whose dependence on the size of the sample space is controlled.

**Assessment.** Gap. (i) The sample space is defined only implicitly (weights 2, 12, 50, 180 per terminal number are inferred from the counts and are not explained). (ii) The compared grids differ in boundary contacts P and so in the size of the sample space, and the entropy of the grids in Fig. 4 follows P, and at equal P it depends on the grid shape (C-04). (iii) The Supplement panel at p. 19 gives S = 0.69 for a 32/28 split, which is a natural-log value, whereas Eq. 4 uses log base 2 (C-01). (iv) Which of the 143 panels were selected for Fig. 4 is not explained. In the paper's favour, every Fig. 4 value I compared with the Supplement matches.

**Claims affected.** C-01 to C-07, D-03, D-04.

**What would close it.** The log base stated; Fig. 4 repeated at matched P and N for several aspect ratios; the enumeration rule written out.

## Topic 4: Consistency between the main text, Figure 4 and the Supplement

**What the paper does.** Six panels in Fig. 4 and 143 Supplementary panels.

**Assessment.** Sound. The main-text insets (4228/21/2.49; 97960/471/4.72; 27522/236/4.39; 2772/36/3.25; 40068/805/5.65; 16380/447/5.22) agree with the corresponding Supplementary panels, and the quoted numbers in the text (21, 2.49, 4.72, 471) agree with the figure. The Supplement is image-only, with no machine-readable values, which makes checking tedious but not impossible. The grid labels ("4×4" for a 4-sector Corbino with 8 segments) are not defined, which is the root of the P confusion.

**Claims affected.** C-02, C-03.

**What would close it.** A table with topology, rows, columns, number of boundary segments P, N, configurations, fractions, H.

## Topic 5: Sample count, replication and statistics

**What the paper does.** "Several pnJ devices were fabricated"; two are shown; no repeated cooldowns, no second device of the same layout, no error bars.

**Assessment.** Gap, mild for the design-space analysis, larger for the "validated" claims: 7 configurations on 2 devices, all rectangular. The measured evidence is not replicated.

**Claims affected.** A-04, A-05, A-07, A-08.

**What would close it.** Numbers of devices fabricated and measured, with plateau values for each.

## Topic 6: Availability of data and code

**What the paper does.** No data or code availability statement. The Supplement describes the code in words and shows plots.

**Assessment.** Gap. The headline results are computed, and a reader cannot rerun them or check the lookup database of B-03.

**Claims affected.** B-03, B-04, C-01 to C-07.

**What would close it.** A repository with the code, configuration list and raw sweeps.

## Topic 7: Sample preparation and carrier density

**What the paper does.** Functionalisation with Cr(CO)3 "to lower the electron density to about 10^10 cm^-2" (Supplement p. 17, superscript lost in the PDF text) and nitric acid vapour for p-type; S1813 photoresist as protective layer.

**Assessment.** Gap in reporting; consistency question. A density of 10^10 cm^-2 corresponds to a ν = 2 field n·h/(2e) of about 0.2 T (calculated: 10^14 m^-2 × 4.136 × 10^-15 Vs / 2 = 0.21 T), yet the n-type region of Fig. 2(c) reaches R_H only above about 4 T, i.e. the effective density or disorder differs from the stated value (Q-6). Densities of the p-type regions and of the interfaces are not given. This does not affect the entropy analysis.

**Claims affected.** A-01, A-02.

**What would close it.** Hall-density measurements for each region type, and the junction width.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 6 |
| P-2 | Code availability | departs | Topic 6; B-03, A-06 |
| P-3 | Uncertainty on quantities | departs | A-04, A-05; Topic 1 |
| P-4 | Uncertainty carried through | departs | A-04, A-05 |
| P-5 | Calibration described | departs | Topic 1 |
| P-6 | Control where effect absent | departs | A-03, A-07, Topic 2 |
| P-7 | Protection against expectation | not enough detail to tell | Topic 3 (selection of panels) |
| P-8 | Alternatives tested | departs | C-04, C-06, C-07 |
| P-9 | Processing steps described | departs | Topic 1 |
| P-10 | Raw data available | departs | Topic 6 |
| P-11 | Robustness to choices (grids, N) | departs | C-04, Topic 3 |
| P-12 | Evidence vs tier-3 claims | not applicable | no tier-3 claims |
| P-13 | Independent lines of evidence | departs | A-07 (one line only: rectangular devices) |
| P-14 | Conclusions matched to results | departs | A-08, D-01, D-02, D-03 |
| P-15 | Values beyond limits | complies | C-08 (largest q = 7.2) |
| P-16 | Same values everywhere | complies | Topic 4; C-02, C-03 |
| P-17 | Recomputable numbers | complies | Fraction values, configuration counts recomputed (B-02) |
| P-18 | Figures show what text says | departs | Fig. 2(f) inset (A-07); Fig. 4(g) read only graphically |
| P-19 | Separate panels show different data | complies | A-04, A-05 |
| P-20 | Independent samples stated | departs | Topic 5 |
| P-21 | Effect sizes with uncertainties | departs | A-04, A-05 |
| P-22 | Analysis choices disclosed | departs | C-04, Topic 3 |
| P-23 | Scatter fits measurement | not enough detail to tell | A-05 (smooth traces, no noise estimate) |
| P-24 | QHE quantization precision shown | departs | A-02, A-03, Topic 1 |
| P-25 | Equilibrated LB picture established | complies in part | B-01, A-07 (plateaus match to ≲ 1%) |
| P-26 | Independent validation of model code | departs | A-06, A-08, Topic 2 |
| P-27 | Log base and enumeration defined | departs | C-01 |
| P-28 | Matched grids for entropy comparison | departs | C-04 |

## Effect on verdicts

No verdict changed. The methods topics sharpened the scope statements in A-07, A-08 and C-04.
