# Review of "Study on Thickness and Temperature Dependence of Thermoelectric Properties in SnS Nanofilms"

| | |
|---|---|
| Paper | arXiv:2609.08734, v1 (English translation of Acta Phys. Sin. 75, 070709 (2026), doi:10.7498/aps.75.20251794) |
| Notices on the paper | none found on arXiv or in OpenAlex; the journal's own page could not be reached |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Opus 5.6 (claude-opus-5-6); effort: medium |
| Tool | Claude Code 2.1.354 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures the Seebeck coefficient, electrical conductivity and thermal conductivity of four sputtered SnS films (82, 199, 616 and 813 nm) from 300 to 600 K. It reports a thermoelectric figure of merit ZT of up to 1.01, calls all four films better than bulk SnS, and credits their low dimension through quantum confinement, energy filtering and phonon scattering. The plotted data are consistent with each other, ZT does rise with temperature, and the two thick films do lie above the comparison curve. The explanation does not hold. The best films are the thickest ones, the Seebeck coefficient is lowest in the thinnest film, and 82 nm is about 6 to 19 times too thick for quantum confinement at room temperature. The most important reason is the missing control: the only bulk reference is a doped crystal from another laboratory, so a difference in composition, doping or crystal axis cannot be told from a size effect. The ZT values also need support, because they appear to combine electrical data taken along the film with thermal data taken mainly through it, and they carry no uncertainty.

**In plain language.** Thermoelectric materials turn heat into electricity, and ZT is the usual score for how well they do it. This paper reports good scores for thin films of tin sulfide and says they are good because the films are thin. Its own graphs show the thicker films doing best and the thinnest one about level with ordinary material. The films may well be good, but the paper does not show why, and the scores need error bars and a check that every part was measured in the same direction.

## 2. What the paper establishes

- Four films of clearly different thickness contain Sn and S (A-02, A-03) and were measured at seven temperatures (A-04).
- All films conduct by holes (B-01, B-02). Their Seebeck coefficients are 266 to 406 µV/K, generally above the comparison crystal (B-04, B-09), and rise with thickness (B-05).
- Their conductivity is below that of the crystal and falls with temperature, as expected when lattice vibrations limit the carriers (B-10, B-12, B-13, F-06).
- Thermal conductivity falls with temperature and is lower in the thinner films. In the two thick films it is close to that of the crystal, and carriers contribute little to it (D-02, D-05, D-06, D-07).
- ZT rises with temperature in every film (E-05).
- Every plotted power factor and ZT can be recomputed from the other figures (C-02, and the checks in C-01 and E-02). The raw TDTR signals are shown with their fits, and the fits are good (A-06).

## 3. Main problems

### 3.1 Critical

#### I-1: Nothing ties the improvement to low dimension (F-01)

If making SnS thinner improved it, ZT would rise as thickness falls. At 500-600 K the 616 and 813 nm films are best, and the 82 nm film exceeds the crystal by only 2-16% (Fig. 8, p. 14). The 199 nm film leads at 350-450 K, but by no more than 7% over the 813 nm film, within uncertainty. The power factor of the 82 nm film is 14-26% below the crystal's (Fig. 5, p. 10). At its best point the 616 nm film beats the crystal by 1.52 times, of which 1.46 comes from the power factor and 1.04 from thermal conductivity, in a film whose behaviour the paper calls bulk-like (pp. 8 and 13). The reference is a doped crystal from another laboratory, of unstated axis, so differences in composition, doping, axis or measurement direction could produce the gap without any size effect. A bulk or very thick sample made from the same source, compared at equal carrier density, would settle it.

#### I-2: The data run against quantum confinement (F-02)

Confinement should grow stronger in thinner films, yet the Seebeck coefficient at 300 K is 266 µV/K at 82 nm and 314-318 µV/K at 616-813 nm (Fig. 3, p. 7). The scale is also wrong. The energy h²/(8 m d²) for an 82 nm film is about 0.3 meV for a carrier mass of 0.2 electron masses, against a thermal energy of 26 meV at 300 K. The paper's own reference [18] finds a gain only below the thermal de Broglie wavelength [C-004], which is 4 to 14 nm for masses of 1 to 0.1. The paper suggests that grain-boundary states could confine carriers (p. 6) but gives no data for it. If more carriers in thinner films hide the effect (p. 8), then carrier density, not confinement, controls the Seebeck coefficient.

#### I-3: Energy filtering is asserted, and simpler causes fit (F-03, F-05, C-03)

In energy filtering, barriers at grain boundaries stop slow carriers and so raise the Seebeck coefficient. No barrier height, grain size, carrier density or mobility is measured. Conduction limited by barriers should improve with temperature; in Fig. 4 (p. 9) it falls roughly as T to the power -1.1 to -1.5, which the paper itself assigns to lattice vibrations. The rise of the Seebeck coefficient with temperature is steeper in the comparison crystal (109 µV/K from 300 to 600 K) than in any film (37 to 88 µV/K), so film grain boundaries are not needed to explain it. About 3.5 times fewer carriers than in the doped crystal would explain the higher Seebeck coefficient at 300 K without filtering. Fewer carriers would not explain why the power factor of the two thickest films is also higher. That gain is real relative to this crystal, but nothing shown ties it to band structure or filtering, and it is absent in the thinnest film. Hall measurements on each film would decide.

### 3.2 Major

#### I-4: ZT has no uncertainty and probably mixes directions (E-01, E-02, E-03, E-04)

The three properties in ZT must be measured in the same direction [C-006]. The electrical instrument measures along a film and TDTR senses mainly through it; the paper never mentions direction. In SnS the calculated cross-plane lattice conductivity is 40-60% below the in-plane value [C-002]. If the layers lie in the plane, the 1.01 could be as low as 0.4-0.6; with random orientation the effect would be small. No texture data are given. Fig. 8 has no error bars. The 10% on thermal conductivity, with assumed errors of 5% on the Seebeck coefficient and 7% on conductivity, gives about 16% on ZT. The 82 nm film is then not resolved from the crystal, so "all four" are not shown to be better. The thickness dependence rests on what appears to be one film per thickness and is not monotonic. The TDTR signal at 550 K, where the best value lies, is not shown. In-plane thermal conductivity and repeat films would resolve this.

#### I-5: Electrical values far outside known SnS films are not explained (A-05, B-11)

The films have conductivities of 310-350 S/cm at 300 K. Sputtered undoped SnS is reported at 0.004 to 0.07 S/cm and an undoped crystal at 0.18 S/cm [C-003], some 2000 times less than here. No dopant, substrate or carrier density is given. Substrates can distort such measurements [C-007], although the near-constant conductivity from 82 to 813 nm argues against a large contribution. The paper explains the lower conductivity by a mobility "far lower" than in the crystal. The weighted mobility computed from its own data [C-005] is instead higher in three films (498 to 610 against 356 cm²/(V s) at 300 K); a heavier carrier mass could account for that, but none is shown. Hall data, the dopant and a bare-substrate run would resolve it.

#### I-6: The bulk reference is mislabelled (B-03)

The comparison curve is called undoped SnS (p. 6). The abstract of the cited work [32] describes hole-doped crystals with a 300 K power factor near 30 µW/(cm K²), the value plotted [C-001]. The plotted conductivity, 690 S/cm, is thousands of times that of an undoped crystal [C-003]. Since doping lowers the Seebeck coefficient, the label matters for every comparison. The same paper reports better Se-alloyed crystals. The composition and axis of the curve should be stated.

#### I-7: Scale bars and printed thicknesses disagree (A-01)

In Fig. 1 (p. 4) the 100 nm bars give about 106, 156, 546 and 782 nm for films labelled 82, 199, 616 and 813 nm: differences of +29%, -22%, -11% and -4%. The labels are consistent with each other, so the bars may simply be drawn wrongly, but the paper gives no way to tell. Conductivity scales inversely with thickness, so an error of this size at 82 nm would outweigh that film's whole ZT margin. The original micrographs would settle it.

#### I-8: The thermal conductivity values and their explanation need support (A-07, D-03, D-04, F-04)

A good fit does not show that thermal conductivity is what the fit determines. No model inputs or sensitivities are given, although sensitivity to the film can be low and must be shown; the source describes this for well-conducting films [C-013], and SnS is an easier case. The error bars, the fall with temperature and the match of the thick films to the crystal make the values plausible. In Fig. 6(a) the 300 and 400 K curves coincide, yet the reported values are 2.1 and 1.5 W/(m K). The size argument rests on phonon mean free paths peaking at 50-150 nm, taken from [56], which could not be opened. A first-principles study read in full finds 1-30 nm, with half the heat carried below about 5 nm [C-002]; an 82 nm film would then lose roughly 10-20% by this review's estimate, not the 36% observed. Phonon scattering in some form does help the thin films. In the two best films the thermal conductivity is within 16% of the crystal's and adds little to ZT. Input and sensitivity tables, grain sizes and a calculated film conductivity would resolve this.

## 4. Minor and cosmetic points

- B-07: the text says the 82 nm Seebeck curve flattens and the 199 nm curve declines after 550 K; Fig. 3 shows the steepest rise of both there.
- B-08: the bipolar effect is offered for that decline, which is one 6 µV/K dip that reverses at 600 K.
- B-06: carrier density and crystallinity are used to explain the thickness trend but were not measured. Eq. (4) is the form for metals and degenerate semiconductors, which does not suit coefficients of 266-406 µV/K.
- C-01: the 199 nm film's power factor is below the crystal's at 300, 550 and 600 K.
- D-01: the thermal conductivities of the thick films are not significantly below the crystal, as p. 13 itself says.
- E-06: most of the rise of ZT comes from the factor T; the ratio of power factor to thermal conductivity rises by only 1.07 to 1.26.
- G-02, G-04, G-05: the stated limits of bulk SnS have no source, no framework is presented, and structure was characterized only by SEM and by EDS of one film.
- The thickest film is called both 813 and 800 nm.
- Reference [45] is given as article 47; the record found for these authors is article 78. Reference [1] could not be found. The DOI in the first-page note has two extra digits.

## 6. References

Four references were on the reading list. [18] was read in full: it supports the general idea of confinement and sets a size limit that these films exceed. [32] was read as an abstract: it supports the plotted power factor and contradicts the word "undoped". [9] was read as an abstract, which does not settle whether filtering was shown. [56] could not be opened. Of the other references, all but [1] have a matching record, with a wrong article number in [45]. [31], cited for p-type SnS, is about YbB6.

## 7. Methods

- Samples: preparation, substrate, phase, texture and carrier density are missing.
- Electrical measurement: suitable instrument and correct arithmetic; no substrate check.
- TDTR: signals, fits and error bars are shown; inputs and sensitivities are not.
- Direction: not stated, and probably different for the electrical and thermal data.
- Comparison: one doped crystal; no control made the same way.
- Statistics: error bars on one quantity only; number of films not stated.

## 8. What would settle the open questions

1. Hall carrier density and mobility for all four films, with the dopant and substrate named (I-1, I-3, I-5). **Smallest set for the Critical findings, with item 2.**
2. A bulk or very thick SnS sample from the same source, measured the same way and compared at equal carrier density (I-1, I-2, I-6).
3. In-plane thermal conductivity, or texture data that bound the anisotropy (I-4).
4. Propagated uncertainties and repeat films at each thickness (I-4).
5. The original SEM images with instrument scale bars (I-7).
6. TDTR inputs, sensitivities and the 550 K signals (I-8).
7. X-ray diffraction and grain size for each film, with a calculated film conductivity (I-8).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| E-01: all four films are superior to bulk | established in part |
| E-02: ZT of 1.01 at 550 K at 616 nm | established in part |
| E-04: ZT depends strongly on thickness | established in part |
| E-05: ZT rises with temperature | established |
| F-01: low dimension boosts performance | not established |
| F-02: quantum confinement is a cause | contradicted |
| F-03: energy filtering is a cause | not established |
| F-04: phonon scattering is a cause | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | film thicknesses | 2 | Partially Supported | Major | Medium |
| A-02 | elements present | 1 | Supported | none | Medium |
| A-03 | sputtered films | 1 | Supported | none | Medium |
| A-04 | temperature range measured | 1 | Supported | none | High |
| A-05 | electrical measurement of the films | 2 | Partially Supported | Major | Medium |
| A-06 | quality of the TDTR fits | 1 | Supported | none | Medium |
| A-07 | reliability of the conductivity values | 2 | Unsupported | Major | Medium |
| B-01 | positive Seebeck coefficient | 1 | Supported | none | High |
| B-02 | p-type conduction | 1 | Supported | none | High |
| B-03 | comparator called undoped | 2 | Contradicted | Major | Medium |
| B-04 | Seebeck above the crystal | 1 | Supported | none | High |
| B-05 | Seebeck rises with thickness | 2 | Supported | none | High |
| B-06 | carrier concentration explains the thickness trend | 2 | Unsupported | Minor | Medium |
| B-07 | high-temperature reversal | 1 | Contradicted | Minor | High |
| B-08 | bipolar contribution | 2 | Unsupported | Minor | Medium |
| B-09 | largest Seebeck coefficient | 1 | Supported | none | High |
| B-10 | conductivity below the crystal | 1 | Supported | none | High |
| B-11 | much lower mobility | 2 | Unsupported | Major | Medium |
| B-12 | conductivity falls with temperature | 1 | Supported | none | High |
| B-13 | conductivity values of the 616 nm film | 1 | Supported | none | High |
| C-01 | power factor above the crystal | 2 | Partially Supported | Minor | High |
| C-02 | power factor near 500 K | 1 | Supported | none | High |
| C-03 | breaking the trade-off | 3 | Unsupported | Major | Medium |
| D-01 | conductivity below the crystal | 2 | Partially Supported | Minor | Medium |
| D-02 | conductivity falls with thickness | 2 | Supported | none | Medium |
| D-03 | phonon mean free paths in SnS | 2 | Contradicted | Major | Medium |
| D-04 | 82 nm truncates the main phonons | 2 | Unsupported | Major | Medium |
| D-05 | conductivity falls with temperature | 1 | Supported | none | High |
| D-06 | thick films near bulk | 1 | Supported | none | Medium |
| D-07 | small electronic share | 1 | Supported | none | Medium |
| E-01 | all films better than bulk | 3 | Partially Supported | Major | Medium |
| E-02 | highest ZT | 3 | Partially Supported | Major | Medium |
| E-03 | 1.5-fold improvement | 2 | Partially Supported | Major | Medium |
| E-04 | ZT depends on thickness | 2 | Partially Supported | Major | Medium |
| E-05 | ZT rises with temperature | 1 | Supported | none | High |
| E-06 | why ZT rises | 2 | Partially Supported | Minor | High |
| F-01 | low dimension improves performance | 3 | Unsupported | Critical | High |
| F-02 | quantum confinement as a cause | 3 | Contradicted | Critical | High |
| F-03 | energy filtering as a cause | 3 | Unsupported | Critical | High |
| F-04 | phonon scattering as a cause | 2 | Partially Supported | Major | Medium |
| F-05 | filtering drives the temperature trend | 2 | Unsupported | Major | High |
| F-06 | phonon scattering lowers conductivity | 1 | Supported | none | Medium |
| G-01 | potential of SnS | 1 | Supported | none | Medium |
| G-02 | limits of bulk SnS | 2 | Unsupported | Minor | Medium |
| G-03 | role of low-dimensional engineering | 1 | Supported | none | Medium |
| G-04 | foundation for materials development | 2 | Unsupported | Minor | Medium |
| G-05 | comprehensive characterization | 1 | Partially Supported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | He et al., Science 365, 1418 (2019) | abstract | confirmed |
| C-002 | Guo et al., Phys. Rev. B 92, 115202 (2015) | full_text | confirmed |
| C-003 | Motai et al., arXiv:2502.18922 (2025) | full_text | confirmed |
| C-004 | Hung et al., Phys. Rev. Lett. 117, 036602 (2016) | full_text | confirmed |
| C-005 | Snyder et al., Adv. Mater. 32, 2001537 (2020) | full_text | confirmed |
| C-006 | Nandihalli, Mater. Today Phys. 36, 101173 (2023) | full_text | confirmed |
| C-007 | Riss et al., Phys. Rev. Applied 19, 054024 (2023) | abstract | confirmed |
| C-008 | Wu et al., Adv. Energy Mater. 8, 1800087 (2018) | abstract | confirmed |
| C-009 | Tan et al., J. Mater. Chem. A 2, 17302 (2014) | abstract | corrected |
| C-010 | Zhu et al., Mater. Res. Lett. 12, 140 (2024) | abstract | confirmed |
| C-011 | Li and Yang, Physica E 145, 115521 (2023) | metadata | unverified |
| C-012 | Meng et al., Appl. Phys. Lett. 125, 044003 (2024) | abstract | confirmed |
| C-013 | Jiang et al., Rev. Sci. Instrum. 87, 075101 (2016) | abstract | corrected |

## Appendix C: Limits of this review

- Reference [56] could not be read in any form beyond its record; whether it says what the paper attributes to it is unknown (C-011).
- Reference [32] was read only as an abstract. The comparison curve could not be checked against its figures, so its composition and axis are inferred from the abstract and from the plotted values.
- The journal version of the paper could not be opened; only its Chinese abstract was seen.
- Values were read from plots with the uncertainties given in the extraction. No data files are available.
- The uncertainties of 5% and 7% used for ZT, the 1.5 MJ/(m³ K) and 10 MHz used for the thermal penetration depth, the masses used for confinement and the spread of phonon mean free paths used for the 82 nm estimate are this review's assumptions.
- The directions of the measurements are inferred from how the instruments normally work; the paper does not state them.
