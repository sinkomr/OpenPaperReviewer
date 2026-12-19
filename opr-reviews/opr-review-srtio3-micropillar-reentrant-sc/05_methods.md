# Phase 5: Methods deep-dive

## Topic 1: Scanning-SQUID susceptometry as used

**What the paper does.** A SQUID susceptometer with a 20 μm pickup loop and a field coil, on a Si chip mounted on a brass cantilever, approaches from ~50 μm and then presses on the pillar top, which sits inside the loop on the flat Si surface (pp. 4–5, Fig. 1c). Signal in Φ0/A vs piezo voltage (Fig. 2). The pickup loop is set coplanar with the pillar top to avoid electrical shorts, a sound solution to the contact problem.

**What standard practice requires.** For a quantitative statement about a sample's superconductivity: the excitation (field-coil current, frequency), which lock-in component is plotted (P-41), the noise floor (P-42), and a model of the mutual-inductance coupling to the sample geometry so that the signal can be attributed to the pillar and converted to a penetration depth (P-23, P-25, P-29, P-30). Scanning-SQUID susceptometers of this type are described in ref. [51] of the paper (record checked, not opened).

**Assessment.** Gap. None of the excitation parameters, the lock-in phase or the out-of-phase signal is given. No coupling model; the smooth, several-volt-long SrTiO3 approach curve, unlike the abrupt Ti approach (Fig. 2 vs Fig. 3), suggests significant signal from material other than the pillar tip. A simple cylinder estimate with λ ≈ 0.9–1.6 μm [C-010] bounds the possible rise of the pillar's own signal at the lowest temperatures to roughly a factor 2–3.6, at or below the measured 2.9–4.0 at 13–48 mK (B-06).

**Claims affected.** A-07, B-04, B-06, C-04, D-03.

**What would close it.** Excitation and lock-in details; a reference measurement over the base at pillar-top height; a finite-element mutual-inductance model of the pillar giving signal vs λ.

## Topic 2: Sample preparation and characterization

**What the paper does.** One SrTi0.996Nb0.004O3 crystal (5 × 5 × 0.5 mm3) hand-polished to ~30 μm, PFIB-milled with Xe at 1.3 μA then 15 nA–24 pA into a 6 × 12 μm pillar; terracing noted (pp. 3–4, Fig. 1a). Carrier concentration taken from [37] (confirmed in [C-003] for crystals of the same composition). Post-experiment SEM shows no deformation (Fig. 1b).

**What standard practice requires.** For any argument about c-axis direction: the crystal-face and pillar-axis orientation (P-43). For a 6 μm superconducting pillar: some consideration of the FIB-damaged or Xe-implanted surface layer (tens of nm), which can be non-superconducting and strained (P-44), using a FIB review such as ref. [85] of the paper (record checked, not opened). The zero-stress Tc and homogeneity of the parent crystal.

**Assessment.** Gap. The orientation is not given anywhere, though the whole interpretation depends on it (E-04, F-04). Surface damage is not discussed; with λ ≈ 1 μm the damaged layer is a small fraction of the screening volume, so it is unlikely to dominate but could contribute to contact effects. Fabrication and post-mortem imaging are otherwise clearly reported.

**Claims affected.** E-04, E-05, F-01, F-04.

**What would close it.** Laue/EBSD orientation of the crystal and pillar; statement of whether the surface was annealed or characterized after milling.

## Topic 3: Stress and strain determination

**What the paper does.** Force from cantilever-to-plate capacitance; stress = force/area; contact point from the capacitance onset at ~4 V; strain estimated as stress/E with E "on the order of 100 GPa" (p. 5); stress step-like at low load (Fig. S1).

**What standard practice requires.** Calibrated spring constant and capacitance–displacement conversion with uncertainties; the area used; identification of contact independently of the force signal; load–unload curves; checks for misalignment between a flat punch and the pillar top (P-21, P-22, P-32, P-45, P-46). Micropillar compression practice (ref. [45] of the paper; record checked, not opened) normally reports load–displacement curves.

**Assessment.** Gap. No calibration or uncertainty is given; the low-stress region, where half the headline lies, is described by the authors as unstable and step-like. The Young's modulus used is a factor ~2.7 below the ~270 GPa reported for Nb:SrTiO3 along a cubic axis [C-009], so strains are likely ~0.04% rather than 0.1% (A-04 is still right as an order-of-magnitude upper estimate). The contact point (~4 V) is placed where the stress begins to rise, while the susceptibility turns at ~3.6–3.8 V (B-01), so either contact precedes measurable force by ~0.3 V of piezo travel or the reduction starts before contact. Only loading is shown.

**Claims affected.** A-03, A-04, B-02, B-10, C-02, F-12, F-14.

**What would close it.** Calibration with uncertainties; load–unload curves; an independent contact indicator (e.g. the SQUID's own mechanical resonance or a touch sensor).

## Topic 4: Thermometry and contact heating

**What the paper does.** Bluefors LD250 dilution refrigerator; pulse tube switched off for ~3 min per measurement; stage "stable" (p. 5); temperatures labelled on each panel. Sample in mechanical contact with the SQUID chip during loading.

**What standard practice requires.** The thermometer and its calibration; evidence that the sample is at the stage temperature while in contact with the chip; a heating test, e.g. varying field-coil current, or measuring at constant load over time (P-34, P-35, P-36, P-31).

**Assessment.** Gap. No thermometer, calibration or temperature log is given, and no heating test. The SrTiO3 suppression on contact is largest near Tc, and the Ti contact dip has the same sign and temperature trend (D-02); contact heating of the lower-conductivity SrTiO3 pillar is therefore not excluded (B-04, D-03).

**Claims affected.** A-06, B-04, C-02, C-03, D-03.

**What would close it.** Thermometer identity and calibration; susceptibility vs field-coil current at fixed contact; a temperature log over each 3-minute window.

## Topic 5: Controls

**What the paper does.** A Ti micropillar of 6 μm diameter, measured with the same procedure (Fig. 1d, Fig. 3, Fig. S1). A clear, well-chosen control: superconducting, similar Tc, no ferroelastic domains.

**What standard practice requires.** The control should differ from the sample only in the property under test (P-7, P-9).

**Assessment.** Sound in design, with gaps in matching: tapered vs cylindrical pillar; ~0.04 vs ~0.1 GPa; much higher thermal conductance of Ti; possibly different coupling geometry (abrupt vs gradual approach); same SQUID chip not stated. The control does show that the instrument alone does not produce several-fold changes at ≤40 MPa (D-03).

**Claims affected.** D-03, D-07, B-04, B-06.

**What would close it.** A second SrTiO3 pillar of different orientation (the domain model predicts a different sequence), and a low-conductivity non-ferroelastic superconducting pillar.

## Topic 6: Data processing and internal consistency

**What the paper does.** One loading sweep per temperature, magnified x1 to x200 for display (Fig. 2). Fig. 4a plots three extrema per temperature: "local maximum near the point of contact", "local minimum ... after the point of contact" and "global maximum" (p. 7).

**What standard practice requires.** A stated zero reference and background treatment; extraction rules that do not depend on noise excursions; consistency between figures and text (P-2, P-3, P-14, P-15).

**Assessment.** Gap. (i) The zero is the far-from-sample value; positive "susceptibility" at 247–328 mK (Fig. 4a) shows that it shifts at contact. (ii) The "local minimum" is taken in a region the authors call unstable, so it is sensitive to noise. (iii) The "global maximum" is the end point of each sweep. (iv) Fig. 4a does not match Fig. 2 at 247 and 282 mK (C-05). (v) Text/caption mismatches: 70–100% vs "80% typical"; "400%" vs "300-400%"; suppression range ~0–5 MPa (p. 6) vs ~0–10 MPa (p. 12); enhancement ~10–100 MPa (p. 6) vs ~10–50 MPa (p. 12); "Fig. 1" for the local minima (p. 7) should be Fig. 2. Unprocessed sweeps are shown (Fig. 2), which is good practice.

**Claims affected.** B-03, B-07, C-02, C-05, F-14.

**What would close it.** Tabulated extrema with uncertainties and scale factors; a defined extraction rule; corrected cross-references.

## Topic 7: Replication and statistics

**What the paper does.** One SrTiO3 pillar, one Ti pillar; one sweep shown per temperature; "compressed the pillar many times" (Fig. 1b caption) but those other sweeps are not shown or summarized.

**What standard practice requires.** Number of samples and of sweeps, how representative curves were chosen, and reproducibility across cycles and samples (P-16, P-18, P-37, P-38, P-39). For ferroelastic switching, hysteresis on unloading (P-27, P-33).

**Assessment.** Gap. No uncertainties anywhere; no repeat sweeps; no unloading; no second pillar. For tier-3 claims about mechanism and generalization to "small SrTiO3 samples" (E-06, F-06) this is the main limitation.

**Claims affected.** B-10, B-06, E-02, E-05, E-06, F-05, F-06.

**What would close it.** Repeat load–unload cycles at a few temperatures on this pillar and on at least one further pillar.

## Topic 8: Availability of data and supplementary material

**What the paper does.** "The data supporting the findings of this study are available within the Article, its Supplementary Information, raw data is available from the corresponding author upon a reasonable request." (p. 12). SI = Fig. S1 only.

**What standard practice requires.** Data in a repository with an identifier (P-1); analysis described well enough to repeat (P-2).

**Assessment.** Gap (on request only). The raw sweeps behind Fig. 2 and Fig. 4a would resolve C-05 directly.

**Claims affected.** C-05.

**What would close it.** Deposit the raw sweeps (susceptibility, capacitance, piezo voltage, temperature) and the extraction script.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8 |
| P-2 | Analysis described | departs | Topic 6; C-05 |
| P-3 | Same value everywhere | departs | Topic 6; B-03, B-07, F-14 |
| P-4 | Derived numbers recomputable | complies | B-03, B-07, A-04 |
| P-5 | Figures show what text says | departs | B-09, D-06, C-05 |
| P-6 | Separate panels, separate data | complies | Fig. 2 and Fig. 3 panels differ in shape and noise; Topic 6 |
| P-7 | Control comparison | complies | D-01, D-03; Topic 5 |
| P-8 | Protection against expectation | not enough detail to tell | Topic 7 |
| P-9 | Alternatives tested | departs | B-04, E-02, E-05, D-03 |
| P-10 | Tier-3 evidence strength | departs | B-06, E-05, F-04, F-05 |
| P-11 | Independent lines of evidence | departs | E-05, B-10 |
| P-12 | Conclusions matched to results | departs | F-04, F-05, F-06, F-11 |
| P-13 | Values beyond limits | departs | B-06, C-04; Topic 1 |
| P-14 | Unprocessed data shown | complies | Fig. 2; Topic 6 |
| P-15 | Robustness to processing | departs | C-02, C-05 |
| P-16 | Sample size stated | complies | one pillar each, evident from text; Topic 7 |
| P-17 | Effect sizes with uncertainties | departs | B-03, B-07, C-02 |
| P-18 | Analysis choices disclosed | departs | Topic 7 |
| P-19 | Scatter fits measurement | not enough detail to tell | B-08 |
| P-20 | Uncertainty stated | departs | Topic 3 |
| P-21 | Uncertainty carried through | departs | A-04; Topic 3 |
| P-22 | Calibration described | departs | A-03; Topic 3 |
| P-23 | Shielding as volume fraction | departs | A-07; Topic 1 |
| P-24 | Tc criterion and agreement | departs | C-01, C-02, C-03 |
| P-25 | Pillar carries the signal | departs | A-07; Topic 1 |
| P-26 | Order parameter measured directly | departs | E-04, E-05 |
| P-27 | Hysteresis shown | departs | E-05; Topic 7 |
| P-28 | Inhomogeneity considered | not enough detail to tell | E-05 (model includes mixed states, not measured) |
| P-29 | Sensor distance / sensed region | departs | A-07 |
| P-30 | Signal calibration | departs | Topic 1 |
| P-31 | Probe does not alter state | departs | B-04; Topic 4 |
| P-32 | Strain determined at sample | departs | A-03, A-04; Topic 3 |
| P-33 | Both sweep directions | departs | B-10; Topic 7 |
| P-34 | Sample at thermometer temperature | departs | A-06; Topic 4 |
| P-35 | Thermometer and calibration | not enough detail to tell | Topic 4 |
| P-36 | Equilibration time | not enough detail to tell | A-06 |
| P-37 | Samples made/measured/showing effect | departs | Topic 7 |
| P-38 | Independent preparations | departs | Topic 7 |
| P-39 | Change with repeated measurement | not enough detail to tell | A-02; Topic 7 |
| P-40 | Comparison with other labs' conditions | departs | F-05, F-08 |
| P-41 | Lock-in component plotted | not enough detail to tell | Topic 1 |
| P-42 | Noise floor vs signal | not enough detail to tell | C-03 (noise read from Fig. 2) |
| P-43 | Pillar orientation stated | departs | E-04; Topic 2 |
| P-44 | FIB damage considered | departs | Topic 2 |
| P-45 | Contact alignment / stress concentration | departs | F-14; Topic 3 |
| P-46 | Load–unload elasticity shown | departs | A-02; Topic 3 |

## Effect on verdicts

No verdict changed.
