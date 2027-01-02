# Review of "Collective relaxation dynamics and vitrification in hexatic smectic binary equimolar mixtures containing component with varying C3F7CH2OCmH2m- chain length"

| | |
|---|---|
| Paper | arXiv:2611.34286v2 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper maps six equimolar liquid-crystal mixtures (MHPOBC with 3FmHPhH6, m = 2-7) by calorimetry, microscopy and dielectric spectroscopy. The phase sequence, the appearance of an extra relaxation (Phex) in the hexatic phase, the change in α/β behaviour with chain length and the two glass-like steps on heating stand. Two points need narrowing. The match between the calorimetric Tg and the time at which the PH process reaches 100 s rests on Arrhenius extrapolations, and for m = 2 and 4 the measured PH points are far faster than those lines. The empirical ratio formula leaves four low-temperature points outside its fits without saying so. A smaller point: the "collapse" of all data onto one line follows algebraically from the fits and is not evidence of coupling.

**In plain language.** The measurements of which phases form and how molecular motions slow down on cooling are largely convincing. The link drawn between one particular motion and the glass transition is weaker than it looks, because it extends a straight line beyond where some of the data already bend away. A graph showing all mixtures falling on one line would look that way for any good fit, so it does not show a shared physical mechanism.

## 2. What the paper establishes

- The SmA*, SmC*, SmCA*, SmXA* and glass sequence for all six mixtures (A-01), with an odd-even effect in the SmC* range (A-02), monotropic SmXA* (A-03), a cooling Tg that peaks at m = 3 (A-04) and less cold crystallization at larger m (A-05).
- Two step-like features on heating for m = 5-7 (A-06).
- An additional Phex process in SmXA*, consistent with bond-orientational fluctuations (B-01, B-02), and apparent activation energies of Phex and PH that fall with m (B-09).
- α and β processes that change from one continuous branch at m = 2 to separate branches at m = 6, 7 (C-01, C-02).
- T0 of the ratio fit falls in the calorimetric transition range (E-02).
- Methods done well: seven DSC rates, three complementary techniques, a broad dielectric window, two functional forms for α, and stated caveats on the less reliable fragility and α values (C-03, C-05).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The PH-Tg correspondence rests on extrapolations that part of the data do not follow (D-02, D-05)

The temperatures at which PH "reaches 100 s" come from Arrhenius lines (Fig. 3) fitted, evidently, to the higher-temperature points. For m = 2 the drawn line stops near 283 K; continued to 100 s it gets there near 272 K, where the measured PH times are about 0.6 s, and at 269 K they are about 1 s against several hundred seconds on the line. For m = 4 the line gives about 17 s near 267 K against about 0.7 s measured. These readings are good to about a factor of two. These are two of the three mixtures (m = 2-4) for which the sentence on good agreement is written. The paper states no fit range in words and does not mention the departure or say which points are from heating. The authors could reply that on heating cold crystallization can affect the results for m = 2-4, as Sec. 3.3 says of the Phex/PH ratio; if that is why the points were set aside, the Tg comparison needs to say and show it. For m = 3, 5, 6 and 7 the points do not contradict the lines. Separately, the cooling Tg values for m = 6 and 7 lie 9 K or more from every dielectric temperature (D-04). The most convincing correspondences are the heating steps for m = 5-7: the lower one with α (D-03) and the upper one with PH (Fig. 7). The same group's earlier work treats PH extrapolation as an approximation that slightly overestimates Tg, and finds it close to the calorimetric value in a related ternary mixture [C-004].

*Resolve with:* fit ranges and scan direction marked on Fig. 3, uncertainties on the extrapolated temperatures that include the choice of fit range (Fig. 7 has error bars but does not say what they cover), or relaxation times measured near 100 s.

#### I-2: The ratio formula does not describe all the data it is said to describe (E-01)

In Fig. 8 the m = 2 points at 289, 291 and 293 K lie off the fitted curve, which begins at 295 K, and the ratio there is not monotonic as Eq. 6 requires. The m = 3 point at 295 K is also left out. The text and conclusions say the ratio is described "in all mixtures" and mention no exclusion. The parameter A ranges from 7e-5 to 5.4e-2 K with large uncertainties. The paper invokes partial crystallization for Phex' in m = 2 (Sec. 3.2) and for departures in literature data (Sec. 3.3), which may well be the reason here too, but it does not say so for these points. The formula stands as a description over restricted ranges.

*Resolve with:* stated fit ranges and exclusion rule, and a comparison with another functional form.

## 4. Minor and cosmetic points

- The common line in Fig. 9 is true by construction (E-03). Taking logarithms of Eq. 6 twice gives exactly the plotted equality, with A, c and T0 fitted to each mixture, so the plot shows fit residuals and nothing about coupling between bond-orientational and tilt fluctuations. The coupling is offered only as possible (Sec. 3.3) and the abstract and conclusions do not assert it. A fit sharing c, or an independent prediction of the ratio, would test it.
- Table S1: the m = 3 heating SmXA*/SmCA* temperature is 289.5 K, but Figs. 2 and S2b show about 307 K (A-07).
- σion = S1/ε0 should be σion = ε0 S1; the plotted values agree with the latter (B-05).
- Conductivity is inversely related to the MWS relaxation time, not proportional to it (B-07).
- The m = 2 fragility (23.7) is an Arrhenius extrapolation over about seven decades (C-04).
- "Close to τα = 100 s for m = 7" overstates a 10 K gap (D-04).
- Three points do not fix a low γ barrier for m = 3 (B-11).
- Phex' and crystallization: scans are not distinguished in Fig. 3a (B-04).
- The literature fits of Eq. 6 are given without data or plots (E-04).
- The s-process comparison (B-08) and the MHPB(H)PBC statement (B-12) could not be checked.
- [9] is printed as "J. Chem. Phys. B"; the record is J. Phys. Chem. B [C-012]. [30] lacks the journal name and prints the last author as Weng where the record has Cheng [C-009]. Section numbering jumps from 3 to 5.

## 5. Concerns raised at intake

None (standard review).

## 6. References

The abstracts of [11] and [4] support bond-orientational fluctuations as an origin of hexatic-phase relaxation [C-001, C-002]; neither abstract shows an extra process splitting from PH. The preprint of [22] supports the absence of Phex in MHPOBC [C-005]. The preprint of [19] was read [C-004]. The abstract of [35] ties conductivity to the MWS peak frequency [C-006]. For [15], [20], [25] and [30] only abstracts were read, which did not settle the specific statements [C-003, C-007, C-010, C-009]. [21] was not reached [C-011].

## 7. Methods

- Calorimetry: a good rate series; no enlarged glass steps, Tg construction or uncertainties.
- Phase identification: no wide-angle X-ray data for the mixtures and no purity or enantiomeric excess stated.
- Dielectric assignments: no bias-field or alignment test; Δε and shape parameters are not reported.
- Fitting: fit ranges and exclusions are not stated.
- Availability: no data statement.

## 8. What would settle the open questions

1. Fig. 3 replotted with scan direction and fit ranges, and PH extrapolations with uncertainties (I-1).
2. Fit ranges for Eq. 6 and the reason for the excluded points (I-2).
3. A shared-parameter fit of Eq. 6 (E-03).
4. Enlarged DSC curves showing the two steps.
5. Wide-angle X-ray patterns through the SmCA*/SmXA* transition.

No Critical findings; items 1 and 2 resolve the Major ones.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: phase sequence in all mixtures | established |
| A-06: double glass transition on heating, m = 5-7 | established |
| B-01: additional Phex process, consistent with BOO fluctuations | established |
| C-01: α/β overlap to separation with m | established |
| D-02: PH extrapolation agrees with calorimetric Tg | established in part |
| D-05: composition-dependent Tg correspondence with PH or α at 100 s | established in part |
| E-01: empirical relationship for the Phex/PH ratio | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | phase sequence in all mixtures | 1 | Supported | none | Medium |
| A-02 | odd-even effect in SmC* range | 1 | Supported | none | High |
| A-03 | SmXA* monotropic | 1 | Supported | none | High |
| A-04 | Tg against chain length | 1 | Supported | none | High |
| A-05 | glass formation and cold crystallization | 1 | Supported | none | High |
| A-06 | double glass transition | 2 | Supported | none | Medium |
| A-07 | heating transition temperature for MIX3HH6 | 1 | Contradicted | Minor | High |
| A-08 | glass transition invisible in textures | 1 | Supported | none | Medium |
| A-09 | MHPOBC hexatic below 338 K | 1 | Supported | none | Medium |
| B-01 | additional Phex process | 2 | Supported | none | Medium |
| B-02 | interpretation as BOO phason from [11] | 1 | Supported | none | Medium |
| B-03 | PL and PH in SmCA* | 1 | Supported | none | Medium |
| B-04 | Phex' from crystallized regions | 2 | Cannot Evaluate | Minor | Medium |
| B-05 | formula for ionic conductivity | 1 | Contradicted | Minor | High |
| B-06 | MWS and conductivity activation energies | 1 | Supported | none | High |
| B-07 | proportionality of conductivity and MWS time | 1 | Contradicted | Minor | High |
| B-08 | s-process contribution to PL | 2 | Cannot Evaluate | Minor | Medium |
| B-09 | Phex and PH activation energies | 1 | Supported | none | High |
| B-10 | origin of the β process | 1 | Supported | none | Medium |
| B-11 | activation energy of γ for m = 3 | 1 | Unsupported | Minor | High |
| B-12 | no additional process in MHPOBC and MHPB(H)PBC | 1 | Cannot Evaluate | Minor | Medium |
| C-01 | overlap to separation of α and β | 2 | Supported | none | Medium |
| C-02 | super-Arrhenius α for m = 6, 7 | 1 | Supported | none | High |
| C-03 | apparent α approaches β-like slope | 2 | Supported | none | Medium |
| C-04 | fragility of m = 2 | 2 | Unsupported | Minor | High |
| C-05 | high-temperature fragility with caveat | 1 | Supported | none | High |
| D-01 | α-based Tg below DSC Tg for m = 2-4 | 1 | Supported | none | High |
| D-02 | PH extrapolation agrees with DSC Tg | 2 | Partially Supported | Major | Medium |
| D-03 | lower heating Tg matches α | 2 | Supported | none | Medium |
| D-04 | cooling Tg against PH and α | 2 | Partially Supported | Minor | High |
| D-05 | composition-dependent correspondence | 2 | Partially Supported | Major | Medium |
| E-01 | empirical relationship for the ratio | 2 | Partially Supported | Major | High |
| E-02 | T0 near the DSC transition | 1 | Supported | none | High |
| E-03 | common scaling suggests coupling | 2 | Unsupported | Minor | High |
| E-04 | literature data also follow Eq. 6 | 2 | Cannot Evaluate | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | M. Glogarová, D. Pociecha, E. Gorecka, I. Rychetský, J. Mieczkowski, Dielectric spectroscopy study of the transition into the hexatic phase in chiral smectics, Ferroelectrics 245, 43 (2000) | abstract | confirmed |
| C-002 | I. Rychetský et al., Dielectric behavior of ferroelectric liquid crystals in the vicinity of the transition into the hexatic phase, J. Chem. Phys. 111, 1541 (1999) | abstract | confirmed |
| C-003 | M. B. Pandey, R. Dhar, R. Dąbrowski, Temperature and bias electric field dependence of dielectric parameters of (S)-(+)-4-(1-methylheptyloxycarbonyl) phenyl-4'-(3-butanoiloxyprop-1-oxy)biphenyl-4'-carboxylate, Philos. Mag. 88, 101 (2008) | abstract | confirmed |
| C-004 | A. Deptuch et al., Ternary liquid-crystalline mixture showing broad antiferroelectric smectic CA* and glassy hexatic smectic XA* phases, J. Phys. Chem. B 130, 9655 (2026) | full_text | confirmed |
| C-005 | A. Deptuch et al., Crystallization kinetics of an equimolar liquid crystalline mixture and its components, Appl. Sci. 14, 11701 (2024) | full_text | confirmed |
| C-006 | M. Samet et al., Electrode polarization vs. Maxwell-Wagner-Sillars interfacial polarization in dielectric spectra of materials, J. Chem. Phys. 142, 194703 (2015) | abstract | confirmed |
| C-007 | Ł. Kolek et al., Molecular dynamics and cold crystallization process in a liquid-crystalline substance with para-, ferro- and antiferro-electric phases, J. Mol. Liq. 297, 111913 (2020) | abstract | confirmed |
| C-008 | J. C. Mauro et al., Viscosity of glass-forming liquids, Proc. Natl. Acad. Sci. 106, 19780 (2009) | abstract | confirmed |
| C-009 | W.-L. Tsai et al., Synthesis and liquid crystal properties of chiral compounds containing the core structure of 6-hydroxynicotinic acid or 4-hydroxyphenylacetic acid, J. Chin. Chem. Soc. 53, 1385 (2006) | abstract | confirmed |
| C-010 | K. Ema et al., High-resolution calorimetric study of the antiferroelectric liquid crystals MHPOBC and its octylcarbonylbiphenyl analog, Phys. Rev. E 47, 1203 (1993) | abstract | confirmed |
| C-011 | K. Drużbicki et al., Dynamics and the mesomorphic properties of a novel antiferroelectric liquid crystalline thiobenzoate MHPSBO10, Spectrochim. Acta A 105, 424 (2013) | metadata | unverified |
| C-012 | A. Rudzki et al., Phase behavior and dynamics of binary and multicomponent thioester liquid crystal mixtures, J. Phys. Chem. B 121, 273 (2017) | metadata | unverified |

## Appendix C: Limits of this review

- Citation verification is partial: [21] was not reached and [9] was checked as a record only.
- [19] and [22] were read as arXiv preprints; several other sources as abstracts.
- A HAL copy of [35] could not be opened (hal.science refused by the network settings); its abstract was used.
- mdpi.com was blocked by the network settings; [17] was not read and no claim verdict rests on it.
- Values read from figures carry the reading uncertainty stated; raw spectra and relaxation times are not available.
- Scan direction of the points in Fig. 3 cannot be told, which limits I-1 to Medium confidence.
