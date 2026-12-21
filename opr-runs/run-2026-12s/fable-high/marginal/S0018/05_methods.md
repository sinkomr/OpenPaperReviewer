# Phase 5: Methods deep-dive

## Topic 1: Sample preparation and structural characterization

**What the paper does.** Crystals are grown by slow cooling of a stoichiometric melt in Pt (Sec. II A); phase identity is checked by powder XRD with a Rietveld fit (Fig. 1d); cobalt valence by XPS (Fig. 1c); orientation by back-reflection Laue (Fig. S1). Refined coordinates are given in Table S1.

**What standard practice requires.** A stated recipe; a refinement reported with agreement factors and a complete, self-consistent site list; some quantitative measure of crystal quality; field directions defined unambiguously. No benchmark source was opened for these; they are unverified judgement, except the checks on Table S1, which are arithmetic.

**Assessment.** Partly sound, with a gap. Sound: the recipe is complete and repeatable; the route agrees with the cited phase study, which finds that the melt crystallizes into the rose form [C-001]; the powder fit is visibly good; the cell gives a physical density for four formula units (3.25 g cm⁻³). Gap: Table S1 is not a usable record of the structure. It lists half the atoms the cell must hold (1.63 g cm⁻³), gives no octahedral coordination for Co, and labels sites with Wyckoff letters of P-1 under a caption that says P1 (No. 1). No agreement factors are given, no impurity limit, no measure of crystal quality, no Co–Co distances or angles. In a triclinic cell the direct axes and the plane normals differ by 17° (a) and 26° (c), and the paper does not say which the field directions are. These gaps do not undermine the bulk measurements, but they leave the structural premise of the title (dimers on a triangular net) undocumented in this paper, and they leave open whether disorder broadens the transition.

**Claims affected.** A-01, A-03, A-04, A-06, E-04, E-09; indirectly C-03.

**What would close it.** A CIF with the full site list and the correct space group, agreement factors, the key Co–Co distances and Co–O–Co angle, a rocking-curve width, and a definition of H ∥ a, H ∥ c and H ⊥ a,c.

## Topic 2: Magnetization and Curie–Weiss analysis

**What the paper does.** VSM measurements of M(H) at 2 K to ±9 T and χ(T) at 0.1–9 T (2–20 K) and at 0.1 T (2–300 K) in three directions; dM/dH by numerical differentiation; Curie–Weiss fits of the 0.1 T data over 100–300 K (Secs. II C, III B; Fig. 2).

**What standard practice requires.** For Co2+, whose effective moment changes on cooling into the effective spin-1/2 doublet, the Weiss temperature that measures exchange is taken from a low-temperature window [C-003]; a temperature-independent term is included and the dependence on the window is examined [C-002].

**Assessment.** The measurements are sound; the analysis has a gap. Sound: the data set is internally consistent. χ at 9 T equals M(9 T)/H from the separate M(H) runs in all three directions to within the reading uncertainty, the low-field χ agrees with dM/dH at zero field, and the Curie constants quoted reproduce the plotted fits. The anisotropy is large and unambiguous. Gap: only one fit window is used, it lies entirely in the high-temperature regime, no constant term is mentioned, and the quoted uncertainties (0.1–0.3 K; for H ∥ a 0.14 K in the text and 1.4 K in the legend) are fit statistics only. The paper's own 10–20 K data give Weiss temperatures of −6 to −9 K and g values that match the saturation moments, which the 100–300 K parameters do not. The frustration argument therefore rests on the one analysis choice that was not tested.

**Claims affected.** B-05, E-03, E-10; B-01 and B-07 in wording.

**What would close it.** A table of Curie–Weiss parameters for several windows with a constant term, including one below about 30 K; M(H) at several temperatures; sample masses and a demagnetization estimate.

## Topic 3: Heat capacity, lattice subtraction and entropy

**What the paper does.** Relaxation calorimetry at 2–200 K in zero field and at 2–10 K in fields to 4.5 T along c; a two-Debye lattice model fitted at 30–200 K is subtracted; Cmag/T is integrated from the lowest measured temperature (about 1.93 K) to 9.57 K (Sec. III C; Fig. 3).

**What standard practice requires.** A lattice term fixed where it is used, most directly from a non-magnetic isostructural reference, and an entropy integral that brackets the anomaly [C-005].

**Assessment.** Sound in execution, limited in range. Sound: the Debye parameters reproduce the high-temperature data (recomputed: 198.6 J mol⁻¹ K⁻¹ at 200 K); the paper states that the integral is a lower bound; the field-crossing of Cmag/T at 3.9 K agrees with the inflection of the independently measured χ(T), and the field dependence of the window entropy agrees with the Maxwell relation applied to χ(T, H) (predicted −0.8 ± 0.4, observed −0.57 J mol⁻¹ K⁻¹), so calorimetry and magnetometry are mutually consistent. Limits: (i) the measurement stops 0.3 K below the anomaly, with Cmag = 5.4 J mol⁻¹ K⁻¹ at the cutoff, so neither the shape of the anomaly nor the entropy below it is known; power-law extrapolations would put the total at 116–131 % of R ln 2, so either Cmag falls very steeply (a gap) or the bookkeeping needs revisiting; (ii) the lattice model is extrapolated from 30 K to 2–10 K, and at 9.57 K it is half the size of the magnetic term (0.52 against 0.96 J mol⁻¹ K⁻¹), with no uncertainty given; (iii) the upper limit of 9.57 K is where Cmag/T is still non-zero and field-dependent, so comparisons between fields are comparisons of a window, not of total entropy. No addenda, sample mass or coupling information is given.

**Claims affected.** C-03, C-04, C-07, C-08, C-09, C-10, E-01.

**What would close it.** Helium-3 heat capacity to 0.4 K; a non-magnetic reference (for example a Zn or Mg analogue) or lattice data to bound the phonon term; integration to 30 K or above at each field.

## Topic 4: Deciding between short-range and long-range order

**What the paper does.** Infers short-range correlations without long-range order from the breadth of the heat-capacity and susceptibility maxima (Secs. III C, III E).

**What standard practice requires.** A probe of static order or of the correlation length; the paper's own precedent for a short-range-ordered Co2+ magnet used neutron powder diffraction and ac susceptibility [C-007], and its comparison compound was shown to order by magnetic Bragg peaks [C-002].

**Assessment.** Gap. The thermodynamic data end at 1.9–2.0 K, within 0.3–1 K of the anomalies, and no microscopic probe, ac susceptibility or zero-field-cooled/field-cooled comparison is reported. The features that are measured (a 28 % drop of χ along one direction, a hysteretic dM/dH peak at 1.1 T for that direction, a zero-field dM/dH peak in the transverse direction, a heat-capacity peak of 0.72 R) are those of the ordered comparison compound as much as of a short-range-correlated state. The orthorhombic polymorph of the same composition orders at about 6.5 K [C-012].

**Claims affected.** C-03, C-04, E-01, E-02, D-06, D-09, E-10.

**What would close it.** Any one of: neutron diffraction below 2 K; μSR; heat capacity and susceptibility to 0.4 K.

## Topic 5: Dielectric measurements

**What the paper does.** Capacitance at 44 kHz and 1 V with silver-epoxy electrodes in a custom probe; Δε(H)/ε(0) at 2 K and ε(T)/ε(15 K) at four fields, for E ∥ c (Fig. 4) and E ∥ a (Fig. S2). Supplementary data are smoothed with a 20-point window.

**What standard practice requires.** Loss and frequency dependence examined before a capacitance change is read as intrinsic coupling [C-011]; the geometric contribution from magnetostriction estimated or measured, a background run, and equal data quality for configurations that are compared (unverified judgement for these last three).

**Assessment.** Sound for the main observation, with gaps around it. Sound: Fig. 4 is clean; the field sweep and the temperature sweeps are independent runs that agree in sign and magnitude; the effect vanishes on warming; a thermometry or magnetocaloric artefact is excluded by the small slope of ε(T) (0.02 % per kelvin). Gaps: no loss, absolute ε, second frequency, sample dimensions, sweep rate or background run; one crystal; the E ∥ a data drift by 0.3–0.5 % between runs, more than the effects discussed, so configurations cannot be ranked; the configuration E ∥ c, H ∥ c in Fig. 4(a) is not in the methods list; processing of Fig. 4 is not stated; the two maxima in Fig. 4(a) sit at −2.2 and +3.0 T with only one trace visible. The onset temperature read from Fig. 4(b) is about 6 K, not 4 K.

**Claims affected.** D-02, D-03, D-04, D-05, D-06, D-07, D-08, D-09.

**What would close it.** Loss tangent and a frequency series; up and down sweeps; Δε plotted against M²; a dilatometry estimate; the E ∥ a configurations re-measured with the noise of Fig. 4.

## Topic 6: Consistency between techniques and within the text

**What the paper does.** Ties the results together through a common temperature, "approximately 4 K", and a common field scale.

**What standard practice requires.** One value per quantity throughout, and quantities from different techniques that agree in scale (core card C-CONSISTENCY).

**Assessment.** The data are consistent; the text describing them is not. Cross-checks that pass: χ against M/H; dM/dH against χ; Cmag/T crossing against the inflection of χ(T); window entropy against the Maxwell relation; saturation moments against low-temperature Curie constants; Fig. 4(a) against Fig. 4(b). Statements that do not match the figures: the susceptibility maximum is at 2.4–3.1 K, not 4 K; the Cmag crossover is said to coincide with that maximum but is 1 K above it; the dielectric onset is near 6 K; the uncertainty of θCW for H ∥ a differs tenfold between text and legend; the inset of Fig. 3(a) is Cp, not Cp/T; "Fig. S3" does not exist; Fig. 2(c) uses different colours for the directions from Fig. 2(a), (b); the space group and the Wyckoff labels disagree. No panel repeats another's data.

**Claims affected.** B-03, B-05, C-06, D-05, D-06, E-01, A-03.

**What would close it.** Correcting the text and captions to the plotted values, and one summary figure with χ(T), Cmag(T) and the dielectric difference signal on a common temperature axis.

## Topic 7: Uncertainty and replication

**What the paper does.** Quotes fit uncertainties for θCW, μeff and the lattice parameters; gives no uncertainties for the Debye parameters, the entropy or the dielectric changes; does not state how many crystals were measured.

**What standard practice requires.** An uncertainty on each headline quantity and the number of independent samples (core cards C-UNCERTAINTY, C-STATISTICS).

**Assessment.** Gap, mostly Minor in effect. The qualitative results are large compared with any plausible uncertainty (anisotropy, the existence of the anomalies, the sign of the interactions). The exceptions are the conclusions that depend on precision or reproducibility: the shape of the 2.2 K anomaly, which could differ between crystals; the ranking of dielectric configurations; and the Weiss temperatures, whose real uncertainty is dominated by the choice of window.

**Claims affected.** A-01, B-05, C-01, C-07, D-02.

**What would close it.** The number of crystals for each measurement, a second crystal for the heat-capacity anomaly and the dielectric response, and uncertainties that include systematic terms.

## Topic 8: Availability of data and supplementary material

**What the paper does.** Provides a three-page supplement bound into the PDF. No data, CIF or analysis files, and no availability statement.

**What standard practice requires.** Data behind the main results in a repository, or a stated reason (core card C-AVAILABILITY).

**Assessment.** Gap. Several findings of this review had to be obtained by digitizing figures; the numerical χ(T), M(H) and Cp(T, H) files and a CIF would let a reader repeat the Curie–Weiss window test, the entropy accounting and the structure check directly.

**Claims affected.** none directly.

**What would close it.** Deposited data files and a CIF.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8 |
| P-2 | Analysis repeatable | not enough detail to tell | Topics 2, 3, 5; A-05 |
| P-3 | Uncertainties stated | departs | Topic 7; B-05, C-01, C-07 |
| P-4 | Uncertainties propagated | departs | Topics 3, 7; C-07 |
| P-5 | Calibration described | not enough detail to tell | Topics 1, 5; A-05, A-06 |
| P-6 | Control comparisons | departs | Topics 3, 5; D-08 |
| P-7 | Alternatives tested by measurement | departs | Topic 4; C-04, E-03, E-04 |
| P-8 | Processing described | not enough detail to tell | Topic 5; D-01 |
| P-9 | Unprocessed data shown | departs | Topic 5; D-04, D-08 |
| P-10 | Robustness to processing choices | departs | Topic 2; B-05, E-03 |
| P-11 | Independent lines of evidence | complies for B-06, B-08, C-08, D-08; departs for E-03, E-04, C-04 | claim blocks |
| P-12 | Conclusions matched to results | departs | E-01, E-03, E-04, C-10, D-07, E-10 |
| P-13 | Values beyond established limits | departs (Table S1 density; entropy accounting unresolved) | A-03; C-08; Topic 3 |
| P-14 | Same values everywhere | departs | Topic 6; B-05, C-06, D-06 |
| P-15 | Numbers recomputable | complies (84 %, N1 + N2, Curie constants, M/H); departs for Table S1 | C-01, C-07, B-05, A-03 |
| P-16 | Figures show what the text says | departs | Topic 6; B-03, C-06, D-03, D-05 |
| P-17 | Separate panels, separate data | complies | Topic 6 |
| P-18 | Number of crystals stated | departs | Topic 7; A-01 |
| P-19 | Analysis choices disclosed | not enough detail to tell | Topics 2, 3, 5; D-04 |
| P-20 | Scatter and fit uncertainties credible | departs (θCW uncertainties; Fig. S2 drift) | B-05; D-02 |
| P-21 | Weiss temperature from a valid window | departs | Topic 2; B-05, E-03 |
| P-22 | Frustration judged properly | departs | E-03 |
| P-23 | Short-range order shown by a suitable probe | departs | Topic 4; C-03, C-04, E-01 |
| P-24 | Lattice term bounded, entropy bracketed | departs | Topic 3; C-07, C-08, C-10 |
| P-25 | Loss, frequency, extrinsic contributions | departs | Topic 5; D-08 |
| P-26 | Structural table self-consistent, agreement factors | departs | Topic 1; A-03, A-04 |

## Effect on verdicts

No verdict changed. The methods review confirms the verdicts reached claim by claim; the cross-technique checks in Topic 6 are the reason the observational claims in Groups B and C are rated Supported with high confidence.
