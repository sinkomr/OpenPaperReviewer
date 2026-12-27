# Review of "Quasi-one-dimensional adsorbate-induced refaceting and plasmon evolution mediated by gold atomic wires on Si(775)"

| | |
|---|---|
| Paper | arXiv:2612.17105v1 (with its supplementary figures) |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper follows a Si(775) surface from 0.32 to 0.96 ML of Au with SPA-LEED and momentum-resolved EELS. The data show that extra Au destroys the (775) step order, that a surface with the (553) step period and √3 areas appears by 0.56-0.64 ML, and that the plasmon dispersion changes markedly with coverage. The assignments of (332) facets at 0.48 ML and (331) facets near 1 ML are much weaker than stated: one diffraction energy is used, the 0.48 ML profile is not periodic with the (332) spacing, and no (331) peaks are identified. The statement that the (111) areas are insulating rests on a missing plasmon branch, while photoemission reports a weakly metallic band for √3 Au/Si(111). The main reason for caution is that the named facet sequence, the paper's central result, is established only for part of its members.

**In plain language.** Adding gold to a stepped silicon surface changes the spacing of its atomic steps and the way electrons oscillate along gold wires on it. The measurements show these changes clearly. Some of the specific new surface angles named, and some explanations of why things happen, need more evidence.

## 2. What the paper establishes

- Clean surfaces are poorly ordered and Au at 0.32 ML (775) and 0.48 ML (553) orders them (A-01, A-02).
- A streak modulation persists up to 0.1 ML surplus on (775), and the cited double-chain model has not been shown to reproduce it (A-04, A-05).
- By 0.40 ML the (775) spots broaden and by 0.48 ML they are gone (B-01, B-05). At 0.56-0.64 ML the (553) step period appears, with √3 areas, and the area and Au budget at 0.64 ML recomputes correctly (B-06, B-07, B-08).
- Plasmons disperse along the wires and not across them (C-01). The 0.40 ML dispersion matches 0.32 ML, 0.48 ML is steepest, and 0.56/0.64 ML lie close to Si(553)-Au (C-06, C-07, C-09). No second dispersing branch is resolved (C-13).
- Anisotropic √3 areas coexist with the 1D-wire facets (B-16); this is shown structurally, not as a 2D electronic response.
- Coverage changes the plasmon energy at a given momentum by about 60% (C-16), and structure and electronic response change together (E-01).

Spectra are shown unprocessed for a full momentum series at one coverage and for all coverages at one momentum, so the main dispersing peak can be seen without the fits.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The (332) and (331) facets, and their plasmon fingerprints, are weakly established (B-09, B-12, B-13, C-08, C-14, C-15)

At 0.48 ML one interval of about 19 %SBZ is marked in Fig. 2(c). Read at 400 dpi, the same trace has peaks near −43, −25, 0, +18.5 and +44 %SBZ, with gaps alternating between about 18 and 25; the 0.32, 0.56 and 0.64 ML profiles are close to regular grids. A disordered mixture of (775) and (553) terraces would also give a mean spacing near the midpoint, 19 %SBZ. For (331) no peak position is given, and Ref. 27 predicts a √3-like structure on (775) terraces at 0.96 ML [C-001]. Only 138 eV is used, while facet orientation is normally obtained from the energy dependence of the spots [C-012]. The plasmon assignments inherit this: the steep 0.48 ML curve is real but is tied to (332) only through LEED, and the 0.96 ML curve lies close to the (775) curves. Energy-dependent SPA-LEED or STM at 0.48 and 0.96 ML would settle it.

#### I-2: The mechanism of quasi-1D stabilization is not tested (B-14)

No surface energies are computed or measured and no non-1D comparison is made, so a role of one-dimensionality is not shown. DFT facet energies against Au chemical potential would address this.

#### I-3: What is known about the (111) areas (B-15, C-12)

The abstract states coexistence above 0.40 ML "as evident from" √3 diffraction, but √3 is shown only at 0.64 and 0.96 ML and described as faint at 0.56 ML after long annealing. At 0.48 ML the (111) miniterraces are inferred from geometry and, as Sec. III B says, are invisible in LEED. Their insulating character is inferred from the absence of a second plasmon branch. Photoemission reports a dispersing metallic band on α-√3 Au/Si(111) [C-008], and a later study calls the pristine surface metallic, weakly so, with about 0.1 electron per cell [C-009]. Sec. III C allows "insulating or has very low conductance", which a weakly metallic layer could meet, but the abstract and Sec. IV say insulating, and a missing loss on narrow, domain-walled terraces does not measure conductance: a plasmon could be damped or shifted. A measurement on flat √3 Au/Si(111) with the same instrument would be a direct reference.

#### I-4: Electron-hole pair decay is compatible with the widths, not shown to dominate (D-05)

The argument is that widths extrapolate to zero with energy. No instrumental or momentum-window broadening is removed and no other channel is estimated. In Fig. 4(b) the dispersion lies outside the drawn electron-hole continuum at small and large momentum, while the widths stay large. The conclusions' wording ("fully compatible") is supported; the abstract's "dominant mechanism" is not yet.

## 4. Minor and cosmetic points

- A-03: the 150-180 nm correlation length is ten times the value in Ref. 45 (about 17 nm); likely ångström read as nanometre [C-005].
- A-06: 0.001 Å⁻¹ resolution disagrees with the cited instrument paper (transfer width 960 Å) and the group's own 0.01 Å⁻¹ [C-006, C-003].
- B-02: the 0.03 ML tolerance on Si(553) could not be checked (Cannot Evaluate).
- B-03, B-04: a weak modulation is reported at 0.96 ML, so it is not a unique (775) marker; no 0.56 ML trace exists in Fig. 2(e).
- B-10, B-11, B-18: the 0.48 ML budget is conditional; phase boundaries are not bracketed; the free-energy ordering is asserted.
- B-17: that new terraces keep the Au double strand is not shown by LEED, which the text partly says itself; the group's earlier study read the streak modulation as three Au sub-chains per (775) terrace [C-003], and this is not discussed.
- C-02 to C-04: the perpendicular loss is marked at about 190 meV, not 240 meV; its quantum-well assignment and coverage range are not established.
- C-05, C-10, C-11: "exceptionally narrow" widths have no comparison numbers; surplus Au is not shown to lower the slope; the group's earlier study found the (553)/(775) slope ratio follows terrace width [C-004].
- D-01 to D-04: the intensity maximum is at 0.031 Å⁻¹ at 0.48 ML, so "always 0.05" does not hold; the 0.96 ML resonance is narrower than the 0.48 ML one; one guide line carries the zero-width extrapolation; 0.40 and 0.96 ML rise well above the 0.32 ML line.
- D-06: photoemission gives more than one metallic band on Si(553)-Au [C-007, C-004].
- D-07: widths at 0.56 ML lie about 10% below the Si(553) reference; 0.64 ML matches better.
- Scales: Fig. 2(c) spacings read 6-8% below the printed %SBZ values.

## 6. References

Refs. 27 and 29 support part of what they are used for; Ref. 29's three-sub-chain conclusion and Ref. 27's 0.96 ML structure are not discussed. Ref. 54 supports the fit and reports a width dependence against the new interpretation. Ref. 6 supports (775) stability, not anything on (331). Refs. 45 and 40 do not support the numbers attributed to them. Refs. 23 and 46 were read as abstracts only and do not settle the specific statements. Ref. 5 was not read. Refs. 50-52 and 55 were not read.

## 7. Methods

Sound: in-situ preparation with diffraction checks, coverage control with microbalances, raw EELS spectra shown, and a clear (775) reference. Gaps: one diffraction energy for facet identification, no coverage uncertainty, no fit-parameter table, no width deconvolution, no stated replication, and data available only as figures or on request.

## 8. What would settle the open questions

1. SPA-LEED reciprocal-space maps at 0.48 and 0.96 ML (smallest set for I-1, together with full peak indexing).
2. STM of the 0.48-0.96 ML surfaces (I-1, and the Au row count in B-17).
3. EELS on flat √3 Au/Si(111), or photoemission on the faceted surface (I-3).
4. DFT surface energies across the facets (I-2).
5. Deconvolved line widths against a computed loss function (I-4).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: Au at optimum coverage orders the (775) and (553) step trains | established |
| B-06: (553) facets at 0.56-0.64 ML | established |
| B-09: A (332) facet forms at 0.48 ML | established in part |
| B-13: The sequence (775), (332), (553), (331) seen by LEED | established in part |
| B-14: The quasi-1D nature of the wires stabilizes the sequence | established in part |
| B-15: (111) coexistence above 0.40 ML, shown by sqrt3 diffraction | established in part |
| B-16: Quasi-1D properties mix with anisotropic 2D properties | established |
| C-01: Plasmon response is strictly anisotropic | established |
| C-08: The steep dispersion belongs to (332) facets | established in part |
| C-12: (111) areas are insulating | established in part |
| C-15: Dispersions identify the facets | established in part |
| C-16: Au coverage tunes the plasmon dispersion over a wide range | established |
| D-05: Electron-hole pair generation dominates plasmon decay | established in part |
| E-01: Strong correlation of structure and electronic properties | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Clean surfaces lack long-range step order | 1 | Supported | none | High |
| A-02 | Au at optimum coverage orders the (775) and (553) step trains | 2 | Supported | none | High |
| A-03 | Correlation length along the wires quoted as 150-180 nm | 1 | Contradicted | Minor | Medium |
| A-04 | x2 streaks carry a modulation that is robust up to +0.1 ML | 1 | Supported | none | High |
| A-05 | The double-chain model does not account for the streak modulation | 2 | Supported | none | Low |
| A-06 | Stated instrument resolution | 1 | Contradicted | Minor | Medium |
| B-01 | At 0.40 ML the step-train spots broaden and shift | 2 | Supported | none | Medium |
| B-02 | Si(775) tolerates more surplus Au than Si(553) | 2 | Cannot Evaluate | Minor | Low |
| B-03 | The streak modulation marks Si(775)-Au facets | 2 | Partially Supported | Minor | High |
| B-04 | The modulation vanishes at 0.56 ML | 1 | Unsupported | Minor | High |
| B-05 | (775) spots gone at 0.48 ML | 2 | Supported | none | Medium |
| B-06 | (553) facets at 0.56-0.64 ML | 2 | Supported | none | Medium |
| B-07 | sqrt3 spots show coexisting monolayer-covered (111) areas | 2 | Supported | none | Medium |
| B-08 | Area budget: (553) plus (111) is complete at 0.64 ML | 2 | Supported | none | High |
| B-09 | A (332) facet forms at 0.48 ML | 2 | Partially Supported | Major | Medium |
| B-10 | (332) area fraction and Au budget at 0.48 ML | 2 | Partially Supported | Minor | Medium |
| B-11 | (332) above 0.40 ML, then (553) above 0.50 ML | 2 | Partially Supported | Minor | Medium |
| B-12 | (331) facets near 1 ML | 2 | Unsupported | Major | Medium |
| B-13 | The sequence (775), (332), (553), (331) seen by LEED | 2 | Partially Supported | Major | Medium |
| B-14 | The quasi-1D nature of the wires stabilizes the sequence | 3 | Partially Supported | Major | High |
| B-15 | (111) coexistence above 0.40 ML, shown by sqrt3 diffraction | 2 | Partially Supported | Major | High |
| B-16 | Quasi-1D properties mix with anisotropic 2D properties | 2 | Supported | none | Low |
| B-17 | Surplus Au is accommodated by narrower terraces keeping the double strand | 3 | Unsupported | Minor | Medium |
| B-18 | Surface free energy rises along the facet sequence | 2 | Unsupported | Minor | Medium |
| C-01 | Plasmon response is strictly anisotropic | 2 | Supported | none | Medium |
| C-02 | Non-dispersive perpendicular loss at about 240 meV | 1 | Contradicted | Minor | High |
| C-03 | The perpendicular loss is a quantum well state | 2 | Unsupported | Minor | Medium |
| C-04 | The perpendicular loss appears only between 0.40 and 0.64 ML | 2 | Partially Supported | Minor | Low |
| C-05 | Exceptionally narrow plasmon widths show high coherence | 2 | Unsupported | Minor | Low |
| C-06 | Dispersion at 0.40 ML equals that at 0.32 ML, so (775) still dominates | 2 | Supported | none | Medium |
| C-07 | 0.48 ML has the steepest dispersion, above Si(553) | 2 | Supported | none | Medium |
| C-08 | The steep dispersion belongs to (332) facets | 2 | Partially Supported | Major | Medium |
| C-09 | The 0.56 and 0.64 ML dispersion is that of (553) facets | 2 | Supported | none | Medium |
| C-10 | Lower slope than Si(553) is due to surplus Au atoms | 2 | Unsupported | Minor | Low |
| C-11 | Band structure, not terrace width, explains the (775)-(553) slope difference | 2 | Unsupported | Minor | Medium |
| C-12 | (111) areas are insulating | 3 | Partially Supported | Major | Medium |
| C-13 | No dispersing feature from the (111) facets | 1 | Supported | none | Medium |
| C-14 | The weak loss above 0.64 ML comes from (331) facets | 2 | Unsupported | Major | Medium |
| C-15 | Dispersions identify the facets | 2 | Partially Supported | Major | Medium |
| C-16 | Au coverage tunes the plasmon dispersion over a wide range | 2 | Supported | none | High |
| D-01 | Peak excitation probability is always near 0.05 per angstrom | 1 | Contradicted | Minor | High |
| D-02 | At 0.48 ML the resonance shifts and narrows | 2 | Partially Supported | Minor | Medium |
| D-03 | Line widths extrapolate to zero at zero energy for all coverages | 2 | Partially Supported | Minor | Medium |
| D-04 | Above 230 meV widths split into linear and sub-linear groups | 2 | Partially Supported | Minor | High |
| D-05 | Electron-hole pair generation dominates plasmon decay | 2 | Partially Supported | Major | Medium |
| D-06 | A single band crosses the Fermi level on Si(553)-Au | 1 | Contradicted | Minor | Medium |
| D-07 | Widths on (775) at 0.56 ML match Si(553) at 0.48 ML | 2 | Partially Supported | Minor | Medium |
| E-01 | Strong correlation of structure and electronic properties | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | C. Braun et al., Si(775)-Au atomic chains: Geometry, optical properties, and spin order, Phys. Rev. Materials 1, 055002 (2017) | abstract | confirmed |
| C-002 | L. J. Pedri, W. Wu and M. C. Gallagher, Au-Induced Nanostructuring of Vicinal Si Surfaces, J. Phys.: Conf. Ser. 61, 322 (2007) | full_text | confirmed |
| C-003 | Z. Mamiyev, C. Tegenkamp and H. Pfnür, Plasmon localization by adatoms in gold atomic wires on Si(775), J. Phys.: Condens. Matter 33, 205001 (2021) | full_text | confirmed |
| C-004 | T. Lichtenstein et al., Two-dimensional crossover and strong coupling of plasmon excitations in arrays of one-dimensional atomic wires, Phys. Rev. B 93, 161408 (2016) | full_text | confirmed |
| C-005 | Z. Mamiyev et al., Plasmon Standing Waves by Oxidation of Si(553)-Au, J. Phys. Chem. C 123, 9400 (2019) | full_text | confirmed |
| C-006 | T. Nagao and S. Hasegawa, Construction of an ELS-LEED: an electron energy-loss spectrometer with electrostatic two-dimensional angular scanning, Surf. Interface Anal. 30, 488 (2000) | abstract | confirmed |
| C-007 | J. N. Crain et al., Fractional Band Filling in an Atomic Chain Structure, Phys. Rev. Lett. 90, 176805 (2003) | abstract | confirmed |
| C-008 | H. M. Zhang, T. Balasubramanian and R. I. G. Uhrberg, Surface electronic structure study of Au/Si(111) reconstructions: Observation of a crystal-to-glass transition, Phys. Rev. B 66, 165402 (2002) | abstract | confirmed |
| C-009 | L. V. Bondarenko et al., Large spin splitting of metallic surface-state bands at adsorbate-modified gold/silicon surfaces, Sci. Rep. 3, 1826 (2013) | full_text | confirmed |
| C-010 | Z. Mamiyev et al., Enforced Long-Range Order in 1D Wires by Coupling to Higher Dimensions, Phys. Rev. Lett. 126, 106101 (2021) | abstract | confirmed |
| C-011 | J. N. Crain et al., Electronic Effects in the Length Distribution of Atom Chains, Phys. Rev. Lett. 96, 156801 (2006) | abstract | confirmed |
| C-012 | M. Horn-von Hoegen, Growth of semiconductor layers studied by spot profile analysing low energy electron diffraction – Part I, Z. Kristallogr. 214, 591 (1999) | abstract | confirmed |
| C-013 | R. Hild et al., Kinetics of Au induced faceting of vicinal Si(111), Surf. Sci. 512, 117 (2002) | metadata | unverified |
| C-014 | S. Sanna et al., How One-Dimensional Are Atomic Gold Chains on a Substrate?, J. Phys. Chem. C 122, 25580 (2018) | abstract | confirmed |

## Appendix C: Limits of this review

- Refs. 5, 42, 50-52 and 55 were not read; Ref. 44 was read as an abstract only [C-011]; Refs. 23, 27, 40, 46 and the added sources C-007, C-008, C-011, C-012 were read as abstracts or records only. Some publisher and repository hosts were blocked by the network settings of the run.
- No raw data; values from plots carry the reading uncertainty given.
- The √3 Au/Si(111) literature concerns extended surfaces, not narrow terraces between facets.
