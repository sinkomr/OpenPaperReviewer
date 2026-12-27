# Phase 5: Methods deep-dive

## Topic 1: Crystal growth

**What the paper does.** Flux growth in alumina crucibles sealed in Ar-filled stainless-steel containers; precursors KAs, RbAs, Cd2As; 950 °C for 10 h, cooled to 550 °C at 2 °C/h; one Cd-flux composition and two Cd2As-flux compositions for K, one Cd2As composition for Rb (p. 1, Fig. 1a). The compositions in Fig. 1(a) match the ratios in the text, which I checked on the ternary diagram.

**What standard practice requires.** A flux comparison varies the flux at matched composition ratio, repeats runs, and identifies by-products and the product by diffraction; the choice of a flux is argued from the phase diagram [C-007, abstract level, for the existence of such reasoning only].

**Assessment.** Gap. The use of a phase-diagram argument for choosing Cd2As is sound, and the three compositions are clearly stated with sizes. The comparison between fluxes is one Cd-flux composition against two Cd2As compositions at different ratios, with no replicates stated, and the by-product KCdAs is not shown.

**Claims affected.** B-02, B-03, B-04, B-05.

**What would close it.** A Cd-flux growth at K:Cd:As = 1:5:3, replicate runs, and an XRD of products from each flux.

## Topic 2: Structure and composition (Laue, XRD, EDX)

**What the paper does.** One back-reflection Laue pattern from a K crystal (Fig. 1b); c from XRD for both compounds, to 4–5 significant digits; EDX ratios with ±0.01 (p. 1).

**What standard practice requires.** A diffraction pattern or at least stated reflections; a stated EDX protocol (points, standards, accuracy) [C-009, not opened: unverified judgement].

**Assessment.** Gap, small. The Laue pattern is clean and matches a c-axis-oriented trigonal crystal. The lattice constants are plausible. The EDX uncertainty is unrealistically small for the technique and the K excess of 3 % is called stoichiometric. No evidence is shown for the Rb crystal by Laue.

**Claims affected.** B-01, C-01, C-02, C-03, C-04.

**What would close it.** Laue or rocking-curve data on the Rb crystal and on the largest K crystal; EDX protocol.

## Topic 3: Transport measurement

**What the paper does.** S and ρ above 300 K on an RZ-2001i along a (five points per curve, 300–473 K); ρ below 300 K on a homemade system (p. 1); the crystals are 0.2–0.3 mm thick plates. No geometry, contacts or uncertainty is given.

**What standard practice requires.** Geometry, contact configuration, atmosphere and an uncertainty on S and ρ, and a comparison where two instruments overlap [C-008, abstract level for the existence of measurement considerations; the rest is judgement].

**Assessment.** Gap. The two instruments differ at 300 K by +15 % (K) and −18 % (Rb) in ρ (Fig. 2b: main panel and inset), in opposite directions. The K-above-Rb ordering depends on the instrument. The signs of S and of dρ/dT are far outside this uncertainty.

**Claims affected.** D-01 (not affected), D-02 (not affected), D-04, D-05, E-03, F-05.

**What would close it.** The same crystals measured in both setups over 250–350 K and a stated geometric uncertainty.

## Topic 4: Single crystal against polycrystal

**What the paper does.** Plots the ρ and S of a polycrystal from ref. 7 beside the crystal data and explains ρp/ρab by blocked c-axis conduction (p. 2).

**What standard practice requires.** Comparison of samples of the same composition and carrier density, with the polycrystal's density stated, and an analysis in which the 3/2 factor is treated as a bound.

**Assessment.** Gap. 3/2 is the Voigt lower bound for σc = 0, and the effective-medium value is 2; the measured ratio ρp/ρa is 2.1–2.4, not 1.5. The polycrystal's composition and density are not given. The in-plane isotropy follows from R-3m symmetry.

**Claims affected.** E-01, E-02, E-03, E-04, E-05, F-06.

**What would close it.** ρc measured on a thick crystal; the polycrystal's density and composition.

## Topic 5: Derived quantities (PF, RRR)

**What the paper does.** PF = S²/ρ at 472 K; RRR from the inset (p. 2).

**What standard practice requires.** Uncertainties carried through.

**Assessment.** The PF values follow from the plotted data (F-05, recomputed: 0.48 and 0.58 mW/mK²). No uncertainty is given and the geometry uncertainty of Topic 3 is not carried. The RRR for K is consistent with the inset; for Rb it needs ρ(300 K) = 2.7 µΩm, which is the main-panel value, not the inset's 3.3 µΩm.

**Claims affected.** D-04, F-05, F-06, F-07.

**What would close it.** Stated uncertainties on S, ρ and PF.

## Topic 6: Thermoelectric conclusion

**What the paper does.** Concludes "high-performance" from PF alone (p. 2).

**What standard practice requires.** zT from S, ρ and κ, as the paper's own definition ZT = S²T/ρκ (p. 1) requires; the review of measurement techniques [C-008, abstract level] covers the techniques for the transport properties needed for zT, and its abstract does not name κ (wording corrected in Phase 7).

**Assessment.** Gap. The PF is of the size reported for the best 143 compound of ref. 2 [C-002], a fair basis for "promising"; κ is not measured and PF(T) is not plotted. With the Wiedemann–Franz relation and the plotted S and ρ, ZT at 472 K is bounded by about 0.11 (0.18 for L = 1.5e-8), a verifier's estimate (F-07).

**Claims affected.** F-07.

**What would close it.** In-plane κ and zT of the crystal.

## Topic 7: Availability of data and supplementary material

**What the paper does.** No statement of data or code availability; no supplementary material; the paper is a two-page short note.

**What standard practice requires.** A statement of where the data can be obtained.

**Assessment.** Gap, minor. The figures carry five points per curve, so the main data could be tabulated in a line.

**Claims affected.** none.

**What would close it.** Tabulated S(T), ρ(T) and sizes.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data availability | departs | Topic 7 |
| P-2 | analysis described | not enough detail to tell | Topic 5; F-05 |
| P-3 | uncertainties stated | departs | Topics 2, 3, 5; C-02, F-05 |
| P-4 | uncertainties propagated | departs | F-05; Topic 5 |
| P-5 | calibration described | departs | Topics 2, 3; D-01 |
| P-6 | comparison where effect absent | departs | B-02; Topic 1 |
| P-7 | randomization and blinding | not applicable | not applicable (no subjects) |
| P-8 | alternatives tested by measurement | departs | F-01, F-02, E-04 |
| P-9 | each processing step described | departs | Topic 5; F-05 |
| P-10 | strength proportional to claim | departs | F-07 |
| P-11 | independent lines of evidence | departs | F-01, F-02, F-04 |
| P-12 | conclusions match results | departs | B-05, F-07 |
| P-13 | values beyond limits | complies | D-02 (resistivity and S are ordinary for a poor metal) |
| P-14 | same values everywhere | departs | A-02, B-01, F-06 |
| P-15 | numbers recomputable | departs | E-03 (ratio 2/3 against 0.42–0.47 in Fig. 2b), F-06; F-05 recomputes |
| P-16 | figures show what the text says | departs | E-03; Figs. 1 and 2 are otherwise as described |
| P-17 | separate panels, separate data | departs | D-05 (main panel and inset disagree at 300 K) |
| P-18 | independent sample count | departs | B-01, Topic 1 (one crystal per compound in transport; run counts not stated) |
| P-19 | effect sizes with uncertainties | departs | F-05, F-06 |
| P-20 | analysis choices disclosed | departs | B-02 |
| P-21 | scatter fits the measurement | not enough detail to tell | D-03 (five points per curve) |
| P-22 | flux comparison and by-product | departs | B-02, B-04 |
| P-23 | EDX uncertainty realistic | departs | C-02 |
| P-24 | transport geometry and instrument overlap | departs | D-05, F-05 |
| P-25 | polycrystal comparison justified | departs | E-02, E-03, E-04 |
| P-26 | high-performance claim rests on zT | departs | F-07 |

## Effect on verdicts

No verdict changed.
