# Review of "Rapid supercurrent decay in Mn5Si3 Josephson junctions"

| | |
|---|---|
| Paper | arXiv:2608.14842, v2 |
| Notices on the paper | none found on the arXiv abstract page (https://arxiv.org/abs/2608.14842v2) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports Nb/Pt/Mn5Si3/Pt/Nb junctions with disordered Mn5Si3 barriers. Its central measurement holds: IcRN falls exponentially from 1.0 to 3.5 nm, and a refit of the plotted points gives the quoted decay length of about 0.31 nm, shorter than in junctions with FeMn, Cr or NiMn. The resistivity of about 320 µΩ cm and the absence of a resolved 0-π transition also stand. Two things need change. The temperature dependence of the 1.0 nm junction is visibly not smooth between 3 and 4 K. The suggested cause of the short decay length, a short mean free path, cannot give 0.31 nm by itself; some magnetic pair breaking or another mechanism is needed.

**In plain language.** The authors measured how quickly a superconducting current dies as it passes through a thicker and thicker layer of a manganese-silicon alloy. It dies very fast, and that result checks out. One of the temperature curves has unexplained jumps that the text does not mention. The explanation offered for the fast decay is not enough on its own.

## 2. What the paper establishes

- Exponential decay of IcRN with ξ = 0.31 nm over 1.0-3.5 nm (B-01), robust to the fit range (0.28-0.31 nm).
- A decay length at least three times shorter than in the cited antiferromagnetic junctions (E-05), comparable to strongly ferromagnetic alloys (E-06).
- A CPP resistivity of about 320 µΩ cm, agreeing with an independent in-plane value (B-04, A-04). This two-route agreement is a strength.
- No minimum in IcRN(d) and no cusp in IcRN(T) at the sampled points (D-01, D-04), with a fit scan showing which oscillations could hide (D-02).
- The 0.5 nm point is consistent with large-junction screening (B-02), and the toy model's random-orientation curve reproduces as a three-dimensional average that strongly suppresses the transition (E-01).
- A reference film without oriented crystalline order (A-01); Eq. 6 follows the overall temperature trends (C-02); the recommendation to seek oriented barriers is reasonable as a forward statement (E-03); no supercurrent at 4.5 nm, as expected (B-03); the prior report of the compensated phase is cited correctly (E-07).

## 3. Main problems

### 3.1 Critical

None found.

### 3.2 Major

#### I-1: The 1.0 nm temperature curve is not smooth and monotonic (C-01)

The abstract says the temperature dependence for 1.0, 1.5 and 2.0 nm is smooth and monotonic. In Fig. 4(a), between 2.9 and 4.0 K, points leave the curve by up to about 1.1 µV (11 %). IcRN rises by about 1.4 µV from 3.6 to 3.7 K, although the caption says the uncertainty is smaller than the points (C-03). These jumps do not look like the sharp dip expected at a 0-π transition, so the conclusion that no transition is seen survives. What they are is unknown: flux motion, vortex states in this comparatively wide junction and extraction errors are candidates. Showing the field patterns at those temperatures, or repeating the sweep, would resolve it.

![Fig. 4(a): IcRN against temperature for the 1.0 nm junction, with jumps between 3 and 4 K](figures/fig4a.png)

*What to look at: the points from 3.0 to 4.0 K against the red curve. From Fig. 4 of Sapkota et al., arXiv:2608.14842v2; cropped to panel (a), with the temperature axis and the vertical-axis title moved next to it; data unchanged.*

#### I-2: A short mean free path alone cannot give 0.31 nm (E-04)

The paper calls a short mean free path the most likely origin, by analogy with amorphous CoB and CoFeB. Those are ferromagnets, where exchange splitting acts along with disorder; there the decay length can equal the mean free path [C-026], but the paper argues no comparable splitting for its barrier. In a diffusive metal without pair breaking the decay length is ξN = sqrt(ħD/(2π kB T)) [C-003]. At 4.2 K, 0.31 nm would need D = 3.3e-7 m2/s, a mean free path near 0.005 nm for vF = 2e5 m/s. At an atomic-spacing mean free path (0.25 nm) ξN is still about 2 nm. Disorder can shorten the length together with spin-flip or exchange pair breaking from Mn moments, which the paper does not discuss. IcRN(T) at several thicknesses analysed with Usadel theory including spin-flip scattering, or a non-magnetic control barrier of similar resistivity, would test this.

## 4. Minor and cosmetic points

- A-02: XRR Pt thicknesses (2.90 and 5.30 nm against 4 and 6 nm) do not confirm the Pt deposition rate; Mn5Si3 agrees to 2 %.
- A-03: the reference film shows no sign of the compensated phase, but an AHE can cancel in a film without preferred orientation [C-017], so this does not show the phase is absent.
- A-05: a barrier magnetization of 20 emu/cm3 would shift the pattern by only 0.2-0.8 mT (1-3.5 nm), comparable to the 0.7 mT offset; centring is a weak bound. Field-history patterns would sharpen it.
- A-06: one side lobe in Fig. 2(c) is about 55 % above the fit; the 2.0 nm fitted width is 7 µm (disclosed); diameters of 3 and 6 µm are not assigned to junctions.
- B-02 (note, claim stands): large-junction screening accounts for the 0.5 nm point; intermixing or a discontinuous layer are not excluded.
- B-03 (note, claim stands): the 4.5 nm junction should carry about 40-50 nA, but thermal fluctuations at 4.2 K (current scale about 176 nA) smear it [C-040]. The 10 nA step is not the detection limit.
- B-04 (note, claim stands): the ±10 µΩ cm omits area and fit-range effects (0.5-2.5 nm alone gives about 234 µΩ cm).
- B-05: the bound 2AR < 0.5 fΩ m2 depends on fit range (0.5-2.5 nm gives about 0.9) and is far below about 10 fΩ m2 quoted for Nb S/F/S junctions [C-003]; a Pt-only control would check it.
- C-03: scatter in Fig. 4 exceeds the stated uncertainty.
- D-03 (cosmetic): the cited review lists ξF2 = 7.2 nm, above the quoted upper value of 4.5 nm [C-003].
- E-01 (note, claim stands): the dashed curve of Fig. 5(d) reproduces as a three-dimensional orientation average of a d-wave form factor, not an average over the in-plane angles drawn (which would give J0(Q0 d)). State the average used.
- E-02: cos(QI d) is even in QI, so "same sign in every grain" is not the condition; a narrow spread of |QI| is.
- F-01: the data deposit could not be opened here.
- Reference [21] is still a placeholder.

## 6. References

The FeMn, Cr and NiMn values match their sources [C-009, C-010, C-011]; NiMn was checked from the abstract only. The altermagnet predictions match the theory source [C-006], which also finds oscillations for the diagonal orientation, something the single-momentum toy model does not capture. The ferromagnet decay lengths match [C-025, C-026, C-027]. The review of ferromagnetic barriers supports the fit form but lists a longer ξF2 than quoted [C-003]. The Mn5Si3 phase source supports the cited statement and cautions that an AHE can cancel in polycrystals (read as a preprint) [C-017].

## 7. Methods

The thickness series with replicates and a disclosed fit range is sound, as is the two-route resistivity. The SM scan for hidden transitions is a useful constraint, and the self-field analysis is consistent (its 3 %, 6 % and 11 % reductions follow from the stated numbers). Gaps: area assignment and uncertainty; a weak magnetic-moment bound; unexplained temperature-curve excursions; an unstated averaging in the toy model and a sign criterion that does not follow from it.

## 8. What would settle the open questions

1. Field patterns (or a repeat sweep) for the 1.0 nm junction between 3 and 4 K. This is the smallest set for I-1.
2. A pair-breaking analysis of IcRN(T) and IcRN(d), or a non-magnetic barrier of similar resistivity, for I-2.
3. Cross-sectional microscopy with composition and diffraction of a junction.
4. Measured pillar areas and a Pt-only control junction.
5. Patterns after large in-plane fields of both signs.

No finding is Critical.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: exponential decay, ξ = 0.31 nm | established |
| B-04: CPP resistivity about 320 µΩ cm | established |
| C-01: IcRN(T) smooth and monotonic | established in part |
| D-01: no resolved 0-π transition | established |
| E-05: shorter than FeMn, Cr, NiMn junctions | established |
| E-03: oriented barriers as the key requirement | established (as a recommendation from theory) |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Reference films lack crystalline order | 1 | Supported | none | High |
| A-02 | XRR confirms deposition rates | 1 | Partially Supported | Minor | High |
| A-03 | Reference films lack the compensated phase | 2 | Partially Supported | Minor | Medium |
| A-04 | In-plane resistivity | 1 | Supported | none | Medium |
| A-05 | No significant net magnetization | 2 | Partially Supported | Minor | High |
| A-06 | Airy fits describe the patterns | 1 | Partially Supported | Minor | High |
| B-01 | Single-exponential decay, ξ = 0.31 nm | 2 | Supported | none | High |
| B-02 | 0.5 nm point is in the large-junction limit | 1 | Supported | none | Medium |
| B-03 | No supercurrent at 4.5 nm | 1 | Supported | none | Medium |
| B-04 | CPP resistivity 320 µΩ cm | 1 | Supported | none | High |
| B-05 | Negligible interface resistance | 2 | Partially Supported | Minor | Medium |
| C-01 | IcRN(T) smooth and monotonic | 1 | Partially Supported | Major | High |
| C-02 | Eq. 6 describes IcRN(T) | 1 | Supported | none | High |
| C-03 | Uncertainty smaller than points | 1 | Unsupported | Minor | Medium |
| D-01 | No 0-π transition resolved | 1 | Supported | none | High |
| D-02 | Which transitions could be hidden | 2 | Supported | none | Medium |
| D-03 | Ferromagnet ξ_F2 range | 1 | Partially Supported | Cosmetic | Medium |
| D-04 | No temperature-driven transition nearby | 2 | Supported | none | Medium |
| E-01 | Random orientation suppresses the transition | 2 | Supported | none | Medium |
| E-02 | Same sign of QI needed | 2 | Partially Supported | Minor | High |
| E-03 | Oriented barriers are the key requirement | 2 | Supported | none | Medium |
| E-04 | Short mean free path explains the short ξ | 2 | Unsupported | Major | Medium |
| E-05 | Shorter than in FeMn, Cr, NiMn | 2 | Supported | none | Medium |
| E-06 | Comparable to strong ferromagnetic alloys | 1 | Supported | none | High |
| E-07 | Prior Mn5Si3 altermagnetic phase | 1 | Supported | none | Medium |
| F-01 | Data are publicly available | 1 | Cannot Evaluate | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-003 | Birge and Satchell, APL Mater. 12, 041105 (2024), arXiv version | full_text | confirmed |
| C-005 | Andersen et al., PRL 96, 117005 (2006), arXiv version | full_text | confirmed |
| C-006 | Ouassou et al., PRL 131, 076003 (2023), arXiv version | full_text | confirmed |
| C-008 | Fukaya et al., PRB 111, 064502 (2025) | metadata | unverified |
| C-009 | Bell et al., PRB 68, 144517 (2003), arXiv version | full_text | confirmed |
| C-010 | Weides et al., PRB 80, 064508 (2009), arXiv version | full_text | confirmed |
| C-011 | Klaes et al., IEEE TAS 33, 1800903 (2023) | abstract | confirmed |
| C-017 | Reichlova et al., Nat. Commun. 15, 4961 (2024), preprint | full_text | confirmed |
| C-018 | Kounta et al., PRMaterials 7, 024416 (2023) | metadata | unverified |
| C-022 | Barone and Paterno (1982) | none | unverified |
| C-024 | Sapkota et al., APL 128, 102601 (2026), arXiv version | full_text | confirmed |
| C-025 | Sprungmann et al., J. Phys. D 42, 075005 (2009), arXiv version | full_text | confirmed |
| C-026 | Satchell et al., Sci. Rep. 11, 11173 (2021), arXiv version | full_text | confirmed |
| C-027 | Loving et al., arXiv:2104.03188 | full_text | confirmed |
| C-031 | Data deposit, doi:10.18738/T8/SRDQUU | metadata | unverified |
| C-040 | Ambegaokar and Halperin, PRL 22, 1364 (1969) | abstract | confirmed |
| C-041 | Satchell et al., arXiv:2611.13157 | full_text | confirmed |

## Appendix C: Limits of this review

- The data deposit (doi:10.18738/T8/SRDQUU) was not opened: the host was blocked.
- Values from Figs. 3, 4 and 5 were read from the rendered figures (Figs. 3 and 4 checked against the PDF's vector drawing); refits are unweighted.
- Published versions were mostly not opened; arXiv versions were read. NiMn was read as an abstract only. The Reichlova work was read as a preprint with a different title; the remark on polycrystalline films is the preprint's.
- A web-fetch helper was used once to try the published Reichlova article; no finding rests on its report, and its model was not reported.
- Barone and Paterno (the paper's source for the large-junction and Airy formulas, B-02), Kounta et al. (second source for E-07), the data deposit (F-01) and the background references were not opened.
- Citation verification is partial: background and paper-only references were checked as records, not read.
- The thermal-smearing and dirty-limit estimates are the reviewer's calculations; the second assumes vF and a mean free path.
- The thin-electrode magnetic thickness used to check B-02 is the reviewer's background knowledge; no source was opened for it.
