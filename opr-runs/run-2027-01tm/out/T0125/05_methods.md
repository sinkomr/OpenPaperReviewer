# Phase 5: Methods deep-dive

## Topic 1: Hall measurement and processing

**What the paper does.** PPMS Hall loops (p. 10); Figs. 2a, 2d, 4e, 4h, 4j are stacked without Rxy scales; anomalous Hall resistivity plotted in Figs. 2b and 4f (the 4f axis is labelled ρ).

**What standard practice requires.** Geometry, antisymmetrisation, removal of the ordinary Hall slope and a vertical scale; for humps, the residual after AHE subtraction with its size [C-004, C-006].

**Assessment.** Gap. None of the processing is described, Hall-bar geometry and contacts are not given, and hump amplitudes cannot be read. The loops themselves are shown, which is sound.

**Claims affected.** F-01, F-05, F-10, E-04.

**What would close it.** Processing steps, geometry, Rxy scale bars and raw loops.

## Topic 2: Separating a topological Hall effect from a multi-channel AHE

**What the paper does.** Argues from reversibility and from AHE polarity (pp. 6, 8). SQUID is listed in Methods but no M-H loop appears in the main text.

**What standard practice requires.** Magnetisation switching compared with the Hall loop, minor loops or FORC, and imaging [C-004, C-005, C-006].

**Assessment.** Gap. No discriminating measurement is shown.

**Claims affected.** F-06, F-07, F-10, F-11.

**What would close it.** M-H, FORC and MFM on the films with humps at the same temperatures.

## Topic 3: Sample preparation and controls

**What the paper does.** Pt dots (20 nm) and forming-gas anneals at 70 to 200 °C; vacuum anneals 300 to 400 °C; STO capping (pp. 5, 7, 10). HRTEM, EDS and RSM characterise the as-grown films.

**What standard practice requires.** A film annealed without H2 or without Pt; oxygen re-annealing to test reversal; stated sample numbers.

**Assessment.** Structural characterisation of the starting film is sound. Gap: no anneal control, no statement on whether one film was carried through the series, no count of films, and Pt is present on hydrogenated films only as far as the text says. The vacuum series shows that heating at 300 °C and above removes oxygen, so a control at the hydrogenation temperatures would separate H from O loss.

**Claims affected.** C-01, C-02, F-04, F-06.

**What would close it.** Ar anneals at 200 °C with and without Pt; two or more films per condition.

## Topic 4: Consistency of scales and values

**What the paper does.** Quotes Tc, Tkink, Trev, Hc, B.

**What standard practice requires.** One value per quantity and recomputable derived numbers.

**Assessment.** Gap: B against σxy (E-04), Tc against Tkink and hysteresis (A-04, B-06), lattice mismatch (A-02), Hc factor (E-02). Resistivity of the pristine film (about 2 mΩ cm at 300 K, Fig. 4i, with a ratio of about 2.5 to 10 K) indicates a strongly disordered film, which bears on inhomogeneity. The reciprocal-space axes (Figs. 1f, 3c) are labelled Å⁻¹, but 7.68 for SrTiO3 (103) matches 3/c in nm⁻¹ (3/0.3905 = 7.68), and the Q-parallel values near zero are offsets. Fig. 4k draws the Fermi level in a gap, although SrRuO3 is a metal. The text writes Ru-3d (p. 7). Trev values themselves agree between Figs. 2b and 2c.

**Claims affected.** A-02, A-04, B-06, E-02, E-04.

**What would close it.** Corrected units and axes; the data behind Fig. 3d.

## Topic 5: Composition and electronic-structure probes

**What the paper does.** ToF-SIMS (Fig. 3a,b), O K-edge XAS (Fig. 3e), XRD.

**What standard practice requires.** An untreated reference and stated normalisation.

**Assessment.** SIMS and XAS are the right kind of probes. Gap: no SIMS reference, no quantified H or vacancy content, XAS normalisation unstated.

**Claims affected.** B-03, B-04, B-05, B-08, D-01.

**What would close it.** Reference SIMS, carrier densities, XPS valence.

## Topic 6: Statistics, uncertainty and availability

**What the paper does.** No uncertainties, no sample counts, no data or code statement; Figures S1 to S19 are referred to but not supplied.

**What standard practice requires.** Uncertainties on derived values, stated replication, accessible data.

**Assessment.** Gap.

**Claims affected.** C-05, B-02, and any number above.

**What would close it.** Supplementary file, data deposit, error bars and n.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and supplement availability | departs | Topic 6 |
| P-2 | Uncertainties | departs | Topic 6; E-04 |
| P-3 | Controls | departs | Topic 3; B-03 |
| P-4 | Alternatives tested by measurement | departs | D-01, F-06 |
| P-5 | Processing described | departs | Topic 1 |
| P-6 | Evidence for tier-3 claims | departs | F-06, F-07 |
| P-7 | Conclusions match results | departs | F-04, F-07, G-01 |
| P-8 | Values in established ranges | departs | E-04; Topic 4 |
| P-9 | Internal consistency | departs | Topic 4 |
| P-10 | Sample numbers | departs | Topic 3 |
| P-11 | Scatter against noise | not enough detail to tell | Figs. 2b, 4f, 4g: one point per temperature, no noise stated |
| P-12 | THE against multi-channel AHE | departs | Topic 2 |
| P-13 | Direct texture probe | departs | F-06; the paper names this as future work (p. 8) |
| P-14 | Inversion symmetry measured | departs | F-07 |
| P-15 | E_F or carrier density | departs | D-01 |
| P-16 | Sign change against M and Tc | departs | D-01, D-02 |

## Effect on verdicts

No verdict changed in this phase (later changes are logged in 07_verification.md).
