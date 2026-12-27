# Review of "Creating functional nanostructures for vortex manipulation in superconducting Bi2Sr2CaCu2O8+x thin films via focused He ion beam irradiation"

| | |
|---|---|
| Paper | arXiv:2610.41827, v1 (30 Oct 2026) |
| Notices on the paper | none found (arXiv listing opened 2026-12-18; no correction, concern or retraction) |
| Review | standard; 2026-12-18 |
| Concerns given | none (standard review; the intake question was not asked because the run was automated) |
| Method | OpenPaperReviewer 0.2.3 (commit 1fbbf50, unmodified) |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

Citation verification: partial. Four cited papers ([3], [40], [52], [63]) were opened in full and support the way the paper uses them, apart from the beam-width difference in [40] (I-1). The abstract of one background source ([39], C-013) was read and agrees. Four others that bear on the review (C-005 to C-008) and four background sources (C-009 to C-012) were reached as records only and are unverified; the claims that rest on them are marked in Appendix B.

## 1. Summary

The paper reports 30 keV He-FIB irradiation of 42 and 49 nm Bi-2212 films with a square lattice of 100 nm period, written at 5, 10, 20 and 40 ki/spot, and magnetotransport on four bridges: matching minima in R(B) and peaks in Jc(B), then angular scaling of R and Ic with an effective field B*. The central observations hold: matching sits at the a-priori field Φ0/a² = 0.207 T, in both field signs, at 2Bm and shifted by Bm / cos α up to 75°, and Ic and R agree (A-06, B-01, D-02, D-04). One finding needs narrowing (Major). The statement that Bi-2212 needs "two to four times" more ions per spot than YBCO compares nominal ion numbers taken with a 21 nm beam against a 9 nm beam in the cited YBCO work, a factor 5.4 in fluence that, on the beam widths stated, reverses the comparison (I-1; B-04). A second point is Minor: the fitted γ = 12, and its reading as combining layer and column anisotropies, is not fixed by the data, which cannot separate it from the pure B cos α limit given the angle offset of about 0.8° seen in Fig. 4 (D-03; section 4). The single most important reason is that the quantitative statements outrun a data set of one bridge per fluence with no unirradiated reference, no Tc curves and no uncertainties.

**In plain language.** The authors used a fine helium-ion beam to write a regular grid of damaged spots into thin cuprate films, and showed that magnetic flux lines lock onto the grid at the field where one flux line fits each grid cell. That result is solid. They also say that this material needs two to four times more ions than a related material, and that a fitted number, 12, describes how the grid changes the film's anisotropy; the first is not established by what is shown, because the beams differed, and the second is a loose number that cannot be told apart from a simpler geometric rule, which does not change what the data show.

## 2. What the paper establishes

- A pinning lattice of period 100 nm was written into the films (A-06): resistance minima and Jc peaks at 0.207 T and a weaker feature at 0.414 T, for both field signs, with the dip positions following Bm / cos α to 75° (Fig. 5a), and with Jc and Ic values that recompute from the geometry within 8% (E-01).
- The matching is strong for 20 and 40 ki/spot, weak for 10 and absent for 5 ki/spot (B-01, B-02), on the 40 ki/spot bridge as peaks in Jc between about 12 and 30 K (E-01, E-02) and above 12 K at matching against the neighbouring fields (E-03).
- The dissipation and the critical current in tilted fields follow the c-axis component up to 75°, with the Ic maximum at matching reduced by about 12%, and R and Ic collapse in B* (D-02, D-06, E-05). That places the pancake vortices on the lattice sites under tilt (D-04).
- The high-field dips at about 79° and 102.5° are the matching of the c-axis component (C-06); the ratios of 2.3 and 59 reproduce (C-04); Ic at Bm is 77% of the intrinsic peak at 90° (C-05, in part).
- Background numbers taken from the authors' own work check out against the opened papers: anisotropy about 180 (A-07), λab about 200 nm for similar films (B-03), 0.3 dpa as full suppression in YBCO (A-08), and the YBCO scaling result (D-07).

Methods done well: the field position of the matching is a prediction with no free parameter; the data are shown without smoothing; both polarities of the current are used; R and Ic are two separate observables (Topic 7 of Phase 5).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The "two to four times larger" comparison with YBCO does not account for the beam (B-04, with B-05)

The comparison is in nominal ions per spot: 10 ki/dot in [40] against 20 to 40 ki/spot here. For a Gaussian spot the peak fluence is N × 0.8825 / FWHM². [40] (opened) assumes "an estimated FWHM beam diameter ∅ ∼ 9 nm"; this paper uses about 21 nm (Sec. IV.B, p. 8). That gives 1.09 × 10^16 cm^-2 for 10 ki at 9 nm and 4.0 and 8.0 × 10^15 cm^-2 for 20 and 40 ki at 21 nm: the Bi-2212 bridges with pronounced matching saw 0.37 to 0.73 of the YBCO peak fluence, with the area ratio (21/9)² = 5.4 alone exceeding the claimed factor. A beam of 15 nm instead of 21 would turn 2 to 4 into 0.7 to 1.4 times. The 9 nm belongs to spot control 5, used in [40] for its 10 ki/dot arrays; its dose series (Fig. 4a of [40]) was written at spot control 4, a wider beam of unstated width, and a fluence ratio of 2 to 4 would need a YBCO beam as wide as the 21 nm used here. The pitch (20 to 40 nm in [40], 100 nm here), the film thickness, the substrate and the temperature also differ. The attribution to the absence of CuO chains (B-05) explains a ratio that is not established, and the paper itself follows it with three alternatives and "yet unknown". The claim stands only as a statement about nominal ions per spot. A related limit is that the fluence series is split over two chips (5 and 10 ki/spot on chip A, 20 and 40 on chip B; thickness 42 and 49 nm; beam current 5.6 and 3.2 pA), so the dose trend (B-02) is not separated from the chip. What would resolve it: the beam profile measured for each session, the peak fluence or dpa for each bridge, and all four fluences on one chip.

## 4. Minor and cosmetic points

Minor findings (each leaves the conclusions standing):
- A-02: "optimally-doped" is asserted for chips A and B; no R(T) or Tc is shown, and the second anneal and the irradiation may change the doping.
- A-03: the 30 nm column is a SRIM estimate with a YBCO threshold; [52] reports channeling that SRIM does not include. Hedged ("might") in the text.
- A-04: oxygen disorder in the planes is "a principal mechanism" (Sec. II.A), while Sec. II.B calls the mechanism "yet unknown".
- A-05: the four Tc shifts (-0.9, -4.4, -5.5, -14.5 K) are given without a curve, reference Tc or uncertainty, and they are not proportional to the ion number across the two chips.
- A-09: matching shows local pinning contrast, not the size of the local Tc suppression.
- B-02: see I-1 (chip effect on the dose trend). B-05: attribution untested.
- C-02, C-03: the flat R(α) near the c axis and the rise to the maximum near 50° follow from R(B∥c) read at Bm cos α (within about 15% for 30° to 55°), so they do not by themselves show stiffness or stack dissociation.
- D-03 (was Major, lowered in Phase 7): γ = 12 is a single fit parameter with no uncertainty or fit description. The matching field in tilted fields is geometric, Bm / cos α for γ → ∞, which the authors' own [63] states ("formally increasing γ to infinity ... B∥ = Ba cos α"). At 75° the dip is predicted at 0.763 T for γ = 12 and 0.799 T for γ → ∞ (and γ = 180), and is read at 0.757 ± 0.01 T in Fig. 5a. A 1° error in α moves the cos α position by 6.5%, more than the 4.5% that γ = 12 changes it, and Fig. 4 shows an offset of about +0.8 ± 0.3° (dips at 79.0° and 102.5° against 78.1° and 101.9°, extrema at 91.0°). With that offset the 75° dip is at 0.759 T for γ → ∞ and 0.729 T for γ = 12. Readings from Figs. 5a and 5c fit γ of 15 or more with the offset as well as γ = 12 without it, and disfavour γ below about 8. So the value 12, and "which combines layer and CD anisotropies" (not derived from any model; γ = 12 lies below the intrinsic 180, so not "an additional" anisotropy, D-05), are not fixed. The conclusion the paper draws, that the dynamics follow the field component along the defects (Sec. II.C, p. 4 and Sec. III), holds for any γ above about 10 and for γ → ∞, and the collapse is established (D-02, D-06): a missing interval and a gloss to correct, so Minor. What would resolve it: the angle zero fixed independently, γ with its interval, and the same scaling on an unirradiated or off-matching bridge.
- C-05: the resistance ratio is not a pinning strength; the Ic values (3.4 and 4.4 mA at 20 K) do support "comparable".
- E-03: the enhancement over off-matching fields holds above about 12 K, not at 7.5 to 10 K, and has no unirradiated reference. E-04: the plateau of Ic(α) is what the width of the matching peak gives; "stiffness" is not tested.
- F-03: device prospects and "platform" are an outlook with no device, no smaller pitch and no thinner film.
- Not a claim: the excitation current for R(B) and R(α), the field calibration and the angle zero are not stated; four of the eight bridges are not described; the three 150 µm irradiated areas (450 µm) are shorter than the 497 and 501 µm between the voltage probes.

Cosmetic: Fig. 4b has a stray "Resistance (Ω)" axis label beside "Critical current (mA)"; "samples,the" (p. 3) and "ab planes. reaching" (p. 4) are typos; the component along c is called "perpendicular" and "orthogonal" and written B∥ (p. 4); Bm is 0.207 T in one place and 0.21 T in others.

## 5. Concerns raised at intake

None: the run was automated and is a standard review.

## 6. References

Four references were opened in full (the arXiv versions): [40] supports the doses quoted but has a 9 nm beam (spot control 5; its dose series used spot control 4, width not given), a 20 to 40 nm pitch and 26 to 37 nm films (Supports in part; I-1); [52] supports the dpa of 0.3 and also reports a channeling effect that the paper does not carry over (Supports); [3] supports γ about 180 and λab about 200 nm for similar films, and the linear ρ(T) as an optimal-doping signature for its own films (Supports); [63] supports the statement on YBCO scaling and states the γ → ∞ limit (Supports). Three more (the displacement energies [43], the scaling theory [62], the unpatterned-film comparison [8]) could not be opened (the host of the open copies was refused by the network settings), and two sources on the high-field scaling of layered films (C-008, and [8]) are therefore not used against any claim. Records of all 65 references were checked (57 matched; [1], [20], [23], [24], [29], [50], [52] (journal record), [58] could not be); no correction or retraction notice was found. No placeholder citations.

## 7. Methods

Sound: the matching position is a prediction with no free parameter; both field signs; R and Ic are separate; ρ and Jc recompute from the stated geometry (8% for Jc); no smoothing is evident. Gaps: no unirradiated reference, one bridge per fluence and one for all angle data, no uncertainties, Tc and R(T) not shown, the beam estimate not described, two chips for the fluence series, the excitation current, field calibration and angle zero not stated, the γ fit not described, data only on request (Phase 5, Topics 1 to 8).

## 8. What would settle the open questions

Smallest set for the Major issue and the γ point, most decisive first:
1. The beam profile for each session and the peak fluence or dpa of each bridge; all four fluences written on one chip with one beam setting (I-1, B-02).
2. The angle zero fixed independently (the Ic maximum and the 90° extremum), then γ with its interval from a stated fit, and the same scaling on an unirradiated or off-matching bridge (D-03).
3. R(T) and Tc of each bridge before and after irradiation and of an unirradiated bridge from each chip, with the excitation current stated (A-02, A-05, E-03).
4. A second 40 ki/spot bridge for the Ic and angular data, with error bars (generality of D-02 to E-05).
5. A cross-section image of a column, or a broad-beam dpa series on Bi-2212 (A-03, A-09).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-06: periodic arrays of columnar defects at 100 nm spacing created as artificial pinning centres | established (column shape inferred) |
| B-01: matching minima in R and peaks in Ic at the commensurate fields | established |
| D-02: R and Ic scale with an effective magnetic field | established (the value of γ is not: D-03) |
| D-04: strong confinement of pancake vortices along the tracks | established (straight-line alignment untested) |
| F-02: efficacy of He-FIB nanopatterning in modulating the superconducting properties | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Films by PLD, c-axis oriented | 1 | Supported | none | Medium |
| A-02 | "Optimally-doped" bridges | 1 | Partially Supported | Minor | Medium |
| A-03 | 30 nm columns from SRIM | 2 | Partially Supported | Minor | Medium |
| A-04 | Oxygen disorder as the mechanism | 2 | Unsupported | Minor | Medium |
| A-05 | Tc shifts | 1 | Unsupported | Minor | High |
| A-06 | Periodic arrays of pinning columns (headline) | 2 | Supported | none | Medium |
| A-07 | Anisotropy of about 180 | 1 | Supported | none | High |
| A-08 | dpa threshold of 0.3 in YBCO | 1 | Supported | none | High |
| A-09 | Local suppression of Tc demonstrated by matching | 2 | Partially Supported | Minor | Medium |
| B-01 | Matching minima in R and peaks in Ic (headline) | 2 | Supported | none | High |
| B-02 | Fluence dependence of the matching | 2 | Partially Supported | Minor | Medium |
| B-03 | Penetration depth of about 200 nm | 1 | Supported | none | Medium |
| B-04 | Two to four times more ions per spot than YBCO | 2 | Partially Supported | Major | Medium |
| B-05 | Attribution to the absent CuO chains | 2 | Unsupported | Minor | Medium |
| C-01 | Flat region of R(α) near the c axis | 1 | Supported | none | High |
| C-02 | Pancakes "remain aligned" for α ≤ 10° | 2 | Partially Supported | Minor | Medium |
| C-03 | Partial dissociation raises R(α) to a maximum near 50° | 2 | Unsupported | Minor | Medium |
| C-04 | Resistance ratios 2.3 and 59 | 1 | Supported | none | Medium |
| C-05 | Pinning at the CDs comparable to intrinsic pinning | 2 | Partially Supported | Minor | Medium |
| C-06 | Dips at about 79° and 101° | 1 | Supported | none | High |
| D-01 | Scaling with an effective field (Eq. 1) | 1 | Supported | none | Medium |
| D-02 | Collapse of R(B) onto one curve in B* (headline) | 2 | Supported | none | Medium |
| D-03 | γ = 12 and what it combines | 2 | Partially Supported | Minor | Medium |
| D-04 | Confinement of pancake vortices along the tracks (headline) | 3 | Supported | none | Medium |
| D-05 | Additional extrinsic anisotropy | 2 | Unsupported | Minor | Medium |
| D-06 | Dynamics set by the field component along the defects | 2 | Supported | none | Medium |
| D-07 | Contrast with YBCO | 1 | Supported | none | Medium |
| E-01 | Jc peaks at Bm and shoulders at 2Bm | 1 | Supported | none | High |
| E-02 | Sharp peaks between 15 and 30 K | 1 | Supported | none | Medium |
| E-03 | Enhancement of pinning strength by commensurability | 2 | Partially Supported | Minor | Medium |
| E-04 | Plateau in Ic(α) at Bm, comparable to the intrinsic peak | 2 | Partially Supported | Minor | Medium |
| E-05 | Ic collapses in B* and corroborates R | 2 | Supported | none | Medium |
| F-01 | Patterning ultrathin Bi-2212 is difficult | 1 | Supported | none | Low |
| F-02 | Efficacy of He-FIB nanopatterning (headline) | 2 | Supported | none | Medium |
| F-03 | Platform for vortex matter and device prospects | 2 | Unsupported | Minor | Medium |
| F-04 | Earlier He-FIB work on Bi-2212 limited to flakes | 1 | Supported | none | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | [40] Karrer et al., Phys. Rev. Applied 22, 014043 (2024) (arXiv:2404.05382) | full_text | corrected |
| C-002 | [52] Aichner et al., Phys. Rev. Applied 26, 044076 (2026) (arXiv:2606.14588) | full_text | confirmed |
| C-003 | [3] Aichner et al., Sci. Rep. 15, 11855 (2025) (arXiv:2412.17367) | full_text | confirmed |
| C-004 | [63] Aichner et al., Condens. Matter 8, 32 (2023) (arXiv:2303.15912) | full_text | confirmed |
| C-005 | [43] Tolpygo et al., Phys. Rev. B 53, 12462 (1996) | metadata | unverified |
| C-006 | [8] Raffy et al., Phys. Rev. Lett. 66, 2515 (1991) | metadata | unverified |
| C-007 | [62] Blatter, Geshkenbein, Larkin, Phys. Rev. Lett. 68, 875 (1992) | metadata | unverified |
| C-008 | Kes, Aarts, Vinokur, van der Beek, Phys. Rev. Lett. 64, 1063 (1990) | metadata | unverified |
| C-009 | [20] Huang et al., ACS Appl. Mater. Interfaces 14, 39489 (2022) | metadata | unverified |
| C-010 | [21] Shokri et al., Adv. Electron. Mater. (2024) | metadata | unverified |
| C-011 | [37] Wang et al., IEEE Trans. Appl. Supercond. 31 (2021) | metadata | unverified |
| C-012 | [38] Charaev et al., Nat. Nanotechnol. 18, 343 (2023) | metadata | unverified |
| C-013 | [39] Merino et al., 2D Mater. 10, 021001 (2023) | abstract | confirmed |

Statements resting on unverified sources: D-01 (Medium, through [63]'s use of the same equation), F-01 and F-04 (Low). C-001 is marked corrected: in Phase 7 the 9 nm beam was restricted to spot control 5 (see I-1). No Contradicted verdict and no Critical severity exists.

## Appendix C: Limits of this review

- The journal versions of [3], [40], [52] and [63] were not read; the arXiv versions were.
- [43], [62], [8] and the Kes paper could not be opened (the sites of the open copies were refused by the network settings; publisher pages were not reached). No verdict rests on them.
- The other unchecked records ([1], [23], [24], [29], [50], [58]) could not be looked up by identifier ([20] was found by a title search at Crossref in Phase 7 and matches).
- No supplementary material exists. Raw data were not available (on request). Values read off plots carry the reading uncertainties given in `00_extraction.md`.
- Phase 7 was run in a separate agent; see `07_verification.md`.
