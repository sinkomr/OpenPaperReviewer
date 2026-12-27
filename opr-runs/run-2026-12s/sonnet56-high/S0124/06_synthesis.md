# Review of "Native-oxide-driven layer asymmetry, two-step switching and exchange bias in Co/Ir/Co trilayers"

| | |
|---|---|
| Paper | arXiv:2610.33595v2 |
| Notices on the paper | none found (arXiv abstract page) |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: high |
| Tool | Claude Code 2.1.356 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports sputtered Si/Co/Ir(5 nm)/Co trilayers with 2 to 10 nm Co and argues that the native oxide on the uncapped top layer makes the two Co layers inequivalent, produces two-step switching at 4 and 6 nm, and pins the 4 nm stack (coercivity above 1 kOe, loop shift of about 50 Oe). The measurements themselves largely stand: an oxide signal confined to the surface of the 10 nm stack, thickness-dependent MS, a coercivity maximum at 4 nm, and one or two switching steps on warming, mostly sharp. The explanation built on them is not established. The single most important reason is that no sample without the oxide was measured, and the 4 nm loop shows the whole moment to be hard, including the layer 5 nm of Ir away from the oxide. The stated "nearly constant" inactive thickness also does not follow from the paper's own magnetization values, which give 2.4 to 4.0 nm across the series at 175 and 300 K.

**In plain language.** The authors made very thin magnetic sandwiches and left the top one exposed to air, where it rusts slightly. They say this rust explains how the two magnetic layers reverse. The reversals are real, but nothing was compared with an un-rusted sample, and some of the numbers used to support the story do not add up.

## 2. What the paper establishes

- Structure: nanocrystalline films with total thickness rising with nominal Co thickness, no secondary crystalline phase detected, and grain sizes of a few nanometres that a re-measurement of the micrographs reproduces (A-01, A-02, A-03, A-05, A-06, A-07).
- Surface chemistry: in the 10 nm stack the Co2+ signal sits at the top surface and looks like a native cobalt oxide (B-01, B-04, G-04).
- Magnetization: MS rises with thickness, is nearly temperature independent above 2 nm, and the 2 and 10 nm stacks each lack about 2.4 to 2.7 nm of bulk-equivalent Co; the fitted slope matches bulk Co (C-01, C-02, C-03, C-04, C-08). Every stack lacks some magnetic Co, 2.4 to 3.9 nm at 175 K (C-09, in this narrower form).
- Coercivity: above 1 kOe for 4 nm at 175 K, falling steeply on warming, with the 2 nm stack highest at 250 K (D-01, D-03, D-04). These reproduce from the loops traced out of the vector figures.
- Switching: one ZFC step for 2 and 10 nm, two for 4 and 6 nm, and these are switching of largely continuous ferromagnetic material, not superparamagnetic blocking (E-02, E-03).
- Small residual shifts above the oxide Néel temperature are reasonably assigned to the magnet (F-03); a remanence-set bias direction is possible (F-06).
- The paper states several limits of its own data: the crystallite size is a composite, the step-to-layer assignment is undecided, and the 2 nm shift is left open.

## 3. Main problems

### 3.1 Critical

#### I-1: Pinning by the oxide, and oxide control of the reversal, are not demonstrated (F-04, G-05, D-06, F-05)

No capped or oxide-free stack and no field-cooled loop exists. At -600 Oe only about 13 % of the 4 nm stack's moment has reversed at 175 K, so the bottom layer, separated from the oxide by 5 nm of Ir, is hard too (D-06); either the layers are coupled, against the design premise, or something other than the oxide hardens them. The shift rests on one sample at one temperature. Its sign is positive after positive remanence, the less usual case [C-004], although CoO/Co shows +20 Oe or more at 175 K [C-005], so neither sign nor size excludes exchange bias (F-04, F-05). The paper itself says field-cooled loops would establish the pinning (Sec. 4), yet the abstract and conclusion state it as fact. The chain from oxide to reversal therefore remains a hypothesis (G-05). What would resolve it: the 4 nm stack with and without a cap, loops after +H and -H field cooling, and a fine temperature series between 175 and 250 K.

### 3.2 Major

#### I-2: The inactive thickness and the 1.1 nm layer asymmetry do not follow from the data (C-09, C-05, C-07, C-10)

The fit plotted in Fig. 7 reproduces the quoted dead layer of about 0.77 nm only if Eq. (2) is used without any oxide term, although the caption says tox = 1.1 nm is included (C-05). The paper's MS values give a missing thickness per stack of 2.4, 3.1, 3.9 and 2.4 nm at 175 K (2, 4, 6, 10 nm), not a common 2.6 nm (C-07), and the straight line in Fig. 7c misses the 2 nm point by about a third of its value (C-09). The top-layer deficit of 1.1 nm is the oxide estimate itself, with no dead layer allowed at the Si interface although Sec. 1 expects Co-Si intermixing there (C-10). No uncertainties are given. What stands: every stack lacks magnetic Co, 2.4 to 3.9 nm at 175 K; that it is constant, and how it splits between layers, is not shown. What would resolve it: measured Co thickness and film area with errors, a fit with explicit interface terms and residuals, and a layer-resolved measurement.

#### I-3: The oxide thickness rests on a 70/30 split the plotted fit does not give (B-02, B-03)

Integrating the fitted curves of Fig. 5b gives 8 to 15 % metallic Co, depending on which satellites and doublet partners are counted; peak heights give 28 %. With 11.5 % metal the paper's own formula gives an oxide of about 3.2 nm and 1.8 nm of consumed Co in place of 2 nm and 1.1 nm. A native oxide consuming of order 1 to 2 nm is plausible [C-005]; the value 1.1 nm is not supported.

#### I-4: The 4 nm loop shift is overstated (F-01)

The plotted 175 K loop gives +31 Oe, against +48 in Table 1, where the paper puts the offset at up to 20 Oe. A shift of a few tens of oersted stands. Loops after +H and -H field cooling with a calibrated field would settle it.

#### I-5: That the two steps are the two layers, and that the oxide makes them differ, is inferred (E-05, G-01)

Two steps are clear for 4 and 6 nm, but no measurement ties a step to a layer, the 10 nm stack with two large layers shows one step, and the 4 nm major loop reverses in one transition. The layers differ in underlayer as well as in oxide. Single-layer and capped controls or polarized neutron reflectometry would decide it.

#### I-6: XRR thicknesses exceed nominal by more than the oxide can explain (A-04)

The 2 and 4 nm stacks are 2.1 and 3.1 nm thicker than nominal; oxide swelling adds about 0.8 nm. The paper says deposition rates were calibrated by XRR on single films (Sec. 2) but shows no data, and nominal thickness is used in every later per-layer number. A layer-resolved reflectivity fit is needed.

## 4. Minor and cosmetic points

- The 2 nm HC at 175 K is about 600 Oe in the plotted loop, not 445 Oe (D-02).
- The -55 Oe shift of the 2 nm stack is not resolved on the noisy loop (F-02).
- The 6 nm ZFC steps are broad, not narrow (E-01).
- The 1/t argument uses wrong ratios: Table 1 gives 1.9 and 3.7, not 3.5 and 7, and there is no 3 nm stack, so 48 Oe scales to 25 and 13 Oe, not 14 and 7. The measured 6 and 10 nm shifts stay small, so the dilution reading survives (F-08).
- The interpolation behind the switching temperatures is unstated; agreement depends on it, and the 206 K step of 4 nm is 29 K from the interpolated value (E-04).
- The 0.01 nm change of delta with temperature is far below its uncertainty (C-06).
- "0.15 nm" of top Co at 2 nm is smaller than the uncertainty of the numbers subtracted (C-11); Table 1 rounds it to 0.2.
- Grain size alone cannot give the 4 nm coercivity maximum, but interfaces are not thereby shown (D-05).
- The single 10 nm step is explained, not tested (E-06); F-07 and G-02, G-03 need the caveats in their blocks.
- MS of 4 nm at 175 K is 863 in Table 1 and 810 in Fig. 7a; the MS normalization volume is not stated.
- Histograms of Fig. 4c and f appear swapped relative to the micrographs; the hidden fit table of panel c gives width 0.29 against a label of 0.2; Fig. 4i says 2.6 nm where the text says 2.5 nm.
- Text slips: a "3 nm stack" that does not exist; "Oxide coupling as for 3nm" in Fig. 12; references to Fig. 3(ii) and 9(ii); loops at 380 K "after zero-field cooling from 300 K"; "1-2 nm remain" against 2.2 nm in Table 1; missing GIXRD incidence angle; incomplete references 17, 36 and 37.
- Depth-profile percentages omit oxygen and carbon.

## 6. References

Refs. 71 (remanence-set bias) and 46 (overlayer model, abstract) support their use, ref. 46 for a different material. Ref. 47 (abstract) covers Co IMFPs; the value 1.2 nm was not checked. Ref. 75 (abstract) supports reduced ordering temperature in thin CoO, not a blocking temperature. Ref. 70 studies bias set from an unmagnetized state and only mentions the remanence route, citing others. Refs. 48 and 59 could not be opened. Ref. 14, cited for the dead-layer equation, is by its title a Si/Ni study and was not opened. Relevant work not cited: an air-oxidized CoO/Co bilayer series on sputtered Co with blocking near 186 K, inverse Co-thickness scaling and a small positive bias just below blocking [C-005].

## 7. Methods

Sound: several complementary techniques; loops and M(T) traces that reproduce most quoted values; switching steps visible without any differentiation. Gaps: no control or repeat samples; XRR analysed for total thickness only; XPS fit without background or constraint details; no normalization volume, uncertainties or field calibration in magnetometry; zero-field cooling only for the loop shift; a dead-layer model that does not match its caption; data on request only.

## 8. What would settle the open questions

Smallest set for the Critical findings (items 1 and 2); item 3 addresses the main Major ones:

1. The same series, or at least the 4 nm stack, with an in-situ cap.
2. Loops after +H and -H field cooling, with a training sequence and 10 to 20 K steps from 170 to 250 K.
3. Measured thickness of each Co layer and of the oxide (layer-resolved XRR or cross-section TEM), MS with uncertainties, and a refit with explicit interface terms.

Further:

4. Polarized neutron reflectometry between the two ZFC steps.
5. Single Co layers on Si and on Ir.
6. The XPS fit table and background, and angle-resolved XPS.
7. A repeat of the 4 nm deposition, a paramagnetic field calibration, and deposited raw data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: oxidation confined to the top surface | established |
| B-03: 1.1 nm of Co forms a 2 nm oxide | established in part |
| C-09: a nearly constant inactive thickness in each stack | established in part |
| C-10: top layer magnetically thinner by 1.1 nm | established in part |
| D-01: coercivity above 1 kOe | established |
| E-02: one step for 2 and 10 nm, two for 4 and 6 nm | established |
| E-03: switching, not superparamagnetic blocking | established |
| E-05: the layers switch separately at 4 and 6 nm | established in part |
| F-01: shift of about +50 Oe at 4 nm, 175 K | established in part |
| F-04: the oxide pins the Co strongly | not established |
| G-01: the oxide makes the layers inequivalent | established in part |
| G-05: the oxide governs the reversal | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | broad diffraction features | 1 | Supported | none | High |
| A-02 | apparent crystallite size rises with thickness | 1 | Supported | none | Medium |
| A-03 | XRR thickness increases with nominal Co thickness | 1 | Supported | none | Medium |
| A-04 | excess thickness put down to oxide and roughness | 1 | Unsupported | Major | Medium |
| A-05 | no crystalline secondary phase detected | 1 | Supported | none | Medium |
| A-06 | grain-size medians | 1 | Supported | none | High |
| A-07 | single Co film is hcp | 1 | Supported | none | Medium |
| B-01 | oxidation confined to the top surface | 1 | Supported | none | Medium |
| B-02 | the 70/30 oxide-to-metal split | 2 | Contradicted | Major | High |
| B-03 | 1.1 nm of Co forms a 2 nm oxide | 2 | Partially Supported | Major | Medium |
| B-04 | a Co2+-rich surface layer consistent with CoO | 1 | Supported | none | Medium |
| C-01 | MS against thickness and temperature | 1 | Supported | none | High |
| C-02 | thin or discontinuous Co with lower Curie temperature | 1 | Supported | none | Medium |
| C-03 | reduced active volume rather than reduced atomic moment | 1 | Supported | none | Medium |
| C-04 | fitted M0 matches bulk Co | 1 | Supported | none | Medium |
| C-05 | the dead-layer fit contains no oxide term | 2 | Contradicted | Major | High |
| C-06 | weak rise of delta with temperature | 2 | Unsupported | Minor | High |
| C-07 | 2.6 nm of inactive Co in each stack | 2 | Contradicted | Major | Medium |
| C-08 | the 2 and 10 nm stacks lack about 2.6 nm | 1 | Supported | none | High |
| C-09 | a nearly constant inactive thickness in each stack | 2 | Partially Supported | Major | Medium |
| C-10 | top layer magnetically thinner by 1.1 nm | 2 | Partially Supported | Major | Medium |
| C-11 | less than a monolayer left on top at 2 nm | 2 | Unsupported | Minor | Medium |
| D-01 | coercivity above 1 kOe | 1 | Supported | none | High |
| D-02 | coercivity of the 2, 6 and 10 nm stacks | 1 | Contradicted | Minor | Medium |
| D-03 | coercivity falls with temperature | 1 | Supported | none | High |
| D-04 | 2 nm stack has the largest coercivity at 250 K | 1 | Supported | none | High |
| D-05 | thickness dependence from interfaces rather than grain size | 2 | Partially Supported | Minor | Medium |
| D-06 | 4 nm enhancement attributed to top Co and oxide | 2 | Unsupported | Major | Medium |
| E-01 | shape of the ZFC curves | 1 | Partially Supported | Minor | High |
| E-02 | one step for 2 and 10 nm, two for 4 and 6 nm | 1 | Supported | none | High |
| E-03 | thermally activated switching rather than superparamagnetic blocking | 2 | Supported | none | Medium |
| E-04 | interpolated switching temperatures | 1 | Partially Supported | Minor | Medium |
| E-05 | layers switch separately in the 4 and 6 nm stacks | 2 | Partially Supported | Major | Medium |
| E-06 | layers bulk-like and merged at 10 nm | 2 | Unsupported | Minor | Medium |
| F-01 | loop shift of the 4 nm stack at 175 K | 2 | Partially Supported | Major | Medium |
| F-02 | shifts of the 2, 6 and 10 nm stacks | 2 | Unsupported | Minor | Medium |
| F-03 | residual shifts attributed to magnet remanence | 1 | Supported | none | Medium |
| F-04 | the oxide pins the Co strongly at 4 nm | 2 | Unsupported | Critical | Medium |
| F-05 | loop shifts arise from exchange coupling to the oxide | 2 | Unsupported | Major | Medium |
| F-06 | remanence can set the bias direction | 1 | Supported | none | Medium |
| F-07 | blocking temperature below the Neel temperature of CoO | 1 | Partially Supported | Minor | Medium |
| F-08 | 1/t scaling predicts 14 and 7 Oe | 1 | Contradicted | Minor | High |
| G-01 | the oxide makes the two Co layers inequivalent | 2 | Partially Supported | Major | Medium |
| G-05 | the oxide governs the reversal | 2 | Unsupported | Critical | Medium |
| G-02 | caution for uncapped heavy-metal stacks | 1 | Partially Supported | Minor | Medium |
| G-03 | 5 nm Ir decouples the layers | 1 | Partially Supported | Minor | Medium |
| G-04 | uncapped stacks carry a native oxide | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | S. Tanuma, C. J. Powell, D. R. Penn, Calculations of electron inelastic mean free paths. IX. Data for 41 elemental solids over the 50 eV to 30 keV range, Surf. Interface Anal. 43, 689 (2011) [doi:10.1002/sia.3522](https://api.openalex.org/works/doi:10.1002/sia.3522) | abstract | confirmed |
| C-002 | M. C. Biesinger et al., Resolving surface chemical states in XPS analysis of first row transition metals, oxides and hydroxides: Cr, Mn, Fe, Co and Ni, Appl. Surf. Sci. 257, 2717 (2011) [doi:10.1016/j.apsusc.2010.10.051](https://doi.org/10.1016/j.apsusc.2010.10.051) | metadata | unverified |
| C-003 | B. R. Strohmeier, An ESCA method for determining the oxide thickness on aluminum alloys, Surf. Interface Anal. 15, 51 (1990) [doi:10.1002/sia.740150109](https://api.openalex.org/works/doi:10.1002/sia.740150109) | abstract | confirmed |
| C-004 | F. Radu, H. Zabel, Exchange bias effect of ferro-/antiferromagnetic heterostructures, arXiv:0705.2055 (2007) [arXiv:0705.2055](https://arxiv.org/abs/0705.2055) | full_text | confirmed |
| C-005 | F. Radu, M. Etzkorn, R. Siebrecht, T. Schmitte, K. Westerholt, H. Zabel, Interfacial domain formation during magnetization reversal in exchange-biased CoO/Co bilayers, Phys. Rev. B 67, 134409 (2003) [doi:10.1103/physrevb.67.134409](https://arxiv.org/abs/cond-mat/0204607) | full_text | confirmed |
| C-006 | L. Bufaiçal, E. M. Bittar, Essential aspects of the spontaneous exchange bias effect, J. Magn. Magn. Mater. 599, 172109 (2024) [doi:10.1016/j.jmmm.2024.172109](https://arxiv.org/abs/2405.10397) | full_text | confirmed |
| C-007 | J. Nogués, I. K. Schuller, Exchange bias, J. Magn. Magn. Mater. 192, 203 (1999) [doi:10.1016/s0304-8853(98)00266-2](https://doi.org/10.1016/s0304-8853(98)00266-2) | metadata | unverified |
| C-008 | B. M. Wang et al., Large exchange bias after zero-field cooling from an unmagnetized state, Phys. Rev. Lett. 106, 077203 (2011) [doi:10.1103/physrevlett.106.077203](https://arxiv.org/abs/1101.4737) | full_text | corrected |
| C-009 | T. Ambrose, C. L. Chien, Finite-size effects and uncompensated magnetization in thin antiferromagnetic CoO layers, Phys. Rev. Lett. 76, 1743 (1996) [doi:10.1103/physrevlett.76.1743](https://api.openalex.org/works/doi:10.1103/physrevlett.76.1743) | abstract | confirmed |
| C-010 | G. Herzer, Grain size dependence of coercivity and permeability in nanocrystalline ferromagnets, IEEE Trans. Magn. 26, 1397 (1990) [doi:10.1109/20.104389](https://api.openalex.org/works/doi:10.1109/20.104389) | abstract | confirmed |
| C-011 | S. S. P. Parkin, Systematic variation of the strength and oscillation period of indirect magnetic exchange coupling through the 3d, 4d, and 5d transition metals, Phys. Rev. Lett. 67, 3598 (1991) [doi:10.1103/physrevlett.67.3598](https://api.openalex.org/works/doi:10.1103/physrevlett.67.3598) | abstract | confirmed |
| C-012 | R. Zhang, R. F. Willis, Thickness-dependent Curie temperatures of ultrathin magnetic films: effect of the range of spin-spin interactions, Phys. Rev. Lett. 86, 2665 (2001) [doi:10.1103/physrevlett.86.2665](https://api.openalex.org/works/doi:10.1103/physrevlett.86.2665) | abstract | confirmed |
| C-013 | A. Sharma et al., Thickness dependent structural, magnetic and transport properties of nanostructured cobalt thin films, J. Nanosci. Nanotechnol. 7, 2041 (2007) [doi:10.1166/jnn.2007.765](https://api.openalex.org/works/doi:10.1166/jnn.2007.765) | abstract | confirmed |
| C-014 | I. J. Bruvera, P. Mendoza Zélis, M. P. Calatayud, G. F. Goya, F. H. Sánchez, Determination of the blocking temperature of magnetic nanoparticles: The good, the bad, and the ugly, J. Appl. Phys. 118, 184304 (2015) [doi:10.1063/1.4935484](https://arxiv.org/abs/1508.04413) | full_text | confirmed |
| C-015 | H. Mamiya, M. Ohnuma, I. Nakatani, T. Furubayashi, Extraction of blocking temperature distribution from zero-field-cooled and field-cooled magnetization curves, IEEE Trans. Magn. 41, 3394 (2005) [doi:10.1109/tmag.2005.855205](https://api.openalex.org/works/doi:10.1109/tmag.2005.855205) | abstract | confirmed |
| C-016 | D. Singh, M. S. Kumar, Study of magnetic anisotropy in Si/Ni multilayers by static and dynamic magnetization processes, J. Mater. Sci.: Mater. Electron. 33, 24942 (2022) [doi:10.1007/s10854-022-09203-8](https://doi.org/10.1007/s10854-022-09203-8) | metadata | unverified |
| C-017 | X. Han, X. Wang, C. Wan, G. Yu, X. Lv, Spin-orbit torques: Materials, physics, and devices, Appl. Phys. Lett. 118, 120502 (2021) [doi:10.1063/5.0039147](https://api.openalex.org/works/doi:10.1063/5.0039147) | abstract | confirmed |
| C-018 | T. V V et al., Investigation of the microstructural and magnetic properties of Ni on GeSn layers, J. Phys. D: Appl. Phys. 59, 445003 (2026) [doi:10.1088/1361-6463/aeb9ed](https://api.openalex.org/works/doi:10.1088/1361-6463/aeb9ed) | abstract | confirmed |
| C-019 | V. SR et al., Evolution of structurally induced magnetic and optical properties of Co-doped ZnS nanoparticles, J. Magn. Magn. Mater. 652, 174188 (2026) [doi:10.1016/j.jmmm.2026.174188](https://doi.org/10.1016/j.jmmm.2026.174188) | metadata | unverified |

## Appendix C: Limits of this review

- No supplementary material exists on the arXiv page; no raw data were available.
- Figure values were traced from the vector graphics of the PDF; the grain sizes were segmented from raster micrographs. Both carry reading uncertainties and may differ from the files behind the paper.
- Refs. 48 and 59 and ref. 14 were not opened, ref. 50 was checked by its record title only, and several sources were read at abstract level only. Some hosts were blocked by this session's network settings.
- Refs. 8, 38 and 51 of the paper were not matched to a bibliographic record.
- Most background references were checked for record only, not for content.
- No person has checked this review.
