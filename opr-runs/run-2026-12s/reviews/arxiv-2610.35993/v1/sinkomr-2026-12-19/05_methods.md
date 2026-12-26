# Phase 5: Methods deep-dive

## Topic 1: Hall and van der Pauw measurement of activation

**What the paper does.** Four-point van der Pauw on square samples with Ti/Au contacts at 5 mm spacing, room temperature, dark, ± 3600 G; sheet density Ns = 1/(q|R_H,s|); subtract an identically annealed unimplanted wafer; divide by the nominal 10^14 cm^-2 (p. 13; SI S1; Table S1).

**What standard practice requires.** For a layer on a thick substrate: the carrier sign, a statement of the substrate type and isolation, the Hall scattering factor, awareness that mixed conduction or a graded layer shifts the apparent density, and a consistency check against sheet resistance and an independent dopant count (textbook material, C-008, not opened; [36] used Hall with sheet resistivity and channeling together [C-001]).

**Assessment.** Gap. The method is standard and the reference subtraction is negligible (4 × 10^10 against 6–9 × 10^13 cm^-2). Gaps: sign of R_H discarded; substrate doping type not stated; no Hall factor; error bars (± 1–2 %, Fig. 1d) without a stated origin; one sample per point; normalisation to nominal dose (the retained dose was checked only for one Bi-only sample). The Hall density exceeds the substitutional Bi count in three cells by 1.1–3.1 × 10^13 cm^-2 (C-04), while the Si-preimplanted layer has the higher sheet resistance and the lower Hall mobility (Fig. S1a,b; at 650 °C 867 against 671 Ω/sq from Table S1 and the mobility reading). Because SI S1 defines μ_H = |R_H,s|/R_s, the three quantities are not independent, so this is one observation (lower mobility, which fits defect scattering and mixed conduction alike), not a consistency check that fails. Fig. S1a also seems internally inconsistent: the text says ρ = Rs·d with d the wafer thickness, which reproduces the reference (about 6 × 10^3 Ω cm from N = 4.15 × 10^10 cm^-2 and μ ≈ 1210 cm² V^-1 s^-1 with 0.05 cm), but the implanted points (about 7–10 × 10^-3 Ω cm) correspond to d ≈ 0.1 µm from the same N and μ, a factor of about 5000 lower than 0.05 cm; the resistivity is not used further.

**Claims affected.** B-01, C-04, F-02, F-03.

**What would close it.** The Hall sign and a temperature-dependent Hall series; a Si-only implanted and annealed control; replicate samples; a retained dose for each sample; and a corrected or removed panel S1a.

## Topic 2: RBS and channeling for substitutional fraction and depth

**What the paper does.** 1 MeV He, random (7° tilt, rotating) and Si(100)-aligned, two detectors (165° and 97.5° scattering, the latter at 82.5° exit); substitutional areal density from random against aligned Bi yield; amorphous depth from the as-implanted aligned Si edge (p. 14; SI S2).

**What standard practice requires.** Stated calibration (energy per channel, charge normalisation), stopping powers and the interface criterion, the host-lattice aligned yield at the Bi depth, counting uncertainties and a method to count Bi displaced from rows [C-002, C-007 unverified].

**Assessment.** Gap. Strengths: two detectors (the glancing one gives about 2.5 keV/nm depth sensitivity, shown by the paper's own inset), spectra shown for the key states. Gaps: none of the above analysis details is given; no total Bi areal density is reported in any region for any temperature; the 47 nm interface reads lower from Fig. 2c with the figure's own depth scale (A-01); the Si aligned yield in the annealed Si-preimplanted sample (about 0.25 of random) is not discussed (A-04) and complicates the fraction (C-01, C-06).

**Claims affected.** A-01, A-04, C-01, C-06, D-05, D-06.

**What would close it.** A table of total, random and aligned areal densities per region, temperature and route, with χ and fit windows, and the interface criterion.

## Topic 3: Identification of weak RBS features

**What the paper does.** Reads a weak excess in the Si-preimplanted 650 °C random spectrum as buried Bi from its energy (Fig. 4b) and a surface peak at the Bi energy in the Bi-only 950 °C spectrum (Fig. 4c).

**What standard practice requires.** Mass identification by kinematic factor and a check against elements near that mass, the feature's area and significance, and spectra in which it must be absent (C-007, unverified judgement).

**Assessment.** Gap. At 165° the surface energies are 0.810 (As), 0.805 (Ge), 0.798 (Ga) and 0.9275 MeV (Bi) for 1 MeV He (calculation); the feature at about 0.80 MeV coincides with the first three. The paper names As and calls it unlikely without a test. The surface peak in Fig. 4c is at the Bi energy (a heavy contaminant within about 5 keV would not be separated). The window is not shown for the as-implanted Si-preimplanted spectrum or for the Bi-only 650 °C spectrum from the regular detector; Fig. 4c shows the Bi-only 650 °C spectrum from the glancing detector only, where Bi at 220 nm would lie near 0.4 MeV on the Si signal (not a control).

**Claims affected.** D-01, D-02, D-04, D-06, F-01, F-04.

**What would close it.** Those spectra in the same window; a second beam energy or angle; SIMS to 300 nm.

## Topic 4: SIMS, retained dose and nominal-fluence normalisation

**What the paper does.** One as-implanted SIMS profile of the Bi-only sample (Fig. 1c); retained dose 9.7 × 10^13 cm^-2; no SIMS for the Si-preimplanted route or for annealed samples (p. 5); all yields normalised to the nominal 10^14.

**What standard practice requires.** Calibration route and uncertainty for SIMS; a retained dose for each yield normalisation, particularly where the processing differs (here a 10^16 cm^-2 Si implant that sputters the surface).

**Assessment.** Gap. The Bi-only profile is a useful check of the nominal dose; the Si-preimplanted sample, which carries the 90 % result, has none. The retained dose of 9.7 × 10^13 cm^-2 is reported to 3 % agreement without a calibration uncertainty.

**Claims affected.** A-02, B-01, B-04, F-02.

**What would close it.** SIMS or RBS total Bi for every sample used in Hall, and the calibration uncertainty.

## Topic 5: XPS depth profiling

**What the paper does.** Ar sputter profile of the annealed Bi-only sample, depths from an AFM-calibrated rate; Bi 4f7/2 at 156.5–156.8 eV, 0.02–0.03 at.% at 11–28 nm; conclusions limited to no resolved Bi2O3 contribution and that XPS "does not determine its lattice-site occupancy" (pp. 7–8; Table S2).

**What standard practice requires.** Awareness that the detection limit is of order 0.1 at.% and that sputter profiling broadens by ion mixing (my recollection; no source could be opened, unverified).

**Assessment.** Largely sound in what it concludes, which is modest and hedged. Gap: the XPS Bi amount is flat in depth and 3–8 times below the SIMS profile around the peak (E-02); the 4f5/2 position (162.4 eV, a splitting of 5.7 eV from the 4f7/2 position) was not checked against the standard spin–orbit splitting for Bi 4f (about 5.3 eV, my recollection, not opened, so no verdict rests on it); the cited XPS knowledge-base page (ref. 39) could not be opened.

**Claims affected.** E-01, E-02.

**What would close it.** An XPS spectrum from a Bi-only sample after a surface-sensitive anneal, which is where oxide would appear, and a quantified comparison with RBS.

## Topic 6: Photoluminescence

**What the paper does.** 6 K PL, 0.12–3 mW at 532 nm, integrated area of a line near 1.1475 eV against power for the Bi-only 650 °C sample; both routes after 15 min anneals in the SI (Fig. 3d,e; Fig. S3).

**What standard practice requires.** A reference spectrum of the unimplanted substrate, the published line energy, and knowledge of the sample temperature under illumination (C-004, C-003).

**Assessment.** Gap. The line is weak, no reference is shown, and the explanation of the power dependence does not consider laser heating (E-04). The PL does not locate Bi (the paper says so). The SI PL (Fig. S3) uses a different anneal time (15 min), as the paper notes, and is not interpreted.

**Claims affected.** E-03, E-04.

**What would close it.** An unimplanted-wafer spectrum and PL on the Si-preimplanted sample at 650 °C, 300 s.

## Topic 7: Experimental design, controls and replication

**What the paper does.** Two process routes, four anneals each, one unimplanted wafer per anneal (p. 4, p. 13).

**What standard practice requires.** For a causal statement about one variable: a single variable changed, controls for the co-varying treatment (a Si-only implanted wafer), a third condition, and replicates (P-6, P-8, P-20).

**Assessment.** Gap. The comparison is clean in that all else is stated to be equal (same Bi implant, wafers, anneals, contacts). But the route difference is the presence of a 10^16 cm^-2 Si implant, whose effect on depth, damage and interstitials cannot be separated, and no sample is replicated. The temperature series, with four points per route, gives the trend for each route and shows the convergence at 850–950 °C.

**Claims affected.** F-01, F-02, F-03, D-04.

**What would close it.** Si-only control, several Si energies, replicate wafers.

## Topic 8: Consistency between techniques

**What the paper does.** Compares Hall (active), RBS (substitutional, redistributed), SIMS (as-implanted profile), XPS (chemical state) and PL.

**Assessment.** Partly sound, partly a gap. The paper commendably states that the substitutional fraction and the Hall yield use different reference populations (p. 9). Numerically: substitutional 7.1 ± 0.5 against Hall 6.0 (Bi-only) and 9.0 (Si-preimplanted) × 10^13 cm^-2 at 650 °C; the SIMS retained dose of 9.7 × 10^13 for Bi-only; XPS amounts flat and below SIMS. The main region holds about 7.8–8.0 × 10^13 (from the fractions) and the remaining roughly 2 × 10^13 is unlocated. The Hall excess over substitutional Bi in three cells (C-04) is not discussed as such.

**Claims affected.** C-04, C-06, E-02, F-02, F-03.

**What would close it.** One table of total, substitutional, active and surface Bi per route and temperature, with uncertainties.

## Topic 9: Availability

**What the paper does.** Methods are described at instrument level; no data or code statement; raw spectra are not provided (P-1, P-2).

**Assessment.** Gap. The extraction of areal densities from RBS and the Hall calculation (given in SI S1) are the two analyses a reader would need; only the Hall one is specified.

**Claims affected.** A-01, C-01, C-06.

**What would close it.** Raw RBS spectra and fit files and a data statement.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs (no statement) | Topic 9 |
| P-2 | Analysis repeatable | departs (RBS analysis not described; Hall described) | Topics 2, 9; A-01, C-01 |
| P-3 | Uncertainty on headline numbers | departs (47 nm, yields, 91/89 % without derivation) | A-01, B-01, C-06 |
| P-4 | Uncertainty carried into derived values | departs | B-01, C-06; Topic 8 |
| P-5 | Calibration described | departs (RBS, SIMS calibration not stated; XPS and PL calibration stated) | Topics 2, 4 |
| P-6 | Control where the effect is absent | departs (unimplanted reference only; no Si-only control) | C-04, F-02; Topic 7 |
| P-7 | Randomisation or blinding | not enough detail to tell | Topic 7 |
| P-8 | Alternatives tested | departs | D-02, D-04, F-01, F-02 |
| P-9 | Processing steps described | departs (RBS fit, PL fit details brief) | A-03, D-05; Topic 2 |
| P-10 | Raw next to processed | complies in part (spectra shown; no raw files) | Topics 2, 9 |
| P-11 | Robustness of weak features to processing | departs | D-01, D-02 |
| P-12 | Evidence matches tier-3 claims | departs | F-01, F-02, F-03 |
| P-13 | Independent lines of evidence | departs for the mechanism; complies for the yield difference (Hall and RBS together) | F-01, D-04 |
| P-14 | Conclusions match results | departs (abstract and conclusion stronger than Fig. 4) | F-01, F-03, D-06 |
| P-15 | Values beyond limits or previous work | departs (Hall above substitutional count; 90 % against the cited 64 %) | C-04, B-06 |
| P-16 | Same samples and values everywhere | complies (values agree between abstract, text, tables and SI) | Phase 0 |
| P-17 | Numbers recomputable | complies for Table S1 and the SI example; S1a does not follow its text | Topic 1 |
| P-18 | Figures show what the text says | complies in part (Fig. 4a–c: windows and panels differ; unlabeled blue curve in 4b; Fig. 2 legend typo "random rot") | A-01, D-05 |
| P-19 | Separate measurements, separate data | complies (no duplicate traces seen) | Phase 0 |
| P-20 | Number of independent samples | departs (one per condition, not stated) | Topic 7 |
| P-21 | Effect sizes with uncertainties | departs (activation without error origin; 91 vs 89 %) | C-06, C-07 |
| P-22 | Analysis choices disclosed | departs (which spectra are shown) | D-06 |
| P-23 | Scatter fits the measurement | not enough detail to tell | B-02, C-03 |
| P-24 | Hall consistent with R_s and μ; mixed conduction; sign | departs | C-04, F-02; Topic 1 |
| P-25 | Carriers vs independent Bi count | departs (carriers exceed substitutional Bi in three cells) | C-04 |
| P-26 | Normalised to retained dose | departs (nominal dose; one retained dose) | A-02, B-04; Topic 4 |
| P-27 | Substrate type, isolation, replication | departs | B-01; Topic 1 |
| P-28 | Substitutional fraction defined | departs | C-01, C-06 |
| P-29 | Weak feature area, mass identity, control | departs | D-01, D-02 |
| P-30 | Depth conversion and interface criterion | departs | A-01, D-01 |
| P-31 | Total Bi tracked against temperature | departs | C-06, D-05, D-06 |
| P-32 | XPS amount above detection limit and consistent with SIMS | departs | E-01, E-02 |
| P-33 | PL assignment, reference, regime | departs | E-03, E-04 |

## Effect on verdicts

No verdict changed.
