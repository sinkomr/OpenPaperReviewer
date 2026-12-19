# Review of "Grain-Size Dependence of Thermal and Electrical Properties in (Cr,Mo,Ta,V,W)C1-δ High-Entropy Carbide Ceramics"

| | |
|---|---|
| Paper | arXiv:2610.20864, version v1 (14 Oct 2026); the arXiv listing gives a journal reference, J. Am. Ceram. Soc. 109(10), e71312 (2026), which was not reviewed |
| Notices on the paper | none found (arXiv abstract page and the Crossref record of the journal DOI checked on 2026-12-18; no correction, expression of concern or retraction) |
| Review | standard; 2026-12-18 to 2026-12-19 |
| Concerns given | none (standard review; the run was automated and the intake question was not asked) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high (phases 0-6). Phase 7 ran in a separate sub-agent on Claude Sonnet 5.5 (claude-sonnet-5-5); effort: none exposed (its context did not show a setting) |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper sinters one (Cr,Mo,Ta,V,W)C1-δ composition by SPS at five temperatures (1750-1950 °C), obtains mean grain sizes of 9.3 to 28.8 µm, measures laser-flash diffusivity (room temperature to about 200 °C) and room-temperature Van der Pauw resistivity on one specimen per condition, and reports that thermal conductivity (about 7 W/m K), resistivity (152-177 µΩ cm) and the Wiedemann-Franz electron share of heat conduction (58-68%) show no resolvable dependence on grain size. It concludes that intrinsic disorder and defect chemistry may exert stronger influences. The measurements are plausible, the numbers recompute and the main null observation is stated with appropriate hedging: no change larger than a few per cent was resolved over a factor-three range of grain size, and the free-electron mean free path (0.2-0.6 nm) is orders of magnitude below the grain size. No Critical or Major finding stands after Phase 7. The most important reasons for caution, both rated Minor because the paper restricts its conclusions to this series and words the mechanism as a hypothesis, are that (i) the series is not a one-variable series (the lattice parameter rises 0.09% with sintering temperature and the group's own earlier paper on these specimens reports falling Ta partitioning and a tendency to lower Cr at higher temperature, whereas this paper cites that work for "homogeneous for all densification temperatures", which holds only at the scale of the EDS maps), and (ii) the null result, which is the expected outcome for micrometre-scale grains with these mean free paths, cannot by itself identify what does control transport, so the mechanism language ("intrinsic disorder/defect scattering ... dominated") is a hypothesis that no measurement in the paper tests.

**In plain language.** The authors made five versions of the same ceramic whose crystals grow bigger as the furnace gets hotter, and measured how well each one conducts heat and electricity. Within the measurement scatter, bigger crystals made no clear difference. That is what one would expect, because heat and charge carriers in this material travel only a fraction of a nanometre before scattering, far less than the crystal size. The paper then suggests that atomic-scale disorder is what controls the properties, but it did not measure or vary disorder, and the five specimens differ in other ways too.

## 2. What the paper establishes

- A-01, A-02, A-03, A-04: five dense (open porosity 0.11-1.42%), single-phase rock-salt specimens with mean 2D Feret grain sizes of 9.3, 13.3, 18.7, 21.5 and 28.8 µm exist, with grain size rising about linearly with sintering temperature (R² = 0.98 from Table 1, my recomputation). Density (10.46-10.66 g/cm³) and phase are constant within uncertainty, so porosity is unlikely to drive any trend. Using a single Cp for all specimens and repeated flashes on one specimen as technical replicates rather than independent observations are sound choices (Topics 3 and 4).
- B-03, B-05, B-07, E-01, E-02: diffusivity (0.0246-0.0255 cm²/s near 22 °C, 0.028-0.029 near 195 °C) and thermal conductivity are the same within a few per cent across specimens and show no monotonic dependence on grain size; resistivity is non-monotonic (Spearman ρ ≈ 0.1; C-01). The statistics reported in Table S1 are correctly computed and honestly labelled exploratory.
- B-01, C-03, D-01, D-02, D-04 (as the hedged possibility it is written), D-06, E-05: the Wiedemann-Franz arithmetic reproduces (κe = 4.1-4.8 W/m K), the Drude mean free path is 0.18-0.61 nm for 1-5 electrons per formula unit (a few nanometres at most for lower carrier density), grain-boundary electron scattering is therefore expected to be negligible at 9-29 µm, and the authors correctly limit the conclusion to the range and temperatures studied.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

None. Two findings first rated Major (A-05 and D-05) were lowered to Minor in Phase 7 after the defence pass (`07_verification.md`, section 5): the paper itself restricts its conclusion to "this ... specimen series" (p. 21), says that defect chemistry "cannot be independently separated from the influence of grain size" (p. 20) and words the mechanism as a hypothesis ("may", "suggest", "hypothesis", pp. 16-17, 21-22). They are kept at the head of section 4 in full, because they bear most on how far the conclusions reach.

## 4. Minor and cosmetic points

- **A-05 (Partially Supported, Minor): the series is not a grain-size-only series, and the citation of Ref. [9] is stronger than the source.** The paper writes (p. 13) "Our previous study confirmed that the elemental distributions were homogeneous for all densification temperatures [9]" and "The elemental distributions also remained qualitatively similar for all sintering temperatures". Ref. [9] (read in full, C-001) shows maps that are "nominally uniform" at map scale for the same five specimens, which is the narrower statement the paper itself words ("no obvious large-scale elemental segregation detected at the spatial resolution of the EDS measurements") and which is established. But Ref. [9] also reports "reduced Ta segregation" as temperature rises (Ta-rich and Ta-deficient regions differ by ≈3.3 at% at 1750 °C and ≈1.5 at% at 1950 °C, "a small residual compositional inhomogeneity remained, most evidently in Ta"), tendencies to lower Cr at higher temperature, a lattice-parameter rise (4.2767 to 4.2806 Å, which is Table 1 of this paper; 0.09%) and unmeasured carbon and oxygen. This paper shows no composition, carbon, oxygen or Ta data of its own, and its text never mentions the lattice-parameter trend; the caveat on p. 20 lists carbon, oxygen and WC but not Ta partitioning or Cr. A null result in a series where composition changes along with grain size can hide offsetting effects, so the attribution of the properties to "grain size and intrinsic disorder" is not isolated; the paper's own statement that no dependence on "sintering temperature" was found (p. 21) stands. What would resolve it: per-specimen metal ratios (Ta partition, Cr), carbon and oxygen analysis, and a statement of the lattice-parameter trend.
- **D-05 (Partially Supported, Minor; D-04 is Supported as hedged): the mechanism ("intrinsic disorder and defect chemistry") is not tested, and the null result cannot discriminate it.** The abstract says the results lead "to the conclusion that intrinsic disorder and defect chemistry may exert stronger influences" (a hedge, which the evidence supports: the grain-size effect is below a few per cent, while specimen-to-specimen resistivity differs by 16% and Ref. [10] shows excess carbon changing ρ by 14%); the Conclusions (p. 21) say the results "support the hypothesis that intrinsic disorder/defect scattering and electron heat transport dominated". Shown: no resolved grain-size dependence; mean free paths far below grain size; resistivity of 152-177 µΩ cm, about twice that of another HEC (80.9 µΩ cm, C-012, different composition), which does show strong scattering within the grains. Not shown: any measurement or variation of disorder or defect content, ρ(T) or κ(T) that would separate residual from phonon scattering, or a positive control with sub-micrometre grains. My estimate (not in the paper; boundary resistance 10⁻⁹-10⁻⁸ m² K/W assumed, not taken from Swartz and Pohl, C-010, whose abstract was read) puts the expected grain-boundary effect between 9.3 and 28.8 µm below 1% of κ, smaller than the one-specimen scatter (±3%): a null is expected for any bulk mechanism. The narrower statement that stands is that grain boundaries do not limit electron transport and that strong scattering occurs within the grains. What would resolve it: specimens that differ in carbon or oxygen content at fixed grain size, with ρ(T) and κ(T).
- A-06 (Contradicted, Minor): the S1950 diffusivity curve (Fig. 4; eight temperatures) coincides with that of the 1950 °C specimen of Ref. [10] (its Fig. 4a) to better than 0.1% in diffusivity at every temperature (C-002), whereas p. 12 says S1950 was "from a separate powder-processing and SPS batch". The resistivity differs by about 34% (160.7 against ≈120 µΩ cm). Which specimen and run each S1950 value comes from needs stating. Fig. 4/5 also show S1950's lowest point at about 38 °C, not at room temperature.
- B-02, B-04, C-02: the Neumann-Kopp Cp has no stated uncertainty and the measured Cp scatters ±15-20% (DSC and LFA on one specimen differ by up to a factor 1.4; Fig. S1). Absolute κ, κph and the 58-68% inherit this (with Cp 12% higher the share is 52-61%). The abstract's 6.8-7.1 W/m K excludes S1950 (7.25 at about 38 °C, Fig. 6b); S1850's plotted κ is 2.4% below its recomputed value.
- B-06: the κ differences are attributed to density, which varies ±1% while κ varies ±3% and S1850 (lowest κ) has a mid-range density.
- C-04: the resistivity differences are attributed to defects without any defect measurement.
- D-03: no estimate of phonon mean free paths (a gray estimate of mine gives 0.4-0.7 nm, agreeing).
- E-03: n = 5 tests cannot support a null; all six slopes and Spearman coefficients in Table S1 are negative, an unexplained sign opposite to a grain-boundary effect; no multiplicity or slope interval.
- E-04: "establishes baseline grain size-property relationships" overstates a null in one narrow range.
- Cosmetic: "R²=1" for a three-point quadratic fit; "Vacancy" capitalised (p. 5); electron mean free path described as "sub-nanometer", "a few nanometers", "several orders of magnitude" and "more than two orders of magnitude" in different places; electron share "58-68%" (abstract) against "60 to 70%" (Conclusions); the abstract's "9.3 ± 4.9" is a standard deviation of a distribution, not an uncertainty of the mean; no data or code availability statement.

## 5. Concerns raised at intake

None: standard review; the run was automated and the question could not be asked.

## 6. References

Read in full: Ref. [9] (Supports in part: the narrower statement of no large-scale segregation is supported, "homogeneous for all densification temperatures" is not) and the arXiv preprint of Ref. [10] (Supports that properties were reported; its Fig. 4a is inconsistent with a separate-batch S1950). Abstract only: Ref. [26] (thin films, not bulk; the comparison for the mean free path could not be checked), Ref. [16] (supports in part), Ref. [13] and Ref. [12] (context for the electron share and resistivity). Abstract only also: Ref. [15] (insulators, predictive model; supports in part). Record only: the JANAF tables [25] (not opened; unverified) and Refs. [17], [18] (bibliographic records only; they are background in the paper). All 24 reference records with identifiers match the paper's reference list.

## 7. Methods

Sound: single recipe, one Cp for all specimens, flashes treated as technical replicates, Archimedes density with propagated uncertainty, XRD with internal standard, resistivity at several currents and configurations, the Wiedemann-Franz arithmetic and the Drude estimate. Gaps: composition and defect content per specimen, thickness and uncertainty budgets for diffusivity and resistivity, one specimen per condition with no effect bound, the Cp uncertainty and the unexplained resistivity error bars (Topics 1-8 in `05_methods.md`).

## 8. What would settle the open questions

Smallest set that resolves the two most consequential Minor findings (A-05, D-05), most decisive first:
1. Per-specimen EDS metal ratios (including Ta partitioning), carbon and oxygen analysis, and a plot of ρ and κ against these as well as grain size (A-05, D-05).
2. Replicate specimens (or a second batch) at one or two sintering temperatures to give a between-specimen SD and a bound on the grain-size slope (D-05; also B-05, E-03).
3. A sub-micrometre-grain specimen as a positive control for boundary effects, and ρ(T) and κ(T) to separate residual from phonon scattering (D-05).
4. An uncertainty on the Neumann-Kopp Cp, carried into κ and the 58-68%; the S1950 room-temperature measurement; the provenance of the S1950 data (A-06).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: dense single-phase series of 9.3-28.8 µm grain size | established |
| B-05: no systematic dependence of κ on grain size | established (at a resolution of a few per cent, one specimen per condition) |
| C-01: ρ of 152-177 µΩ cm with no grain-size dependence | established |
| D-02: mean free path ≪ grain size, so boundary scattering of electrons is not expected to dominate | established |
| D-04: intrinsic disorder and defect chemistry "may exert stronger influences" | established as hedged (boundaries are not limiting; excess carbon changes ρ more than grain size does [10]); the stronger statement that disorder "dominated" (D-05) is untested |
| E-02: coarsening gave no clearly resolvable change | established (hedged as written) |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Dense single-phase series, 9.3-28.8 µm | 1 | Supported | none | High |
| A-02 | Grain size about linear in T | 1 | Supported | none | High |
| A-03 | Grain-size measurement procedure | 1 | Supported | none | Medium |
| A-04 | Density and phase constant; porosity not the driver | 1 | Supported | none | Medium |
| A-05 | Elemental distributions homogeneous at all temperatures [9] | 2 | Partially Supported | Minor | Medium |
| A-06 | S1950 from a separate batch than Ref. [10]'s specimen | 1 | Contradicted | Minor | Medium |
| B-01 | Cp measured and estimated; estimate used | 1 | Supported | none | High |
| B-02 | Measured Cp an independent check on Neumann-Kopp | 2 | Partially Supported | Minor | High |
| B-03 | D about 0.025 to 0.029 cm²/s | 1 | Supported | none | High |
| B-04 | κ 6.8-7.1 W/m K at room temperature | 1 | Partially Supported | Minor | Medium |
| B-05 | No systematic κ dependence on grain size | 2 | Supported | none | Medium |
| B-06 | κ differences due to bulk density | 1 | Unsupported | Minor | Medium |
| B-07 | Data do not demonstrate a robust D dependence | 1 | Supported | none | Medium |
| C-01 | ρ 151.9-177.0 µΩ cm, no grain-size dependence | 2 | Supported | none | Medium |
| C-02 | Electron share 58-68% | 2 | Partially Supported | Minor | Medium |
| C-03 | Neither κe nor κph depends on grain size | 2 | Supported | none | Medium |
| C-04 | Differences reflect defect state, not grain size | 2 | Partially Supported | Minor | Medium |
| D-01 | Electron mean free path 0.2-0.6 nm | 1 | Supported | none | High |
| D-02 | Boundary electron scattering not expected to dominate | 2 | Supported | none | High |
| D-03 | Phonon mean free paths limited by disorder | 2 | Unsupported | Minor | Medium |
| D-04 | Disorder and defect chemistry "may exert stronger influences" | 2 | Supported | none | Medium |
| D-05 | Results support disorder/defect scattering and electrons dominating | 2 | Partially Supported | Minor | Medium |
| D-06 | Smaller grains reduce κ via boundary scattering [15,16] | 1 | Supported | none | Medium |
| E-01 | Regression and Spearman results as reported | 1 | Supported | none | High |
| E-02 | Coarsening gave no clearly resolvable changes | 2 | Supported | none | Medium |
| E-03 | Null "supported by statistical analysis" | 1 | Partially Supported | Minor | Medium |
| E-04 | "Establishes baseline grain size-property relationships" | 2 | Partially Supported | Minor | Medium |
| E-05 | Result confined to the investigated range | 1 | Supported | none | High |

Counts: 17 Supported, 8 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate. Severities: 0 Critical, 0 Major, 11 Minor, 17 none.

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Sarikhani et al., Grain Growth Kinetics in (Cr,Mo,Ta,V,W)C High Entropy Carbide Ceramics, arXiv:2604.08961 (2026) (paper's Ref. [9]) | full_text | confirmed |
| C-002 | Sarikhani et al., Thermal and Electrical Properties of (Cr,Mo,Ta,V,W)C High-Entropy Carbide Ceramics, J. Eur. Ceram. Soc. 46, 118347 (2026) (Ref. [10]; arXiv:2510.13130 preprint read) | full_text | confirmed |
| C-003 | Rost et al., Acta Materialia 196, 231 (2020) (Ref. [26]) | abstract | confirmed |
| C-004 | Schrade et al., Sci. Rep. 7, 13760 (2017) (Ref. [16]) | abstract | confirmed |
| C-005 | Gheribi and Chartrand, J. Am. Ceram. Soc. 98, 888 (2015) (Ref. [15]) | abstract | confirmed |
| C-006 | Brune et al., J. Am. Ceram. Soc. 107, 5893 (2024) (Ref. [13]) | abstract | confirmed |
| C-007 | Parker et al., J. Appl. Phys. 32, 1679 (1961) | abstract | confirmed |
| C-008 | Kim et al., APL Materials 3, 041506 (2015) | abstract | confirmed |
| C-009 | Gunnarsson, Calandra and Han, Rev. Mod. Phys. 75, 1085 (2003) | abstract | confirmed |
| C-010 | Swartz and Pohl, Rev. Mod. Phys. 61, 605 (1989) | abstract | confirmed |
| C-011 | Chase, NIST-JANAF Thermochemical Tables, 4th ed. (1998) (Ref. [25]) | none | unverified |
| C-012 | Schwind et al., J. Am. Ceram. Soc. 105, 4426 (2022) (Ref. [12]) | abstract | confirmed |
| C-013 | Slack, J. Phys. Chem. Solids 34, 321 (1973) (Ref. [17]) | metadata | unverified |
| C-014 | AlShaikhi and Srivastava, J. Appl. Phys. 103, 083554 (2008) (Ref. [18]) | metadata | unverified |
| C-015 | Corrigendum to Vecchio et al., Acta Materialia 276, 120117 (Ref. [22]); doi:10.1016/j.actamat.2024.120309 | metadata | unverified |
| C-016 | ASTM E1461, laser-flash standard (cited by the paper) | none | unverified |
| C-017 | ASTM F76, Van der Pauw standard (cited by the paper) | none | unverified |

## Appendix C: Limits of this review

- The journal version (J. Am. Ceram. Soc. 109(10), e71312) was not read; the review is of arXiv v1. The open copy of Ref. [10] is an arXiv preprint that may differ from the journal version; Ref. [26] and [15] were read at abstract level only, and Ref. [25] and the ASTM standards cited by the paper were not opened.
- Values read from figures carry reading uncertainties of ±0.0001 cm²/s (Fig. 4), ±0.05 W/m K (Fig. 5), ±0.1 W/m K and ±1 µΩ cm (Fig. 6), ±5 J/kg K (Fig. S1); the S1950/Ref. [10] comparison used marker centroids on embedded images.
- Phonon mean free paths, the boundary-resistance estimate, Maxwell-Eucken porosity correction and sound speeds are the reviewer's assumptions; they are labelled as such and are not the basis of any verdict.
- No data, raw flash data or EDS data for this paper's specimens were available.
- Web access was available; sources marked unverified were not opened beyond their bibliographic record. Ref. [9] was read as arXiv v2 (31 August 2026), the version available before the paper under review.
