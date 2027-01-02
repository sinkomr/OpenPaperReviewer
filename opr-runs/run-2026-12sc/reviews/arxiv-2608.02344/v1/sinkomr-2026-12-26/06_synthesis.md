# Review of "Cryogenic focused-ion-beam microstructuring enabling quantitative c-axis transport measurements in Tl2Ba2CuO6+δ"

| | |
|---|---|
| Paper | arXiv:2608.02344v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that cryogenic focused-ion-beam (FIB) processing makes usable transport devices from the overdoped cuprate Tl2201, and that the c-axis resistivity of those devices is about three times the published bulk values. The damage comparison, the structural imaging, the in-plane resistivity and Hall number, and the measured c-axis resistivity are supported: nine c-axis devices of different sizes give values far above the plotted literature curves. The interpretation is supported only in part. The anisotropy agrees with the quantum-oscillation estimate for the Tc of about 10 K sample (about 3100 against 3350), but for the 30 K sample the highest measured value (about 3950) is well below the estimate (about 6250), and the two are joined by a hand-drawn dashed line. The paper's own source for the estimate (Rourke et al.) had also already called it reasonably consistent with earlier bulk transport [C-001].

**In plain language.** The authors cut very small, well-shaped pieces from a delicate superconductor while keeping it very cold, and measured how well it conducts in two directions. In one direction their numbers match earlier work reasonably well. In the other they find about three times higher resistance than before, which looks real. The claim that this settles an old disagreement with theory holds for one of their two examples, not yet the other.

## 2. What the paper establishes

- Room-temperature FIB milling raises and broadens the superconducting transition, and milling cold reduces this strongly (A-01, A-02, A-03, A-04). Thermal oxygen loss is the natural reading, inferred and not measured.
- Cryo-FIB lamellae keep the Tl2201 diffraction pattern and an intact atomic lattice (B-01, B-02, B-04), for the lamellae imaged.
- Device in-plane resistivity follows the bulk curves of nearest Tc to within about 25 % (C-01). Device Hall resistivity is linear and nH agrees with published bulk data (C-02, C-03); the slope of Fig. 3c independently gives nH of about 0.2 per Cu.
- The c-axis resistivity of the devices is about three times the plotted literature values, has the same metallic temperature dependence, and falls with doping (D-01, D-03, D-04). The higher residual resistivity ratio argues against added disorder as the cause (D-08).
- The two measured dopings order in anisotropy as the Fermi-surface calculation does (E-03), and both earlier data sets in Fig. 5 lie below that calculation (E-04).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Anisotropy agreement and resolved discrepancy shown for one doping only (E-02, E-05, E-06)

For the 10 K sample the measured anisotropy at 16 K is about 7 % below the calculated 3350. For the sample the paper calls 30 K, the calculation (Rourke's Tc = 26 K crystal) gives 6200; the data reach about 3950 at 35 K and are nearly flat above 70 K. The text on p.6 says so in part: the match is "a plausible one to that for the Tc ∼ 30 K sample, for which an extrapolation with a larger temperature dependence would be required". The abstract and Discussion nevertheless state quantitative agreement and a resolved discrepancy without that limit. The dashed extrapolation is described as a guide to the eye, so it cannot count as agreement, and the conclusion that anisotropic scattering is not needed rests on the same comparison.

Rourke et al. state that the calculated 3.3e3 and 6.2e3 are in reasonable quantitative agreement with a transport value of 2.5e3 at 30 K, and that the rise with doping is steeper than seen in resistivity [C-001]. So the earlier conflict concerned above all the doping dependence. The new data give a 30 K to 10 K ratio of about 1.3 at the lowest measured temperatures against 1.9 calculated, which does not yet settle it. Measuring both directions on devices at 10 and 26 K to low temperature, with superconductivity suppressed by field, would decide it.

![Figure 5 of the paper](figures/fig5_anisotropy.png)

*What to look at: the upper dashed line, from about 4000 at 35 K to the calculated point near 6250. From Fig. 5 of Maiti et al., arXiv:2608.02344v1; cropped.*

## 4. Minor and cosmetic points

- B-04 (note; verdict Supported): atomic-scale imaging is on Ga+ lamellae made at -60 C, which matches one of the two device routes; no Xe+ -190 C material is imaged.
- B-05: chemical homogeneity over the measured device volume is inferred; no composition measurement is shown.
- C-01 (note; verdict Supported): label Tc on the grey bulk curves of Fig. 3b and quote device-to-bulk ratios; the devices are up to about 25 % below the curves of nearest Tc.
- A-05: no before-and-after data show that annealing reverses the residual inhomogeneity.
- B-03: no detection limit for oxygen disorder in iDPC.
- C-04: "same intrinsic properties" is shown only for rho_ab and nH.
- D-02: the plotted resistive transitions in Fig. 4b are about 2-3.4 K wide (20-80 %), not 1-2 K; the device criterion is not defined.
- D-05: Table III sample counts sum to 24, not 26 (the 29 K and 35 K entries of Table II fall in no row); the 35 K row averages three anneals of one device; agreement between devices is at the 10-25 % level. The single 86 K value (1592 mOhm cm) follows a 300 C step, although devices are said to deform above 300 C.
- D-06, D-07: the single-crystal values behind the 2.9 ± 0.3 average and "every previously reported measurement" are not listed or were not accessible.
- E-01: ratios against earlier anisotropy data range from about 2 to 5, not one factor.
- F-01, F-02, F-03, F-04: the defect short-circuit explanation (stated as speculation), the "unmatched" picture and the inference that pairing strength drives Tc are not tested by the data.
- F-05: generality to other materials rests on one compound.
- Cosmetic: Fig. A1(b), labelled Tc = 30-40 K, includes a curve with its transition near 50 K; the nH point at 80 K is below the device Tc of 85 K.
- Reference [36] (Honma and Hor), cited for metallic c-axis transport in overdoped cuprates, concerns underdoped ones by its abstract.

## 6. References

Rourke, Bangura, Putzke, Abdel-Jawad, Analytis and Tyler were read in full (mostly preprints). Rourke supports the calculated values but weakens the framing of a large earlier conflict [C-001]. Putzke supports the Hall comparison [C-002]. Abdel-Jawad supports isotropic scattering only at low temperature [C-003]. Hussey 1996, Manako and Ma were read as abstracts only; Hussey 2003 and Hermann were not read, so the literature c-axis values are taken from the paper's plots.

## 7. Methods

Sound: four-terminal measurement within one lamella, nine c-axis devices of varied size, antisymmetrised Hall measurement, a bulk and room-temperature comparison for the damage test. Gaps: no uncertainty on dimensions or resistivity; no imaging of measured channels for cracks; no structural test of Xe+-milled material; an unidentified bulk rho_ab denominator; an unmodelled extrapolation; no data availability statement.

## 8. What would settle the open questions

1. Low-temperature, high-field rho_c and rho_ab on devices at Tc of about 10 and 26 K, compared with no hand-drawn extrapolation (I-1).
2. A table of the rho_ab curves used and of literature values by Tc (I-1, C-01).
3. STEM and diffraction of a Xe+-milled device channel (B-05).
4. Cross-sections of measured c-axis channels and dimension uncertainties (D-04).
5. One bulk crystal measured conventionally and then microstructured (F-02).

No finding is Critical, so no experiment is marked as needed to resolve one.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-03: cryo-FIB largely suppresses the degradation | established |
| A-04: conventional FIB causes thermally driven oxygen loss | established |
| B-04: structure preserved bulk to atomic scale | established |
| C-01: in-plane results reproduce bulk without rescaling | established |
| C-03: Hall number agrees with bulk | established |
| D-04: c-axis resistivity about three times larger | established |
| E-02: anisotropy agrees with Fermi surface | established in part |
| E-06: long-standing discrepancy resolved | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | the FIB-sculpted Tl2201 devices instead show an enhancement of Tc | 1 | Supported | — | High |
| A-02 | Room-temperature FIB processing produces a substantial broadening and … | 1 | Supported | — | High |
| A-03 | cryogenic FIB microstructuring largely suppresses this degradation | 2 | Supported | — | Medium |
| A-04 | conventional FIB processing causes thermally driven oxygen loss | 2 | Supported | — | Medium |
| A-05 | the small remaining inhomogeneity is reversible and can be removed by … | 2 | Unsupported | Minor | Medium |
| B-01 | both datasets exhibit identical Bragg reflections consistent with the … | 1 | Supported | — | Medium |
| B-02 | demonstrating preservation of the lattice at the atomic scale even aft… | 1 | Supported | — | Medium |
| B-03 | Oxygen-sensitive iDPC imaging reveals no detectable signatures of oxyg… | 2 | Partially Supported | Minor | Medium |
| B-04 | preserves the crystal structure from the bulk to the atomic scale | 2 | Supported | — | Medium |
| B-05 | preserves the crystal structure and chemical homogeneity over the tr… | 2 | Partially Supported | Minor | Medium |
| C-01 | Microstructured devices quantitatively reproduce established in-plane … | 2 | Supported | — | Medium |
| C-02 | The Hall resistivity is linear in magnetic field above Tc (Fig. 3c) | 1 | Supported | — | High |
| C-03 | The corresponding Hall carrier density nH agrees with previous measure… | 2 | Supported | — | High |
| C-04 | the devices display the same intrinsic properties as single crystals | 2 | Partially Supported | Minor | Medium |
| D-01 | The superconducting Tc and the temperature dependence of the normal-st… | 1 | Supported | — | Medium |
| D-02 | The superconducting transition widths are typically ∆Tc ∼ 1–2 K, compa… | 2 | Partially Supported | Minor | Medium |
| D-03 | The absolute resistivity decreases monotonically with increasing hole … | 1 | Supported | — | High |
| D-04 | we obtain absolute ρc (T ) values approximately three times larger tha… | 3 | Supported | — | Medium |
| D-05 | The results are mutually consistent across all devices and dopings stu… | 2 | Partially Supported | Minor | High |
| D-06 | At 200 K, the average resistivity enhancement relative to the equivale… | 2 | Cannot Evaluate | Minor | Medium |
| D-07 | we found a systematic discrepancy with every previously reported measu… | 2 | Cannot Evaluate | Minor | Medium |
| D-08 | This is clearly not an issue of disorder: the residual resistivity rat… | 2 | Supported | — | Medium |
| E-01 | The resulting anisotropy is systematically larger than previous transp… | 2 | Partially Supported | Minor | High |
| E-02 | bringing the transport anisotropy into quantitative agreement with the… | 3 | Partially Supported | Major | High |
| E-03 | We also note that the trend (decreasing anisotropy as Tc decreases) is… | 1 | Supported | — | Medium |
| E-04 | the temperature-dependent anisotropies reported in Ref. [34] and the l… | 2 | Supported | — | Medium |
| E-05 | This agreement suggests that anisotropic scattering, or other hypothes… | 3 | Partially Supported | Major | Medium |
| E-06 | These results resolve a long-standing discrepancy between transport an… | 3 | Partially Supported | Major | High |
| F-01 | the small scatter in the microstructure measurements in samples of sim… | 2 | Unsupported | Minor | High |
| F-02 | these factors provide a consistent explanation for why previous bulk m… | 3 | Unsupported | Minor | High |
| F-03 | a quantitatively consistent picture of the normal-state electronic str… | 2 | Unsupported | Minor | Medium |
| F-04 | the relative change in going from Tc = 25 K to Tc = 10 K is only a few… | 3 | Unsupported | Minor | Medium |
| F-05 | establish cryogenic FIB microstructuring as a route to reliable quanti… | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | P. M. C. Rourke et al., A detailed de Haas-van Alphen effect study of the overdoped cuprate Tl2Ba2CuO6+δ, New J. Phys. 12, 105009 (2010) | full_text | confirmed |
| C-002 | C. Putzke et al., Reduced Hall carrier density in the overdoped strange metal regime of cuprate superconductors, Nat. Phys. 17, 826 (2021) | full_text | confirmed |
| C-003 | M. Abdel-Jawad et al., Anisotropic scattering and anomalous normal-state transport in a high-temperature superconductor, Nat. Phys. 2, 821 (2006) | full_text | confirmed |
| C-004 | N. E. Hussey et al., Angular dependence of the c-axis normal state magnetoresistance in single crystal Tl2Ba2CuO6, Phys. Rev. Lett. 76, 122 (1996) | abstract | confirmed |
| C-005 | T. Manako, Y. Kubo, Y. Shimakawa, Transport and structural study of Tl2Ba2CuO6+δ single crystals prepared by the KCl flux method, Phys. Rev. B 46, 11019 (1992) | abstract | confirmed |
| C-006 | Y. C. Ma et al., Out-of-plane temperature-dependent resistivity studies on Tl-based superconductors, J. Phys.: Condens. Matter 19, 186203 (2007) | abstract | confirmed |
| C-007 | T. Honma and P. H. Hor, Universal scaling of the c-axis dc conductivity for underdoped high-temperature cuprate superconductors, Solid State Commun. 150, 2314 (2010) | abstract | confirmed |
| C-008 | A. M. Hermann et al., Single crystal studies of the pairing mechanism in Tl2Ba2CuO6 superconductors, Physica C 209, 199 (1993) | metadata | unverified |
| C-009 | R. Caruso et al., Effects of focused ion beam lithography on La2-xSrxCuO4 single crystals, Condens. Matter 8, 35 (2023) | abstract | confirmed |
| C-011 | A. F. Bangura et al., Fermi surface and electronic homogeneity of the overdoped cuprate superconductor Tl2Ba2CuO6+δ as revealed by quantum oscillations, Phys. Rev. B 82, 140501 (2010) | full_text | confirmed |
| C-012 | N. E. Hussey et al., A coherent three-dimensional Fermi surface in a high-transition-temperature superconductor, Nature 425, 814 (2003) | metadata | unverified |
| C-013 | A. W. Tyler et al., High-field study of normal-state magnetotransport in Tl2Ba2CuO6+δ, Phys. Rev. B 57, R728 (1998) | full_text | confirmed |
| C-014 | J. G. Analytis et al., Angle-dependent magnetoresistance measurements in Tl2Ba2CuO6+δ and the need for anisotropic scattering, Phys. Rev. B 76, 104523 (2007) | full_text | confirmed |

## Appendix C: Limits of this review

- Full text not read: Hussey 1996, Manako, Ma, Honma (abstract or keyword search only), Hussey 2003 and Hermann (not at all); theses [5], [21], [23] not sought. Preprint versions were read for Putzke, Abdel-Jawad, Bangura, Analytis and Tyler.
- Phase 7 readings of Fig. 3b bulk curves are from rendered pixels, and the bulk Tc values are read from unlabelled transitions.
- Values read from plots carry the reading uncertainties given in the extraction.
- No raw data are available; the c-axis results cannot be reanalysed.
- The transition-width measurement is from rendered figure pixels.
