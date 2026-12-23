# Review of "Electrolyte Dependent Structure Transport Relationships in Electrodeposited Prussian Blue Analogue Thin Films"

| | |
|---|---|
| Paper | arXiv:2609.26008v1 |
| Notices on the paper | none found (arXiv abstract page) |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.356 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper deposits Fe, Co and Ni hexacyanoferrate films from KCl, NaCl, NH4Cl and LiCl, and concludes that the electrolyte controls structural disorder and, through it, ion transport. The films do differ with electrolyte, most clearly for NaCl (split or weak diffraction, broad CN bands, more oxygen, cracking). The transport part does not stand. Scan-rate and impedance measurements were made only on KCl films, so the electrolyte never varies in them; the only variable there is the metal. In addition, the plotted data disagree with the numbers that carry the correlation: the NiHCF voltammograms give a b-value near 0.86, not 0.29, and the tabulated circuit parameters cannot reproduce the plotted CoHCF and NiHCF spectra. The KCl micrographs and composition table, and apparently the KCl diffraction patterns, also appear in an earlier paper [41] that states a different deposition charge; this is not marked. Several entries in the reference list do not match existing works.

**In plain language.** Changing the dissolved salt while growing these films changes what the films look like. The paper does not show that this changes how fast ions move through them, because that was never measured across salts. Some of the numbers it uses to link structure with transport do not match its own graphs.

## 2. What the paper establishes

- All films show diffraction consistent with cubic PBA frameworks (A-02). NaCl peaks sit at lower angle than KCl ones, by little for FeHCF and NiHCF (A-06, partly).
- NaCl films are cracked in all three compositions (C-02), richest in oxygen with detectable Na (C-08), and strongly broadened in Raman for CoHCF, with a single broad band for NiHCF (B-02, B-04).
- LiCl FeHCF has a slightly smaller cell (A-10). NH4Cl NiHCF shows sharp diffraction with three CN bands (B-06).
- For the three KCl electrochemical films, low-frequency impedance differs by about fifteenfold between FeHCF and NiHCF (E-03); Nyquist shapes and Rs are as described (E-01, E-08).
- [41] reports the K and Fe2+ result the paper attributes to it (G-03).

Deposition potential, concentrations, substrate and Raman acquisition settings were held fixed across samples, and cross-sectional thicknesses are given with spreads.

## 3. Main problems

### 3.1 Critical

#### I-1: The effect of electrolyte on transport was never measured (F-02, F-07, F-08, F-09, F-10)

Section 2.3 and 3.4.1 state that scan-rate and EIS work used only KCl films in KCl, and that electrolyte-specific kinetics are outside the scope. The abstract nevertheless claims that electrolyte-induced disorder correlates with transport, controls defect connectivity and sets an optimum. Fig. 5 compares electrolytes during deposition but gives no dispersion measure. No measurement probes connectivity [C-011], and the three KCl films differ in metal, cracking and probably thickness. KCl is said to give the lowest transport resistance, but no other electrolyte's resistance exists. Resolve by measuring transport on films of one metal from each electrolyte, with measured thickness and replicates.

#### I-2: The NiHCF b-value contradicts its own voltammograms (D-07, D-08)

Fig. 6c anodic peaks are about 0.008, 0.016 and 0.032 mA/cm² at 10, 25 and 50 mV/s, giving b ≈ 0.86. Fig. 7 plots about 0.006, 0.010 and 0.009 mA/cm² and reports 0.29. The stated decreasing Fe–Co–Ni trend therefore does not follow from the voltammograms. Resolve by tabulating the currents used.

#### I-3: The CPE exponent and its correlation with Raman width (E-07, F-03, F-04)

Table 6 parameters do not reproduce Fig. 8 (see I-4): for NiHCF the R‖CPE element can supply at most about 2.3 kΩ of −Z″ against 9.4 kΩ measured. Lowest-frequency angles in Fig. 8a are about 66°, 58° and 67° for Fe, Co and Ni, with no monotonic trend. The correlation has three points, confounded with metal identity, with Raman and EIS on different films, and only one of the two tabulated band widths is monotonic. Resolve with published raw spectra, refits with uncertainties, and paired measurements on many films.

### 3.2 Major

#### I-4: Impedance fits disagree with the plot (E-06, E-09)

The fit lines miss the data by about 20% at high impedance, against a stated error below 10%, and the fitted R behind "almost two orders of magnitude" is not constrained.

#### I-5: Electrochemical film thickness is not established (E-04)

The same 50 mC protocol is stated for micrometre films and ~200 nm films, thickness of the latter is not measured, and thickness of the micrometre films differs by metal.

#### I-6: KCl data shared with an earlier paper that states another charge (A-01)

The KCl micrographs of Fig. 3a–c are those of Fig. 2 of [41], the KCl rows of Table 4 equal its EDS table, and the KCl patterns of Fig. 1a appear to be those of its Fig. 8. [41] states 30 mC [C-001]; this paper states 50 mC, calls the cation the only experimental variable and marks no reuse. KCl is the reference for the cross-electrolyte comparison. Resolve by stating which data are reused and the charge of every film.

#### I-7: Structural statements stronger than the data (A-04, A-09, F-01, F-05, F-06)

NaCl CoHCF diffraction is split into two cell sizes, against the claim of phase purity. Vacancy concentration and microstrain are not measured. Electrolyte-dependent change is real for NaCl; a general ordering of electrolytes is only partly supported.

## 4. Minor and cosmetic points

- The reflection labelled (311) in Fig. 1 is (220), as [41] labels it; (311) is hardly visible and the reference ticks for (200), (220) and (311) are displaced (A-03).
- Table 1 gives no NaCl expansion for NiHCF (9.99→9.98 Å) although its Fig. 1 peaks move to lower angle (A-06).
- NiHCF Z′ at 0.1 Hz reads about 4.0 kΩ in Fig. 8a, not 9.0 kΩ; the more than tenfold rise from FeHCF still holds (E-02).
- "Closer to framework stoichiometry" for NH4Cl films fits the metal ratios of Co and Ni but not the carbon-to-metal ratios (C-10).
- Reference ticks for one PDF card move between panels of Fig. 1.
- CoHCF "broadening" is splitting (A-08); 269 cm⁻¹ is about twice the plotted envelope (B-03).
- KCl NiHCF is cracked (C-01); NiHCF is not generally thinnest (C-06); CoHCF does not vary most (C-07).
- Voltammetry: LiCl separation and NH4Cl polarization statements do not match Fig. 5a (D-03, D-04); no substrate blank (D-01); CoHCF anodic marker is not a peak (D-06); window stated as 0.0–0.6 V but plotted from −0.2 V.
- Fig. 5 is said to be recorded during potentiostatic deposition; how is not explained.
- The reference list: several entries have wrong titles or authors ([7], [21], [41], [42], [57], [60], [73], [74], [75]), a volume and page that hold unrelated work ([25], [39]), or were not found ([38] among them). Statements resting on [38] and [39] cannot be checked (G-01, G-02).
- The PDF abstract and the arXiv listing abstract are worded differently.

## 6. References

[41] was read in full, figures included: it supports the KCl lattice agreement and XPS statement, studies KCl only, shares data with this paper (I-6), and has a different title from that listed. [19] was read in abstract: it concerns vacancy networks by diffuse scattering. [38] and [39] could not be found as listed. [60] is listed with authors that belong to no article at that location; it was not read. Most other references were checked only as records.

## 7. Methods

XRD uses one reflection without uncertainty and a misindexed reference pattern; Raman acquisition is sound but fits are not shown; EDS lacks uncertainty and independent chemistry; b-value and EIS analyses disagree with their figures; electrochemical samples are not matched to structural ones; data are available on request only.

## 8. What would settle the open questions

1. Smallest set for the Critical findings: raw CV currents and EIS spectra with refits; transport on films of one metal from all four electrolytes with measured thickness and replicates; a probe of defect arrangement if connectivity is to be claimed.
2. Statement of which data are reused from [41] and the charge of every film.
3. ICP-OES, CHN and TGA for composition, vacancies and water.
4. Refined XRD with internal standard; Raman fit decompositions.
5. A corrected reference list.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| F-01: electrolyte induces disorder | established in part |
| F-02: disorder correlates with transport | not established |
| F-06: variations in lattice, defects, coordination | established in part |
| A-09: Na+ expansion, vacancies, strain | established in part |
| F-05: K+, NH4+ more coherent | established in part |
| F-04: disorder accompanies dispersed electrochemistry | not established |
| E-03: impedance rises over tenfold Fe to Ni | established |
| F-03: CPE exponent correlates with Raman width | not established |
| E-07: n falls 0.80 to 0.60 | not established |
| D-07: NiHCF b ≈ 0.29 | contradicted |
| F-07: defect-network connectivity controlled | not established |
| F-08: performance optimum | not established |
| F-09: defect-limited transport | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Deposition charge of the films studied | 1 | Unsupported | Major | High |
| A-02 | Cubic PBA framework | 1 | Supported | none | Medium |
| A-03 | All five reflections observed | 1 | Partially Supported | Minor | High |
| A-04 | Phase purity | 2 | Contradicted | Major | Medium |
| A-05 | KCl lattice parameters agree with earlier work | 1 | Partially Supported | Minor | High |
| A-06 | Systematic low-angle shift for NaCl films | 2 | Partially Supported | Minor | Medium |
| A-07 | CoHCF expands from 10.01 to 10.22 Å | 2 | Partially Supported | Minor | Medium |
| A-08 | Peak broadening in NaCl CoHCF | 2 | Partially Supported | Minor | Medium |
| A-09 | Na+: expansion with vacancies, microstrain and heterogeneity | 2 | Partially Supported | Major | High |
| A-10 | Contraction for LiCl FeHCF | 1 | Supported | none | High |
| A-11 | Co and Ni films could not be grown from LiCl | 1 | Cannot Evaluate | Minor | Medium |
| B-01 | Narrow bands and superior coherence for KCl films | 2 | Partially Supported | Minor | High |
| B-02 | Broadening in NaCl films | 1 | Supported | none | High |
| B-03 | FWHM of 269 cm⁻¹ | 1 | Contradicted | Minor | Medium |
| B-04 | Single broad band in NaCl NiHCF | 1 | Supported | none | High |
| B-05 | NH4Cl films have narrow bands and uniform environments | 2 | Partially Supported | Minor | High |
| B-06 | Sharp diffraction can coexist with several CN environments | 1 | Supported | none | High |
| B-07 | LiCl FeHCF broadening and Li+ insertion | 2 | Unsupported | Minor | Medium |
| C-01 | KCl films dense with limited cracking | 1 | Partially Supported | Minor | High |
| C-02 | NaCl films crack regardless of composition | 1 | Supported | none | High |
| C-03 | Vacuum cracking shows retained water | 2 | Unsupported | Minor | Medium |
| C-04 | NiHCF cracks during growth | 2 | Unsupported | Minor | Medium |
| C-05 | LiCl FeHCF compact and less porous | 1 | Partially Supported | Minor | Medium |
| C-06 | NiHCF generally thinner | 1 | Contradicted | Minor | High |
| C-07 | CoHCF thickness depends most on electrolyte | 1 | Contradicted | Minor | High |
| C-08 | NaCl films richest in oxygen, with Na | 1 | Supported | none | Medium |
| C-09 | KCl films: lower oxygen and more homogeneous | 1 | Partially Supported | Minor | High |
| C-10 | NH4Cl films closest to framework stoichiometry | 2 | Unsupported | Minor | Medium |
| D-01 | Substrate contributes negligibly | 1 | Unsupported | Minor | Medium |
| D-02 | KCl gives the best voltammetry | 2 | Partially Supported | Minor | Medium |
| D-03 | LiCl peaks far more separated | 1 | Contradicted | Minor | Medium |
| D-04 | NH4Cl has reduced polarization | 1 | Contradicted | Minor | Medium |
| D-05 | b ≈ 0.71 for FeHCF | 1 | Partially Supported | Minor | Medium |
| D-06 | b ≈ 0.55 for CoHCF | 1 | Partially Supported | Minor | Medium |
| D-07 | b ≈ 0.29 for NiHCF | 2 | Contradicted | Critical | High |
| D-08 | Decreasing b indicates increasing dispersion from disorder | 2 | Unsupported | Major | High |
| E-01 | Shape of the Nyquist plots | 1 | Supported | none | High |
| E-02 | Impedance rises to 9.0 kΩ for NiHCF | 1 | Contradicted | Minor | High |
| E-03 | More than tenfold increase from FeHCF to NiHCF | 1 | Supported | none | High |
| E-04 | Identical film thickness | 1 | Unsupported | Major | High |
| E-05 | Simple circuit adequate for compact films | 1 | Unsupported | Minor | Medium |
| E-06 | Fit errors below 10% | 1 | Contradicted | Major | High |
| E-07 | CPE exponent falls from 0.80 to 0.60 | 2 | Unsupported | Critical | High |
| E-08 | Solution resistance constant | 1 | Supported | none | High |
| E-09 | Transport resistance rises almost 100-fold | 2 | Unsupported | Major | High |
| F-01 | Electrolyte identity induces structural disorder | 2 | Partially Supported | Major | Medium |
| F-02 | Induced disorder correlates with transport dispersion | 2 | Unsupported | Critical | High |
| F-03 | CPE exponent correlates with Raman broadening | 2 | Unsupported | Critical | High |
| F-04 | Disorder broadens environments and disperses electrochemistry | 2 | Unsupported | Critical | Medium |
| F-05 | K+ and NH4+ give coherent frameworks | 2 | Partially Supported | Major | Medium |
| F-06 | Variations in lattice, defects and coordination | 1 | Partially Supported | Major | High |
| F-07 | Electrolyte controls defect-network organization and connectivity | 2 | Unsupported | Critical | High |
| F-08 | Optimal performance from coherence plus pathways | 2 | Unsupported | Critical | Medium |
| F-09 | Transport governed by defect-induced pathway disruption | 2 | Unsupported | Critical | High |
| F-10 | KCl gives lowest transport resistance among electrolytes | 2 | Unsupported | Major | High |
| F-11 | Electrolyte effects on defects not systematically studied | 2 | Cannot Evaluate | Minor | Low |
| G-01 | You et al. on zeolitic water | 1 | Cannot Evaluate | Minor | Medium |
| G-02 | Traducci et al. on Li+ insertion barrier | 1 | Cannot Evaluate | Minor | Medium |
| G-03 | Previous XPS result on K and Fe2+ | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Garcia et al., Electrodeposited Co and Ni Hexacyanoferrates: Insights into Structure and Morphology, Materials 18, 5547 (2025) | full_text | confirmed |
| C-002 | Garcia et al., Interplay of composition, crystallinity, and chemical structure in CoHCF and NiHCF thin films prepared at different temperatures, Micro and Nanostructures 216, 208714 (2026) | abstract | confirmed |
| C-003 | Hirschorn et al., Constant-Phase-Element Behavior Caused by Resistivity Distributions in Films, J. Electrochem. Soc. 157, C452 (2010) | abstract | confirmed |
| C-004 | Boukamp, A Linear Kronig-Kramers Transform Test for Immittance Data Validation, J. Electrochem. Soc. 142, 1885 (1995) | abstract | confirmed |
| C-005 | Wang, Polleux, Lim, Dunn, Pseudocapacitive Contributions to Electrochemical Energy Storage in TiO2 (Anatase) Nanoparticles, J. Phys. Chem. C 111, 14925 (2007) | abstract | corrected |
| C-006 | Williamson, Hall, X-ray line broadening from filed aluminium and wolfram, Acta Metall. 1, 22 (1953) | metadata | unverified |
| C-007 | Hurlbutt, Wheeler, Capone, Pasta, Prussian Blue Analogs as Battery Materials, Joule 2, 1950 (2018) | metadata | unverified |
| C-008 | Phadke, Mysyk, Anouti, Effect of cation (Li+, Na+, K+, Rb+, Cs+) in aqueous electrolyte on the electrochemical redox of Prussian blue analogue (PBA) cathodes, J. Energy Chem. 40, 31 (2020) | metadata | unverified |
| C-009 | Xu et al., Prussian Blue Analogues in Aqueous Batteries and Desalination Batteries, Nano-Micro Lett. 13, 166 (2021) | abstract | unverified |
| C-010 | Wi et al., Cathode Electrolyte Interphase Engineering for Prussian Blue Analogues in Lithium-Ion Batteries, Nano Lett. 24, 7783 (2024) | abstract | unverified |
| C-011 | Simonov et al., Hidden diversity of vacancy networks in Prussian blue analogues, Nature 578, 256 (2020) | abstract | confirmed |
| C-013 | Ishizaki et al., Negative Thermal Expansion in Lead-Free La-Substituted Bi0.5Na0.5VO3, Chem. Mater. 32, 4832 (2020) | abstract | confirmed |
| C-014 | Romero-Aguirregomezcorta et al., Hyperactivated stallion spermatozoa fail to exhibit a rheotaxis-like behaviour, unlike other species, Sci. Rep. 8, 16897 (2018) | abstract | confirmed |
| C-015 | Pohlitz, Müller, Study of Growth and Properties of Electrodeposited Sodium Iron Hexacyanoferrate Films, Materials 15, 7491 (2022) | metadata | unverified |
| C-016 | Rodríguez-Hernández et al., An atypical coordination in hexacyanometallates: Structure and properties of hexagonal zinc phases, J. Phys. Chem. Solids 68, 1630 (2007) | metadata | unverified |
| C-017 | Wu et al., Diffusion-free Grotthuss topochemistry for high-rate and long-life proton batteries, Nat. Energy 4, 123 (2019) | metadata | unverified |
| C-018 | Cattermull, Pasta, Goodwin, Structural complexity in Prussian blue analogues, Mater. Horiz. 8, 3178 (2021) | metadata | unverified |
| C-019 | Pasta et al., Full open-framework batteries for stationary energy storage, Nat. Commun. 5, 3007 (2014) | metadata | unverified |
| C-020 | Takachi, Matsuda, Moritomo, Cobalt Hexacyanoferrate as Cathode Material for Na+ Secondary Battery, Appl. Phys. Express 6, 025802 (2013) | metadata | unverified |
| C-021 | Tong et al., Up-Scalable Fabrication of SnO2 with Multifunctional Interface for High Performance Perovskite Solar Modules, Nano-Micro Lett. 13, 155 (2021) | metadata | unverified |

## Appendix C: Limits of this review

- One AI model; no person checked it.
- Values read from figures carry the reading uncertainties given; no raw data were available.
- The impedance recomputation assumes common Warburg conventions; the paper does not define W.
- The XRD match with [41] rests on positions and relative intensities at published resolution.
- Most references were checked only as records, mostly by title and author matching; "not found" means not found in Crossref or OpenAlex.
- Cited benchmarks [C-006] were not opened. The novelty statement F-11 was not searched.
