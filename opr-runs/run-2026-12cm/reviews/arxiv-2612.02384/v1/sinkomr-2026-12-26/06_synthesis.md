# Review of "Enhanced Performance of Grafted Diamond/GaN p-n Diodes via Bilayer Interfacial Engineering and Thermal Budget Optimization"

| | |
|---|---|
| Paper | arXiv:2612.02384, v1 |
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

The paper reports grafted p+ diamond / n GaN diodes with a nominal 0.1 nm SiNx + 0.4 nm Al2O3 interlayer, a 200 °C bond and a Ti/Au-based anode, and compares them with the authors' earlier diodes. The electrical improvement is real: the representative diode has a rectification ratio of 1.86e6 and Ron of 8.77 ohm cm2, and 11 diodes are shown. The explanation for it is not established. The quoted interface-state density does not follow from the stated data (the plotted trace matches the 100 kHz curve, not the 10 kHz one), the capacitance shows a large rather than small frequency dispersion, and the comparison changes many variables at once. The 29x forward-current factor holds; the 40x on-resistance factor depends on which definition is used. The single most important problem is the interface-state analysis, on which the passivation argument rests.

**In plain language.** The new diodes pass much more current than the authors' old ones. The paper says a new ultrathin layer between the two materials is the reason. Too many other things also changed to know that, and the measurement offered for the layer's quality does not hold up.

## 2. What the paper establishes

- Working grafted diamond/GaN diodes with low hysteresis in the representative device (B-01), rectification near 1e6 (B-04), 22 times the earlier best (D-01), 29 times the earlier forward current (D-02) and Ron of order 10 ohm cm2 (B-06).
- The starting surfaces and layers are characterised: GaN and diamond roughness and diamond sheet resistance (A-01, A-02, A-03).
- The bonded interlayer is several nanometres thick, much more than deposited (E-02).
- Both sweep directions, all 11 reported diodes, raw multi-frequency C-V curves and EDS line profiles are shown, which is what made most of the checks below possible.

## 3. Main problems

### 3.1 Critical

#### I-1: The interface-state density and the small-dispersion argument (C-01, C-02)

The text says 1.74e11 cm-2 eV-1 came from 10 kHz and 2 MHz (the Fig. 2 caption says 5 MHz). Applying eq. (1) of the supplement to the Fig. S9 curves of device H with those frequencies gives about 2.6e11. The 100 kHz curve gives 1.80e11 with 2.7% scatter and follows Fig. 2e point by point (correlation 0.88); Fig. 2e has mean 1.81e11 and 2.5% scatter, while the 10 kHz curve would give 13% scatter.

![D_it from Fig. 2e and rebuilt from Fig. S9](figures/dit_rebuilt.png)

*The blue trace (paper) lies on the orange one (100 kHz), not the grey one (10 kHz). Redrawn from curves digitised from Figs. 2e and S9 of Tsai et al., arXiv:2612.02384v1; assumed td = 5 nm and a 28 um anode.*

The same figure S9 shows capacitance falling about five-fold from 10 kHz to 2 MHz, so the "small frequency dispersion" statement is contradicted. It is also flat from -4 to +1 V, at a low-frequency value close to the geometric capacitance of the 180 nm n- layer (calculation: 2.7e-13 F); that is expected if the layer is depleted, but it leaves no bias response to show that interface states are probed. The method the paper cites is for MOS capacitors and notes that series resistance makes capacitance fall with frequency [C-002]. Series resistance, leakage or stray capacitance are hypotheses here; a single series resistor does not fit all frequencies. Also affected: the conclusion that D_it improved on the earlier 3.14e11.

**Resolution.** Measure G with C, correct for series resistance, use the conductance method, and state the data used.

### 3.2 Major

#### I-2: Passivation and the causes of the improvement are not isolated (A-05, F-01, F-02)

The text lists three changes (interlayer, anneal, anode). The paper's own figures and the earlier work also show a different substrate, n- doping 8e16 against 9e17 cm-3, n+ thickness 155 against 1500 nm, and a different membrane-release process [C-001]. No split experiment isolates any change. The SiNx dose is 0.105 nm, under a monolayer, with no nitrogen co-reactant stated and no chemical analysis. The claims that hold are about the revised process as a whole.

#### I-3: The 40x on-resistance factor (D-03)

The ratio is 354 / 8.77, with earlier device A. Present Ron values follow (5 V - Von)/J, while that rule gives 112 for device A (13x); V/J for both gives 29x. The earlier paper states no rule [C-001]. The improvement stays large, more than tenfold.

#### I-4: Interface sharpness (E-03)

GaN-side edges look sharper than before, but the interlayer (5-8 nm) is no thinner than the earlier 6.2 nm [C-001], O and Al have second maxima on the diamond side (Fig. S12), and the two maps are processed differently. No quantified profile of the earlier sample is shown.

## 4. Minor and cosmetic points

- The minimum ideality factor of 1.46 is the step out of a flat current floor (other points 2 to 4.7), and the 1.55 it is compared with is the earlier device B, not the device A used elsewhere (1.03, flagged there as possibly inaccurate [C-001]). No decrease is shown (B-03, D-04).
- "Negligible" intermixing is too strong: the supplement calls the interlayer intermixed (E-05).
- The Raman lines labelled GaN at about 778 and 965 cm-1 are at 4H-SiC positions [C-008]; GaN E2 is the weak line near 570 cm-1 [C-009] (A-04).
- Device D shows about 0.2 V hysteresis near turn-on (B-02). The 1.65e-7 A/cm2 reverse current is at the noise floor (B-05).
- Table S1 gives Ron = 4.58e1 for device J; the data imply about 4.6. Table S1 and Fig. S8c values differ. Only 11 of 40 sites are reported (B-07, D-05).
- The abstract states the earlier limits more firmly than the earlier paper does (D-06).
- Fig. 3a shows V-shaped pits at the interface and is about 0.5 um wide, not micrometre-scale (E-01). O and Al are not only at the interface (E-04). EDS cannot show bonding (E-06).
- Ref 46 gives O levels at Ec-2.8 and Ec-1.9 eV, not 2.6 eV [C-003] (E-07). The diffusion-barrier source read concerns Zn [C-005]; ref 44 was not read [C-010] (E-08).
- The ideality-factor and recombination mechanisms are not shown; added recombination would usually raise forward current (F-03, F-04).
- Ref 39, an ion-cut membrane paper, is cited for the C-V method [C-004] (C-03).
- Not registered as claims: Fig. 1a labels an HTHP substrate while the text says CVD; the Dit note averages the two permittivities arithmetically for layers in series (negligible effect here); the Fig. 2 caption and text name different high frequencies.

## 6. References

Ref 35 (read as its arXiv version) supports the device A numbers but not the n comparison as used. Its device D forward current (6.99e-2 A/cm2) is ten times what its own rectification ratio and reverse current imply; this review reads it as 6.99e-3. Ref 46 does not support the 2.6 eV level. Ref 39 does not support the C-V method statement. Ref 40 supports the formula but not its use here. Refs 42, 43 and 45 support narrower statements. Ref 44 could not be read. Refs 36 and 37 and background references were checked for record only or not at all.

## 7. Methods

J-V data are shown in both directions for several diodes, and the headline ratios recompute. Reverse current is noise-limited. The C-V/D_it analysis is the weakest part. There are no one-factor controls. STEM resolves both lattices; the EDS comparison is not like-for-like. Raman assignments need correction. No data or code availability statement.

## 8. What would settle the open questions

Smallest set for the Critical finding: (1) G-V and C-V data with series-resistance correction and the frequencies actually used.

Then: (2) a split batch on one GaN wafer varying interlayer, anneal and anode one at a time, with TLM; (3) medians over all devices from both batches with one Ron rule; (4) low-noise I-V for the ideality factor; (5) XPS of the SiNx film and matched EDS/EELS profiles; (6) a full device table with yield.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-05: bilayer improves passivation | established in part |
| B-01: negligible hysteresis | established |
| B-04: rectification 1.86e6 | established |
| B-06: Ron 8.77, Von 2.28 | established |
| C-02: D_it 1.74e11 | contradicted |
| D-01: 22x rectification | established |
| D-02: 29x forward current | established |
| D-03: 40x lower Ron | established in part |
| E-03: sharper interface, less interdiffusion | established in part |
| F-01: causes of the improvement | established in part |
| F-02: importance of interfacial engineering | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | GaN epistack and roughness | 1 | Supported | none | High |
| A-02 | Diamond sheet resistance | 1 | Supported | none | High |
| A-03 | CMP roughness | 1 | Supported | none | High |
| A-04 | Raman shows single crystals | 1 | Unsupported | Minor | High |
| A-05 | Bilayer passivates both surfaces | 2 | Partially Supported | Major | High |
| B-01 | Negligible hysteresis in device H | 1 | Supported | none | High |
| B-02 | Other diodes show negligible hysteresis | 1 | Partially Supported | Minor | High |
| B-03 | Minimum ideality factor 1.46 | 2 | Unsupported | Minor | High |
| B-04 | Rectification 1.86e6 | 2 | Supported | none | High |
| B-05 | Leakage current density | 1 | Partially Supported | Minor | High |
| B-06 | Ron and Von of device H | 1 | Supported | none | High |
| B-07 | Uniform Von and Ron | 1 | Partially Supported | Minor | High |
| C-01 | Small dispersion means low Dit | 2 | Contradicted | Major | High |
| C-02 | Dit = 1.74e11 from 10 kHz and 2 MHz | 2 | Contradicted | Critical | High |
| C-03 | Method references | 1 | Partially Supported | Cosmetic | High |
| D-01 | 22x rectification | 2 | Supported | none | High |
| D-02 | 29x forward current | 2 | Supported | none | High |
| D-03 | 40x lower Ron | 2 | Partially Supported | Major | Medium |
| D-04 | Ideality 1.55 to 1.46 | 2 | Unsupported | Minor | High |
| D-05 | Improved uniformity | 1 | Partially Supported | Minor | Medium |
| D-06 | Limits of the earlier diodes | 1 | Partially Supported | Minor | High |
| E-01 | Flat interface without defects | 1 | Partially Supported | Minor | High |
| E-02 | Interlayer broader than nominal | 1 | Supported | none | High |
| E-03 | Sharper interface, less interdiffusion | 2 | Partially Supported | Major | Medium |
| E-04 | O and Al confined near interface | 1 | Partially Supported | Minor | Medium |
| E-05 | Negligible intermixing | 2 | Partially Supported | Minor | Medium |
| E-06 | Bond formation | 2 | Unsupported | Minor | High |
| E-07 | O level 2.6 eV | 1 | Contradicted | Minor | Medium |
| E-08 | SiNx blocks O and Al | 2 | Partially Supported | Minor | Medium |
| F-01 | Causes of the improvement | 2 | Partially Supported | Major | High |
| F-02 | Importance of interfacial engineering | 2 | Partially Supported | Major | High |
| F-03 | n lowered by lower Dit | 2 | Unsupported | Minor | High |
| F-04 | Recombination suppressed the current | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | J. Zhou et al., Preliminary demonstration of diamond-GaN p-n diodes via grafting, Appl. Phys. Lett. 128, 182111 (2026) | full_text | confirmed |
| C-002 | W. Lee et al., Comparative study of C-V-based extraction methods of interface state density for a low-temperature polysilicon thin film, Mater. Res. Express 8, 085902 (2021) | full_text | confirmed |
| C-003 | K. M. Etmimi et al., Density functional theory study of substitutional oxygen in diamond, Condens. Matter Phys. 19, 33301 (2016) | full_text | confirmed |
| C-004 | X. Zhou et al., Hydrogen ion-cut single-crystal diamond membranes for wide and ultrawide bandgap semiconductor heterointegration (2026) | full_text | confirmed |
| C-005 | A. Hashimoto et al., Properties of PECVD SiOxNy films as selective diffusion barriers, J. Electrochem. Soc. 133, 1464 (1986) | abstract | confirmed |
| C-006 | K. Hirama et al., Diamond field-effect transistors with 1.3 A/mm drain current density by Al2O3 passivation layer, Jpn. J. Appl. Phys. 51, 090112 (2012) | full_text | confirmed |
| C-007 | T. Hashizume et al., Surface passivation of GaN and GaN/AlGaN heterostructures by dielectric films, J. Vac. Sci. Technol. B 21, 1828 (2003) | abstract | confirmed |
| C-008 | I. Chowdhury et al., High growth rate 4H-SiC epitaxial growth using dichlorosilane in a hot-wall CVD reactor | full_text | confirmed |
| C-009 | J. Pernot et al., Strain relaxation in GaN grown on vicinal 4H-SiC(0001) substrates | full_text | confirmed |
| C-010 | K. Deng et al., Effective suppression of deep interface states and dielectric trapping in SiNx/GaN MIS structures by a SiOxNy interfacial layer, Appl. Surf. Sci. 607, 154937 (2023) | metadata | unverified |
| C-011 | R. Jones, J. P. Goss, P. R. Briddon, Acceptor level of nitrogen in diamond and the 270-nm absorption band, Phys. Rev. B 80, 033205 (2009) | abstract | confirmed |

## Appendix C: Limits of this review

- The published version of ref 35 was not read; findings that rest on its Table 1, doping and release process come from arXiv:2510.25028v1.
- Ref 44 was not read; only abstracts were read for refs 42, 45 and 47; refs 36, 37, 41 and background references were not used as evidence.
- Some publisher and repository sites were refused by the network policy.
- D_it, curve scatter and several values were digitised from figures; raw data are not available.
- The reviewer has no access to the samples or instrument settings.
