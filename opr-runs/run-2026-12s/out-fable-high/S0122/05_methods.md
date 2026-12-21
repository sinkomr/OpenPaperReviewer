# Phase 5: Methods deep-dive

Eight topics. Each says what is sound as well as what is missing. Checklist items are those of `01_checklist_and_references.md`.

## Topic 1: Growth and identity of the material

**What the paper does.** A Te-poor charge (Te/Ti = 1.47 by the stated masses) is sealed in an ampoule with 0.5-5 Torr of nitrogen and cycled to 900-1000 C three to five times (Sec. II). Identity is argued from four (00n) XRD reflections and one SAED pattern (Sec. IV.i). The paper is open about the charge not being 1:2 and about other products (nanowhiskers) forming under other conditions.

**What standard practice requires.** A growth pressure that is measured or calculated (P-29, unverified judgement); the composition of the product by a quantified method, with a full set of lattice parameters (P-11, P-27, unverified judgement).

**Assessment.** Gap. The growth description is detailed enough to repeat except for the ampoule diameter, which is what fixes the pressure. The pressure "above 1 atm" is not measured, and the nitrogen fill accounts for 2-21 Torr at 1000 C by the ideal-gas law. No composition is reported although EDS and XPS spectra were recorded, so a Ti-rich layered telluride is not excluded. This matters because the paper attributes the material's behaviour to its growth route and names the product TiTe2 in the title.

**Claims affected.** A-01, A-02, A-09; through them B-16 and E-08.

**What would close it.** The ampoule volume and a pressure estimate; Ti:Te of the as-grown crystal from quantified EDS or XPS.

## Topic 2: X-ray diffraction and lattice parameters

**What the paper does.** One pattern of a plate crystal in air, Cu K-alpha, showing (001) to (004) (Fig. 2); peak angles listed; a, c and the space group quoted (Sec. IV.i).

**What standard practice requires.** Lattice parameters from reflections that determine them, with a zero or displacement correction and an uncertainty (P-28, unverified judgement; P-3, P-4).

**Assessment.** Sound for what it shows, with a gap in what is quoted. The pattern is clean and the listed angles agree with the figure within 0.1 degree. It establishes a c-oriented layered crystal. It cannot give a or the space group, and the quoted c = 6.415 A does not follow from the listed angles: order by order they give 6.28 to 6.45 A, and with one fitted offset of 0.48 degrees they give 6.50 A, which is the literature value of [5] (6.495 A, C-001). The discrepancy is a matter of analysis, not of data quality, and no conclusion depends on the second decimal of c.

**Claims affected.** A-05, A-06, A-07.

**What would close it.** A refinement of c with an offset term; an in-plane reflection for a.

## Topic 3: TEM imaging and electron diffraction

**What the paper does.** A particle from an ethanol dispersion on a Cu grid is examined at 190 kV; SAED patterns at three stages (Fig. 3), bright-field and HR-TEM images before and after (Fig. 4). The paper states plainly that TEM "is not a surface sensitive technique".

**What standard practice requires.** Indexed patterns against a calibrated camera constant, with zone axis, tilt and selected area held or recorded through a series (P-25, unverified judgement); electron dose or dose rate (P-26; reference [36], which the paper cites, reports both, C-004); magnification calibration for fringe spacings (P-5).

**Assessment.** Gap. That the particle changes under the beam is well shown by three independent kinds of data (diffraction, image, EDS). Everything beyond that rests on patterns that are not indexed. Measured in this review: Fig. 3(a) is one hexagonal net whose spacing, with the printed scale bar, is 0.090 per angstrom, 3.4 times smaller than the first reflections of the quoted cell (0.306 per angstrom); Fig. 3(b) is an oblique net whose vector ratio (1.13-1.15) and angles (63, 64, 52 degrees) are those of the undistorted cell viewed along a <011> direction (1.12; 63.5, 63.5, 52.9 degrees). Panels (b) and (c) have no scale bars and each panel has a different colour map. Fringe spacings in Fig. 4 are labelled but not assigned to planes, and the 0.35 nm "inter-layer separation" is half the layer period given by XRD. No dose is stated, so "1-2 min" cannot be transferred to another instrument.

**Claims affected.** A-08, B-03, B-04, B-06, B-07, B-09, E-01, E-03.

**What would close it.** Camera constant, indices and tilt for each pattern; dose rate; fringe assignments; a second particle.

## Topic 4: Energy-dispersive spectroscopy

**What the paper does.** Two spectra, before and after long exposure, overlaid in arbitrary units (Fig. 5); Cu assigned to the grid and Si to detector fluorescence; the limit on light elements is stated.

**What standard practice requires.** Stated acquisition conditions or normalisation, correct line assignment and a quantified composition (P-27, unverified judgement; P-8).

**Assessment.** Gap. The spectra are informative and the qualitative trend the paper states (Ti and Te down, O up) is there. But the after-exposure spectrum gains most at 0.25 keV and at the Si line, and the Si peak grows while every higher-energy line falls, which a detector artefact cannot do; the after-exposure oxygen may therefore sit in contamination. The label "Cu" on the 0.25 keV peak appears misplaced (flagged for an expert: the line energies could not be opened in a reference table in this run). The initial spectrum could have given the Ti:Te ratio that Topic 1 lacks.

**Claims affected.** B-02, B-10, B-11, B-12, B-05, A-09.

**What would close it.** Spectra with counts and live time from the same area; a spectrum of the bare support; quantified atomic fractions.

## Topic 5: X-ray photoelectron spectroscopy

**What the paper does.** Survey and core-level spectra of a tape-mounted crystal after a few minutes and after more than ten minutes in air; a stated Mg K-alpha source; component fits of C 1s, O 1s, Ti 2p and Te 3d (Figs. 6-8). The paper states that its "initial" surface had already seen air and already shows oxide.

**What standard practice requires.** One photon energy for spectra that are compared, with Auger lines identified by their shift between anodes (P-23; the anode energies are 1253.6 and 1486.6 eV, C-015); a referenced energy scale and constrained fits (P-24, unverified judgement); quantification from areas and sensitivity factors.

**Assessment.** Sound at its core, with gaps around it. The central result is robust: the Ti 2p and Te 3d spectra show telluride-like and oxidised components at sensible positions, the main doublet splittings recompute to 6.07 and 10.39 eV, the before/after change in Ti 2p is far above the noise, and the Ti-against-Te comparison is made at similar electron kinetic energy, so at similar depth. Gaps: (1) the two surveys were not taken with the same photon energy; the Auger triplet sits 233 eV higher in the "before" survey while all core lines coincide, so the "new peaks" are not an effect of exposure, and Sec. III is incomplete about the source. (2) The C 1s and O 1s maxima lie near 288 and 536-537.5 eV, which indicates a charging insulator, most simply the tape, in the analysed area, so the O 1s spectrum mixes sample and mount. (3) No charge reference, pass energy or fit constraints are given, and the weak-component splittings are not held fixed. (4) The stated 0.02 eV resolution is not a resolution. (5) No atomic ratios are derived. None of these undoes the oxidation result; (1) and (2) undo the interpretations built on the Auger lines and on the high-energy O 1s components.

**Claims affected.** C-01 to C-12; E-01, E-02, E-08.

**What would close it.** The anode used for each spectrum; a tape-free conductive mount; fit parameters; Ti:Te and oxide fractions from peak areas; a surface cleaved in vacuum as the true starting point.

## Topic 6: STM and tunnelling spectroscopy

**What the paper does.** Cleaves in the STM chamber, measures, exposes the sample to air in the load lock, and measures again; reports two roughness values and shows one I-V curve for each state over +/-25 mV (Fig. 9); states 298 K and a set point of 1.1 V and 1 nA "unless mentioned otherwise". In-situ cleaving followed by controlled exposure is a good design for the question asked.

**What standard practice requires.** A claimed gap larger than the thermal resolution of 3.5 kB T (P-21, C-014); dI/dV spectra, set points, numbers of curves and locations, and a tip check (P-22, unverified judgement); the images behind any topographic statement (P-9).

**Assessment.** Gap, and the one that matters most. At 298 K, 3.5 kB T is 90 meV; the quoted gap is 8.22 meV. A density-of-states gap of that size cannot be resolved, or even exist as a transport gap, at that temperature, so the plateau in Fig. 9(b) has another origin, and the paper offers no test of what it is. The quoted value also does not match the plateau width in the figure (13-15 mV) and comes with no extraction method. The two curves were taken at different set points (curve (b) reaches 1 nA at 22-24 mV), which the text does not mention. No topography image is shown, so neither roughness value can be assessed, and a 27 nm RMS roughness is not that of a cleaved terrace. What stands is the observation that the I-V curve changes from linear to strongly non-linear after exposure.

**Claims affected.** D-01 to D-08; E-02, E-06, E-07.

**What would close it.** Images with scan sizes; dI/dV over a volt-scale range at many points; the set point of each curve; confirmation of the temperature; a tip check on a clean metal.

## Topic 7: Controls, replication and statistics

**What the paper does.** Each result is shown once: one XRD pattern, one particle in TEM, one before/after XPS pair, one I-V curve per state. Sec. III says the STM cycle "was repeated several times".

**What standard practice requires.** A comparison in which the effect should be absent (P-6); the number of independent samples (P-18); disclosure of how representative data were chosen (P-19).

**Assessment.** Gap. The paper's framing is comparative (this material against conventional TiTe2; ethanol against no ethanol; exposed against fresh) but only the last comparison has data on both sides, and its "fresh" side in XPS had already seen air. No conventionally grown TiTe2 was measured, and no cited source was found to establish that it is inert in air: reference [24], by its abstract, does not study TiTe2 (C-005), and other ditellurides are reported to oxidise within an hour (C-016). Sample numbers are not given anywhere. Scatter in the data shown is unremarkable (P-20): the XPS noise is visible and plausible, and the I-V curves are smooth with small ripples.

**Claims affected.** B-05, B-16, E-08, and every claim resting on a single measurement.

**What would close it.** A conventional TiTe2 control through the same XPS and STM sequence; a dry-prepared TEM sample; the number of crystals and repeats.

## Topic 8: Availability of data and analysis detail

**What the paper does.** No data or code statement; no supplementary material.

**What standard practice requires.** Data for the main results in a repository, or a reason why not (P-1); enough analysis detail to repeat (P-2).

**Assessment.** Gap. Several open questions in this review could be answered at once from the raw files: the SAED camera length and scale, EDS counts, XPS anode and fit parameters, STM images and the full set of I-V curves. The analysis steps are not described for the lattice parameters, the XPS fits, the roughness or the gap.

**Claims affected.** None directly; it limits what a reader can check.

**What would close it.** Depositing the raw diffraction, EDS, XPS and STM files and stating the fit and extraction procedures.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8 |
| P-2 | Analysis repeatable | departs | Topic 8; A-06, D-05 |
| P-3 | Uncertainties stated | departs | A-06, B-03, D-01, D-05; Topics 2, 6 |
| P-4 | Uncertainties propagated | departs | A-06; Topic 2 |
| P-5 | Calibration described | departs | A-08, B-03, C-01; Topics 3, 5 |
| P-6 | Control comparison | departs | B-05, B-16, E-08; Topic 7 |
| P-7 | Alternatives tested | departs | B-05, B-06, D-04, E-01; Topics 3, 6 |
| P-8 | Processing steps described | departs | B-10; Topics 4, 5 |
| P-9 | Unprocessed data shown | departs | D-01, D-02, D-07; Topic 6 |
| P-10 | Robust to processing | not enough detail to tell | C-05, C-06; Topic 5 |
| P-11 | Independent lines of evidence | departs for A-09, B-07, D-04, E-01; complies for surface oxidation (XPS plus changed I-V) | A-09, B-07, D-02, D-04; Topics 1, 6 |
| P-12 | Conclusions match results | departs | A-01, B-07, D-02, D-04, E-01, E-08 |
| P-13 | Values beyond limits | departs | D-05 (8.22 meV at 298 K), C-01, D-01; Topic 6 |
| P-14 | Same samples and values throughout | departs | B-03 (0.35 nm against c), A-03 (glass and quartz); Topic 3 |
| P-15 | Numbers recomputable | complies for Ti:Te and doublet splittings; departs for c and the ampoule pressure | A-02, A-03, A-06, C-08, C-10 |
| P-16 | Figures show what text says | departs | A-08, B-06, B-12, C-02; Topics 3, 4, 5 |
| P-17 | Separate panels, separate data | complies | Figs. 3, 8 and 9 show visibly different data in each panel; Topic 7 |
| P-18 | Sample numbers stated | departs | Topic 7 |
| P-19 | Choice of representative data | departs | D-03, B-07; Topic 7 |
| P-20 | Scatter fits the measurement | complies | Topic 7 |
| P-21 | Gap against thermal resolution | departs | D-04, D-05; Topic 6 |
| P-22 | STS reporting | departs | D-03, D-05, D-06; Topic 6 |
| P-23 | One photon energy; Auger identified | departs | C-02, C-07; Topic 5 |
| P-24 | XPS energy reference and fit constraints | not enough detail to tell | C-05, C-06, C-10; Topic 5 |
| P-25 | SAED indexed; phase against orientation | departs | A-08, B-06, B-09, E-03; Topic 3 |
| P-26 | Electron dose and damage channels | departs | B-01, B-05; Topic 3 |
| P-27 | EDS assignment and quantification | departs | B-10, B-12, A-09, C-04; Topic 4 |
| P-28 | XRD determines what is quoted | departs | A-06; Topic 2 |
| P-29 | Growth pressure measured or calculated | departs | A-01, A-02; Topic 1 |

## Effect on verdicts

No verdict changed.
