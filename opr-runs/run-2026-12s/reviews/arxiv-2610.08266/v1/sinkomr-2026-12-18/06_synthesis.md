# Review of "Gradual Localization of Itinerant Cobalt 3d Electrons in the Pyrochlore Ferromagnetic Metal LuInCo4"

| | |
|---|---|
| Paper | arXiv:2610.08266v1 (cond-mat.str-el, submitted 6 Oct 2026) |
| Notices on the paper | none found on the arXiv abstract page (opened 2026-12-18); no ancillary files |
| Review | standard; 2026-12-18 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high (phases 0 to 6); Phase 7 sub-agent: claude-sonnet-5-5, effort: none exposed |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

Outside sources were reached at the level of the bibliographic record and the abstract only (the publisher full texts were not reachable from this environment), and several numbers used in the checks come from recollection and are labelled as such; see Appendix C.

## 1. Summary

The paper reports zero-field neutron diffraction on LuInCo4: powder data (HERMES) and a single-crystal triple-axis study (GPTAS 4G). It concludes that the magnetic structure is a q = 0 ferromagnet with an ordered Co moment of about 0.9 µB, that there is no antiferromagnetic or long-period helical order, and that a diffuse scattering signal whose Q-profile flattens on cooling shows "gradual localization" of the Co-3d electrons, which it proposes as the origin of the low-temperature metamagnetic transition. The structural and moment results stand: the powder refinement is a standard one, its moment (0.88(3) µB) agrees with the bulk saturation moment per Co (0.858 µB), and no extra magnetic reflections are seen. The title result does not stand as a finding. The diffuse signal was measured with unpolarized neutrons and no nuclear, empty-can or paramagnetic reference, the profile is shown only as a ratio to a single point, no form-factor fit is made, and the plotted ratios are larger than any Co-3d form factor allows, so a flat component that changes with temperature could produce the same trend. The most important reason is the missing separation of the magnetic signal, together with the missing fit, behind the localization inference (I-1). The helical-modulation exclusion is limited by an undocumented resolution to pitches below roughly 450 to 1400 Å (I-2).

**In plain language.** The authors used neutrons to look at how the magnetic moments of cobalt are arranged in a metal in which cobalt atoms form a lattice of corner-sharing tetrahedra. They show convincingly that the moments simply line up in the same direction, as in an ordinary magnet, with a size close to what bulk magnetization gives. They also saw a smooth, broad background of scattering that changes shape on cooling, and they read this as the cobalt electrons becoming more tightly bound to their atoms. The change of shape is real in their data, but the measurements do not yet show that the background comes from magnetism, nor that the change of shape means what they say; the explanation they offer for a low-temperature magnetic jump is therefore a hypothesis that remains to be tested.

## 2. What the paper establishes

- The powder pattern is described by a q = 0 ferromagnetic structure with a Co moment of 0.88(3) µB at 3 K, and the moment follows the saturation magnetization in the same direction at 50 and 200 K (A-02, A-03, A-04, A-06, A-08). The refined moment equals M_sat/4 = 0.858 µB within 0.7σ, an independent check the paper only mentions in passing. Noncollinear states are disfavoured by that agreement (canting θ ≲ 13° to 20° if only Co carries moment, A-09 calculation) and by the (200) intensity, though the latter is not quantified.
- The magnetic moment direction cannot be determined from powder data (A-05) and the lattice contracts by 0.41% from 400 to 3 K (A-10).
- Along four lines and in the (hhl) plane at 3 and 50 K no extra magnetic reflection is seen apart from nuclear, Al-can and stainless-steel features, which supports the absence of antiferromagnetic order along those directions (B-01, B-02; the scan temperature and sensitivity limit are not stated).
- The (111) reflection is a single Gaussian at 16 temperatures from 3 to 300 K with constant width and a peak height that doubles on cooling (B-05, B-06, B-07); the "forbidden (003)" peak is the Al(111) powder line (B-08, checked by calculation).
- A diffuse signal broadly distributed over the (hhl) plane exists, and along (h,h,2h) its intensity at |Q| up to 4.2 Å⁻¹ relative to that at 0.66 Å⁻¹ rises from 0.41 (300 K) to about 0.68 (50 K, flat below), with positive I(T) − I(200 K) at high |Q| at 3 and 50 K (C-01, C-04).
- Methods done well: a can with exchange gas to avoid container lines, a 400 K nuclear reference, 16-temperature single-crystal fits with scatter near counting statistics (Topic 3), raw maps shown beside the difference maps (P-10), and a growth procedure described in enough detail to repeat.

## 3. Main problems

### 3.1 Critical

None. No headline claim fails in every form its evidence supports.

### 3.2 Major

#### I-1: The diffuse signal is not shown to be magnetic, and the form-factor reading is not tested (C-02, C-07, D-01)

What is wrong. The title claim rests on a chain of three steps: the diffuse scattering is magnetic (C-02), its Q-dependence is the square of the Co-3d form factor times a constant (C-07), and the flattening of the profile therefore means more compact Co-3d spin density (D-01). Only the last link is argued, and none of the three is tested. The signal is unpolarized and elastic; there is no empty-can, no nuclear or paramagnetic reference (the crystal was measured only up to 300 K, below T_C = 306 K, and the reference temperature 200 K is itself ferromagnetic), and no field dependence (Sec. II, Fig. 5; Topic 5). The profile is a ratio to the single point h = 0.3 (|Q| = 0.66 Å⁻¹) without error bars (Fig. 5(h)) and no f²(Q) fit is made. Calculation (C-07): for a spherical Co²⁺-like form factor with coefficients recalled from the International Tables (unverified), f² falls to 0.19 of its h = 0.3 value at h = 1.9, yet the plotted ratio is 0.41 to 0.67 at every temperature, so a Q-independent or slowly varying component must be present, and a change in the weight of that component alone (B/(S f0²) from 0.4 at 300 K to 1.5 at 3 K) would reproduce the whole trend; a uniform offset of +130 ± 50 units (the size of the high-|Q| difference in the maps, assumed to apply also at h = 0.3, which the colour scale cannot show) would explain about 40% of the change at h = 1.9. Subtracting the 200 K map removes everything that does not depend on temperature (can, screws, incoherent scattering), and thermal diffuse scattering would fall on cooling, so a magnetic origin is the natural reading; what the subtraction cannot remove is a temperature-dependent nonmagnetic term or the change of the ferromagnetic fluctuation spectrum seen through the analyzer window. Other ordinary alternatives, a change of what part of the dynamics the analyzer integrates, and the q-dependence of the ferromagnetic susceptibility near T_C, are not excluded either. Timing also does not fit: about 0.19 of the 0.26 rise of the ratio at h = 1.9 occurs above 100 K, while the anisotropy and the metamagnetic transition are below about 100 K. The text itself notes that "further detailed measurements" are required, but it does so about the "origin of the gradual localization", which it treats as established in the title and the metamagnetic scenario.
Evidence. Fig. 5(a)-(h), p. 10 to 11; Sec. II; C-005 (abstract of [36]: a fitted form factor to energy-resolved data in a paramagnet); C-003.
What would resolve it. Polarized-neutron diffuse scattering at several temperatures (or an empty-can run plus a measurement above T_C), fitted with f²(Q) times a susceptibility factor plus a measured background, giving the form-factor radius and its uncertainty against T. The narrower statement that stands is that the elastic diffuse profile flattens on cooling.

#### I-2: The limit on long-period helical modulation is set by a resolution that is not documented (B-03, B-04)

What is wrong. The abstract says the data suggest "the absence of both antiferromagnetic order and long-period helical magnetic modulation". For the helical half, the evidence is a single Gaussian at (111) with a temperature-independent width, said to equal "the calculated instrumental resolution together with a modest sample mosaic spread" (p. 10). The resolution and the mosaic are not given (Sec. II, p. 4, gives only the collimations 40′-40′-40′-80′ and λ_i = 2.3665 Å), and the mosaic is adjustable. Calculation from Fig. 4(c): the FWHM in |Q| is 0.031, 0.014, 0.013 and 0.010 r.l.u. along the four lines; a splitting is resolved only if 2q ≳ FWHM, so pitches a/q longer than about 450 to 1430 Å (±30%) would not show as a splitting, and a constant width is also what an unresolved modulation present at all temperatures would give. The (111) has a magnetic part at all temperatures measured and no nuclear-only width is given.
Evidence. Fig. 3(g)-(j), Fig. 4(c); B-03, B-04.
What would resolve it. The calculated resolution and the mosaic, and the width of a purely nuclear reflection in the same geometry (or of the (111) above T_C); then state the pitch limit. The narrower statement that stands is that no splitting is resolved for pitches below about 450 to 1400 Å.

## 4. Minor and cosmetic points

- A-07: the moment is called "similar" to a DFT value of 1.3 µB that carries no reference; the refined 0.88(3) µB is 32% lower.
- A-09: the exclusion of noncollinear q = 0 states rests on a visual comparison of the (200) intensity at 3 K and 400 K with no calculated expectation; a stronger argument, the match of the refined moment to M_sat/4, is not used.
- A-10, B-09: the same peak shift is called a "spontaneous volume contraction" (p. 6) and a "thermal contraction" (p. 9); "spontaneous" needs a non-magnetic reference. In Fig. 4(a), two of four single-crystal scans shift by less than the 0.0029 that the powder contraction predicts (+0.0013 and −0.0010 against +0.0029).
- C-03: "around q = 0" cannot be checked; the data begin at |Q| = 0.66 Å⁻¹ and the map minimum is at the origin.
- C-05, C-06: isotropy is stated, not quantified, and "paramagnetic" spin fluctuations is a label for scattering measured entirely below T_C.
- D-02: [36] used a time-of-flight energy-resolved fit in a paramagnetic metal, not elastic diffuse scattering in a ferromagnet.
- D-04, D-05, E-01, E-02, E-04, E-05, E-06: the flat-band link, the association with the anisotropy, the mechanism for the metamagnetic transition and its extensions are labelled possible or conceivable and have no measurement behind them; the paper states that a model and in-field data are needed.
- The temperature of the survey scans in Fig. 3(b)-(e) is not stated; Fig. 5(e)-(g) uses a colour scale starting at 0, hiding negative differences; Figs. 4 and 5(h) have no error bars; the h = 1.5 point attributed to the Al can does not coincide with the calculated Al(111) and Al(200) positions along (h,h,2h) (h = 1.22 and 1.41).
- Refinement χ² of 0.585 to 0.940 is below 1; the e.s.d. scaling, the Lu2O3 fraction, the form factor and the occupancies are not given.
- No data or code availability statement.

## 5. Concerns raised at intake

Not applicable: standard review; the intake question could not be asked because the run was automated.

## 6. References

- [22] (Shiotani et al. 2024): abstract confirms T_C = 306 K, M_sat = 3.43 µB/f.u. at 5 K, Co-3d flat bands, the [100] easy axis and the [111] metamagnetic transition (supports its use); the DFT moment of 1.3 µB is not in the abstract.
- [36] (Tomiyasu et al. 2014): supports in part (a fitted partially delocalized form factor, but in energy-resolved data of a paramagnetic metal).
- [30], [32] (Mirebeau et al.): abstracts consistent with the ordered-spin-ice and ferromagnetic structures; the statement about the (200) reflection could not be checked.
- [40], [41]: support the general itinerant-metamagnetism statement in part; abstracts only.
- A Crossref lookup of 33 of the paper's 42 references found matching records for 31; [25] has no registry record for its built DOI; some, such as [7, 8, 11 to 15, 20, 24], were not checked. None carries a correction or retraction in its record.

## 7. Methods

Sound: the powder instrument, can and temperature set, the cross-check of the refined moment against the bulk, the 16-temperature single-crystal peak analysis, and the survey coverage (Topics 1, 3, 4, 8). Gaps: the diffuse measurement has no background, polarization or paramagnetic reference and no stated energy window or absorption treatment (Topic 5); the processing of Fig. 5 and the lack of error bars (Topics 6, 7); the sample characterization (Topic 2); and data availability (Topic 9).

## 8. What would settle the open questions

1. Polarized-neutron diffuse scattering at 3, 100 and 200 K, or an empty-can run plus a measurement above T_C, fitted with f²(Q) times a susceptibility factor plus a measured flat background (settles I-1, the smallest set for the title claim).
2. The calculated resolution, the mosaic and a nuclear-only reflection width, with the pitch limit stated (settles I-2; the smallest set for the helical statement).
3. The scan temperature and the AFM sensitivity limit for Fig. 3(b)-(e) (B-02).
4. The integrated (200) intensity with its uncertainty against the calculated noncollinear models (A-09).
5. Diffuse scattering in a field along [111] through the transition field and the temperature dependence of that field (E-01).

There is no Critical finding, so no set is marked as the smallest to resolve one.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-03: powder data well described by a q = 0 collinear ferromagnetic structure | established |
| A-04: Co moment 0.88(3) µB at 3 K | established |
| B-02: no antiferromagnetic order | established |
| B-03: no long-period helical modulation | established in part |
| C-02: the diffuse scattering is magnetic | established in part |
| C-04: the diffuse intensity distribution broadens on cooling | established |
| D-01: gradual localization of the Co-3d electrons | established in part |

For D-01 and C-02, the part that is established is that the elastic diffuse profile changes shape on cooling; that it is magnetic and means localization is a hypothesis consistent with the data.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | LuInCo4 as an itinerant-electron ferromagnet | 1 | Supported | none | Medium |
| A-02 | Same magnetic and paramagnetic cell | 1 | Supported | none | High |
| A-03 | q = 0 collinear ferromagnetic structure describes the powder data | 1 | Supported | none | Medium |
| A-04 | Co moment 0.88(3) µB at 3 K | 1 | Supported | none | Medium |
| A-05 | Moment direction undetermined | 1 | Supported | none | High |
| A-06 | Co moment comparable to the saturation magnetization | 1 | Supported | none | Medium |
| A-07 | Moment "similar" to the DFT value of 1.3 µB | 1 | Partially Supported | Minor | Low |
| A-08 | Temperature dependence follows M_sat | 1 | Supported | none | Medium |
| A-09 | Noncollinear states made less likely by the (200) intensity | 2 | Partially Supported | Minor | Medium |
| A-10 | Peak shift as "spontaneous volume contraction" | 1 | Partially Supported | Minor | High |
| A-11 | T_C and the low-temperature anisotropy, from [22] | 1 | Supported | none | Medium |
| B-01 | No additional magnetic reflections | 1 | Supported | none | Medium |
| B-02 | No antiferromagnetic order (antiferromagnetic half of the abstract sentence) | 2 | Supported | none | Medium |
| B-03 | No long-period helical modulation (helical half of the abstract sentence) | 2 | Partially Supported | Major | Medium |
| B-04 | Widths accounted for by resolution and mosaic | 2 | Unsupported | Major | Medium |
| B-05 | q = 0 over the whole temperature range | 1 | Supported | none | Medium |
| B-06 | A single Gaussian describes (111) at all temperatures | 1 | Supported | none | High |
| B-07 | Peak height grows with the moment | 1 | Supported | none | Medium |
| B-08 | (003) peak is from the aluminium can | 1 | Supported | none | High |
| B-09 | Peak shifts "consistent with thermal contraction" | 1 | Partially Supported | Minor | Medium |
| C-01 | Diffuse scattering is broadly distributed | 1 | Supported | none | High |
| C-02 | The diffuse scattering is magnetic | 2 | Partially Supported | Major | Medium |
| C-03 | The scattering is "around q = 0" | 2 | Partially Supported | Minor | Medium |
| C-04 | The intensity distribution broadens on cooling | 2 | Supported | none | Medium |
| C-05 | The scattering is nearly isotropic | 2 | Partially Supported | Minor | Low |
| C-06 | Paramagnetic spin fluctuations rather than spin-ice-like correlations | 2 | Partially Supported | Minor | Medium |
| C-07 | The q dependence follows the square of the Co-3d form factor | 2 | Unsupported | Major | Medium |
| D-01 | The Co-3d electrons gradually localize on cooling (title claim) | 2 | Partially Supported | Major | Medium |
| D-02 | [36] showed a partially delocalized form factor from low-q diffuse scattering | 1 | Partially Supported | Minor | Medium |
| D-03 | Itinerant and localized form factors differ most at low q | 1 | Supported | none | Low |
| D-04 | Localization reflects flat-band-derived localized character | 2 | Unsupported | Minor | Medium |
| D-05 | The anisotropy below 100 K is associated with the evolution | 2 | Unsupported | Minor | Medium |
| D-06 | Nearly flat Co-3d bands near the Fermi level | 1 | Supported | none | Medium |
| E-01 | A possible origin of the metamagnetic transition | 2 | Unsupported | Minor | Medium |
| E-02 | Localization narrows the flat bands and enhances the instability | 2 | Unsupported | Minor | Medium |
| E-03 | Transition only along [111], and H_m rises on cooling | 1 | Supported | none | Low |
| E-04 | Fluctuations compete with the ferromagnetic instability | 2 | Unsupported | Minor | Medium |
| E-05 | The critical field set by frustration-induced fluctuations | 2 | Unsupported | Minor | Medium |
| E-06 | LuInCo4 as a model system | 1 | Partially Supported | Minor | Medium |
| E-07 | The ground state and the metamagnetic origin were unresolved | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | McCusker et al., Rietveld refinement guidelines, J. Appl. Cryst. 32, 36 (1999) | abstract | confirmed |
| C-002 | Rodríguez-Carvajal, Physica B 192, 55 (1993) | metadata | unverified |
| C-003 | Moon, Riste, Koehler, Polarization analysis of thermal-neutron scattering, Phys. Rev. 181, 920 (1969) | abstract | confirmed |
| C-004 | Sears, Neutron scattering lengths and cross sections, Neutron News 3, 26 (1992) | abstract | confirmed |
| C-005 | Tomiyasu et al., Phys. Rev. Lett. 113, 236402 (2014) (ref [36]) | abstract | confirmed |
| C-006 | Shiotani et al., Phys. Rev. Mater. 8, 114409 (2024) (ref [22]) | abstract | confirmed |
| C-007 | Mirebeau et al., Phys. Rev. Lett. 94, 246402 (2005) (ref [30]) | abstract | confirmed |
| C-008 | Mirebeau et al., Phys. Rev. B 74, 174414 (2006) (ref [32]) | abstract | confirmed |
| C-009 | Givord, Laforest, Lemaire, J. Appl. Phys. 50, 7489 (1979) (ref [40]) | abstract | confirmed |
| C-010 | Neznakhin et al., Phys. Rev. B 101, 224432 (2020) (ref [41]) | abstract | confirmed |
| C-011 | Ballou et al., J. Magn. Magn. Mater. 70, 129 (1987) (ref [8]) | metadata | unverified |
| C-012 | Harris et al., Phys. Rev. Lett. 79, 2554 (1997) (ref [2]) | metadata | unverified |
| C-013 | Ross et al., Phys. Rev. Lett. 103, 227202 (2009) (ref [42]) | metadata | unverified |
| C-014 | Wakefield et al., Nature 623, 301 (2023) (ref [10]) | metadata | unverified |
| C-015 | Roentgen et al., Phys. Rev. B 97, 035161 (2018) (ref [37]) | metadata | unverified |
| C-016 | Neves et al., npj Comput. Mater. 10, 39 (2024) (ref [38]) | metadata | unverified |
| C-017 | Mirebeau et al., Phys. Rev. B 78, 174416 (2008) (ref [31]) | metadata | unverified |
| C-018 | Bramwell et al., Phys. Rev. Lett. 87, 047205 (2001) (ref [33]) | metadata | unverified |
| C-019 | Clancy et al., Phys. Rev. B 79, 014408 (2009) (ref [34]) | metadata | unverified |
| C-020 | Fennell et al., Phys. Rev. B 70, 134408 (2004) (ref [35]) | metadata | unverified |
| C-021 | Goto et al., Physica B 177, 255 (1992) (ref [39]) | metadata | unverified |
| C-022 | International Tables for Crystallography Vol. C, Co2+ form-factor coefficients (recalled) | none | unverified |

## Appendix C: Limits of this review

- No source was read in full text: the publisher pages were not reachable and only records and abstracts (Crossref, OpenAlex) were opened. Confirmations above are at abstract level. The specific statements about the (200) reflection in [30, 32], the DFT moment of 1.3 µB, and the temperature dependence of H_m in [22] could not be checked.
- Sources C-011 to C-021 (the paper's references [2, 8, 10, 31, 33 to 35, 37 to 39, 42], mentioned in the scrutiny blocks) were confirmed at record level only, and C-022 (the International Tables form-factor coefficients) was not opened; none carries a verdict, but the form-factor ratio in C-07 and I-1 rests on the recalled coefficients in C-022 (a Phase 7 recalculation with a second recalled set, neutral Co, gave 0.18 against 0.19, so the result does not depend on the choice of ion).
- C-002 was reached at record level only and is unverified; the statement it supports (FullProf as the standard program) is not used for any verdict.
- Some numbers in the checks come from recollection and are not verified in this run: the Co²⁺ j0 form-factor coefficients (International Tables Vol. C), neutron absorption cross sections of Lu, In and Co, the lattice constant of Al (4.0495 Å), and the pitch of the YMn2 helix. They bear on C-07 (the form-factor ratio), on Topic 5 (absorption) and on B-03; the ratio argument is robust to a factor of 1.5 to 2 in f² (the observed ratios exceed the calculated 0.19 by a factor 2 to 3.5) but not to a larger error.
- Values read off figures (Fig. 2(c), 4(a), 5(h) and the Fig. 5 colour scales) carry reading uncertainties of ±0.01, ±0.0003, ±0.02 and about ±50 (colour reading) respectively; the offset estimate in C-02 is an order-of-magnitude estimate.
- No supplementary or ancillary material exists; no data were available to re-derive Figs. 3 to 5.
- The review is an AI-assisted draft for a qualified person to check.
