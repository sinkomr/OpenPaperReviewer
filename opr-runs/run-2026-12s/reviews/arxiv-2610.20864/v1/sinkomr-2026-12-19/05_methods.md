# Phase 5: Methods deep-dive

## Topic 1: The specimen series and what varies along it

**What the paper does.** One powder batch recipe (two ~20 g batches), carbothermal reduction, SPS at five temperatures with 10 min dwell (pp. 4-5). Density, phase (XRD) and microstructure are characterised for each specimen (Table 1, Figs. 1-2). Composition, carbon, oxygen and Ta partitioning are not characterised in this paper; Ref. [9] is cited for homogeneity (p. 13).

**What standard practice requires.** A single-variable series reports every other variable that could change with processing, or shows it did not. Here the lattice parameter in Table 1 rises monotonically (0.09%), and Ref. [9] (C-001) reports temperature-dependent Ta partitioning, Cr content and unquantified carbon and oxygen across the same specimens.

**Assessment.** Gap. Grain size is the intended variable but not the only one; the paper's text says the elemental distributions were homogeneous at every temperature, which [9] supports only at the scale of the EDS maps (A-05, Partially Supported, Minor). The statement about density and phase being constant is sound (A-04).

**Claims affected.** A-05, A-04, C-04, D-04, D-05, E-02.

**What would close it.** Per-specimen composition (EDS metal ratio, Ta partition), carbon and oxygen analysis, and mention of the lattice-parameter trend and its likely cause.

## Topic 2: Replication, statistics and what the design can detect

**What the paper does.** One physical specimen per sintering condition; three flashes per temperature on it (p. 9). The authors state the flashes are technical replicates and run linear regression and Spearman tests on five specimen means at six temperatures (Table S1), calling them exploratory.

**What standard practice requires.** Independent specimens as the unit of replication (C-STATISTICS 1); effect sizes with intervals for a null result (C-STATISTICS 2). A null result needs to state what size of effect it excludes.

**Assessment.** Sound in the unit of replication (flashes not treated as independent; stated limits). Gap in the bound: no slope interval or minimum detectable effect is given. From the figures, between-specimen scatter is about ±1.3% (SD) in D and ±3% in κ, so a trend of a few per cent over the series would not be resolved. The estimate in B-05 (my calculation, boundary resistance 10⁻⁹-10⁻⁷ m² K/W assumed, Swartz and Pohl, C-010, abstract only, gives no such values) suggests the expected boundary effect is below 1% except at R ≈ 10⁻⁷ m² K/W, so the null is expected and the experiment cannot discriminate it from a small effect.

**Claims affected.** B-05, E-02, E-03, D-04.

**What would close it.** Replicate specimens at each condition (or the same condition from two batches) to give a between-specimen SD; a sub-µm grain-size specimen as a positive control; slope confidence intervals.

## Topic 3: Laser-flash diffusivity

**What the paper does.** Flashline L-S2, ASTM E1461, ~12 mm squares, graphite coating, 25 °C steps to ≈200 °C, three flashes per point (p. 9). Error bars are the SD of three flashes.

**What standard practice requires.** Thickness measured and reported, pulse-width and heat-loss corrections identified, repeatability and accuracy stated (Parker et al., C-007, for the method; the standard itself not opened).

**Assessment.** Sound in the choice of method, the repeated flashes and the sensible handling of replicates. Gap: specimen thickness, the correction model and absolute accuracy are not given. The "room-temperature" point of S1950 was measured at about 38 °C, not 22 °C (Fig. 4), without comment. S1850 shows no visible points above 172 °C.

**Claims affected.** B-03, B-04, B-05.

**What would close it.** Thickness and correction model in the Methods, accuracy of the instrument, the S1950 room-temperature value.

## Topic 4: Heat capacity

**What the paper does.** Neumann-Kopp Cp from JANAF data for TaC and from elements plus graphite for CrC, MoC, VC and WC rock-salt "monocarbides", three points and a quadratic fit (Fig. 3); DSC and LFA Cp for each specimen in Fig. S1, used as a check only (pp. 8-9, 14).

**What standard practice requires.** An uncertainty on any Cp that enters κ, with the check quantified (C-UNCERTAINTY 2; P-24).

**Assessment.** The decision to use one Cp for all specimens is sensible for a comparison across specimens (the factor cancels in trends). Gap: Neumann-Kopp has no stated uncertainty; Fig. S1 shows measured Cp scatter of 235-345 J/kg K near 50 °C, with DSC and LFA on the same specimen differing by up to a factor 1.4; DSC's mean is 12% above Neumann-Kopp. Absolute κ, κph and the electron fraction depend on this. The R² = 1 of the three-point fit is uninformative.

**Claims affected.** B-02, B-04, C-02.

**What would close it.** A Cp uncertainty (repeat DSC on one specimen with a reference), carried into κ and the 58-68%.

## Topic 5: Electrical resistivity and the Wiedemann-Franz split

**What the paper does.** Van der Pauw (ASTM F76), four edge contacts, three currents, switched configurations; WF with L = 2.44 × 10⁻⁸ W Ω K⁻² (pp. 10, 19). The paper states that defects and boundaries "likely cause deviations from ideal behavior" (p. 10).

**What standard practice requires.** Thickness reported, uncertainty derived; for a split into κe and κph, the Lorenz number's uncertainty (Kim et al., C-008, abstract).

**Assessment.** The use of switched configurations and several currents is good practice. Gaps: thickness not stated; the Fig. 6a error bars are not explained and differ by a factor of 20 between specimens; Ref. [10] (C-002) gives about 120 µΩ cm for a specimen with the same nominal processing as S1950 (160.7 µΩ cm here), a 34% difference that implies either large specimen variability or limited reproducibility of the resistivity measurement. The κe/κtot fraction (58-68%; 88% in [10] for the specimen with the same κ) depends directly on ρ. The WF arithmetic reproduces (C-02).

**Claims affected.** C-01, C-02, C-03, C-04.

**What would close it.** Thickness and the origin of the error bars; a second resistivity measurement on S1950; L from a Seebeck measurement.

## Topic 6: Mean-free-path argument

**What the paper does.** Drude/free-electron l = ħ k_F σ/(n e²) with n assumed at 1-5 electrons per formula unit (p. 18); l = 0.2-0.6 nm; "several orders of magnitude" below grain size; phonon argument stated without estimate (p. 19).

**What standard practice requires.** A stated carrier density or a bound over its range; recognition that near l ≈ a (here 0.43 nm) the semiclassical picture is at its limit (Gunnarsson et al., C-009, abstract).

**Assessment.** Sound: my recomputation gives 0.18-0.61 nm for n = 1-5 and 2.4-2.8 nm for n = 0.1 per formula unit (D-01), so the conclusion holds over the plausible range, and l ≪ d by at least 3 orders of magnitude. The phonon statement is asserted (D-03); a gray estimate of mine gives 0.4-0.7 nm. The text uses different descriptions of the same magnitude ("sub-nanometer", "a few nanometers", "several orders", "more than two orders").

**Claims affected.** D-01, D-02, D-03.

**What would close it.** A phonon mean-free-path estimate; consistent wording.

## Topic 7: Microstructure, phase and density characterisation

**What the paper does.** SEM tracing of 200-500 grains; XRD with internal standard and Rietveld; Archimedes density; open porosity; EDS-based theoretical density with WC correction (pp. 6-7).

**What standard practice requires.** Density and porosity with propagated uncertainty; phase identification with a stated detection limit; grain-size distributions with a stated sampling.

**Assessment.** Sound: all quantities have propagated uncertainties and the use of an internal standard for lattice parameters is good practice; the authors acknowledge that relative densities above 100% reflect the ±2-3% uncertainty of the EDS-based theoretical density. Gaps: the number of SEM fields, grains cut by field edges and any 2D-to-3D correction are not stated; EDS data of this paper are not shown; the XRD detection limit is not quantified (WC from milling is below it).

**Claims affected.** A-01, A-02, A-03, A-04.

**What would close it.** Number of fields, correction, XRD detection limit.

## Topic 8: Availability and provenance of data

**What the paper does.** No data or code availability statement; the supplementary material (Fig. S1, Table S1) is included; EDS evidence is left to Ref. [9]. S1950 diffusivity coincides with that of a specimen in Ref. [10] (A-06) without being marked as such.

**What standard practice requires.** A data and code availability statement (checklist P-1, P-2); reused data are marked.

**Assessment.** Gap: no data statement; unmarked overlap with earlier data.

**Claims affected.** A-06.

**What would close it.** A data availability statement, individual flash data and a note on which data are reused.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 8 |
| P-2 | Analysis repeatable | not enough detail to tell | Topics 3-5 |
| P-3 | Uncertainties stated | departs | B-04; C-01; Topic 4 |
| P-4 | Uncertainty propagated | departs | B-02; C-02; Topic 4 |
| P-5 | Calibration described | departs | Topics 3, 5 |
| P-6 | Control/positive control for null | departs | B-05; D-04; Topic 2 |
| P-7 | Alternatives tested | departs | A-05; C-04; D-04 |
| P-8 | Processing steps described | complies | A-03; Topic 4 |
| P-9 | Raw data available | departs | A-03; Topic 8 |
| P-10 | Robustness to processing choices | departs | C-02; Topic 4 |
| P-11 | Independent lines of evidence | complies | κ, D, ρ and mean free path agree; D-02 |
| P-12 | Conclusions match results | departs | D-05; E-03; E-04 |
| P-13 | Values beyond limits discussed | departs | C-01; D-01 (mean free path near lattice spacing; 34% difference from [10]) |
| P-14 | Same samples and values everywhere | departs | A-01; B-04; C-02 (58-68% vs 60-70%; 6.8-7.1 vs 7.25) |
| P-15 | Numbers recomputable | complies | B-01; B-04 (S1850 2.4%); C-02; D-01; E-01 |
| P-16 | Figures show what text says | departs | B-03; Fig. 6b S1950 temperature |
| P-17 | Separate measurements, separate data | departs | A-06 (S1950 coincides with [10]) |
| P-18 | Unit of replication | complies | E-01; Topic 2 |
| P-19 | Effect sizes with uncertainties | departs | B-05; E-03 |
| P-20 | Analysis choices disclosed | departs | Table S1 omits the lowest and highest temperature without comment |
| P-21 | Scatter fits the measurement | departs | C-01 (error bars differ by a factor 20; specimen scatter exceeds repeatability) |
| P-22 | Multiplicity | departs | E-01 (six tests, shared specimens) |
| P-23 | Laser-flash practice | not enough detail to tell | Topic 3 |
| P-24 | Cp validated with uncertainty | departs | B-02; Topic 4 |
| P-25 | Lorenz number justified | departs | C-02 (assumption stated; deviation not bounded) |
| P-26 | Carrier density, Ioffe-Regel | complies | D-01; D-02; D-03 |
| P-27 | Grain-boundary effect size estimated | departs | B-05; D-04 |

## Effect on verdicts

No verdict changed.
