# Review of "Hydrogen-induced modification of the local charge density in MnSb2Te4"

| | |
|---|---|
| Paper | arXiv:2611.04649 v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-23 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: high |
| Tool | Claude Code 2.1.356 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports static and time-resolved ARPES, resonant photoemission and XPS on ferromagnetic (FM) and antiferromagnetic (AFM) MnSb2Te4 before and after immersion in HCl, and concludes that hydrogen binds near specific lattice sites, changes the local charge density and acts as a selective dopant. The basic photoemission observations stand: a p-type valence band, two pumped-electron regions, and spectra that differ between treated and untreated crystals. The interpretation goes further than the data. The single most important reason is that hydrogen is never detected or shown to have entered the measured crystals, and no control separates hydrogen from the other effects of acid immersion, so a difference between two crystals cannot be assigned to hydrogen at a particular site. Several specific statements also conflict with the paper's own figures or numbers (C-07, C-11, E-05) or with its sources (B-08, B-09). Hydrogen doping of MnSb2Te4 itself is supported by earlier work (Ref. [18]), which is why the headline claims are judged established in part rather than not established.

**In plain language.** The researchers soaked a magnetic material in acid to put hydrogen into it, then used light to see how its electrons had changed. The measurements differ before and after. They do not show that hydrogen caused all of the difference, or where the hydrogen went. Some of the numbers quoted in the text do not match the plots.

## 2. What the paper establishes

- The valence band crosses the Fermi level in these crystals, consistent with p-type transport in earlier work (B-01). The polarization dependence of the bands is an ordinary matrix-element effect (B-02).
- No rigid band shift larger than a few tens of meV is seen after treatment (B-07).
- Resonant photoemission locates Mn 3d weight near 0.5 and 3.2 eV binding energy, with a faint deeper feature (B-10).
- Pumping populates a region at the Fermi level and one about 0.5 eV above it (C-01). The as-grown upper-region signals decay with about 2.4 ps (C-03), and the near-Fermi-level window decays faster than the upper one (C-13).
- The background statements about antisite levels, magnetic ground states and earlier hydrogenation work agree with the sources opened (A-01 to A-04), and the two-component Mn 2p assignment follows published work on this compound (E-08).

Methods done well, as far as they go: two compositions measured before and after treatment; cleaving in vacuum after immersion, which exposes a fresh surface; instrument resolutions stated; fit uncertainties printed with the time constants, and the plotted fit curves reproduce the printed values; and two photon energies for the core levels, which is what makes the Sb 3d and Sb 4d mismatch visible (methods topics 1, 3, 4).

## 3. Main problems

### 3.1 Critical

No claim was graded Critical.

### 3.2 Major

#### I-1: Hydrogen uptake is neither verified nor controlled (A-07, F-03)

Crystals were immersed in HCl for 46 h (FM) and 93 h (AFM). No concentration, rinse, delay, hydrogen detection, carrier density or magnetization of the measured crystals is reported (A-07). Ref. [18] defined its procedure on exfoliated flakes and devices and checked it by transport and magnetization; Ref. [26] used mass spectrometry and notes that HCl also removes native oxide. The broad statement that the work provides a basis for controlling electronic and magnetic properties rests on one material, one dose per composition and no magnetic measurement (F-03). Resolution: magnetometry, Hall data and a hydrogen depth profile on pieces of the same crystals, a dose series and a dehydrogenated control.

#### I-2: No measurement here locates hydrogen or charge at a lattice site (B-06, F-01)

The title and abstract state a local modification and site-specific binding. The evidence is a momentum-integrated difference spectrum and unfitted core levels, neither of which locates hydrogen (B-06, F-01). Earlier XPS and DFT in Ref. [18] place hydrogen mainly at Mn on Sb sites in Mn-H-Te units, next to Te, so the data are compatible with site-specific binding without revealing it. Resolution: DFT of candidate sites predicting the observed changes, or a site-sensitive probe.

#### I-3: The doping picture does not follow from the observations (B-09, F-02, F-04)

The paper explains the absent band shift by saying that hydrogen spread through the bulk pins the chemical potential (B-09). Removing a surface field does not stop a bulk donor from moving the chemical potential: Refs. [26] and [18], both used by the paper, report that bulk hydrogenation moves it or lowers the hole density. With no shift observed and no carrier density measured, selective doping (F-02) and compensation of acceptor defects (F-04) are not shown by this work, though electron donation by hydrogen is reported in Ref. [18]. A small shift from limited uptake, hydrogen loss before measurement or a large density of states would explain the null result. Resolution: Hall carrier density before and after, converted into an expected shift.

#### I-4: Static spectral-weight changes cannot yet be assigned (B-04, B-05, B-11, D-02)

In Fig. 1g the treated crystal has more weight near the Fermi level and less near 9 eV; values read from the figure give a change of about 1.36 in the ratio of the two, independent of normalization. One untreated and one treated cleave cannot attribute it to hydrogen or to a transfer of weight (B-04). The normalization is not stated; equal-area normalization would force the zero sum presented as conservation (B-05). Resonant data are shown for one sample state only, so they do not show that the affected states are Mn 3d (B-11). Higher intensity does not identify which defect hydrogen touches or show that states were added (D-02). Resolution: stated normalization, several cleaves, and resonant photoemission of both states.

#### I-5: The second Sb 3d component is unlikely to be antisite antimony (E-05, E-06, E-07)

A two-component fit made for this review, from the vector curves of Fig. 5c, puts about half of the Sb 3d signal of the untreated sample in the upper component. At the paper's largest antisite level, 40% of Mn sites, antisite Sb is at most about 19% of all Sb in Mn0.93Sb2.07Te4, and Sb 4d shows at most about a tenth (E-05). Oxidized Sb on the measured cleave or spot is an ordinary explanation: Ref. [8] assigns shoulders at 539.0 and 530.0 eV in this compound to Sb-O bonds. The paper argues that UHV cleaving excludes it but shows no O 1s or survey spectrum. The weak feature in Sb 4d counts against a uniform oxide film too, so the origin is open. The passivation reading of its disappearance depends on the assignment (E-06), and absence from Sb 4d does not establish a bulk origin (E-07). Resolution: O 1s, survey and photon-energy or angle series on fresh cleaves.

#### I-6: Core-level changes are not tied to hydrogen or to sites (E-01, E-02, E-04)

Line shapes differ, most clearly for Sb 3d and Te 3d, but without fits, energy reference or control, differences between cleaves or spots remain open (E-01). The Mn 2p maxima move to lower binding energy, by about 0.5 to 1.0 eV (2p3/2) and 1.0 to 1.6 eV (2p1/2) depending on smoothing, but without a fit this does not establish more electron density on Mn, and Ref. [8] assigns the lower-energy component to broken Mn-Te bonds (E-02). Te 3d narrows, from about 1.34 to 0.88 eV, while Te 4d changes much less, and no two-site fit shows a relative shift (E-04). Resolution: constrained fits of all levels from the same spot.

#### I-7: The composition-dependent transient response is confounded (D-03, D-04, D-05)

The plotted signal at the upper energy does change by about 0.54 (FM) and 2.7 (AFM), which confirms the paper's arithmetic. But the pump fluence of each dataset is not stated (20 and 400 µJ/cm2 are both listed), the immersion times differ by a factor of two, and there is one dataset per state (D-03, D-04). Transient intensity is population times matrix element over a small background, so it does not count states (D-05). Resolution: equal dosing, matched fluence, raw intensities and repeats.

#### I-8: The quoted gaps are not band gaps (C-05, C-08)

E1 is the population at the Fermi level, and the valence band crosses the Fermi level, so its maximum lies higher and was not measured. E2 - E1 is therefore about the conduction-band energy above EF, and the gap would be smaller (C-05). Tunnelling data in Ref. [10] on other crystals put the gap near 0.4 eV with the valence-band top 0.2 eV above EF. The stated small change with hydrogen concerns the same quantity, has no uncertainty and is not a gap change (C-08). Resolution: locate both band edges with uncertainties.

#### I-9: Not all changes in the dynamics are minor, and fluences are unstated (C-09)

The slow constants change modestly (FM 2.35 to 2.6 ps, AFM 2.4 to 3.10 ps), but the near-Fermi-level FM constant rises from 0.57 to 0.97 ps, the hole constants are too uncertain to compare, and the fluence of each dataset is not stated. Resolution: fluence-matched traces for all four states and a dose series.

## 4. Minor and cosmetic points

- Electron doping moves bands to higher, not lower, binding energy; the cited Ref. [32] shows this (B-08).
- No rise time is fitted, so thermalization within about 150 fs by electron-electron scattering is not shown, though the traces do not exclude that time scale (C-02).
- The text says recombination is unchanged in FM and slower by 1 ps in AFM; Fig. 3 gives 2.35 to 2.6 ps (FM upper trace), 0.57 to 0.97 ps (FM near-Fermi-level trace) and a 0.7 ps change for AFM (C-11).
- The explanation of the larger AFM effect rests on a saturation assumption the paper states and does not test, and links elastic scattering to population lifetime (C-12).
- Hydrogen next to Te is supported by the Mn-H-Te units of Ref. [18], not by these data (D-06).
- The introduction's attribution to Mn-Sb defect concentration has no defect measurement, and Sec. III itself says that mechanism alone cannot explain the opposite trends (D-07).
- The gap difference is 67 meV, not 100 meV, and Ref. [10] reports equal gaps for its two compositions (C-07). The change with hydrogen is 20 and 30 meV without uncertainties (C-10).
- Hole time constants of 1.4±0.9 and 2.3±1.7 ps cannot identify a recombination channel (C-04).
- "Never observed" cannot be established (A-05); Ref. [18] already used XPS on this material, so "first spectroscopic study" needs narrowing (A-06).
- The orbital statement relies on a calculation for the Bi compound (B-03). The flat band keeps its position but loses a little intensity (B-12). Higher V1 and V2 weight is seen as plotted, with unstated normalization (D-01). The Mn satellite shifts and prominence are not quantified (E-03).
- The comparison with Xi et al. could not be checked (C-06).
- Fig. 3 legends swap E1 and E2 relative to the brackets; Fig. 5 caption panel letters do not match the panels; "Fig. 4" is cited where Fig. 3 is meant; Fig. 1e is labelled 77 K while the methods give other temperatures; conduction-band energies above EF are called binding energies; reference entries [2], [4] and [22] are garbled (methods topic 6).

## 6. References

- Ref. [18] supports the background statements and electron donation by hydrogen in this compound; as a protocol it covers flakes and devices.
- Ref. [26] supports hydrogenation by HCl and H-Te coordination in related tellurides; it conflicts with the pinned-chemical-potential argument.
- Ref. [10] supports the antisite levels and magnetic trend; it does not support attributing the gap difference to Mn content.
- Ref. [32] supports that doping moves the chemical potential and contradicts the stated direction of the band shift.
- Ref. [33], a graphene review, supports electron donation by adsorbed potassium and the resulting Fermi-level shift; it does not discuss the surface 2D electron gas or band bending.
- Refs. [9], [8] support the defect types and Mn 2p assignment (Ref. [8] also assigns Sb 3d shoulders like the paper's second component to Sb-O bonds); [1] and [30] support the orbital statement only in part.
- Refs. [34] and [35] were read as abstracts only; the gap values of [35] could not be checked.
- Ref. [25] was not located.

No retraction or correction notice was found on the references checked by DOI.

## 7. Methods

1. Hydrogenation: a cited protocol with stated immersion times and a fresh cleave, but no verification of uptake and no control.
2. Intensity comparisons: normalization not stated; difference curve drawn at a different scale without saying so.
3. Time-resolved ARPES: resolutions and fit uncertainties given; fluence per dataset and fit model not given.
4. Core levels: two photon energies, but no fits, energy reference, survey or O 1s.
5. Replication: one dataset per state; composition and immersion time change together.
6. Consistency: several mismatches between text, figures and captions.
7. Availability: no data or code statement.

## 8. What would settle the open questions

No claim is Critical, so no set is marked for that purpose. Most decisive first:

1. Show hydrogen in the measured crystals (depth profile) and its effect (Hall carrier density, magnetization) before and after.
2. Equal immersion times for both compositions, a dehydrogenated or non-acid control, and at least three cleaves per state.
3. O 1s, survey and Cl 2p spectra, with constrained fits of all core levels at two or more photon energies or angles.
4. Fluence for every trace, a fluence series, the fit function and raw intensity maps.
5. Stated normalization of the photoemission spectra, and resonant photoemission of both states.
6. DFT of candidate hydrogen sites compared with the measured spectral and core-level changes.
7. An independent measurement of both band edges.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-04: Spectral weight moves from 8.5 eV toward EF and Mn 3d | established in part |
| B-06: H locally modifies charge density and hybridization | established in part |
| C-08: Band gap changes little with H | established in part |
| C-09: Picosecond dynamics change little with H | established in part |
| D-04: Conduction-band response depends on stoichiometry | established in part |
| E-01: XPS gives direct evidence of site modification | established in part |
| F-01: H binds near specific lattice sites | established in part |
| F-02: H is a selective dopant interacting with defects | established in part |
| F-03: Basis for using H to control layered materials | established in part |
| F-04: H compensates acceptor-like defects | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | MBT is n-type AFM TI; Sb substitution gives n-to-p | 1 | Supported | - | Medium |
| A-02 | Antisite disorder larger in MST (15%, 40%) | 1 | Supported | - | High |
| A-03 | Mn content selects FM or AFM | 1 | Supported | - | High |
| A-04 | Ref. [18]: H lowers hole density, FM to AFM | 1 | Supported | - | High |
| A-05 | Band-structure effect of H never observed | 2 | Cannot Evaluate | Minor | Low |
| A-06 | First spectroscopic study of H in MST | 2 | Partially Supported | Minor | Medium |
| A-07 | Hydrogenation per protocol of [18], [26] | 2 | Partially Supported | Major | Medium |
| B-01 | Valence band crosses EF (p-type) | 1 | Supported | - | High |
| B-02 | Polarization dependence is a matrix-element effect | 1 | Supported | - | Medium |
| B-03 | Te/Sb p_z dominate near EF and invert | 1 | Partially Supported | Minor | Medium |
| B-04 | Spectral weight moves from 8.5 eV toward EF and Mn 3d | 2 | Partially Supported | Major | Medium |
| B-05 | A1+A2+A3 = 0 shows conservation | 2 | Unsupported | Major | High |
| B-06 | H locally modifies charge density and hybridization | 2 | Partially Supported | Major | Medium |
| B-07 | No shift of bands relative to EF | 1 | Supported | - | Medium |
| B-08 | Electron doping would move bands to lower binding energy | 1 | Contradicted | Minor | High |
| B-09 | Bulk H leaves chemical potential pinned | 2 | Contradicted | Major | High |
| B-10 | Mn 3d components at 0.5, 3.2, 6-9 eV | 1 | Supported | - | Medium |
| B-11 | H affects the Mn 3d states | 2 | Unsupported | Major | High |
| B-12 | Flat band at -3.2 eV not affected | 2 | Partially Supported | Minor | Medium |
| C-01 | Pumped electrons appear at E1 and E2 | 1 | Supported | - | High |
| C-02 | Thermalization within about 150 fs | 2 | Unsupported | Minor | Medium |
| C-03 | About 2.4 ps decay in both as-grown | 1 | Supported | - | Medium |
| C-04 | Recombination with holes just below EF | 2 | Unsupported | Minor | Medium |
| C-05 | Gap 0.554 (FM), 0.487 eV (AFM) | 2 | Unsupported | Major | High |
| C-06 | Consistent with Xi et al. | 1 | Cannot Evaluate | Minor | Low |
| C-07 | 100 meV gap difference reflects Mn content | 2 | Contradicted | Minor | High |
| C-08 | Band gap changes little with H | 1 | Partially Supported | Major | Medium |
| C-09 | Picosecond dynamics change little with H | 2 | Partially Supported | Major | Medium |
| C-10 | Gap reduced by about 30 meV | 1 | Unsupported | Minor | Medium |
| C-11 | Recombination unchanged (FM), 1 ps slower (AFM) | 2 | Contradicted | Minor | Medium |
| C-12 | Saturation explains larger AFM effect | 2 | Unsupported | Minor | Medium |
| C-13 | E1 relaxes faster than E2 | 1 | Supported | - | Medium |
| D-01 | H raises low-energy spectral weight | 2 | Partially Supported | Minor | Medium |
| D-02 | H+ acts on negative defects, adds states | 2 | Unsupported | Major | High |
| D-03 | E2 signal halved (FM), tripled (AFM) | 2 | Partially Supported | Major | Medium |
| D-04 | Conduction-band response depends on stoichiometry | 2 | Partially Supported | Major | Medium |
| D-05 | Intensity changes mean changed number of states | 2 | Unsupported | Major | High |
| D-06 | H sits preferably near Te | 2 | Partially Supported | Minor | Medium |
| D-07 | Difference due to Mn content and Mn-Sb defects | 2 | Unsupported | Minor | Medium |
| E-01 | XPS gives direct evidence of site modification | 2 | Partially Supported | Major | Medium |
| E-02 | Mn 2p shift means more electron density on Mn | 2 | Partially Supported | Major | Medium |
| E-03 | Satellites show changed hybridization | 2 | Unsupported | Minor | Medium |
| E-04 | Te components shift and narrow | 2 | Partially Supported | Major | Medium |
| E-05 | Second Sb 3d component is SbMn antisites | 2 | Contradicted | Major | High |
| E-06 | H passivates the antisites | 2 | Unsupported | Major | High |
| E-07 | Double features are bulk effects | 2 | Unsupported | Major | Medium |
| E-08 | Mn 2p has Mn2+ and reduced-valence parts | 1 | Supported | - | Medium |
| F-01 | H binds near specific lattice sites | 2 | Partially Supported | Major | Medium |
| F-02 | H is a selective dopant interacting with defects | 2 | Partially Supported | Major | Medium |
| F-03 | Basis for using H to control layered materials | 2 | Partially Supported | Major | Medium |
| F-04 | H compensates acceptor-like defects | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | A. N. Tamanna et al., Transport chirality generated by a tunable tilt of Weyl nodes in a van der Waals topological magnet, Nature Communications 15, 9830 (2024) | full_text | confirmed |
| C-002 | H. Deng et al., Topological surface currents accessed through reversible hydrogenation of the three-dimensional bulk, Nature Communications 13, 2308 (2022) | full_text | confirmed |
| C-003 | Y. Liu et al., Site Mixing for Engineering Magnetic Topological Insulators, Physical Review X 11, 021033 (2021) | full_text | confirmed |
| C-004 | J. Xiong et al., High Concentration Intrinsic Defects in MnSb2Te4, Materials 16, 5496 (2023) | full_text | confirmed |
| C-005 | L. Zhao et al., Stable topological insulators achieved using high energy electron beams, Nature Communications 7, 10957 (2016) | full_text | confirmed |
| C-006 | J. Zhang et al., Band structure engineering in (Bi1-xSbx)2Te3 ternary topological insulators, Nature Communications 2, 574 (2011) | abstract | confirmed |
| C-007 | J.-Q. Yan et al., Evolution of structural, magnetic, and transport properties in MnBi2-xSbxTe4, Physical Review B 100, 104409 (2019) | full_text | confirmed |
| C-008 | H. Li et al., Glassy magnetic ground state in layered compound MnSb2Te4, Science China Materials 65, 477 (2022) | full_text | confirmed |
| C-009 | J. Li et al., Intrinsic magnetic topological insulators in van der Waals layered MnBi2Te4-family materials, Science Advances 5, eaaw5685 (2019) | full_text | confirmed |
| C-010 | H. Pinto and A. Markevich, Electronic and electrochemical doping of graphene by surface adsorbates, Beilstein Journal of Nanotechnology 5, 1842 (2014) | full_text | corrected |
| C-011 | J. Zhang et al., Manipulating Dirac States in BaNiS2 by Surface Charge Doping, Nano Letters 23, 1830 (2023) | abstract | confirmed |
| C-012 | M. Xi et al., Relationship between Antisite Defects, Magnetism, and Band Topology in MnSb2Te4 Crystals with TC about 40 K, J. Phys. Chem. Lett. 13, 10897 (2022) | abstract | confirmed |
| C-013 | Srisuai et al., Mixed-Phase Crystallization and Resonance Tuning in Sn-Incorporated GST Thin Films, ACS Omega (2026) | full_text | confirmed |
| C-014 | J. A. Sobota, Y. He and Z.-X. Shen, Angle-resolved photoemission studies of quantum materials, Reviews of Modern Physics 93, 025006 (2021) | full_text | confirmed |
| C-015 | F. Boschini, M. Zonno and A. Damascelli, Time-resolved ARPES studies of quantum materials, Reviews of Modern Physics 96, 015003 (2024) | full_text | confirmed |
| C-016 | G. H. Major et al., Practical guide for curve fitting in x-ray photoelectron spectroscopy, J. Vac. Sci. Technol. A 38, 061203 (2020) | abstract | confirmed |
| C-017 | S. V. Eremeev, M. M. Otrokov and E. V. Chulkov, Competing rhombohedral and monoclinic crystal structures in MnPn2Ch4 compounds, J. Alloys Compd. 709, 172 (2017) | full_text | confirmed |

## Appendix C: Limits of this review

- The paper has no supplementary material, and no data or code statement; no raw data were available.
- Values quoted as read, digitized or fitted from Figs. 1g, 3, 4 and 5 were obtained by this review from the PDF vector paths or rendered panels. They carry reading and fit-model uncertainty that was not propagated, and are not the authors' numbers.
- Refs. [34] and [35] were read as abstracts only; the abstract of [36] was not available; Refs. [20] and [21] were not opened; Ref. [25] was not located.
- The supplementary information of Ref. [18] was not opened.
- Refs. [1], [8], [10], [30], [31] and the two photoemission reviews were read as arXiv versions, which may differ from the published ones.
- Some publisher and repository hosts were not reachable from the review environment; official open copies were used where they existed.
- The priority claims (A-05, A-06) were checked only by a brief search, not a systematic one.
