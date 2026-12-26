# Review of "Electrolyte Dependent Structure Transport Relationships in Electrodeposited Prussian Blue Analogue Thin Films"

| | |
|---|---|
| Paper | arXiv:2609.26008v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-23 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: high |
| Tool | Claude Code 2.1.357 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper electrodeposits Fe, Co and Ni hexacyanoferrate films from KCl, NaCl, NH4Cl and LiCl and argues that the electrolyte cation sets the structural disorder (defects), which in turn governs ion and electron transport. The films do differ with the salt: NaCl films crack and hold more oxygen, NaCl CoHCF shows doubled diffraction peaks and a broad CN stretching envelope, and LiCl FeHCF is slightly contracted with broad peaks and bands. The link from electrolyte to transport is not established. The single most important reason: impedance and scan-rate data exist only for three films all made in KCl, which differ in metal and not in electrolyte, and no defect concentration or defect arrangement is measured. Several supporting statements also disagree with the paper's own figures and tables, among them peak broadening in NaCl, the impedance fit parameters, two Raman widths, the peak-separation ranking and the NiHCF scan-rate exponent. Separately, a number of reference-list entries do not match any published record as cited.

**In plain language.** The authors made thin films of a family of battery-like materials in four different salt solutions. The films do come out differently. But how fast charge moves was only tested on films from one of the four salts, so the paper cannot show that the salt controls it. Some numbers in the text do not agree with the graphs.

## 2. What the paper establishes

- Films of all three metals form from KCl, NaCl and NH4Cl, and FeHCF also from LiCl; raw XRD, Raman and SEM data are shown for all ten (methods topics 2 to 4).
- LiCl FeHCF has a lattice constant about 0.1 Å below KCl FeHCF, seen in two reflections (B-10), and the KCl lattice constants agree with the authors' earlier work to within 0.05 Å (B-05).
- All three NaCl films are cracked (D-02), contain Na (D-09) and have the highest oxygen content for their metal (D-10, single EDS values).
- NaCl CoHCF and NH4Cl NiHCF show three CN stretching components (C-06).
- The three KCl films give impedances at the lowest plotted frequency that differ about 15-fold from FeHCF to NiHCF (F-03); the Nyquist curves have no high-frequency arc and no 45 degree region (F-01, F-09). Charge storage by coupled ion and electron transfer is the established behaviour of this material class (F-02).

## 3. Main problems

### 3.1 Critical

#### I-1: Transport was never compared across electrolytes (G-13, G-10, G-12, E-05)

Scan-rate and impedance measurements were made only on films deposited and tested in KCl (Sec. 2.3, 3.4). The "identical conditions" under which disorder is said to correlate with transport are therefore conditions in which the electrolyte was not varied. What varies is the metal, together with its redox chemistry, film morphology and amount of active material. No transport resistance exists for any NaCl, NH4Cl or LiCl film, yet KCl films are said to have the lowest. The reason given for choosing KCl, that it gave the most coherent films and most reproducible response, has no replicate data. Resolution: one metal deposited from all four salts, tested in one common electrolyte, with matched and measured charge and replicates.

#### I-2: Impedance parameters do not reproduce the spectra, and the headline correlation rests on them (G-06, F-04, F-06, F-07, F-08)

Putting Table 6 into the stated circuit gives at most about 3.5 kohm at 0.1 Hz for NiHCF, under four readings of the circuit and Warburg unit, against about 10 kohm plotted in Fig. 8a; CoHCF is not reproduced either. As labelled (ohm s^-1/2), the Warburg term is about 2 milliohm and cannot indicate diffusion limitation. The "below 10 %" error statement is not consistent with this, and in Fig. 8a the drawn NiHCF and CoHCF fit lines themselves miss the data by about 20 to 25 %. The correlation of CPE exponent with Raman broadening then has three points, one per metal, with an exponent from these fits and only one of the two band widths (FWHM2) monotonic. The raw spectra still show a large difference between the three films. Resolution: release the spectra and fit files, state units, refit with errors.

#### I-3: Defects, vacancies and their connectivity were not measured (G-02, G-07, G-03)

The abstract reports electrolyte-dependent defect concentration and control of the organization and connectivity of defect networks. The paper has no composition-based vacancy determination, no thermogravimetry and no diffuse or total scattering, and states itself that EDS cannot quantify vacancies. Microstrain is not analysed. What stands is structural heterogeneity of some films, mainly NaCl CoHCF. Resolution: ICP/CHN with TGA for vacancy and water content; diffuse or pair-distribution analysis for arrangement.

#### I-4: No relaxation-time analysis and no performance measure (G-09, G-08)

The highlights say disorder broadens relaxation times and the graphical abstract draws distributions; none is computed. The abstract speaks of optimal electrochemical performance, but no capacity, rate capability or cycling result is reported. Resolution: distribution-of-relaxation-times analysis of validated spectra, and charge-storage metrics per amount of active material.

### 3.2 Major

#### I-5: Film thickness and active amount are uncontrolled (A-06, E-11)

The electrochemical films are said to be about 200 nm thick, from the same 0.30 V, 50 mC protocol that gives 0.5 to 1.7 µm films in Table 3. A Faraday estimate allows up to about 1.6 µm for that charge. No electrochemical film was measured. Cathodic peak currents at 50 mV/s differ about 40-fold and 130-fold between FeHCF and the Co and Ni films, so differences in active amount or contact could explain much of the impedance hierarchy. Resolution: report charge and thickness for the actual films and normalize by redox charge.

#### I-6: Several diffraction statements disagree with Fig. 1 (B-01, B-03, B-04, B-06, B-08, B-09, B-12)

Read from the figure, the main NaCl CoHCF peaks are narrower than the KCl ones, not broader, and the NaCl NiHCF (111) peak is no broader (its (222) is too weak to judge). KCl peaks are sharp but not the sharpest of the series. The NaCl shift is clear only for CoHCF; NiHCF does not expand in Table 1. NaCl CoHCF has two (111) and two (222) peaks, one (111) at the KCl position, which is not discussed and could be two phases or a rhombohedral distortion (hypothesis). A peak at 38.65 degrees, which the caption puts down to a surface oxide without naming a phase, appears in Fe, Co and Ni films alike, so purity is not shown, and a substrate origin should be tested. Four films show only the (111) family. The weak NaCl NiHCF pattern comes from the thinnest film. Resolution: longer scans, substrate blank, profile refinement.

#### I-7: Raman widths and ranking (C-01, C-02, C-03)

The 269.2 cm-1 component of NaCl CoHCF cannot have appreciable amplitude given that the spectrum is at baseline by about 2260 cm-1; the NaCl NiHCF band is about 43 cm-1 wide, not 137.7. By Table 2 itself, NH4Cl bands are narrower than KCl bands in four of six entries. The high frequency of the NaCl NiHCF band may reflect oxidation state more than disorder (hypothesis). Resolution: show fitted components and add an oxidation-state measurement.

#### I-8: No consistent measure of structural disorder (G-01, G-04, G-05)

XRD widths, Raman widths and cracking rank the films differently. The salt clearly changes the films, but "disorder" is not one quantity that is higher or lower across them, and K+ and NH4+ give more coherent films only for particular comparisons, mainly CoHCF against NaCl. Resolution: define one metric, with spread over replicates.

#### I-9: Voltammetry comparisons (E-01, E-02, E-03, E-04)

No substrate blank is shown, and Fig. 5 is recorded in the deposition bath with dissolved precursors. As plotted, KCl FeHCF does not have the smallest peak separation (0.14 V against about 0.07 to 0.10 V for NaCl and LiCl), and NH4Cl has the largest (0.18 V), not reduced polarization. Uncompensated resistance could account for about 0.13 V of the KCl value (estimate with 18 ohm, assumed), which would reverse part of the raw ranking; no correction is reported. Resolution: blanks and iR-corrected peak positions.

#### I-10: Scan-rate exponents (E-06, E-08, E-10)

The NiHCF peaks in Fig. 6c give b of about 0.87 (anodic) and above 1 (cathodic), not 0.29, and the values plotted in Fig. 7 match neither. The FeHCF data give an average slope near 0.7 to 0.8 but do not follow a power law. The claimed decrease in b with disorder therefore does not hold as shown. Resolution: tabulate peak currents, use all rates, report fit quality.

#### I-11: Water content inferred from cracking (D-03)

Cracking under vacuum is read as retained water without a water measurement, although electron-beam cracking is reported for such films, including in the authors' earlier work. Resolution: TGA and water-specific spectroscopy.

## 4. Minor and cosmetic points

- A-01: the introduction cites Cattermull et al. for vacancies hindering transport; the article says a lower vacancy concentration lowers ionic conductivity. No result of the paper rests on the sentence.
- A-02: the cited study reports nearly zero strain for NH4+; its lower compatibility with K+ fits the sentence.
- A-03, A-04: the two cited articles could not be found as cited.
- A-05: thickness and yield change with the salt, so it is not the only variable.
- B-02: no (220) is shown; the peak labelled (311) sits at the (220) position; reference-card ticks are wrong and move between panels.
- B-07: the second NaCl CoHCF (111) peak, at the KCl position, is not reported; the main component does expand.
- B-11: the failed LiCl depositions are reported without data.
- B-13: Co K-alpha cannot excite K fluorescence in Fe, Co or Ni.
- C-04, C-05: LiCl FeHCF broadening is the largest among FeHCF films; NH4Cl Co and Ni films have a third band that Table 2 omits.
- D-01, D-05, D-06: KCl and NH4Cl NiHCF, and LiCl FeHCF, are visibly cracked.
- D-04: NiHCF cracks in all three salts; growth stress as the origin is not shown.
- D-07, D-08, D-13: thickness and oxygen comparisons do not follow from Tables 3 and 4 as worded.
- D-11: homogeneity is asserted without maps.
- D-12: NH4Cl Co and Ni metal ratios are near one, but carbon-to-metal ratios (7.0 and 12.6 for Fe and Ni) are far above the bound of 3 implied by the general formula.
- E-07: b = 0.55 holds for the cathodic peaks; the anodic CoHCF markers are not peaks.
- E-09: the NiHCF cathodic peak grows with scan rate.
- F-05: plotted high-frequency intercepts differ more than the tabulated Rs.
- F-10: Fig. 8a shows about 4.0 kohm, not 9.0 kohm, for NiHCF.
- G-11: K+ is said to give the best energy balance; no term of it is measured or computed, as Sec. 3.7 itself says.
- Fig. 8b: the dashed "45 degree" line has a slope of about 3.5, not 1 (it only looks near 45 degrees because the axes are scaled differently), and the legend calls it a fit.
- The arXiv listing abstract is worded differently from the PDF abstract; the findings here apply to the PDF.

## 6. References

Of the references checked in depth, one contradicts the use made of it for transport ([18]) and one contradicts, for NH4+ only, the use made of it for lattice strain ([35]); [19] has no Raman spectroscopy, for which Sec. 3.2 cites it (its other uses are not disputed); [76], on its abstract a grid-battery review, does not cover the scan-rate reading it is cited for; and [14] concerns an organic liquid crystal, not Prussian blue. [41], [37], [61], [62] and [74] support their use in part. [53], [77], [73], [60] and [36] could not be judged from what was reachable.

Record checks on the reference list found entries that do not match a published record as cited: wrong titles, authors or locations for [4], [5], [7], [21], [41], [42], [48], [60], [73], [74], [75], and no record matching the cited title for [20], [25], [28], [31], [33], [34], [38], [39], [57]. For several of the latter the cited volume and page belong to unrelated work. These need to be corrected or replaced before the statements that rest on them can be checked. The details are in the Phase 1 triage.

## 7. Methods

Sound: raw data are shown for every film in XRD, Raman and SEM; low Raman laser power is stated; the paper says that b values are empirical, that peaks were not baseline-corrected, that the CPE exponent has several origins and that EDS cannot quantify vacancies.

Gaps: two film sets of unmeasured equivalence; no replicates or uncertainties for the structural and fitted values; no substrate blank or iR correction; XRD and Raman analysis procedures not described; impedance fits that cannot be reproduced from the table; data only on request.

## 8. What would settle the open questions

The first three items are the smallest set that would resolve the Critical findings.

1. Impedance and scan-rate data for one metal deposited from each salt and tested in a common electrolyte, on films of measured thickness and charge, at least three each.
2. Vacancy and water content of those same films (ICP or CHN with TGA), and a scattering measurement sensitive to vacancy correlations if connectivity is to be claimed.
3. The raw impedance spectra and fit files, refitted with stated units and errors, with a relaxation-time analysis if relaxation times are to be discussed.
4. Capacity and rate capability per active material, if performance is to be discussed.
5. XRD to higher angle with a substrate blank and profile refinement.
6. Raman fit components over the data, with an oxidation-state measurement.
7. iR-corrected voltammograms, substrate blanks and tabulated peak currents.
8. A corrected reference list.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: all films are cubic PBA | established in part |
| B-06: NaCl films expand the lattice | established in part |
| F-02: coupled ion-electron transport | established |
| F-03: impedance rises over tenfold from Fe to Ni | established |
| G-01: the electrolyte induces structural disorder | established in part |
| G-02: defect concentration varies with electrolyte | not established |
| G-03: Na+ promotes vacancies, microstrain, heterogeneity | established in part |
| G-04: K+ and NH4+ give more coherent frameworks | established in part |
| G-05: disorder accompanies dispersed electrochemistry | established in part |
| G-06: CPE exponent falls with Raman broadening | not established |
| G-07: electrolyte controls defect-network connectivity | not established |
| G-08: performance balances coherence and pathways | not established |
| G-09: disorder broadens relaxation times | not established |
| G-10: defect disruption governs transport | not established |
| G-13: electrolyte-induced disorder correlates with transport | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | other studies report that structural disorder and vacancy formation hinder … | 1 | Partially Supported | Minor | Medium |
| A-02 | larger cations such as K+ and NH+ … may induce … | 1 | Partially Supported | Minor | Medium |
| A-03 | zeolitic water occupying vacancy sites acts as a steric barrier … | 1 | Unsupported | Minor | Medium |
| A-04 | for strongly hydrated ions such as Li+ , interactions with … | 2 | Unsupported | Minor | Medium |
| A-05 | with the supporting-electrolyte cation being the only experimental variable | 1 | Partially Supported | Minor | High |
| A-06 | Thin films (approximately 200 nm) were used for electrochemical measurements | 1 | Contradicted | Major | Medium |
| B-01 | all systems crystallize in the cubic PBA structure | 1 | Partially Supported | Major | Medium |
| B-02 | exhibiting the characteristic (111), (200), (220), (311), and (222) reflections | 1 | Contradicted | Minor | High |
| B-03 | No secondary crystalline phases associated with the PBA framework are … | 2 | Unsupported | Major | Medium |
| B-04 | Films deposited in KCl exhibit sharp, well-defined diffraction peaks, indicating … | 2 | Partially Supported | Major | Medium |
| B-05 | The calculated lattice parameters agree well with our previous reports … | 1 | Supported | none | Medium |
| B-06 | NaCl-derived films exhibit a systematic shift of the diffraction peaks … | 2 | Partially Supported | Major | High |
| B-07 | This effect is most pronounced for CoHCF, whose lattice parameter … | 2 | Partially Supported | Minor | High |
| B-08 | CoHCF and NiHCF display marked peak broadening, indicative of increasing … | 2 | Contradicted | Major | Medium |
| B-09 | The diffraction pattern of NaCl-derived NiHCF becomes particularly weak and … | 1 | Partially Supported | Major | Medium |
| B-10 | LiCl-derived FeHCF exhibits a slight shift toward higher 2θ values, … | 2 | Supported | none | Medium |
| B-11 | CoHCF and NiHCF could not be reproducibly electrodeposited in LiCl, … | 2 | Unsupported | Minor | Medium |
| B-12 | Films deposited in NH4 Cl exhibit intermediate structural characteristics, combining … | 1 | Partially Supported | Major | Medium |
| B-13 | The comparatively weak higher-order reflections are attributed to the combined … | 1 | Partially Supported | Minor | High |
| C-01 | KCl-derived films exhibit comparatively narrow Raman bands with well-resolved CN … | 2 | Partially Supported | Major | High |
| C-02 | NaCl-derived films show pronounced band broadening, particularly for CoHCF, where … | 2 | Contradicted | Major | High |
| C-03 | For NaCl-derived NiHCF, the CN stretching region collapses into a … | 2 | Partially Supported | Major | High |
| C-04 | LiCl-derived FeHCF exhibits moderate band broadening together with relatively small … | 1 | Partially Supported | Minor | High |
| C-05 | NH4 Cl-derived films display comparatively narrow Raman bands, suggesting relatively … | 2 | Partially Supported | Minor | High |
| C-06 | An additional CN stretching component appears in NH4 Cl-derived NiHCF … | 1 | Supported | none | High |
| D-01 | KCl-derived films exhibit comparatively dense and continuous morphologies composed of … | 1 | Partially Supported | Minor | High |
| D-02 | NaCl-derived films exhibit extensive cracking and fragmentation regardless of composition | 1 | Supported | none | High |
| D-03 | these films retain comparatively large amounts of coordinated or trapped … | 2 | Unsupported | Major | Medium |
| D-04 | Extensive cracking is observed irrespective of the supporting electrolyte, indicating … | 2 | Partially Supported | Minor | Medium |
| D-05 | these films preserve good morphological integrity, illustrating that local disorder … | 1 | Partially Supported | Minor | High |
| D-06 | LiCl-derived FeHCF exhibits a compact morphology with closely packed domains … | 1 | Partially Supported | Minor | High |
| D-07 | CoHCF exhibits the strongest electrolyte dependence, reaching its maximum thickness … | 1 | Contradicted | Minor | High |
| D-08 | NiHCF generally forms thinner and less continuous films, particularly in … | 1 | Partially Supported | Minor | High |
| D-09 | Na-containing films exhibit measurable Na incorporation, indicating that interstitial alkali … | 1 | Supported | none | Medium |
| D-10 | NaCl-derived films exhibit the highest oxygen contents | 1 | Supported | none | Medium |
| D-11 | KCl-derived films show comparatively lower oxygen incorporation and a more … | 2 | Partially Supported | Minor | High |
| D-12 | NH4 Cl-derived films remain closer to the expected framework stoichiometry | 2 | Partially Supported | Minor | Medium |
| D-13 | CoHCF suggest enhanced incorporation of coordinated water, vacancies, and local … | 2 | Contradicted | Minor | Medium |
| E-01 | the observed faradaic processes originate from the formation and redox … | 1 | Unsupported | Major | Medium |
| E-02 | KCl produces the sharpest voltammetric features, the highest peak currents, … | 1 | Partially Supported | Major | Medium |
| E-03 | LiCl produces broader peaks with significantly larger peak separation, consistent … | 2 | Partially Supported | Major | Medium |
| E-04 | NH4 Cl yields comparatively symmetric redox peaks with reduced polarization | 1 | Contradicted | Major | High |
| E-05 | KCl produced the most structurally coherent films and the most … | 1 | Unsupported | Major | High |
| E-06 | FeHCF exhibits the highest apparent exponent (𝑏 ≈ 0.71) | 2 | Partially Supported | Major | High |
| E-07 | CoHCF presents an intermediate response (𝑏 ≈ 0.55) | 2 | Partially Supported | Minor | High |
| E-08 | NiHCF exhibits a markedly lower apparent exponent (𝑏 ≈ 0.29) | 2 | Contradicted | Major | High |
| E-09 | broad, poorly defined redox peaks that progressively disappear at higher … | 1 | Partially Supported | Minor | Medium |
| E-10 | The progressive decrease in 𝑏 from FeHCF to NiHCF therefore … | 2 | Unsupported | Major | High |
| E-11 | the observed differences primarily reflect intrinsic framework-dependent transport properties | 2 | Unsupported | Major | High |
| F-01 | The Nyquist plots (Figure 8) exhibit depressed impedance responses without … | 1 | Supported | none | High |
| F-02 | charge storage is governed by coupled ion-electron transport processes | 1 | Supported | none | Medium |
| F-03 | with the impedance increasing by more than one order of … | 2 | Supported | none | Medium |
| F-04 | The fitted spectra reproduce the experimental response with relative fitting … | 2 | Contradicted | Major | High |
| F-05 | The fitted solution resistance remains nearly constant (𝑅𝑠 ≈ 18–20 … | 1 | Partially Supported | Minor | Low |
| F-06 | the transport resistance increases by almost two orders of magnitude … | 2 | Unsupported | Major | High |
| F-07 | The constant phase element exponent decreases systematically from 𝑛 = … | 2 | Unsupported | Major | Medium |
| F-08 | the fitted Warburg element indicates diffusion-related transport limitations | 2 | Unsupported | Major | High |
| F-09 | the absence of an ideal 45◦ region shows that transport … | 1 | Supported | none | Medium |
| F-10 | The low-frequency real impedance increases from approximately 2.6 × 102 … | 2 | Contradicted | Minor | Medium |
| G-01 | electrolyte identity induces structural disorder | 2 | Partially Supported | Major | High |
| G-02 | pronounced electrolytedependent variations in … defect concentration | 2 | Unsupported | Critical | High |
| G-03 | simultaneously promotes vacancy … formation, microstrain, and structural heterogeneity | 2 | Partially Supported | Major | High |
| G-04 | produce more … structurally coherent frameworks with reduced disorder | 2 | Partially Supported | Major | High |
| G-05 | increasing structural disorder broadens the distribution of local coordination environments, … | 2 | Partially Supported | Major | High |
| G-06 | the constant phase element (CPE) exponent decreases systematically with increasing … | 2 | Unsupported | Critical | High |
| G-07 | electrolyte identity controls not only lattice dimensions but, more importantly, … | 2 | Unsupported | Critical | High |
| G-08 | optimal electrochemical performance arises from a balance between structural coherence … | 2 | Unsupported | Critical | High |
| G-09 | Structural disorder broadens relaxation times and limits ion transport | 2 | Unsupported | Critical | High |
| G-10 | transport limitations are governed primarily by defect-induced disruption of ion-transport … | 2 | Unsupported | Critical | High |
| G-11 | K+ provides the most favorable balance between desolvation, electrostatic stabilization, … | 2 | Unsupported | Minor | High |
| G-12 | KCl-derived films exhibit the highest crystallographic coherence together with the … | 2 | Unsupported | Major | High |
| G-13 | structural disorder, which correlates with transport dispersion measured under identical … | 2 | Unsupported | Critical | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Garcia et al., Materials 18, 5547 (2025), paper ref [41] | full_text | corrected |
| C-002 | Simonov et al., Nature 578, 256 (2020), [19] | full_text | confirmed |
| C-003 | Cattermull, Pasta, Goodwin, Mater. Horiz. 8, 3178 (2021), [18] | full_text | confirmed |
| C-004 | Wu et al., Adv. Funct. Mater. (2024), [37] | abstract | confirmed |
| C-005 | Wu et al., ACS Appl. Energy Mater. 1, 3077 (2018), [35] | abstract | corrected |
| C-006 | Avila et al., J. Mol. Liq. 402, 124757 (2024), [14] | abstract | confirmed |
| C-007 | Córdoba-Torres et al., J. Phys. Chem. C 119, 4136 (2015), [61] | abstract | confirmed |
| C-008 | Hirschorn et al., J. Electrochem. Soc. 157, C452 (2010), [62] | abstract | confirmed |
| C-009 | Dunn, Kamath, Tarascon, Science 334, 928 (2011), [76] | abstract | confirmed |
| C-010 | Augustyn, Simon, Dunn, Energy Environ. Sci. 7, 1597 (2014), [77] | abstract | confirmed |
| C-011 | He, Powder Diffraction 18, 71 (2003), [53] | abstract | confirmed |
| C-012 | Desmau et al., ACS Omega (2026), Fe K-edge energy | full_text | confirmed |
| C-013 | Lazanas and Prodromidis, ACS Meas. Sci. Au 3, 162 (2023), EIS tutorial | full_text | corrected |
| C-014 | Phadke, Mysyk, Anouti, J. Energy Chem. 40, 31, [73] | metadata | unverified |
| C-015 | Pohlitz and Müller, Materials 15, 7491 (2022), [42] | full_text | corrected |
| C-016 | Gao et al., Energy Environ. Sci. 17, 9278 (2024), [36] | abstract | confirmed |
| C-019 | Xu et al., Nano-Micro Lett. 13, 166 (2021); record at [7] and [74] | abstract | confirmed |
| C-020 | Pasta et al., Nat. Commun. 3, 1149 (2012); record at [5] | abstract | confirmed |
| C-021 | Pasta et al., Nat. Commun. 5, 3007 (2014); title given at [5] | abstract | confirmed |
| C-022 | Yan et al., Adv. Energy Mater. 11, 2100186 (2021); record at [20] | abstract | confirmed |
| C-023 | Rodríguez-Hernández et al., J. Phys. Chem. Solids 68, 1630 (2007); record at [21] | metadata | unverified |
| C-024 | Sci. Rep. 8, 16897 (2018), stallion spermatozoa; record at [25] | abstract | confirmed |
| C-025 | Low and Walsh, Electrochim. Acta 53, 5280 (2008); record at [28] | metadata | unverified |
| C-026 | Najafpour et al., New J. Chem. 37, 2448 (2013); record at [31] | abstract | confirmed |
| C-027 | Dillon, Chem. Rev. 94, 1441 (1994); record at [33] | metadata | unverified |
| C-028 | Protein-ligand binding paper, J. Am. Chem. Soc. 137, 2608 (2015); record at [38] | abstract | confirmed |
| C-029 | La-substituted Bi0.5Na0.5VO3, Chem. Mater. 32, 4832 (2020); record at [39] | abstract | confirmed |
| C-030 | Takachi et al., Appl. Phys. Express 6, 025802 (2013); record at [48] | abstract | confirmed |
| C-031 | Hurlbutt et al., Joule 2, 1950 (2018), [32]; record at [60] | metadata | unverified |
| C-032 | Wi et al., Nano Lett. 24, 7783 (2024); record at [75] | abstract | confirmed |
| C-033 | Feldman, Feldberg, Murray, J. Phys. Chem. 91, 6558 (1987); record at [4] | metadata | unverified |
| C-034 | Itaya et al., J. Am. Chem. Soc. 104, 4767 (1982), [3] | metadata | unverified |
| C-035 | Sanjuan et al., J. Electrochem. Soc. 170, 099001 (2023), erratum to [83] | abstract | confirmed |

## Appendix C: Limits of this review

- Values from figures were read from the embedded images; peak positions to about ±0.03 degrees, widths ±0.05 degrees (less certain for weak or very narrow peaks), peak separations ±0.02 V. Statements that turn on small differences carry Medium or lower confidence.
- No raw data, fit files or supplementary material exist for the paper.
- Several references were read only as abstracts or confirmed only as records; [38], [39] and [57] were not found, and [43] was not read.
- Field knowledge used without an opened source is marked where used (CN stretching frequencies against oxidation state, solution redox couples).
- Record statements about [4], [21], [28], [33], [60] and [73] rest on bibliographic records only (C-014, C-023, C-025, C-027, C-031, C-033), and the reading of charge storage in F-02 recalls [3, 4] without re-reading them (C-033, C-034).
- Reference entries outside those listed in section 6 and Phase 1 were not all checked for title against record.
- The impedance reconstruction assumes the circuit and units as written, or the alternatives named; another undisclosed convention could change it.
