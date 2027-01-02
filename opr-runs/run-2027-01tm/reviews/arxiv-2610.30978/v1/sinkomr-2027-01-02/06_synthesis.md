# Review of "Role of Chalcogen-p States in the Optical Response of Bulk PtSe2 and PtTe2"

| | |
|---|---|
| Paper | arXiv:2610.30978v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper compares the in-plane infrared response of bulk PtSe2 and PtTe2 with DFT and attributes the differences to a chalcogen-p band that sits higher in PtTe2. The measured contrast holds: PtTe2 has about ten times the Drude weight and a strong mid-infrared absorption that PtSe2 lacks. The calculated band shift and the assignment of the continuum to transitions from that band into a Pt-d band are supported. Three things are stated more strongly than the evidence allows. The calculated PtTe2 spectrum does not contain the measured low-energy peak. Transitions between the "Dirac cone" bands are not negligible in the paper's own decomposition. No calculated Drude weight ties the tenfold difference, or the plasmon, to particular bands.

**In plain language.** Two closely related metals were studied with infrared light, and the one containing tellurium responds much more strongly. The measurements show this clearly. The computer explanation accounts for the broad picture, but misses one measured feature in the tellurium compound and is summarized more firmly than its own plots justify.

## 2. What the paper establishes

- Measured contrast (B-01, C-01, C-04, B-07): Drude weight 7 to 10 times larger in PtTe2 from 10 to 300 K, and a mid-infrared continuum absent in PtSe2, visible without any fit.
- Plasma parameters (B-02 to B-04, B-06, B-08, B-09): internally consistent; zero crossings and loss maxima agree; derived numbers recompute.
- Low-energy peak positions (C-02, C-03, C-05) and the transport ordering (A-02, A-03).
- Calculated results (D-03, D-05, D-07, E-01, E-02, E-03): band B rises by about 0.7 eV, the calculated overlap grows from 0.46 to about 1.26 eV, and B→C supplies most of the calculated continuum.
- Interband damping of the PtTe2 plasmon and its energy match with EELS (E-05, E-06, E-08, E-11, E-12). At the plasma frequency the fitted Drude term is only about a tenth of σ1.
- Method strengths: broadband reflectivity with in situ gold evaporation, x-ray-function Kramers-Kronig extrapolation, temperature series, spin-orbit DFT on dense meshes, and a band-pair decomposition that lets a reader test the conclusions.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Dirac-band transitions are larger than the abstract and conclusions say (E-09, E-10)

The abstract says transitions between the bands forming the Dirac cones "do not contribute appreciably to the interband conductivity", and the conclusions that the cones "leave no signature in the infrared response". These are the A→B transitions of Fig. 2c,f. Reading the vector curves, they carry 15% (PtSe2) and 7% (PtTe2) of the calculated interband weight from 100 to 18000 cm^-1, reach 28% of the total near 10300 cm^-1 in PtTe2 and 32% at 18000 cm^-1 (2.2 eV, the upper end of the measured range) in PtSe2. Section IV itself says A→B contributes near 1 and 1.4 eV. What holds: transitions at the Dirac points are Pauli blocked, A→B is negligible below about 0.9 eV, and it is never the largest term. To resolve it: state the energy range, or separate the cone region in k.

![Band-pair decomposition](figures/fig2cf_bandpairs.png)

*Blue areas are A→B, the "Dirac cone" band pair; upper panel PtSe2, lower PtTe2. From Fig. 2(c,f) of Lee et al., arXiv:2610.30978v1; CC BY 4.0; cropped.*

#### I-2: The calculated PtTe2 spectrum does not contain the measured low-energy peak (D-01, D-04)

The measured PtTe2 interband spectrum peaks at 1131 cm^-1 (about 1.9e3 Ω^-1 cm^-1). The calculated total has about 0.5e3 there and rises from 600 to 3500 cm^-1 with only a shoulder near 1400 cm^-1. The C→D term on its own has a broad hump near 1100 cm^-1, about a fifth of the measured height. The text says the calculations reproduce the low-energy peak and assigns it to C→D in both compounds. For PtSe2 the position agrees after scaling by 1.21, but the calculated height is about seven times the measured one (the inset of Fig. 2a multiplies experiment by 3).

What holds: the PtSe2 peak assignment, a C→D maximum at the right energy in PtTe2, and a calculated PtTe2 continuum. To resolve it: a calculation that produces the PtTe2 peak, for example under a Fermi-level or structure variation, or a statement that it does not.

![Calculated and measured PtTe2 interband conductivity](figures/fig2d_ptte2.png)

*The measured peak near 1100 cm^-1 has no calculated counterpart, and the calculated rise near 5000 cm^-1 comes earlier than the measured one. From Fig. 2(d) of Lee et al., arXiv:2610.30978v1; CC BY 4.0; cropped.*

#### I-3: The Drude difference and the plasmon are not tied to bands by any calculation (E-04; also E-07, Minor)

No intraband (Drude) plasma frequency is calculated, though the differences are said to be "mainly due" to band B. Bands C and D also move, and several pockets contribute. The statement that the plasmon is "accounted for by the Drude spectral weight of all bands crossing EF" uses ε∞ defined as (ωp/ωscr)^2, so the energy follows identically from the fit and is not a test. The paper's numbers give band B most of the increased overlap (0.7 of about 0.8 eV), and a Drude weight by definition comes from all bands crossing EF, with the Dirac points 0.8 eV below it. For the plasmon statement (E-07) this leaves a caveat only, rated Minor; the Major part is the attribution of the Drude difference (E-04). What holds: the interband difference follows from the band B shift, and the PtTe2 plasmon is a screened, strongly damped free-carrier edge. To resolve it: band-resolved DFT plasma frequencies for both compounds, compared with 8758 and 27632 cm^-1.

## 4. Minor and cosmetic points

- D-02: "no scaling is required for PtTe2" holds only qualitatively. The calculation reaches 4e3 at about 4900 cm^-1 and experiment at about 6900 cm^-1 (a factor of about 1.4, larger than the PtSe2 correction of 1.21). The paper treats the scaling as phenomenological, and the band assignments do not depend on it.
- B-05: the Drude fits miss the measured dc resistivity by factors of about 1.6 to 4.7, above it at 10 K and below it at 300 K (10 K: 132 and 19 µΩ cm from the fits, about 28 and 6 measured; 300 K: 225 and 52 against 370 and 129). The PtTe2 value in Fig. 5 is about five times the 24 µΩ cm published in the paper's own ref. [10] (C-005). This deserves a check of geometry factor and sample.
- D-08: "calculated anisotropy is weak" disagrees with Fig. 7, where σzz and σxx differ by about a factor of two over much of the range and several-fold at low frequency.
- D-06: an onset at 2125 cm^-1 cannot explain weak absorption up to about 8000 cm^-1.
- A-01: "high-quality" crystals are not characterized.
- C-06: the 2500 cm^-1 film value could not be checked.
- Caveat on E-02: the PtSe2 overlap would be about 0.28 eV with the 0.18 eV shift of ref. [8] (C-001).
- No uncertainties, sample count or data-availability statement.

## 6. References

Of 44 references with identifiers, 43 records matched; [28] differed only in that the reference text gives no year. Sources read support their uses for [5], [8], [29] (abstract only), [30], [45], [47] (preprint versions where the published one was not opened); [9], [10], [46] and [1] support in part. [31], [3] and [48] could not be read well enough. [9] reports relatively poor DFT agreement for PtTe2 quantum oscillations, which the paper does not mention.

## 7. Methods

Reflectivity and Kramers-Kronig analysis are sound. The fits lack a parameter table and a dc check. The DFT description lacks the structural internal coordinate, and no intraband weights are reported. The decomposition is useful but its summary omits the energy range. Characterization, uncertainties and data are missing.

## 8. What would settle the open questions

1. Band-resolved calculated Drude plasma frequencies (I-3).
2. A calculated PtTe2 spectrum tested for the 1131 cm^-1 peak, with sensitivity to EF and structure (I-2).
3. A k-resolved A→B spectrum, or a restated conclusion with its energy range (I-1).
4. dc resistivity on the optical crystals and a constrained fit.
5. Fit uncertainties, sample characterization and deposited spectra.

There are no Critical findings; items 1 to 3 cover the Major ones.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: Drude weight ten times larger in PtTe2 | established |
| C-01: PtTe2 mid-infrared continuum, PtSe2 weak | established |
| D-04: low-energy peak is C→D near K | established in part |
| D-05: continuum is chalcogen-p to Pt-d transitions | established |
| E-01: band B 0.7 eV higher in PtTe2 | established |
| E-02: larger overlap, consistent with Drude weight | established |
| E-03: shift lowers onset and produces continuum | established |
| E-04: differences mainly due to band B | established in part |
| E-09: Dirac-band transitions not appreciable | established in part |
| E-10: no infrared signature of Dirac cones | established in part |

"Established" for calculated quantities means the calculation shows it.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Crystal quality | 1 | Unsupported | Minor | Medium |
| A-02 | Resistivity ordering | 1 | Supported |  | High |
| A-03 | Cited resistivity comparison | 1 | Supported |  | High |
| B-01 | Drude weight ratio | 1 | Supported |  | Medium |
| B-02 | Drude plasma frequencies | 1 | Supported |  | Medium |
| B-03 | Screened plasma frequency | 1 | Supported |  | High |
| B-04 | Background dielectric constant | 1 | Supported |  | High |
| B-05 | Origin of the lower resistivity | 2 | Partially Supported | Minor | High |
| B-06 | Temperature stability of ωscr | 1 | Supported |  | Medium |
| B-07 | Drude ratios at all temperatures | 1 | Supported |  | High |
| B-08 | Scattering rate doubling | 1 | Supported |  | High |
| B-09 | Loss peak height | 1 | Supported |  | High |
| C-01 | Mid-infrared continuum | 1 | Supported |  | High |
| C-02 | Low-energy peak positions | 1 | Supported |  | Medium |
| C-03 | Visibility of the peak | 1 | Supported |  | Medium |
| C-04 | PtSe2 interband gap region | 1 | Supported |  | High |
| C-05 | Fit of the continuum | 1 | Supported |  | Medium |
| C-06 | Film absorption | 1 | Cannot Evaluate | Minor | Low |
| D-01 | Overall agreement with DFT | 2 | Partially Supported | Major | High |
| D-02 | No scaling needed for PtTe2 | 2 | Partially Supported | Minor | High |
| D-03 | Nature of the scaling | 1 | Supported |  | High |
| D-04 | Origin of the low-energy peak | 2 | Partially Supported | Major | High |
| D-05 | Continuum assignment | 2 | Supported |  | Medium |
| D-06 | Onsets explain weak PtSe2 response | 2 | Partially Supported | Minor | High |
| D-07 | Orbital character of band B | 1 | Supported |  | Medium |
| D-08 | Anisotropy | 1 | Contradicted | Minor | Medium |
| E-01 | Upward shift of band B | 1 | Supported |  | High |
| E-02 | Overlap and Drude weight | 2 | Supported |  | Medium |
| E-03 | Lower onset produces the continuum | 2 | Supported |  | Medium |
| E-04 | Main cause of the differences | 2 | Partially Supported | Major | Medium |
| E-05 | Plasmon damping | 1 | Supported |  | High |
| E-06 | Agreement with EELS plasmon | 1 | Supported |  | Medium |
| E-07 | Plasmon without a Dirac model | 2 | Partially Supported | Minor | High |
| E-08 | Dirac point energies | 1 | Supported |  | High |
| E-09 | Dirac-band transitions | 2 | Partially Supported | Major | High |
| E-10 | No infrared signature | 2 | Partially Supported | Major | Medium |
| E-11 | A→B near 1 and 1.4 eV | 1 | Supported |  | Medium |
| E-12 | Novelty | 1 | Supported |  | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | H. Yang et al., Quantum oscillations in the type-II Dirac semi-metal candidate PtSe2, New J. Phys. 20, 043008 (2018) | full_text | confirmed |
| C-002 | K. Zhang et al., Experimental evidence for type-II Dirac semimetal in PtSe2, Phys. Rev. B 96, 125102 (2017) | full_text | confirmed |
| C-003 | A. Politano et al., 3D Dirac Plasmons in the Type-II Dirac Semimetal PtTe2, Phys. Rev. Lett. 121, 086804 (2018) | abstract | confirmed |
| C-004 | B. Ghosh et al., Broadband excitation spectrum of bulk crystals and thin layers of PtTe2, Phys. Rev. B 99, 045414 (2019) | full_text | confirmed |
| C-005 | O. Pavlosiuk and D. Kaczorowski, Galvanomagnetic properties of the putative type-II Dirac semimetal PtTe2, Sci. Rep. 8, 11297 (2018) | full_text | confirmed |
| C-006 | S. Macis et al., Terahertz and Infrared Plasmon Polaritons in PtTe2 Type-II Dirac Topological Semimetal, Adv. Mater. 36, 2400554 (2024) | abstract | unverified |
| C-007 | B. Xu et al., Temperature-Driven Topological Phase Transition and Intermediate Dirac Semimetal Phase in ZrTe5, Phys. Rev. Lett. 121, 187401 (2018) | full_text | confirmed |
| C-008 | Y. Wu et al., Temperature-Induced Lifshitz Transition in WTe2, Phys. Rev. Lett. 115, 166602 (2015) | full_text | confirmed |
| C-009 | R. Mathew Roy et al., Interlayer charge transfer induced by electronic instabilities in the natural van der Waals heterostructure 4Hb-TaS2, Phys. Rev. Lett. 135, 116503 (2025) | full_text | confirmed |
| C-010 | G. Y. Guo and W. Y. Liang, The electronic structures of platinum dichalcogenides: PtS2, PtSe2 and PtTe2, J. Phys. C 19, 995 (1986) | abstract | confirmed |
| C-016 | D. Dai et al., Trends in the structure and bonding in the layered platinum dioxide and dichalcogenides PtQ2, J. Solid State Chem. 173, 114 (2003) | metadata | unverified |
| C-017 | M. K. Hooda et al., Electronic and topological properties of group-10 transition metal dichalcogenides, J. Phys.: Condens. Matter 33, 103001 (2021) | abstract | unverified |
| C-018 | D. B. Tanner, Use of x-ray scattering functions in Kramers-Kronig analysis of reflectance, Phys. Rev. B 91, 035123 (2015) | abstract | confirmed |
| C-019 | W. Zheng et al., Detailed study of the Fermi surfaces of the type-II Dirac semimetallic candidates XTe2 (X=Pd, Pt), Phys. Rev. B 97, 235154 (2018) | full_text | confirmed |

## Appendix C: Limits of this review

- Curve values were read from the vector paths of Figs. 2 and 7 and by eye from Figs. 4 to 6; Fig. 1 is a raster image. No raw data were available and the DFT was not rerun.
- Not reached: [31] full text (repository refused by the network policy; publisher link returned 403), [3] (publisher 403; no open copy), [29] full text (no open copy; abstract only), [48] (abstract only), [1] (abstract only). Publisher versions were not opened for sources read as preprints.
- Ad hoc checklist items P-15 to P-18 are unverified judgement.
- The references not on the reading list were checked for record and notices only, and [35], [37], [39], [43] not at all.
