# Review of "Electrolyte Dependent Structure Transport Relationships in Electrodeposited Prussian Blue Analogue Thin Films"

| | |
|---|---|
| Paper | arXiv:2609.26008v1 |
| Notices on the paper | none found on the arXiv page |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

A journal article with the same title and authors is listed as Electrochimica Acta 578, 149852 (2026) [C-009]. Its full text was not reached. This review covers arXiv v1 only, and the published text may differ.

## 1. Summary

The paper reports electrodeposited Fe, Co and Ni hexacyanoferrate films from KCl, NaCl, NH4Cl and LiCl baths, and concludes that the electrolyte sets structural disorder, which in turn sets ion-transport dispersion. The structural survey shows real electrolyte effects: cracking, broader CN Raman bands for several NaCl films and for LiCl FeHCF, more oxygen in NaCl films, and some lattice changes. The impedance of three KCl films differs by a factor of about 15. The central link does not stand: transport was measured only on KCl films, so no electrolyte effect on transport is tested. The two quantitative dispersion measures also conflict with the paper's own figures: the NiHCF b-value does not follow from the voltammograms, and the fitted CPE exponent for NiHCF cannot produce the plotted spectrum.

**In plain language.** The authors grew thin films of related compounds in different salt solutions. The films clearly look different depending on the salt. But the electrical "transport" tests were only done on films from one salt, so they cannot say how the salt affects transport. Some of the numbers used to rank the films also do not match the paper's own graphs.

## 2. What the paper establishes

- The films give reflections at cubic PBA positions (A-02), and LiCl FeHCF has a smaller lattice parameter than KCl FeHCF (A-06).
- LiCl FeHCF has broader CN bands than the other FeHCF films (B-05), and extra CN components appear in NH4Cl NiHCF and NaCl CoHCF (B-06).
- All NaCl films are cracked (C-02) and have the highest oxygen content for their metal, with Na present (C-06).
- The three KCl films give distributed, semicircle-free spectra (E-01) whose low-frequency impedance rises about 15-fold from FeHCF to NiHCF (E-02), steeper than semi-infinite diffusion (E-07), consistent with coupled ion–electron transport known for these materials (E-08).
- The FeHCF and CoHCF b-values (0.71, 0.55) can be reproduced from Fig. 6, for CoHCF from the cathodic branch (D-06).

The XRD, Raman, SEM, cross-section and voltammetry data are shown for all ten films that could be made, and the Nyquist data are plotted with their fits, which makes the paper checkable. The text itself cautions that b and n are empirical descriptors.

## 3. Main problems

### 3.1 Critical

#### I-1: No electrolyte effect on transport is measured (F-01, F-06)

Scan-rate and EIS data exist only for films deposited and measured in 1 M KCl (§2.3, §3.4, §3.4.1). Across them only the metal changes, along with morphology and, apparently, loading. So the statements that electrolyte-induced disorder correlates with transport dispersion, and that performance follows a balance of coherence and pathways rather than lattice expansion, have no supporting comparison. Resolution: transport on one metal deposited in each electrolyte and measured in one.

#### I-2: The structure–dispersion correlation rests on measures that do not hold (F-03, F-04)

n and FWHM exist together for three films of three metals, measured on different film sets; FWHM1 is not monotonic (20.0, 18.8, 33.3 cm⁻¹), no correlation is computed, and n itself fails (I-6). Resolution: many films of one composition, both quantities on the same films, with errors.

#### I-3: The NiHCF b-value, and so the b trend, are not supported by the voltammograms (D-03, D-05)

Fig. 6c shows NiHCF anodic peaks of about 0.008, 0.016, 0.032 mA/cm² at 10, 25, 50 mV/s, which gives b ≈ 0.9 (0.7–1.1), while Fig. 7 plots 0.0059, 0.0097, 0.0090 and reports 0.29. Methods state that no baseline correction was applied. FeHCF (b ≈ 0.7–0.8) and CoHCF (b ≈ 0.56 from the cathodic peak; there is no anodic maximum) agree with the reported values, so the decrease from FeHCF to NiHCF is what fails. Resolution: the raw curves and a table of the currents used.

#### I-4: Defect-network control is asserted without a measurement (F-05)

Nothing in the paper probes how defects are arranged or connected. Vacancy arrangements matter for diffusion in PBAs [C-012], which is why they would need to be measured.

### 3.2 Major

#### I-5: The two film sets cannot come from one protocol, and the measured films are uncharacterised (A-01, F-08)

50 mC on 0.5 cm² corresponds to about 1.6 µm (one electron per formula unit, full efficiency), as Table 3 shows; a 200 nm film needs about 6 mC. The thickness, loading and morphology of the electrochemical films are not reported, so their differences cannot be called intrinsic.

#### I-6: The equivalent-circuit results do not reproduce the spectra (E-04, E-05, E-06)

The plotted CoHCF and NiHCF fits miss −Z″ by about 20–25% at large impedance; Table 6 values in the stated circuit, with W as labelled, give −Z″ too small by factors of about 4 to 40 (at least about 4 for NiHCF under other readings of W); n = 0.60 limits the phase to 54° while the NiHCF data reach 67°. Measured phase angles are 67°, 58°, 67° (Fe, Co, Ni), with no monotonic trend. Resolution: refit with residuals, errors and a validity test [C-001].

#### I-7: Vacancies and microstrain are inferred, not measured (B-01, F-02)

No occupancy, water content or XRD peak width is measured. NaCl films of CoHCF and NiHCF are more heterogeneous locally and take up more oxygen; the rest is interpretation.

#### I-8: XRD statements conflict with Fig. 1 and Table 1 (A-03, A-04, A-05)

No (220) reflection is seen. NaCl CoHCF has doubled peaks (a ≈ 10.24 and 10.01 Å). The NaCl expansion holds for CoHCF and marginally for FeHCF, not for NiHCF (9.99 to 9.98 Å). The NaCl CoHCF peaks are not broader than the KCl ones.

#### I-9: The ranking of KCl and NH4+ as most coherent is only partly supported (B-02, F-07)

Against NaCl and LiCl films it largely holds by Raman width; KCl is not shown to beat NH4Cl, and KCl NiHCF is cracked.

#### I-10: Only part of the b-value ranking holds (D-06)

Fig. 6 reproduces b ≈ 0.7 for FeHCF and, from the cathodic peak, ≈ 0.55 for CoHCF. "Highest" and "intermediate" rely on NiHCF being lowest, which fails (I-3). Resolution: state the branch fitted and give uncertainties.

## 4. Minor and cosmetic points

- B-04: the 269 cm⁻¹ Raman width does not match Fig. 2f, where the whole envelope is about 140 cm⁻¹ wide (±20 or more with another baseline). The broadening itself is clear.
- D-04: the NiHCF anodic peak fades to a shoulder at 100 mV/s, but the cathodic peak is strongest there; that rate is missing from Fig. 7.
- E-05: the "almost two orders" rise in fitted resistance comes from a fit that does not hold (I-6); the 15-fold rise in impedance stands.
- A-07, C-03: failed LiCl depositions and in-vacuum cracking are reported without data.
- A-08: the fluorescence explanation of weak reflections is unsupported.
- A-09: the cited earlier lattice values could not be checked.
- B-03, C-01: "narrow bands" and "limited cracking" for KCl films need restricting.
- C-04: growth-versus-drying origin of NiHCF cracks is not separated.
- C-05: NiHCF, not CoHCF, has the strongest thickness dependence.
- C-07: no element maps for "more homogeneous".
- C-08: NH4Cl NiHCF has C:Fe ≈ 26 (expected about 6).
- D-01, D-02: LiCl does not have a larger peak separation than KCl for FeHCF.
- E-03: NiHCF Z′ is about 4.0 kΩ, not 9.0 kΩ; the ratio is 1.2 orders.
- CV window in Methods (0.0–0.6 V) differs from Figs. 5 and 6; the Fig. 5 caption says the curves were recorded during deposition, which was potentiostatic.
- Fig. 8b's dashed line is called a 45° guide in the caption and the FeHCF fit in the legend.
- Table 2 frequencies differ from several labels in Fig. 2 and omit third components.

## 6. References

[61] and [62] support in part the caution about reading n [C-004, C-005]. [41], [43] and [77] could not be judged from abstracts [C-007, C-008, C-006]. Several reference entries do not match the records found: [41] (title and authors), [42] (title; the record at that volume and page is a NaFeHCF growth study [C-010]), [57] (the title belongs to another paper, [18]; nothing found at the printed volume and page) [C-011], [60] (journal and pages of [32]) [C-014], [73] (authors, volume, pages) [C-015], [74] (repeats [7]) [C-016]. [20], [25], [28], [31], [33], [34], [38], [39] were not found in the searches made. These are record problems to check, and no verdict rests on them. The record lookup also reports corrections on [7]/[74] (doi:10.1007/s40820-021-00715-2) and [83] (doi:10.1149/1945-7111/acf346); no claim leans on either.

## 7. Methods

The electrolyte comparison stops at the structural measurements. Impedance fitting lacks validity tests, errors and a model that matches the data. The scan-rate analysis has no anodic maximum for CoHCF and NiHCF points that do not match the voltammograms. XRD and Raman numbers lack uncertainties and fit descriptions. EDS on rough films is semi-quantitative [C-002]. One film per condition is implied. Data are on request only. Showing raw voltammograms, spectra and Nyquist data is sound practice.

## 8. What would settle the open questions

Smallest set for the Critical findings (first three):

1. EIS and sweep-rate data for one metal deposited in all four electrolytes and measured in one, at measured thickness and electroactive charge.
2. Raw voltammograms and the table of currents behind Fig. 7.
3. Refitted spectra with residuals, errors and Kramers–Kronig test.
4. Occupancy and water content (ICP-OES, TGA), and diffuse or total scattering if defect connectivity is claimed.
5. Two-phase XRD fit for NaCl CoHCF; peak and band widths with errors on replicate films.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| F-01: electrolyte disorder correlates with transport dispersion | not established |
| A-02: all films cubic PBA | established |
| F-02: variations in lattice, defects, environments | established in part |
| B-01: Na+ promotes vacancies, strain, heterogeneity | established in part |
| B-02: K+ and NH4+ more coherent | established in part |
| F-03: broadening accompanies dispersed behaviour | not established |
| E-08: coupled ion–electron transport | established |
| E-02: impedance up more than tenfold Fe to Ni | established |
| F-04: n falls with Raman broadening | not established |
| F-05: electrolyte controls defect networks | not established |
| F-06: balance rather than expansion alone | not established |
| F-07: KCl most coherent | established in part |
| D-03: NiHCF b = 0.29 | contradicted |
| D-06: FeHCF b = 0.71, CoHCF b = 0.55 | established in part |
| D-05: falling b shows disorder-driven dispersion | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | the two film types | 1 | Contradicted | Major | Medium |
| A-02 | cubic structure | 1 | Supported | none | Medium |
| A-03 | reflections and phase purity | 1 | Contradicted | Major | High |
| A-04 | NaCl lattice shift | 2 | Partially Supported | Major | High |
| A-05 | peak broadening and microstrain | 2 | Contradicted | Major | Medium |
| A-06 | LiCl contraction | 1 | Supported | none | Medium |
| A-07 | LiCl failures | 1 | Cannot Evaluate | Minor | Low |
| A-08 | weak reflections | 1 | Unsupported | Minor | Medium |
| A-09 | agreement with earlier work | 1 | Cannot Evaluate | Minor | Medium |
| B-01 | Na+ effects | 2 | Partially Supported | Major | High |
| B-02 | K+ and NH4+ coherence | 2 | Partially Supported | Major | Medium |
| B-03 | KCl band widths | 1 | Partially Supported | Minor | High |
| B-04 | the 269 cm⁻¹ width | 2 | Contradicted | Minor | High |
| B-05 | LiCl Raman | 1 | Supported | none | Medium |
| B-06 | extra CN component | 1 | Supported | none | High |
| C-01 | KCl morphology | 1 | Partially Supported | Minor | High |
| C-02 | NaCl cracking | 1 | Supported | none | High |
| C-03 | cracking in vacuum | 1 | Cannot Evaluate | Minor | Medium |
| C-04 | origin of NiHCF cracks | 2 | Unsupported | Minor | Medium |
| C-05 | thickness dependence | 1 | Contradicted | Minor | High |
| C-06 | NaCl oxygen and Na | 1 | Supported | none | Medium |
| C-07 | KCl oxygen and uniformity | 1 | Partially Supported | Minor | High |
| C-08 | NH4Cl stoichiometry | 1 | Contradicted | Minor | High |
| D-01 | KCl voltammetry | 1 | Partially Supported | Minor | Medium |
| D-02 | LiCl peak separation | 1 | Contradicted | Minor | Medium |
| D-03 | the NiHCF b-value | 2 | Contradicted | Critical | High |
| D-04 | NiHCF peaks at high rate | 1 | Partially Supported | Minor | High |
| D-05 | b and disorder | 2 | Unsupported | Critical | High |
| D-06 | FeHCF and CoHCF b-values | 2 | Partially Supported | Major | High |
| E-01 | Nyquist shape | 1 | Supported | none | High |
| E-02 | impedance FeHCF to NiHCF | 1 | Supported | none | High |
| E-03 | the NiHCF Z′ value | 1 | Contradicted | Minor | High |
| E-04 | fit quality | 1 | Contradicted | Major | High |
| E-05 | fitted resistance | 2 | Unsupported | Minor | High |
| E-06 | the CPE exponent | 2 | Contradicted | Major | High |
| E-07 | no semi-infinite diffusion | 1 | Supported | none | Medium |
| E-08 | coupled transport | 1 | Supported | none | Medium |
| F-01 | electrolyte, disorder, transport | 2 | Unsupported | Critical | High |
| F-02 | structural variations | 2 | Partially Supported | Major | High |
| F-03 | broadening and dispersion | 2 | Unsupported | Critical | High |
| F-04 | CPE exponent against Raman width | 2 | Unsupported | Critical | High |
| F-05 | defect network connectivity | 2 | Unsupported | Critical | High |
| F-06 | balance rather than expansion | 2 | Unsupported | Critical | High |
| F-07 | KCl as most coherent | 2 | Partially Supported | Major | High |
| F-08 | intrinsic properties | 2 | Unsupported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | A. C. Lazanas, M. I. Prodromidis, Electrochemical Impedance Spectroscopy: A Tutorial, ACS Meas. Sci. Au 3, 162 (2023) | full_text | confirmed |
| C-002 | D. E. Newbury, N. W. M. Ritchie, Performing elemental microanalysis with high accuracy and high precision by SEM/SDD-EDS, J. Mater. Sci. 50, 493 (2015) | full_text | confirmed |
| C-003 | J. Wang, J. Polleux, J. Lim, B. Dunn, Pseudocapacitive contributions to electrochemical energy storage in TiO2 (anatase) nanoparticles, J. Phys. Chem. C 111, 14925 (2007) | abstract | corrected |
| C-004 | P. Córdoba-Torres, T. J. Mesquita, R. P. Nogueira, J. Phys. Chem. C 119, 4136 (2015) | abstract | confirmed |
| C-005 | B. Hirschorn et al., Constant-phase-element behavior caused by resistivity distributions in films, J. Electrochem. Soc. 157, C452 (2010) | abstract | confirmed |
| C-006 | V. Augustyn, P. Simon, B. Dunn, Energy Environ. Sci. 7, 1597 (2014) | abstract | unverified |
| C-007 | L. de O. Garcia et al., Electrodeposited Co and Ni hexacyanoferrates: insights into structure and morphology, Materials 18, 5547 (2025) | abstract | confirmed |
| C-008 | L. de O. Garcia et al., Interplay of composition, crystallinity, and chemical structure in CoHCF and NiHCF thin films, Micro and Nanostructures 216, 208714 (2026) | abstract | confirmed |
| C-009 | L. de O. Garcia et al., Electrolyte-dependent structure-transport relationships in electrodeposited Prussian Blue analogue thin films, Electrochimica Acta 578, 149852 (2026) | abstract | confirmed |
| C-010 | M. Pohlitz, C. K. Müller, Study of growth and properties of electrodeposited sodium iron hexacyanoferrate films, Materials 15, 7491 (2022) | abstract | confirmed |
| C-011 | J. Cattermull, M. Pasta, A. L. Goodwin, Structural complexity in Prussian blue analogues, Mater. Horiz. 8, 3178 (2021) | abstract | confirmed |
| C-012 | A. Simonov et al., Hidden diversity of vacancy networks in Prussian blue analogues, Nature 578, 256 (2020) | abstract | confirmed |
| C-013 | C. D. Wessells et al., The effect of insertion species on nanostructured open framework hexacyanoferrate battery electrodes, J. Electrochem. Soc. 159, A98 (2011) | abstract | confirmed |
| C-014 | K. Hurlbutt, S. Wheeler, I. Capone, M. Pasta, Prussian blue analogs as battery materials, Joule 2, 1950 (2018) | metadata | unverified |
| C-015 | Phadke et al., Effect of cation (Li+, Na+, K+, Rb+, Cs+) in aqueous electrolyte on the electrochemical redox of Prussian blue analogue cathodes, J. Energy Chem. 40, 31 (2020) | metadata | unverified |
| C-016 | Xu et al., Prussian blue analogues in aqueous batteries and desalination batteries, Nano-Micro Lett. 13, 166 (2021) | abstract | confirmed |

## Appendix C: Limits of this review

- Only abstracts were reached for [C-003] to [C-013] and [C-016], and only records for [C-014] and [C-015]; publisher and repository sites were blocked by the network settings.
- The published journal version was not read.
- Values read from figures carry the stated reading uncertainties; no raw data were available.
- Reference records were searched in Crossref and OpenAlex; "not found" is not proof that a work does not exist.
- Statements about XRD and Raman good practice (P-21, P-22) and the X-ray fluorescence remark in A-08 are unverified reviewer judgement or recall.
