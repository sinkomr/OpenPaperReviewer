# Review of "One-Step Epitaxial Access to Rhombohedral Graphene Flat-Band States on Step-Bunched SiC"

| | |
|---|---|
| Paper | arXiv:2607.29022v1 |
| Notices on the paper | none found |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that flash annealing 4° off-axis 4H-SiC in vacuum gives stepped surfaces carrying 2 to 22 graphene layers with rhombohedral (ABC) stacking, near-Fermi-level flat bands and signs of intervalley order. The images, the ARPES trend, a flat near-E_F feature in the 17-layer film that supports the hedged flat-band assignment, and the √3×√3 peaks are visible in the data. The stronger statements are not yet established: stacking rests on one noisy six-layer region, thickness control on one location per temperature with no statistics or stated temperature calibration, and the correlated-state framing on one spectrum and one small field. The most important reason is that the thickness series, which differs widely from an on-axis vacuum-growth benchmark, is documented only by single representative images.

**In plain language.** The authors heated a tilted silicon carbide wafer and got stacks of graphene on it. Pictures show the stacks and some unusual electron behaviour. It is not yet shown how reliably the thickness or the special stacking order can be made, or that the electrons are acting collectively.

## 2. What the paper establishes

- One anneal yields a stepped surface carrying graphene (A-01), with a 17-layer film of even thickness over a step (A-03) and local images with 2, 3, 17 and 22 layers (B-04).
- ARPES weight moves to the Fermi level with annealing temperature (C-01, C-02), with a hedged screening explanation (C-03). The 17-layer data have a weakly dispersive feature near E_F (C-05) that supports the hedged assignment to rhombohedral flat-band states (C-06), and the calculation agrees with established theory (C-04, E-01).
- STM shows wide terraces (D-01), and a √3×√3 modulation with peaks at the K–K′ wavevector is present (D-04, D-05). The STS and ARPES energies overlap (D-03). The compatibility with intervalley mixing, stated with its limits, holds (D-07).
- LEED shows graphene order (A-07). The framing and background statements are sound (E-02, E-04).

The paper itself limits stacking to local signatures and states that STM/STS cannot identify the origin of the modulation.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Stacking evidence is thin (B-01, B-02)

Only one six-layer region is analysed. In the published raster the lateral period is weak. Reviewer measurement of layer-to-layer shifts gives +0.27, +0.10, +0.28, +0.18, −0.44 of a period (±0.05). Read modulo 1 this favours a same-sense, ABC-like shift over Bernal alternation, but not uniform third-period steps. The FFT has maxima near the ABC positions that stand only modestly above other maxima, and no Bernal simulation is shown. The paper limits the assignment to local signatures (p. 3); what remains open is how firmly this one region shows it. Column fits over several drift-corrected regions and a Bernal simulation would resolve it. These measurements were made on compressed published images; the raw data may do better.

#### I-2: Thickness control is not demonstrated (B-05, B-06)

Fig. 2h is captioned as mean layer number but shows the integers of single images, with no n or spread. Face, anneal time and temperature calibration are not in the main text. Vacuum growth gives coexisting thicknesses [C-002]. One UHV study on Si-face 6H-SiC saw a single layer only at 1250–1300 °C [C-001], against 2 layers at 900 °C and 17 at 1200 °C here. The benchmark used on-axis substrates, and the paper argues that off-axis surfaces grow thicker, but its own comparison does not establish that (I-3). That comparison also assumes the same face and comparable temperature readings. Area-averaged thickness on replicate samples with calibrated temperature would settle it.

#### I-3: Why the off-axis film is thick is not shown (A-05)

One on-axis image, grown under conditions described only as "comparable", is the control. Surface temperature, polar face and location-to-location variation are not excluded. Co-annealed substrates with measured temperature and thickness at many locations would test it.

#### I-4: The 13.4 meV reconstruction rests on one pair of maxima in one curve (D-02)

The pair is two of a series of maxima at about −31, −17, −3, +12 and +41 mV, and the suppression between them is centred near −10 mV, not at E_F. The two are the tallest, but no spectral statistics show that they are a feature distinct from the series. Spatially resolved spectra would settle it.

#### I-5: Correlated flat-band platform is not established (E-05)

No temperature, doping or field dependence isolates an interaction effect, and the conclusion drops the caveat that p. 4 states. Flat bands in epitaxial five-layer rhombohedral graphene on SiC (3C-SiC(111) on 2° off-axis 6H-SiC) were reported in 2015 [C-004].

## 4. Minor and cosmetic points

- A-02: step-height standard deviation given as 1.7, 1.76 and 1.8 nm.
- A-04: conditions of the on-axis control are unstated.
- A-06: step-edge Si escape has literature support, but enhanced local carbon accumulation is not measured; Fig. 1d shows the same thickness on flat and sloped parts.
- A-08, B-03, D-06: Supplementary Figs. S1–S4 are not available.
- A-09: the general step-geometry principle is not tested here.
- E-03: reference 31 reports Bernal trilayer with no ABC [C-003] and should not be listed among rhombohedral reports.
- C-06: no Bernal calculation, overlay, resolved subbands or resolution is given for the 17-layer comparison.
- D-04: the √3 peaks are unequal along the three directions and come from one field of about 4 nm. With the 5 Å scale bar the graphene lattice constant comes out near 0.28–0.29 nm, so the scan calibration or the bar appears wrong by about 15–18%.
- The 1050 °C, five-layer sample appears in ARPES but has no STEM image.

## 5. Concerns raised at intake

None (standard review).

## 6. References

Reference 31 does not support its use. References 28 and 29 support theirs (abstracts). Reference 34 and references 37 and 38 support narrower statements (abstracts). Reference 35 could not be judged from its abstract. References 1 and 4 support the theory. Reference 36 was not checked.

## 7. Methods

Layer counting in the images and the √3 peak geometry are sound. Gaps: growth calibration and replication, quantitative stacking analysis, ARPES conditions and a Bernal comparison, STM length calibration and statistics, and an unavailable supplement.

## 8. What would settle the open questions

1. Area-averaged thickness and ABC fraction (Raman mapping, ARPES subbands) on replicate samples with calibrated temperature and stated face.
2. Fitted column positions from several STEM regions, with ABC and Bernal simulations.
3. Many STS spectra and larger calibrated maps at several sites.
4. Temperature or doping dependence of the spectral feature.
5. Co-annealed on-axis and off-axis pieces.

No finding is Critical. Items 1 and 2 address the most consequential Major findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: one anneal gives steps and graphene | established |
| B-01: local ABCABC registry | established in part |
| B-05: thickness tuned by temperature | established in part |
| C-01: weight moves to E_F | established |
| C-06: assignment to ABC flat band | established |
| D-02: 13.4 meV reconstruction | established in part |
| D-04: √3×√3 Kekulé-like modulation | established |
| D-07: compatible with intervalley mixing | established |
| E-05: platform for correlated flat-band states | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Flash annealing under ultrahigh vacuum simultaneously produces directional macrosteps… | 2 | Supported | none | Medium |
| A-02 | Atomic-force-microscopy topography yields a mean macrostep height of 6.2… | 1 | Partially Supported | Minor | High |
| A-03 | Cross-sectional STEM shows a conformal 17-layer graphene film across… | 2 | Supported | none | Medium |
| A-04 | an on-axis 4H-SiC control treated under comparable graphitization conditions… | 1 | Partially Supported | Minor | Medium |
| A-05 | This control establishes that ultrahigh-vacuum flash annealing alone is… | 2 | Partially Supported | Major | Medium |
| A-06 | Relative to flat terraces, which are rapidly passivated by… | 2 | Partially Supported | Minor | Medium |
| A-07 | The LEED pattern contains ordered graphene diffraction features and… | 1 | Supported | none | Medium |
| A-08 | Raman spectra provide complementary information on the multilayer graphitic… | 1 | Cannot Evaluate | Minor | High |
| A-09 | crystallographically defined step geometries can couple interfacial growth to… | 3 | Unsupported | Minor | Medium |
| B-01 | In the representative six-layer region in Fig. 2a, the… | 3 | Partially Supported | Major | Medium |
| B-02 | The observed registry and the stacking-sensitive diffraction features agree… | 3 | Partially Supported | Major | Medium |
| B-03 | Additional fast Fourier transform (FFT) and inverse-FFT analyses provide… | 2 | Cannot Evaluate | Minor | High |
| B-04 | Representative cross-sectional STEM images show graphene thicknesses of 2… | 3 | Supported | none | Medium |
| B-05 | The thickness is tuned from bilayer to more than… | 3 | Partially Supported | Major | Medium |
| B-06 | The temperature-dependent layer-number statistics are summarized in Fig. 2h.… | 2 | Unsupported | Major | High |
| C-01 | With increasing annealing temperature and representative local thickness, the… | 2 | Supported | none | High |
| C-02 | showing a shift of the charge-neutrality-point spectral weight towards… | 1 | Supported | none | High |
| C-03 | Its systematic upward shift is consistent with progressive screening… | 1 | Supported | none | Medium |
| C-04 | Tight-binding calculations for 17-layer rhombohedral graphene yield pronounced surface-band… | 1 | Supported | none | Medium |
| C-05 | the experimental spectra develop an increasingly prominent, weakly dispersive… | 2 | Supported | none | Medium |
| C-06 | The momentum-resolved EDCs of the 17-layer film follow the… | 2 | Supported | none | Medium |
| D-01 | Large-area topography reveals terraces extending over more than 100… | 1 | Supported | none | High |
| D-02 | At 4.2 K, a representative dI/dV spectrum shows two… | 2 | Partially Supported | Major | Medium |
| D-03 | This reconstruction occurs within the same energy range as… | 1 | Supported | none | Medium |
| D-04 | Atomic-resolution topography and differential-conductance mapping further reveal a commensurate… | 2 | Supported | none | Medium |
| D-05 | The corresponding Fourier transforms contain inner peaks rotated by… | 1 | Supported | none | High |
| D-06 | Bias-dependent conductance maps show that the inner peaks remain… | 2 | Cannot Evaluate | Minor | High |
| D-07 | The coexistence of a low-energy spectral reconstruction and a… | 3 | Supported | none | Medium |
| E-01 | In ABC-stacked N-layer graphene, the low-energy chiral bands near… | 1 | Supported | none | Medium |
| E-02 | direct, transfer-free epitaxial access to thickness-tunable multilayers remains limited.… | 1 | Supported | none | Medium |
| E-03 | Rhombohedral graphene has been reported through SiC graphitization, curvature-assisted… | 1 | Partially Supported | Minor | High |
| E-04 | A recent independent study established step geometry–guided growth of… | 1 | Supported | none | Medium |
| E-05 | This one-step, transfer-free approach establishes step-bunched SiC as an… | 3 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | K. V. Emtsev, Th. Seyller, F. Speck, L. Ley, P. Stojanov, J. D. Riley, R. G. C. Leckey, Initial stages of the graphite-SiC(0001) interface formation studied by photoelectron spectroscopy (arXiv preprint, 2006) | full_text | confirmed |
| C-002 | K. V. Emtsev et al., Atmospheric pressure graphitization of SiC(0001): a route towards wafer-size graphene layers (arXiv preprint, 2008) | full_text | confirmed |
| C-003 | Hajlaoui et al., High Electron Mobility in Epitaxial Trilayer Graphene on Off-axis SiC(0001), Sci. Rep. 6, 18791 (2016) | full_text | confirmed |
| C-004 | Pierucci et al., Evidence for Flat Bands near the Fermi Level in Epitaxial Rhombohedral Multilayer Graphene, ACS Nano 9, 5432 (2015) | abstract | confirmed |
| C-005 | Norimatsu and Kusunoki, Selective formation of ABC-stacked graphene layers on SiC(0001), Phys. Rev. B 81, 161410 (2010) | abstract | confirmed |
| C-006 | Henck et al., Flat Electronic Bands in Long Sequences of Rhombohedral-stacked Multilayer Graphene (arXiv preprint, 2017) | full_text | confirmed |
| C-007 | Liao et al., Promoting and imaging intervalley coherent order in rhombohedral tetralayer graphene on MoS2 (arXiv preprint, 2024) | full_text | confirmed |
| C-008 | Zhao et al., Step geometry-guided growth of rhombohedral graphene, Science 393, 422 (2026) | abstract | confirmed |
| C-009 | Sun et al., Si diffusion path for pit-free graphene growth on SiC(0001), Phys. Rev. B 84, 195455 (2011) | abstract | confirmed |
| C-010 | Kageshima et al., Stability and reactivity of steps in the initial stage of graphene growth on the SiC(0001) surface, Phys. Rev. B 88, 235405 (2013) | abstract | confirmed |
| C-011 | Min and MacDonald, Chiral decomposition in the electronic structure of graphene multilayers, Phys. Rev. B 77, 155416 (2008) | abstract | confirmed |
| C-012 | Kopnin, Heikkilä and Volovik, High-temperature surface superconductivity in topological flat-band systems, Phys. Rev. B 83, 220503 (2011) | abstract | confirmed |
| C-013 | Yazdi, Iakimov and Yakimova, Epitaxial Graphene on SiC: A Review of Growth and Characterization, Crystals 6, 53 (2016) | abstract | confirmed |
| C-014 | Emtsev et al., Interaction, growth, and ordering of epitaxial graphene on SiC{0001} surfaces, Phys. Rev. B 77, 155303 (2008) | abstract | confirmed |

## Appendix C: Limits of this review

- The Supplementary Information (Figs. S1–S4, methods, temperature calibration) was not available.
- Raw images and spectra were not available; measurements were made on the published rasters.
- Several sources were read only as abstracts: references 1, 4, 28, 29, 34, 35, 37, 38 and Emtsev et al. 2008. No finding rests on reference 35, whose abstract did not settle the point. Some repository hosts were not reachable.
- Reference 36 and most background references were not checked.
- The polar face is unstated; benchmark comparisons assume Si-face.
