# Review of "Reconfigurable Chiral Phonons and Their Selection in Asymmetrically Stacked Graphene Moiré Superlattices"

| | |
|---|---|
| Paper | arXiv:2611.32466v1 |
| Notices on the paper | none found on https://arxiv.org/abs/2611.32466v1 |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports helicity-resolved Raman spectra of twisted graphene multilayers. The central observation holds: in asymmetric stacks t(m+n)LG the two cross-circular channels differ strongly, in a symmetric t(2+2)LG they do not, and the sign flips between mirrored stackings, as symmetry requires. No finding is rated Critical. The main limits are that mirrored samples often do not give equal and opposite magnitudes, although the text says they do; that the theory support for the gate result and the explanation for the weak G-mode response are weaker than stated; and that reversibility under gate voltage is not shown. All methods are in a supplement that was not available.

**In plain language.** Certain stacks of graphene sheets scatter left- and right-circularly polarised light differently when they create some lattice vibrations. The experiment shows this clearly, and shows that it can be changed with laser colour, twist angle and a voltage. How exactly the voltage does this, and how reproducible the sizes are between samples, is not yet settled.

## 2. What the paper establishes

- A finite degree of circular polarisation (DoCP) for C and G modes in t(2+1)LG (B-01, B-03), and none in the one symmetric sample (B-02).
- A symmetry analysis that is correct on recomputation: D3 forces zero, C3 allows a value set by the phase between two tensor elements, and mirror or flip operations change its sign (A-04, A-05, C-03).
- Sign inversion with twist sense and stacking order (C-01, C-02).
- Strong dependence on laser energy and twist angle, with a shift of the profile to higher energy with angle, and values spanning about -1.0 to +0.9 across modes and samples (D-02, E-01, E-02, E-05).
- A large gate-induced change, about -0.9 to +0.5, on one device (F-02), with visible opposite intensity trends in the two channels.
- A platform in which circularly polarised Raman excitation creates the two phonon chiralities at tunably unequal rates (G-01), with reproducibility between devices still to be shown.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Mirrored samples do not give nearly opposite values (C-04)

The text says that at each excitation energy samples with opposite twist sense give nearly opposite DoCP. Reading Fig. 4d (about ±0.03 per value), CW plus CCW exceeds 0.2 in size for 10 of 24 mode-energy pairs and reaches about 0.37. At 2.18 eV both t(2+1) samples read about +0.12. Ideal enantiomers must cancel. Device differences, a helicity-dependent optical offset or error bars that omit device scatter could explain it; the paper excludes none. Sign inversion survives wherever the signal is large. A polarisation check at each laser line and replicate devices with angle uncertainties would resolve it.

#### I-2: Gate mechanism and reversibility (F-03, F-04)

The calculation is for 13.2° and 2.32 eV, the device for 8.0° and 1.58 eV; the calculated case was chosen for a similar zero-field DoCP, the quantity then compared. The curves share a rise but differ at positive voltage. One back gate changes field and carrier density together (estimate: about 1e13 cm^-2 at 40 V on 90 nm SiO2), and the model includes only a static potential. No return sweep is shown, so "reversible" is not established. A calculation at the measured conditions with doping, a dual-gated device and forward-backward sweeps would settle it.

#### I-3: The reason for the small G-mode DoCP is assumed (B-08)

The paper infers |e| ≪ |c| for G from displacement maps. No G Raman tensor is computed, and G and C differ greatly in phonon energy, which also affects resonance. Computing c and e for both modes would test it.

## 4. Minor and cosmetic points

- A-02, A-07, D-01, E-03: evidence only in the unavailable supplement (Cannot Evaluate).
- E-04: the calculated and measured DoCP-energy profiles of t(2+1)LG agree from about 2.33 to 2.71 eV but have opposite signs at 2.28 eV (about -0.65 against +0.05) and 2.81 eV (about +0.25 against -0.45); the twist-angle shift rests on the data (Fig. 5b1). State any energy shift, broadening and fitted parameters.
- B-05: ref. [43] studies twisted bilayer graphene and no shear modes; it does not show the C2,1 resonance in t(2+1)LG.
- A-03, F-05, G-03: refs. [38] (MoS2), [50] (3R-MoS2) and [28] (MoTe2/WSe2) concern other materials.
- A-06: ref. [24] attributes C-mode localisation to weak interface coupling, not to loss of C2.
- C-05: thicker stacks invert in sign but not in size.
- D-03: C4,3 reaches 0.96 in size at 2.33 eV and about 0.7 at 2.41 eV.
- G-02: Song et al. (ACS Nano 2024, doi:10.1021/acsnano.4c01934) reported shear-mode Raman optical activity in twisted few-layer graphene and is not cited (abstract read).
- Outside the claim list: Fig. 2a labels the photon quantity "l_phn" where l_pht is meant; ref. [24] reports a Davydov doublet in t(2+2)LG and the paper does not say which partner Fig. 2c shows.

## 6. References

[24] supports its use for the C modes. [38] and [50] support their uses only in part, being other materials. [43] does not support its use. [28] is not a graphene source. Song et al. is relevant uncited work. [31], [27], [39] and [49] were read as abstracts and are consistent with their use here. Most background references were not opened.

## 7. Methods

Sound: the symmetry analysis; a symmetric-stack null and enantiomer comparison at 2.33 eV; C-mode identification consistent with earlier shear-mode work. Gaps: no polarisation-purity check at other energies; uncertainty from two or three sites on one device per configuration; twist angles without errors; theory compared at unmatched conditions; one gate sweep; no methods, data or code available.

## 8. What would settle the open questions

1. The supplement: methods, angle and sense determination, control spectra.
2. Polarisation calibration at each laser line, and replicate mirrored devices (I-1).
3. Gate hysteresis loops, a dual-gated device, and a calculation at 8.0° and 1.58 eV with doping (I-2).
4. Computed c and e for G and C modes (I-3), and fit details for Fig. 5b2 (E-04).

There are no Critical findings to resolve.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: finite DoCP for C and G | established |
| B-02: symmetric stacks show none | established |
| B-06: C2 breaking plus vHS resonance | established |
| C-01: inversion by twist sense or stacking order | established |
| E-05: near full-range control | established |
| F-02: substantial gate modulation | established |
| F-03: mechanism is interlayer potential redistribution | established in part |
| G-01: versatile platform for chiral phonons | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | HRRS with lpht(i) = −1 and lpht(s) = +1 selectively probes chiral phon… | 1 | Supported | — | High |
| A-02 | the G phonons in 1LG exhibit Raman signals exclusively under the σ+σ− … | 1 | Cannot Evaluate | Minor | High |
| A-03 | This observation is fully consistent with PAM conservation and prior r… | 1 | Partially Supported | Minor | Medium |
| A-04 | the Raman tensors for the chiral phonons with lphn = ±1 are given by R… | 1 | Supported | — | High |
| A-05 | Obviously, the observation of a nonzero DoCP in GMSs necessitates nonz… | 1 | Supported | — | High |
| A-06 | Due to the absence of C2 symmetry at the twisted interface in t(m+n)LG… | 1 | Partially Supported | Minor | High |
| A-07 | These results reproduce the experimental HRRS behavior shown in Supple… | 1 | Cannot Evaluate | Minor | High |
| B-01 | We observe a finite degree of circular polarization for both chiral in… | 2 | Supported | — | High |
| B-02 | Asymmetric stacks exhibit a pronounced chirality-dependent Raman respo… | 2 | Supported | — | Medium |
| B-03 | At Eex = 2.33 eV, the C2,1 phonons exhibit a large DoCP of 0.70, where… | 2 | Supported | — | High |
| B-04 | The prominent peaks at ∼ 31 cm−1 and ∼ 1580 cm−1 in both samples corre… | 1 | Supported | — | High |
| B-05 | Previous studies on GMSs at θ = 12.5◦ have indicated that the C2,1 pho… | 1 | Unsupported | Minor | Medium |
| B-06 | A chiral-phonon Raman-tensor model attributes this response to interfa… | 2 | Supported | — | Medium |
| B-07 | The comparison results reveal that breaking the C2 symmetry fundamenta… | 1 | Supported | — | Medium |
| B-08 | the C2 symmetry breaking introduces only very small changes to the Ram… | 2 | Unsupported | Major | Medium |
| C-01 | Reversing either the twist sense or the stacking order inverts the deg… | 2 | Supported | — | Medium |
| C-02 | the C2,1 phonons in t(2+1)LG-CCW and t(2+1)LG-CW at the same twist ang… | 2 | Supported | — | High |
| C-03 | and hence to a sign reversal of the DoCP between CW and CCW stacks thr… | 1 | Supported | — | High |
| C-04 | at each excitation energy, samples with opposite twist senses exhibit … | 2 | Contradicted | Major | High |
| C-05 | The observed inversion of the DoCP in t(n+1)LG-CW and t(n+1)LG-CCW (n … | 2 | Partially Supported | Minor | Medium |
| D-01 | in t(2+1)LG-CW (θ = 12.5◦ ), the σ+σ− intensity of the C2,1 phonon at … | 1 | Cannot Evaluate | Minor | High |
| D-02 | the DoCP of the C2,1 phonons is nearly zero at 2.18 eV but increases t… | 2 | Supported | — | High |
| D-03 | the DoCP of the C4,1 and C4,2 phonons reverses sign, whereas that of t… | 2 | Partially Supported | Minor | High |
| E-01 | As twist angle increases from 11.0◦ to 13.2◦ , the DoCP of the C2,1 ph… | 2 | Supported | — | High |
| E-02 | all three samples display a similar DoCP evolution, whereas the entire… | 2 | Supported | — | Medium |
| E-03 | the DoCP profiles of the C4,1 , C4,2 , and C4,3 phonons in t(4+1)LG-CW… | 2 | Cannot Evaluate | Minor | High |
| E-04 | the calculated DoCP–Eex profiles, obtained from the tight-binding calc… | 2 | Partially Supported | Minor | Medium |
| E-05 | By tuning the excitation energy and twist angle, we achieve nearly ful… | 2 | Supported | — | Medium |
| F-01 | The band components associated with the 1LG and 2LG constituents exhib… | 2 | Supported | — | Low |
| F-02 | the extracted DoCP evolves from −0.9 to 0.5 as gate voltage is swept f… | 2 | Supported | — | High |
| F-03 | gate-induced interlayer potential redistribution enables substantial a… | 2 | Partially Supported | Major | Medium |
| F-04 | electric-field gating provides substantial and reversible in situ modu… | 2 | Unsupported | Major | High |
| F-05 | The accompanying small phonon-frequency shift is consistent with gate-… | 1 | Partially Supported | Minor | Medium |
| G-01 | These results establish asymmetrically stacked graphene moiré superlat… | 2 | Supported | — | Medium |
| G-02 | This structural tunability provides a direct handle to tailor chiral p… | 2 | Partially Supported | Minor | Medium |
| G-03 | In graphene moiré superlattices (GMSs), such highly tunable structures… | 1 | Partially Supported | Cosmetic | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Wu J.-B. et al., Resonant Raman spectroscopy of twisted multilayer graphene, Nat. Commun. 5, 5309 (2014) | full_text | confirmed |
| C-002 | Drapcho S. G. et al., Apparent breakdown of Raman selection rule at valley exciton resonances in monolayer MoS2, Phys. Rev. B 95, 165417 (2017) | abstract | confirmed |
| C-003 | Carozo V. et al., Resonance effects on the Raman spectra of graphene superlattices, Phys. Rev. B 88, 085401 (2013) | abstract | confirmed |
| C-004 | Zhang X. et al., Electric Field Tuning of Interlayer Coupling in Noncentrosymmetric 3R-MoS2 with an Electric Double Layer Interface, ACS Appl. Mater. Interfaces 12, 46900 (2020) | abstract | confirmed |
| C-005 | Song G. et al., Observation of Chirality Transfer in Twisted Few-Layer Graphene, ACS Nano 18, 17578 (2024) | abstract | confirmed |
| C-006 | Li T. et al., Quantum anomalous Hall effect from intertwined moiré bands, Nature 600, 641 (2021) | abstract | confirmed |
| C-007 | Tatsumi Y., Kaneko T., Saito R., Conservation law of angular momentum in helicity-dependent Raman and Rayleigh scattering, Phys. Rev. B 97, 195444 (2018) | abstract | confirmed |
| C-008 | Zhang H. et al., Observation of dichotomic field-tunable electronic structure in twisted monolayer-bilayer graphene, Nat. Commun. 15, 3737 (2024) | abstract | confirmed |
| C-009 | Loudon R., The Raman effect in crystals, Adv. Phys. 13, 423 (1964) | abstract | confirmed |
| C-010 | Serlin M. et al., Intrinsic quantized anomalous Hall effect in a moiré heterostructure, Science 367, 900 (2020) | abstract | confirmed |

## Appendix C: Limits of this review

- No supplement: preparation, angle determination, measurement settings and computation were not assessed.
- Plot values were read by eye from rendered figures.
- [38], [43], [50], [28], [27], [31], [39], [49] and Song et al. were read as abstracts only; most background references were not opened.
- "Citation verification: all" refers to the sources this review relies on, listed in Appendix B; it does not cover the paper's reference list.
- No person has checked this review.
