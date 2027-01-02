# Review of "Exploring the Anomalous Nernst Effect in SrRuO3"

| | |
|---|---|
| Paper | arXiv:2511.20962v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports transverse thermoelectric voltages from a polycrystalline SrRuO3 pellet and two SrRuO3 films (about 800 nm and 10 nm) on c-cut sapphire. The measurement itself shows something real: at 2 kOe both films have a sharp voltage peak near 140–145 K, and the field loops reverse with hysteresis. What does not stand is the explanation. The conclusions attribute the behaviour to magnetic anisotropy, crystal orientation, strain, Berry curvature and topology, but none of these is measured or isolated. The single most important reason: the three samples differ in many ways at once, the signals are measured in fields too small to saturate the films at low temperature, and they are not converted to a Nernst coefficient.

**In plain language.** Heating one side of a magnet can produce a sideways voltage. The authors measured it in three forms of one material and saw a strong peak near the temperature where magnetism sets in, in the thin films. That observation is shown. The reasons they give for it are not tested by their data.

## 2. What the paper establishes

- The films and pellet are metallic and order ferromagnetically (B-01).
- At 2 kOe the films show a pronounced transverse voltage peak near Tc (C-01), with remanent, field-reversing loops.
- Loop shapes and amplitudes differ between samples and temperatures (D-01).
- The plotted loops of the 10 nm film differ from its magnetization loops, strongly at 145 K (D-06).
- A study of the transverse thermoelectric response of SrRuO3 on c-sapphire against a pellet is a useful data set; the temperature sweeps are dense and the field loops at four temperatures are shown for all three samples.
- Reported elsewhere, and consistent with the paper's background statement: trigonal SrRuO3 on SrTiO3(111) is easy-plane (B-10).

## 3. Main problems

### 3.1 Critical

#### I-1: Magnetic anisotropy is not measured or isolated (E-01, E-03, D-10)

The central interpretation is that anisotropy tunes Berry curvature and hence the Nernst effect. The only anisotropy-related data are ZFC–FC splits at one field in one direction (Fig. 1). The films are called "uniaxial in the SRO 800nm film and planar in the 10nm film" (p. 5), but no second field direction or torque measurement is shown. The samples also differ in thickness, substrate, grain structure, resistivity and heat-flow geometry, with one of each. Easy-plane order reported for coherent films on SrTiO3(111) [C-007] does not carry over to these films, whose strain state is unknown. Resolution: measure anisotropy and saturated coefficients on films that differ in anisotropy alone.

#### I-2: Orientation and strain state are asserted, not shown (E-04, A-02, A-03, A-04)

No diffraction data appear. The citation for (111) growth [37] concerns about 40 nm films made for an electrocatalysis study [C-002]. Relaxation of the 800 nm film and full coherence of the 10 nm film have no data; at the stated 4.91% mismatch a Matthews–Blakeslee estimate puts the critical thickness below 1 nm (an order-of-magnitude, equilibrium argument that assumes this mismatch is the relevant one). Only one film orientation was studied, so the conclusion that orientation and strain "critically influence" transport has no comparison behind it. Resolution: XRD and reciprocal-space maps of the two films, and a (001) control.

#### I-3: No intrinsic or topological contribution is identified (E-05, D-08, D-07, D-02)

The case rests on the 800 nm film at 55 K, where V(H) is linear while M(H) is open (Fig. 4d). The signal is about 5.5 nV mm⁻¹ K⁻¹, some 7% of its 145 K value, and neither loop is saturated; normalising to the 2 kOe values hides both facts. An ordinary Nernst or reversible-rotation term, a different field history or direction in the two measurements, or a film temperature different from the label would give the same picture. The premise that loop area measures Berry curvature is cited to an anomalous Hall study with no such statement [C-017]. The paper says the topological origin "requires further investigation" (pp. 4–5), but the conclusion still presents the ANE as shown to probe topological effects. Resolution: high-field Nernst, M, Hall and Seebeck data on one film with one protocol.

### 3.2 Major

#### I-4: Voltages are not normalised to the gradient in the material (C-05)

The unit nV mm⁻¹ K⁻¹ is V/(l_y ΔT). A coefficient is S = (V/l_y)/(ΔT/l_z) = [V/(l_y ΔT)]·l_z, where l_z is the length over which the 10 K falls. It is given for no sample, and for a film much of the drop can be in substrate and contacts. Comparisons of size between samples are therefore not comparisons of Nernst coefficients. The two films share a substrate type, so their ratio to each other is more likely to hold than either ratio to the pellet, if substrate thickness and mounting matched, which is not stated. Resolution: sample dimensions and the temperature drop in each SrRuO3 layer.

#### I-5: The peak is measured at a field that does not saturate the films at low temperature (C-09)

At 100 K and 55 K the film loops are narrow, nearly linear minor loops (Fig. 3c,d). The fall of the signal below about 120 K in Fig. 2 therefore reflects at least partly how much magnetization 2 kOe can align. The data show a peak in the voltage at fixed field, not an amplified anomalous Nernst coefficient. Resolution: saturated loops from 20 to 180 K.

#### I-6: Skew scattering is inferred from loop overlap (D-04, D-05)

At fixed temperature any anomalous term reverses with the magnetization, so overlap of V(H) with M(H) does not identify a mechanism. From Fig. 1 the conductivities are roughly 10³–10⁴ S/cm, well below the very clean regime in which the crystal study the paper cites places skew-dominated behaviour [C-001]. Resolution: αxy and σxy against σxx.

## 4. Minor and cosmetic points

- A-01: no structural or directional data show the pellet is strain-free and isotropic.
- A-05: the 4.91% mismatch has no derivation.
- B-02: Tc values have no criterion or uncertainty.
- B-03: finite-size scaling cannot shift Tc measurably at 800 nm [C-003, C-012].
- B-04: causes of the 10 nm Tc suppression are not tested.
- B-05: the pellet also shows a ZFC–FC split (Fig. 1a).
- B-06: a split at 2 kOe shows magnetic hardness, not its origin.
- B-07: trapped field and substrate background are not excluded by any shown measurement.
- B-08: reference [52] reports no reversal above 1000 Oe [C-005]; [53] is about tunnelling spin polarization [C-006].
- B-09: reference [12] reports two easy axes, not uniaxial anisotropy [C-004].
- C-02: the slab curve does not follow the cited bulk αxy. In Fig. 3d of Miyasato et al. [C-001] (read as the arXiv version) αxy of a SrRuO3 crystal is about 18% of its maximum at 140 K and peaks near 60–80 K; the pellet signal is at its plateau by 140 K. No conclusion of the paper rests on the comparison.
- C-03: the film signals are not monotonic up to the quoted Tc.
- C-04: the 800 nm ZFC magnetization is negative where the voltage is positive.
- C-06: Fig. 1 does not support lower magnetization as the reason for the lower pellet signal: at an assumed full density of 6.47 g/cm³ the pellet has about 0.07 emu/mm³ at 145 K, about three times the 10 nm film.
- C-07 (cosmetic): the reciprocal of ANE is the anomalous Ettingshausen effect.
- C-08: the ANE weighting is an energy window about E_F, not E_F.
- D-03: at 55 K the pellet coercivities of V and M differ by about 25%.
- E-02: spin textures are discussed without data.
- E-06: strained SrRuO3 films have had their Nernst effect measured before (Kan and Shimakawa, 2019) [C-009].
- Also: the Fig. 2 caption names panels (a)–(c) that do not exist; references 14 and 39 are the same; reference [50] does not support the trigonal easy-plane statement [C-008]; the 10 nm film shows remanence at 145 K, above its quoted Tc of 142 K.

## 6. References

All 66 records match on first author and year; reference [5] has a published correction (background). References [28] and [45] support their use for films on SrTiO3(111). [37], [64], [58], [56], [13], [49], [46], [22] support in part. [53] does not support its use, [52] contradicts it at the paper's field, [12] contradicts "uniaxial", [57]'s SrRuO3 data do not match the comparison made, [63] does not support the loop-area statement, and [50] does not support the trigonal statement. [48] could not be read. [60] was read as an abstract that does not settle its use. References listed as background were checked for their record only.

## 7. Methods

Sound: the field loops reverse and are hysteretic; temperature sweeps are dense; no duplicated traces were seen. Gaps: no methods section; no sample or substrate dimensions, thermometry or definition of the temperature axis; no structural data; one magnetization direction; ±2 kOe only; no Hall or Seebeck data; one sample of each kind; no uncertainties; no data statement.

## 8. What would settle the open questions

1. Loops to saturation at all temperatures with ∇T measured in the ferromagnet, reported as Sxy (µV/K). *
2. In-plane and out-of-plane M(H) (or torque) for each film. *
3. XRD, reciprocal-space maps and composition of the measured films. *
4. ρxx, ρxy and Sxx on the same samples, and αxy against σxx.
5. A series varying one property at a time, including a (001) film. *
6. Remanent-field and substrate-background checks for the negative ZFC moment.

The starred items are the smallest set that would address the Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: pronounced Nernst signal near Tc in the films | established |
| C-09: marked amplification of the Nernst response near Tc | established in part |
| D-08: 800 nm at 55 K suggests intrinsic, possibly topological origin | not established |
| E-01: anisotropy tunes Berry curvature and ANE | not established |
| E-03: ANE highly responsive to anisotropy | not established |
| E-04: orientation and strain critically influence transport | not established |
| E-05: ANE established as probe of topology | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Slab relaxed, strain-free, isotropic | 1 | Unsupported | Minor | High |
| A-02 | (111) orientation confirmed by XRD | 2 | Partially Supported | Major | High |
| A-03 | 800 nm film relaxes toward bulk, stays epitaxial | 2 | Unsupported | Major | High |
| A-04 | 10 nm film fully coherent, pseudo-trigonal | 3 | Unsupported | Major | High |
| A-05 | In-plane mismatch of 4.91% | 1 | Unsupported | Minor | Medium |
| B-01 | All three are ferromagnetic metals | 1 | Supported | none | High |
| B-02 | Curie temperatures 160, 155, 142 K | 1 | Partially Supported | Minor | Medium |
| B-03 | 800 nm Tc shift from finite size | 2 | Contradicted | Minor | High |
| B-04 | 10 nm Tc suppression mechanisms | 2 | Unsupported | Minor | Medium |
| B-05 | Films bifurcate, slab does not | 1 | Partially Supported | Minor | High |
| B-06 | Splitting at 2 kOe indicates strong MCA | 2 | Partially Supported | Minor | Medium |
| B-07 | Negative ZFC M not from trapped field | 1 | Unsupported | Minor | High |
| B-08 | Negative ZFC M matches prior studies | 2 | Contradicted | Minor | Medium |
| B-09 | Bulk SRO anisotropy is uniaxial | 1 | Contradicted | Minor | Medium |
| B-10 | Trigonal SRO is easy-plane | 1 | Supported | none | High |
| C-01 | Pronounced Nernst signal near Tc in films | 2 | Supported | none | High |
| C-02 | Slab signal follows bulk αxy | 2 | Contradicted | Minor | High |
| C-03 | Film signal rises monotonically to Tc | 1 | Partially Supported | Minor | High |
| C-04 | Film signal scales like ZFC magnetization | 2 | Contradicted | Minor | High |
| C-05 | Ordering of signals between samples | 2 | Partially Supported | Major | High |
| C-06 | Slab signal low because M is lower | 2 | Contradicted | Minor | High |
| C-07 | ANE converse of anomalous Peltier | 1 | Partially Supported | Cosmetic | Medium |
| C-08 | ANE weighted by E_F | 1 | Partially Supported | Minor | Medium |
| C-09 | Marked amplification of the Nernst response | 2 | Partially Supported | Major | High |
| C-10 | Slab signal low from averaging and scattering | 2 | Unsupported | Minor | Medium |
| D-01 | Loop area changes with temperature and sample | 1 | Supported | none | High |
| D-02 | Loop area measures Berry curvature | 2 | Unsupported | Major | High |
| D-03 | Slab Nernst scales with M | 1 | Partially Supported | Minor | High |
| D-04 | Slab dominated by skew scattering | 2 | Unsupported | Major | High |
| D-05 | 800 nm film: skew scattering at 145 K | 2 | Unsupported | Major | High |
| D-06 | 10 nm film deviates from M | 2 | Supported | none | Medium |
| D-07 | Variation implies intrinsic contribution only | 3 | Unsupported | Major | High |
| D-08 | 800 nm at 55 K: intrinsic, possibly topological | 3 | Unsupported | Critical | High |
| D-10 | Differences due to uniaxial vs planar anisotropy | 2 | Unsupported | Major | High |
| E-01 | T and field dependence show anisotropy tunes Berry curvature | 2 | Unsupported | Critical | High |
| E-02 | Anisotropy suppresses spin textures | 2 | Unsupported | Minor | Medium |
| E-03 | ANE highly responsive to anisotropy | 2 | Unsupported | Critical | High |
| E-04 | Orientation and strain critically influence transport | 2 | Unsupported | Critical | High |
| E-05 | ANE established as probe of topology | 2 | Unsupported | Critical | High |
| E-06 | ANE in SRO largely unexplored | 1 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | T. Miyasato et al., Crossover Behavior of the Anomalous Hall Effect and Anomalous Nernst Effect in Itinerant Ferromagnets, Phys. Rev. Lett. 99, 086602 (2007) | full_text | confirmed |
| C-002 | A. Biswas et al., Enhanced electrocatalytic oxygen evolution activity in geometrically designed SrRuO3 thin films, Appl. Surf. Sci. 529, 147065 (2020) | full_text | confirmed |
| C-003 | J. Xia, W. Siemons, G. Koster, M. R. Beasley, A. Kapitulnik, Critical thickness for itinerant ferromagnetism in ultrathin films of SrRuO3, Phys. Rev. B 79, 140407 (2009) | full_text | confirmed |
| C-004 | A. Kanbayasi, Magnetocrystalline Anisotropy of SrRuO3, J. Phys. Soc. Jpn. 41, 1879 (1976) | abstract | confirmed |
| C-005 | B. Sarkar, B. Dalal, S. K. De, Temperature induced magnetization reversal in SrRuO3, Appl. Phys. Lett. 103, 252402 (2013) | abstract | confirmed |
| C-006 | D. C. Worledge, T. H. Geballe, Negative Spin-Polarization of SrRuO3, Phys. Rev. Lett. 85, 5182 (2000) | abstract | confirmed |
| C-007 | Z. Ding et al., Magnetism and berry phase manipulation in an emergent structure of perovskite ruthenate by (111) strain engineering, npj Quantum Mater. 8, 43 (2023) | full_text | confirmed |
| C-008 | M. Ziese, I. Vrejoiu, D. Hesse, Structural symmetry and magnetocrystalline anisotropy of SrRuO3 films on SrTiO3, Phys. Rev. B 81, 184418 (2010) | abstract | confirmed |
| C-009 | D. Kan, Y. Shimakawa, Strain effect on thermoelectric properties of SrRuO3 epitaxial thin films, Appl. Phys. Lett. 115, 022403 (2019) | abstract | confirmed |
| C-010 | A. De, A. K. Singh, S. Singh, S. Nair, Temperature dependence of the anomalous Nernst effect in Ni2MnGa shape memory alloy, Phys. Rev. B 103, L020404 (2021) | full_text | confirmed |
| C-011 | A. Rastogi et al., Metal-insulator transition in (111) SrRuO3 ultrathin films, APL Mater. 7, 091106 (2019) | abstract | confirmed |
| C-012 | M. E. Fisher, M. N. Barber, Scaling Theory for Finite-Size Effects in the Critical Region, Phys. Rev. Lett. 28, 1516 (1972) | abstract | confirmed |
| C-013 | P. A. Joy, P. S. A. Kumar, S. K. Date, The relationship between field-cooled and zero-field-cooled susceptibilities of some ordered magnetic systems, J. Phys.: Condens. Matter 10, 11049 (1998) | abstract | confirmed |
| C-014 | Z. Fang et al., The Anomalous Hall Effect and Magnetic Monopoles in Momentum Space, Science 302, 92 (2003) | full_text | confirmed |
| C-015 | X. Guo, X. Li, Z. Zhu, K. Behnia, Onsager Reciprocal Relation between Anomalous Transverse Coefficients of an Anisotropic Antiferromagnet, Phys. Rev. Lett. 131, 246302 (2023) | full_text | confirmed |
| C-016 | D. Xiao, Y. Yao, Z. Fang, Q. Niu, Berry-Phase Effect in Anomalous Thermoelectric Transport, Phys. Rev. Lett. 97, 026603 (2006) | abstract | confirmed |
| C-017 | N. Haham et al., Scaling of the anomalous Hall effect in SrRuO3, Phys. Rev. B 84, 174439 (2011) | full_text | confirmed |
| C-018 | S. N. Guin et al., Anomalous Nernst effect beyond the magnetization scaling relation in the ferromagnetic Heusler compound Co2MnGa, NPG Asia Mater. 11, 16 (2019) | full_text | confirmed |
| C-019 | D. Tian et al., Manipulating Berry curvature of SrRuO3 thin films via epitaxial strain, Proc. Natl. Acad. Sci. 118, e2101946118 (2021) | full_text | confirmed |
| C-020 | P. Zhang et al., Robust skyrmion-bubble textures in SrRuO3 thin films stabilized by magnetic anisotropy, Phys. Rev. Research 2, 032026 (2020) | abstract | confirmed |
| C-021 | B. J. Kennedy, B. A. Hunter, High-temperature phases of SrRuO3, Phys. Rev. B 58, 653 (1998) | abstract | confirmed |
| C-022 | B. P. Belbase et al., Large anomalous Hall effect in single crystals of the kagome Weyl ferromagnet Fe3Sn, Phys. Rev. B 108, 075164 (2023) | abstract | confirmed |
| C-023 | T. C. Chuang, P. L. Su, P. H. Wu, S. Y. Huang, Enhancement of the anomalous Nernst effect in ferromagnetic thin films, Phys. Rev. B 96, 174406 (2017) | abstract | confirmed |
| C-024 | P. S. A. Kumar, P. A. Joy, S. K. Date, On the irreversible magnetic behavior of the anisotropic ferromagnetic system SrRuO3, Physica B 269, 356 (1999) | metadata | unverified |

## Appendix C: Limits of this review

- The paper has no methods section and no supplement; dimensions, thermometry, protocols and raw data could not be checked.
- Values read from plots carry the uncertainties given in the extraction.
- [48] could not be read. [52], [53], [12], [50] were read as abstracts only, after an index search found no open copy; the Minor findings on B-08 and B-09 rest on them.
- Several sources were read as arXiv versions (see the citations table), including [57], on which C-02 rests.
- The critical-thickness estimate and density conversion use assumed textbook parameters.
- No check by a person.
