# Review of "Pressure-Driven Structural Transitions without a Displacive Charge-Density Wave in La2SmNi2O7"

| | |
|---|---|
| Paper | arXiv:2607.03363v1 |
| Notices on the paper | none found on the arXiv abstract page (2026-12-26) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports synchrotron diffraction on La2SmNi2O7: a c-doubled ambient structure, no charge-density-wave (CDW) satellites at 15 K, and monoclinic to orthorhombic (15 GPa) to tetragonal (21 GPa) transitions. The extra reflections that double c are clearly visible and are the firmest result. The other conclusions hold only in narrower forms. The CDW null is not shown in the planes where a CDW is expected, and the displacement bound of "a few thousandths of an Å" applies only if the heavy atoms move. The 15 GPa transition is not fixed by the data: the single-crystal intensity test still reads monoclinic at 15.5 GPa. The statement in the discussion that monoclinic symmetry is incompatible with superconductivity rests on two pressures roughly coinciding.

**In plain language.** The authors looked at a nickel-based superconductor-related crystal with very bright X-rays. They found a subtle repeat pattern that earlier work had missed. Their claims about what is *absent* (a charge ripple) and about exactly where the crystal changes shape under pressure are stronger than the data shown can support.

## 2. What the paper establishes

- Superlattice reflections doubling c are present at 300 K and 15 K (B-01, B-02), with a c-glide extinction (B-04) and a correct cell transformation to a pseudo-orthorhombic setting (B-05).
- Sm sits mainly on the outer La sites; cation ratios agree with the nominal formula (A-02, B-09).
- The volume shrinks smoothly to 26.5 GPa with B0 = 147.3(16) GPa, close to the published La3Ni2O7 value (D-01, D-03).
- The powder cell is not tetragonal at 15 GPa (D-06), and the split reflections merge by 21 GPa (D-08, in narrowed form).
- Measuring single crystals at 10 K in helium under pressure is a real strength of the design, and an 18.5 GPa average tetragonal model has sensible Ni-O distances (E-01, narrowed).
- No large CDW modulation was noticed at 15 K and ambient pressure (C-01, narrowed).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The CDW null and its displacement bound are stronger than what is shown (C-01, C-02, C-03, C-05)

Fig. S3, the only figure cited, is a k = 0 section of the P21/n cell. The setting of q1 and q2 (p. 3) is not stated: in the P21/n setting neither lies in that section, and in Li et al.'s monoclinic setting only q1 would. The (a*, b*) planes the text says were searched are not shown. The sensitivity of 5×10⁻⁵ has no derivation. By this review's rough structure-factor estimate (Q = 6 Å⁻¹, recalled form factors, fully constructive phases), that sensitivity gives about 0.002 Å if all atoms move together, but about 0.012 Å for Ni alone and 0.04 Å for planar O alone. Weak charge-order reflections in La3Ni2O7 (about 10⁻⁴) and La2PrNi2O7 (about 10⁻⁵) needed a more intense beamline [C-004]. The "consistent with La3Ni2O7" citation is a muSR study that concludes a CDW is likely there [C-003]. Needed: (hk l) sections and line cuts at the candidate wave vectors, and a per-sublattice limit.

#### I-2: The trilayer contrast and the inference about correlations do not hold (C-07, C-09)

The cited trilayer study [30] calls its modulation likely weak, about 10⁻⁴ of Bragg intensity [C-002], twice this paper's quoted limit. The other [39] reports strong CDW peaks but finds no evidence that the CDW is secondary to the SDW, which argues against the exchange-striction origin the paper states [C-006]. The inference that electron-electron interactions are weaker in the bilayer family follows by elimination from these premises and from coupling references that do not compare the two families side by side.

#### I-3: A transition at 15 GPa is not fixed by the data (D-04, D-05, D-07, D-09)

![cos β, a/2c and the pair-intensity ratio against pressure](figures/fig3_cosbeta_ratio.png)

*What to look at: the orange ratio is still 0.43 at 15.5 GPa, and the green cos β crosses the blue a/2c and stays below it instead of merging. From Fig. 3 of Huang et al., arXiv:2607.03363v1; cropped and resized.*

An orthorhombic cell requires cos β = a/2c. The difference goes from about +0.002 below 14 GPa to about -0.002 at all pressures from 18 GPa (error bar about ±0.0012, so only 1.5 to 2 error bars on either side). Either β or a/c carries an unrecognized offset of that size, or a distortion remains. The single-crystal ratio, at 10 K rather than the powder's room temperature, drops between 15.5 and 16.5 GPa. Its legend says the c axis, but the SI counts (35/70 along a, 4/70 along c at 12 GPa) indicate the a axis. What is supported is a change somewhere in about 15-18 GPa.

#### I-4: Completion of the tetragonal transition at 21 GPa (D-08)

The peak is single at 21 GPa, but no instrumental width is shown, and only three pressures are plotted. A calibrant width against pressure would settle it.

#### I-5: The pressure refinements support less than stated (E-01, E-03)

The 3.5 GPa model (Table S3) has Ni-O bonds from 1.63 to 2.34 Å and displacement parameters up to 0.12 Å² at 10 K. Inside the dome one refinement is tabulated (18.5 GPa). Needed: CIFs, checkCIF output and restrained refinements for every pressure.

#### I-6: The doubling is not from O4 and O5 alone in the refined model (B-08)

Tables S1 and S2 put apical O2 0.13-0.15 Å off the x = 3/4 glide plane (8-9 σ), more than the 0.06 Å quoted for O4. Constrained refinements and CIFs would show whether this is real.

#### I-7: The link to published superconductivity is approximate (F-01, F-02)

Li et al. annealed their crystals in O2 before transport (preprint [C-001]); no anneal is reported here, so "identical synthesis" (growth) does not establish the same state. The coincidence of about 15 GPa is between room-temperature powder structure and another group's low-temperature transport.

#### I-8: Incompatibility of monoclinic symmetry with superconductivity is not shown (F-03)

The only support is that the reported dome onset and the weakening of the monoclinic distortion fall near the same pressure, using structure and transport from different crystals and temperatures. No test of superconductivity in a monoclinic state at fixed pressure exists here, and at 10 K the pair test still reads monoclinic at 15.5 GPa. The paper's own introduction reads Li et al. as showing that both monoclinic and tetragonal structures can support superconductivity (p. 2). Shi et al. find that structure type alone does not decide superconductivity in La3Ni2O7 [C-008]. What can be said is that the two pressures are close. A comparison at matched pressure and oxygen content would be needed.

## 4. Minor and cosmetic points

- C-04: chromium's strain wave is not 0.05 Å: a film study gives 0.5±0.2% of 2.9 Å, about 0.015 Å, and calls that slightly above bulk [C-005]. The paper's bound is still below that if it holds.
- E-08: Fig. 4a labels as tetragonal a c of about 20.24 Å near 18.9 GPa; Table S4 gives 19.537 Å at 18.5 GPa. The ratio equals sin β, so the curve is in the monoclinic setting.
- E-05: the 180° Ni-O-Ni angle is imposed by I4/mmm at 18.5 GPa, not measured at 21 GPa.
- B-07: metals are not exactly on the glide plane (Ni1 0.06 Å at 300 K).
- B-11, B-12: the 0.4% Ni-Ni contraction is 1.9σ, and the tables give 0.1%.
- B-03: no intensities for the 10⁻² ratio. B-10: DFT agrees on site preference only.
- C-06, C-08: mechanisms offered without estimates.
- D-02: compression isotropic only as in-plane average vs c (a -3.0%, b -2.2%, c -2.5% to 14.4 GPa).
- D-06: splitting excludes tetragonal, not monoclinic. D-11: the 12 GPa reference is for the 1313 polytype.
- E-02: doubling under pressure asserted without data. E-04: Ni-Ni "independent of pressure" within about 1.5%.
- E-06: 784 reflections at 18.5 GPa, not about 1500. E-07: Table S5 and peak positions give 0.40255 Å, not 0.4165 Å.
- F-04, F-06, F-07, F-09: electronic implications stated beyond the evidence; [9] reports superconductivity in the orthorhombic crystals only.
- Reference [36] is garbled (the record is Nature Physics 10, 97); [4], [27], [35], [40] are incomplete; "Table S3 to S5" and "Fig. S5 Rietveld" vs "Le Bail" are inconsistent.

## 6. References

Supporting as used: [48] (a model result); [26] partly (site preference; two-phase diagram). Partly supporting: [23] (preprint read; annealed crystals), [30] (no "sizeable" modulation), [39] (argues against exchange-striction), [11] (bulk modulus yes; the completeness remark not found in the main text), [17] (different polytype), [40], [47], [9]. Not supporting: [14]. Could not be read: [28], [37], [46]. Relevant and uncited: Misawa et al. [C-004] (v2 post-dates this paper).

## 7. Methods

Sound: synchrotron detection of weak superlattice reflections; cation analysis; equation of state; He medium and 10 K single-crystal measurements. Gaps: no CIFs or data statement; no noise analysis for the CDW limit; powder medium and pressure uncertainties not given; pressure refinements not checked for physical reasonableness; oxygen content unknown.

## 8. What would settle the open questions

1. **(resolves I-8)** Structure and resistivity on the same annealing batch, at matched pressures and low temperature.
2. Reciprocal-space sections and line cuts at q1, q2, 2q1, 2q2 with noise, and simulated intensities per sublattice.
3. A table of powder cell parameters with esds, with monoclinic and orthorhombic fits compared, and calibrant widths.
4. The pair ratio with counts along both axes at each pressure.
5. CIFs, structure factors and checkCIF reports for all refinements.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: Structure differs from published | established |
| B-02: c doubling | established |
| B-05: Pseudo-orthorhombic setting | established |
| B-08: Only O4 and O5 | established in part |
| C-01: No satellites | established in part |
| C-03: Displacement bound | established in part |
| C-05: Consistent with La3Ni2O7 | established in part |
| D-04: Abrupt cos beta change | established in part |
| D-05: Pair-intensity ratio | established in part |
| D-07: Monoclinic to orthorhombic at 15 GPa | established in part |
| D-08: Tetragonal at 21 GPa | established in part |
| E-01: Refinements in the SC dome | established in part |

F-03 (incompatibility with superconductivity, discussion) is not established; it is not counted as a headline claim because title and abstract do not depend on it.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Growth conditions | 1 | Supported | none | High |
| A-02 | Composition | 1 | Supported | none | Medium |
| B-01 | Structure differs from published | 2 | Supported | none | Medium |
| B-02 | c doubling | 2 | Supported | none | Medium |
| B-03 | Superlattice intensity | 1 | Unsupported | Minor | Medium |
| B-04 | c glide | 2 | Supported | none | Medium |
| B-05 | Pseudo-orthorhombic setting | 1 | Supported | none | High |
| B-06 | Refinement residuals | 1 | Supported | none | Medium |
| B-07 | Metals do not contribute | 2 | Partially Supported | Minor | Medium |
| B-08 | Only O4 and O5 | 2 | Partially Supported | Major | Medium |
| B-09 | Sm occupancy vs Li | 1 | Supported | none | Medium |
| B-10 | Agreement with DFT | 1 | Partially Supported | Minor | High |
| B-11 | Ni-Ni contraction | 1 | Unsupported | Minor | High |
| B-12 | Coupling increases | 2 | Unsupported | Minor | High |
| C-01 | No satellites | 2 | Partially Supported | Major | Medium |
| C-02 | Sensitivity | 2 | Unsupported | Major | High |
| C-03 | Displacement bound | 2 | Partially Supported | Major | Medium |
| C-04 | Weaker than canonical CDWs | 2 | Contradicted | Minor | Medium |
| C-05 | Consistent with La3Ni2O7 | 2 | Partially Supported | Major | Medium |
| C-06 | Meaning of small amplitude | 2 | Unsupported | Minor | High |
| C-07 | Trilayer CDW contrast | 1 | Contradicted | Major | High |
| C-08 | Smaller SDW | 2 | Unsupported | Minor | Medium |
| C-09 | Weaker interactions in n=2 | 3 | Unsupported | Major | High |
| D-01 | Smooth compression | 1 | Supported | none | High |
| D-02 | Isotropic compression | 2 | Partially Supported | Minor | High |
| D-03 | Bulk modulus | 1 | Supported | none | High |
| D-04 | Abrupt cos beta change | 2 | Partially Supported | Major | High |
| D-05 | Pair-intensity ratio | 2 | Partially Supported | Major | High |
| D-06 | Not tetragonal at 15 GPa | 1 | Partially Supported | Minor | High |
| D-07 | Monoclinic to orthorhombic at 15 GPa | 2 | Partially Supported | Major | Medium |
| D-08 | Tetragonal at 21 GPa | 2 | Partially Supported | Major | Medium |
| D-09 | Intermediate phase range | 2 | Partially Supported | Major | Medium |
| D-10 | Phase absent elsewhere | 1 | Supported | none | High |
| D-11 | Higher than undoped | 1 | Partially Supported | Minor | High |
| E-01 | Refinements in the SC dome | 2 | Partially Supported | Major | High |
| E-02 | Doubling under pressure | 2 | Cannot Evaluate | Minor | High |
| E-03 | Pressure tracking of bonds | 2 | Unsupported | Major | High |
| E-04 | Ni-Ni constant | 2 | Partially Supported | Minor | Medium |
| E-05 | Ni-O-Ni angle to 180 | 2 | Partially Supported | Minor | High |
| E-06 | Reflections per point | 1 | Contradicted | Minor | High |
| E-07 | Pressure wavelength | 1 | Contradicted | Minor | High |
| E-08 | Fig. 4 settings | 1 | Contradicted | Minor | High |
| F-01 | Same synthesis as Li | 1 | Unsupported | Major | Medium |
| F-02 | Dome onset coincides | 2 | Partially Supported | Major | High |
| F-03 | Monoclinic incompatible with SC | 3 | Unsupported | Major | High |
| F-04 | Linear angle optimizes Tc | 2 | Partially Supported | Minor | Medium |
| F-05 | SDW destabilized by tetragonality | 1 | Supported | none | Medium |
| F-06 | Orbital redistribution | 2 | Unsupported | Minor | High |
| F-07 | Electronic impact of distortion | 2 | Unsupported | Minor | Medium |
| F-08 | LT-HP crystallography unexplored | 1 | Supported | none | Low |
| F-09 | SC in both symmetries | 1 | Partially Supported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | F. Li, Z. Xing, D. Peng et al., Bulk superconductivity up to 96 K in pressurized nickelate single crystals, Nature 649, 871 (2025) | full_text | confirmed |
| C-002 | S. Ramakrishnan et al., Tracing the horizon of tetragonal-to-monoclinic distortion in pressurized trilayer nickelate La4Ni3O10, arXiv:2512.04975 (2025) | full_text | confirmed |
| C-003 | R. Khasanov et al., Pressure-enhanced splitting of density wave transitions in La3Ni2O7-d, Nature Physics 21, 430 (2025) | full_text | confirmed |
| C-004 | R. Misawa et al., Polar, checkerboard charge order in bilayer nickelate La3Ni2O7, arXiv:2603.25119 (2026) | full_text | confirmed |
| C-005 | A. Singer et al., Condensation of collective charge ordering in chromium, arXiv:1411.5623 (2014) | full_text | confirmed |
| C-006 | J. Zhang et al., Intertwined density waves in a metallic nickelate, Nature Communications 11, 6003 (2020) | full_text | confirmed |
| C-007 | M. Xu et al., Pressure-induced phase transitions in bilayer La3Ni2O7, J. Phys. Chem. C 130, 4911 (2026) | full_text | confirmed |
| C-008 | M. Shi et al., Spin density wave rather than tetragonal structure is prerequisite for superconductivity in La3Ni2O7-d, Nature Communications 16, 9141 (2025) | full_text | confirmed |
| C-009 | P. Puphal et al., Unconventional crystal structure of the high-pressure superconductor La3Ni2O7, Phys. Rev. Lett. 133, 146002 (2024) | full_text | confirmed |
| C-010 | Y.-F. Zhao and A. S. Botana, Electronic structure trends in La2RNi2O7 (R = Pr, Nd, Sm) from first-principles, arXiv:2606.16195 (2026) | full_text | confirmed |
| C-011 | I. Plokhikh et al., Unraveling spin density wave order in layered nickelates La3Ni2O7 and La2PrNi2O7 via neutron diffraction, Phys. Rev. Research (2026) | full_text | confirmed |
| C-012 | J. Zhan et al., Cooperation between electron-phonon coupling and electronic interaction in bilayer nickelates La3Ni2O7, Phys. Rev. Lett. 134, 136002 (2025) | full_text | confirmed |
| C-013 | S. Bötzel et al., Structural symmetry effects on the competition of density waves and superconductivity in bilayer nickelates, arXiv:2606.23022 (2026) | full_text | confirmed |
| C-014 | S. Kumar, Ø. Fjellvåg, A. O. Sjåstad, H. Fjellvåg, Physical properties of Ruddlesden-Popper (n = 3) nickelate: La4Ni3O10, J. Magn. Magn. Mater. 496, 165915 (2020) | metadata | unverified |
| C-015 | Y. Tsunoda et al., Strain wave in pure chromium, Solid State Commun. 14, 287 (1974) | none | unverified |
| C-016 | J. P. Pouget et al., Evidence for a Peierls transition in the blue bronzes K0.30MoO3 and Rb0.30MoO3, J. Physique Lettres 44, 113 (1983) | metadata | unverified |

## Appendix C: Limits of this review

- [28], [37] and [46] were not read (refused hosts, or no open copy searched successfully).
- The published version of Li et al. could not be opened (503); findings on [23] rest on its preprint v3, whose Tc values differ from those the paper quotes. [14], [39], [17], [9], [40], [47] were also read as preprints.
- Sources were searched and read in the relevant passages, not cover to cover.
- No raw frames, structure factors or CIFs were available; plot values were read by eye from 300 dpi renders.
- The displacement-bound estimate uses recalled form factors and is an order-of-magnitude check.
- Publisher pages were not searched for notices on each reference.
