# Review of "Comprehensive Characterization and Optoelectronic Significance of Ho3+ and Cr3+ Co-doped ZnAl2O4 Spinels"

| | |
|---|---|
| Paper | arXiv:2612.27310v1 (listed as the accepted version of Dalton Trans. 53, 7721 (2024), doi:10.1039/D4DT00198B) |
| Notices on the paper | none found on the arXiv listing or the Crossref record; the publisher's page was not reachable |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports the synthesis and characterization of ZnAl1.99-xHoxCr0.01O4 powders with x = 0 and 0.001. It shows that both are cubic spinels with some ZnO, and that they carry the absorption, excitation and EPR features expected of Cr3+. It does not show that Ho is in the lattice. The features assigned to Ho3+ also appear in the Ho-free sample, and the reported Cr and Ho contents are about 40 times the nominal ones. The 0.58 eV difference in band gap comes from fitting the two samples over different energy windows. The drawn Urbach fits give values that differ from those quoted, in the reverse order. The claims about traps, the cause of disorder and device use have no supporting measurement.

**In plain language.** The authors made two ceramic powders, one with a very small amount of holmium. The measurements show the basic material was made, but not that holmium entered it or changed it. Several numbers in the text do not match the paper's own graphs and tables.

## 2. What the paper establishes

- Both samples are Fd-3m spinels with a ZnO second phase, quantified by two-phase Rietveld refinement with small residuals (A-02, A-03). The route is described (A-01).
- The powders are agglomerated irregular grains (B-01) of similar XRD crystallite size, about 70 nm.
- A broad Cr3+ 4A2g → 4T2g band near 532 nm (E-02), with the expected companion band, supports Cr3+ on octahedral sites (A-04).
- EPR shows two resonances in both samples (F-01), with separate traces for the two, and no Ho3+ line, which the paper reports plainly (F-04).

## 3. Main problems

### 3.1 Critical

#### I-1: Ho3+ incorporation and its f-f lines are not shown (A-05, E-04)

The inset labelled with Ho3+ transitions carries the legend "x=0", the sample without Ho. The main x = 0 curve also has the same small structures as the x = 0.001 curve, so the finding does not depend on the legend alone. In a Ho3+ crystal the corresponding bands lie near 454, 476, 488, 541 and 647 nm [C-001]; the paper's 500 and 528 nm are 12–13 nm off 5F3 and 5F4+5S2. The nominal Ho content is 0.09 wt%. The EDS value of 1.24 at.% is 37 times nominal and so cannot serve as evidence (I-6). Resolution: matched-baseline spectra or Ho3+ emission, plus ICP analysis.

![Figure 10 of the paper: the inset with the Ho3+ labels has the legend x=0](figures/fig10_inset_legend.png)

*What to look at: the inset legend, and the ripple near 478 nm in the blue (x=0) curve. From Fig. 10 (second figure so numbered) of Elhamdi et al., arXiv:2612.27310v1; cropped.*

#### I-2: The band-gap difference follows from the fit window (D-02, D-01, D-03)

The x = 0.001 gap (3.12 eV) is extrapolated from the steep rise at 3.15–3.37 eV; the x = 0 gap (3.70 eV) from 4.0–4.15 eV. Fitting the x = 0 curve of the same figure over 3.10–3.35 eV gives 3.02–3.04 eV. Treated alike, the two samples differ by about 0.1 eV in the opposite direction, which is within the precision of this reading and fit. Polycrystalline ZnAl2O4 is reported at 3.8–3.9 eV [C-005], so the 3.1 eV edge may not be the host gap (D-01), and the proposed link between gap and particle size has nothing to explain (D-03). Resolution: both samples and undoped ZnAl2O4 to at least 5 eV, Kubelka-Munk, one fit rule.

![Figure 9 of the paper with an added extrapolation of the x=0 curve](figures/fig9_same_window.png)

*What to look at: the red dashed line, the x = 0 curve extrapolated as the x = 0.001 curve was. From Fig. 9 (first so numbered) of Elhamdi et al., arXiv:2612.27310v1; cropped, with this review's line and note added.*

#### I-3: EPR identifies no trap (F-02, F-03)

Section 3.10 lists kinds of traps that could exist and methods that could find them; neither DLTS nor TSC was done, and no line is assigned to a trap. The line at g = 3.84 is where Cr3+ in ZnAl2O4 normally appears [C-002], so it does not indicate additional emission centres; amplitudes from two uncalibrated powder loadings cannot be compared. Resolution: spectrum simulation and thermoluminescence or light-induced EPR.

#### I-4: Disorder, Urbach energies and their cause (D-07, D-05, D-06)

The quoted Urbach energies are 325 meV (x = 0) and 275 meV (x = 0.001). The fit lines drawn in the paper's own plot have inverse slopes of about 245 and 370 meV (±10 meV reading). A broad tail is visible, but powder reflectance effects are not excluded. With no undoped or Cr-free sample, and no measurement of defect concentration, the attribution to Cr3+ and Ho3+ cannot be made. Resolution: release α(E) and fit output; add controls.

#### I-5: Device relevance is not tested (G-01)

No emission yield, lifetime, electrical or device measurement is reported. The one citation offered for the value of a broad gap [22] concerns, by its title, a different compound and was not opened [C-011].

### 3.2 Major

#### I-6: The EDS composition cannot be right (B-05)

Table 2 gives Cr 12.6–13.0 % and Ho 1.24 % of the cations; nominal values are 0.33 % and 0.033 %. Al/Zn is 1.3 against 2.0. The plotted spectra show almost no Cr K peak. Resolution: ICP or standards-based analysis. (A possible source of the Cr value is overlap of Cr L with O K; this is a hypothesis.)

#### I-7: Crystal-field analysis (E-03, E-06, E-07, E-08)

The PLE positions in the text (392, 395 nm) differ from the Fig. 11 labels (405, 417 nm). Using the labels, B falls from about 650 to 546 and 501 cm⁻¹. B, C, α and ζ rest on two energies per sample and an assumed common reduction factor. The "good agreement" is with the two fitted levels; the calculated 2E level (722–734 nm) misses the Cr3+ R line near 687 nm [C-002, C-003], next to the 688 nm the paper itself monitors. A Ho-induced change in Dq is not shown, and only about 0.3 % of Cr ions would have a Ho neighbour. Resolution: publish the spectra, fit C to the R line.

#### I-8: The bonding conclusion is inverted (E-09)

h = (B0−B)/(B0 k) grows as B is reduced, which the paper attributes to covalency. A high h therefore means more covalent, not more ionic, bonding [C-004].

#### I-9: Direct transition not independently confirmed (D-04)

The exponent test uses the gap obtained by assuming a direct transition. The data are compatible with that assumption over a narrow window. Resolution: fit exponent and gap together, or compare direct and indirect analyses.

## 4. Minor and cosmetic points

- A-06: Fig. 3 gives the smaller crystallite size for x = 0.001 (about 67 against 71 nm with K = 0.9), the reverse of 68 and 66 nm.
- A-07: these are crystallite sizes, not particle sizes.
- B-03: the sentence inferring purity from EDS conflicts with the 4.76 and 1.50 % ZnO that the paper itself reports from XRD.
- B-02: 304 and 399 nm are Lorentzian modes; histogram means are about 0.45 and 0.44 µm.
- B-04: only composite element maps are shown.
- C-01: the 200 and 522 cm⁻¹ Raman modes are absent at x = 0.001, unexplained.
- C-02: the text gives the 416 and 658 cm⁻¹ symmetries in the reverse order of Table 3.
- C-03: Eq. 2 implies four infrared-active T1u modes, not one.
- C-04: Ho–O and Cr–O vibrations cannot be identified.
- E-01: a 3.38 eV shoulder cannot be band-to-band if the gap is 3.70 eV.
- E-05: the 1 % Dq difference has no uncertainty.
- E-10: Fig. 13 has one line, at Dq/B = 2.62, not two at 2.90 and 2.84.
- Presentation: two figures are numbered 9 and two 10; Fig. 10 (first) labels a curve "x = 0.01"; Table 4 contains "[ref precedent]"; Table 5 lists C/C0 as 707–719 instead of 0.707–0.719; section numbers jump from 3.7 to 3.10; "4s24p6" should be 5s25p6 (recalled).
- Reference list: [16] year, [24] first author, [43] year and [15] volume and pages differ from the records.
- The data statement says no datasets were generated, which an experimental study cannot support.

## 6. References

[11] supports the description of the prior study in part (its abstract does not mention the Urbach energy or Tauc analysis) and reports the R line near 687 nm (abstract only). [45] was read only as an abstract, which does not address Ho3+ resonances. [5], [19], [22], [27], [39], [40], [42], [43] and [44] could not be read well enough to judge; none was found retracted or corrected in the records checked.

## 7. Methods

Sound: two-phase Rietveld refinement; two separate EPR measurements; a standard route to Dq. Gaps: composition not verified; reflectance processing and fit windows unstated or unequal; no undoped or Cr-free control and no replicates; weak features assigned without comparison to the Ho-free sample; no uncertainties; EPR not analysed; PLE instrument not described; no data or code.

## 8. What would settle the open questions

1. ICP analysis of both powders (smallest set, with 2 and 3).
2. Raw reflectance for both samples and undoped ZnAl2O4, converted and fitted by one rule (band gap, Urbach, disorder).
3. Matched-baseline absorption and Ho3+ emission (incorporation).
4. Thermoluminescence or light-induced EPR (traps).
5. PLE data with the R line used to fix C.
6. A Ho concentration series with replicates, and a device-relevant figure of merit.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: both samples are cubic Fd-3m spinels | established |
| A-05: Ho3+ incorporated in the spinel | not established |
| D-01: gap 3.12 eV (x=0.001) | established in part |
| D-02: gap 3.70 eV (x=0) | not established |
| D-04: direct transition confirmed | established in part |
| D-07: disorder caused by Cr3+ and Ho3+ | not established |
| E-02: Cr3+ d-d band | established |
| E-04: Ho3+ 4f-4f peaks | contradicted |
| F-02: EPR shows types of traps | not established |
| G-01: significance for optoelectronics | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Solid-state synthesis | 1 | Supported |  | High |
| A-02 | Cubic spinel | 1 | Supported |  | High |
| A-03 | ZnO minor phase | 1 | Supported |  | High |
| A-04 | Cr3+ on octahedral site | 1 | Supported |  | Medium |
| A-05 | Ho3+ incorporated | 2 | Unsupported | Critical | High |
| A-06 | Sizes 66 and 68 nm | 1 | Contradicted | Minor | High |
| A-07 | Ho negligible for size | 1 | Partially Supported | Minor | Medium |
| B-01 | Agglomerated grains | 1 | Supported |  | High |
| B-02 | Particle sizes 304, 399 nm | 1 | Partially Supported | Minor | High |
| B-03 | Constituents and purity | 2 | Contradicted | Minor | High |
| B-04 | Homogeneous distribution | 1 | Partially Supported | Minor | Medium |
| B-05 | EDS composition | 2 | Contradicted | Major | High |
| C-01 | Raman matches literature | 1 | Partially Supported | Minor | Medium |
| C-02 | 416/658 assignment | 1 | Contradicted | Cosmetic | High |
| C-03 | One IR-active mode | 1 | Contradicted | Minor | High |
| C-04 | IR band assignment | 1 | Partially Supported | Minor | High |
| D-01 | Gap 3.12 eV | 2 | Partially Supported | Major | Medium |
| D-02 | Gap 3.70 eV | 2 | Unsupported | Critical | High |
| D-03 | Gap falls with size | 2 | Unsupported | Major | High |
| D-04 | Direct transition | 2 | Partially Supported | Major | High |
| D-05 | Urbach energies | 2 | Contradicted | Major | High |
| D-06 | Significant disorder | 2 | Partially Supported | Major | Medium |
| D-07 | Disorder due to Cr, Ho | 2 | Unsupported | Critical | High |
| E-01 | 367 nm band-to-band | 1 | Partially Supported | Minor | Medium |
| E-02 | 532 nm Cr3+ band | 1 | Supported |  | High |
| E-03 | PLE positions | 1 | Contradicted | Major | High |
| E-04 | Ho3+ peaks | 2 | Contradicted | Critical | High |
| E-05 | Dq lower with Ho | 1 | Partially Supported | Minor | Medium |
| E-06 | B, C, α, ζ | 2 | Unsupported | Major | High |
| E-07 | Theory agrees with experiment | 2 | Contradicted | Major | High |
| E-08 | Ho changes Dq | 2 | Unsupported | Major | High |
| E-09 | Ionic bonding | 2 | Contradicted | Major | High |
| E-10 | Tanabe-Sugano lines | 1 | Contradicted | Minor | High |
| F-01 | g = 3.84 and 1.99 | 1 | Supported |  | High |
| F-02 | Types of traps | 2 | Unsupported | Critical | High |
| F-03 | Additional emission centres | 2 | Unsupported | Major | High |
| F-04 | No Ho3+ EPR line | 1 | Supported |  | Medium |
| G-01 | Optoelectronic significance | 2 | Unsupported | Critical | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Kaczkan & Malinowski, Materials 2021 | full_text | confirmed |
| C-002 | Omondi et al., arXiv:2610.14262 | full_text | confirmed |
| C-003 | Elhamdi et al., Dalton Trans. 2023 [11] | abstract | confirmed |
| C-004 | Poncet et al., J. Am. Chem. Soc. 2025 | full_text | confirmed |
| C-005 | Amghar et al., RSC Adv. 2022 | full_text | confirmed |
| C-006 | Popa et al. 2013 [45] | abstract | unverified |
| C-007 | Mguedla et al. 2021 [42] | metadata | unverified |
| C-008 | Lorenzi et al. 2006 [43] | metadata | unverified |
| C-009 | Zhang et al. 2018 [44] | metadata | unverified |
| C-010 | Seeber et al. 1994 [40] | metadata | unverified |
| C-011 | Kalyanaraman et al. 2016 [22] | metadata | unverified |
| C-012 | Elhamdi et al., J. Lumin. 2023 [5] | metadata | unverified |
| C-013 | Fang et al. 2002 [19] | abstract | unverified |
| C-014 | Motloung et al. 2018 [27] | metadata | unverified |
| C-015 | Menon et al. 2017 [39] | metadata | unverified |

The checklist cards cite their own benchmarks; this review relies on them only for the questions asked, not for any finding.

## Appendix C: Limits of this review

- The published article was not compared with v1 (publisher HTTP 403; repository host unreachable).
- References [5], [19], [22], [27], [39], [40], [42], [43], [44], [45] were not read in full; searches were OpenAlex and arXiv, and listed repository copies were blocked by the session's network settings. No verdict of Contradicted or severity of Critical rests on them.
- C-002 is a preprint.
- Values read from plots carry reading uncertainty; the D-02 refit traces the plotted curve, not the raw data.
- The EDS detection limit, lamp emission lines, ZnO gap, typical f-f host shifts and the Ho3+ relaxation argument are recalled and unverified; no verdict rests on them alone.
- No raw data, code or supplementary material exists for this paper.
