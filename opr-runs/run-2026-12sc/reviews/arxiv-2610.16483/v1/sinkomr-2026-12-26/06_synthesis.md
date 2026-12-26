# Review of "Molecule-intercalated van der Waals Josephson junctions uncover complex multiband superconductivity"

| | |
|---|---|
| Paper | arXiv:2610.16483v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper builds NbSe2/TaS2 van der Waals Josephson junctions in which molecules are intercalated into one or both crystals, and reports a difference between the two switching-current directions (a Josephson diode effect), also at zero applied field. The junctions work, the intercalated TaS2 has an enhanced transition temperature and exceeds the Pauli limit, and the zero-field diode is clearly resolved, including with the magnet removed. What is not shown is that intercalation or the hybrid electrode produces an unconventional state. A single reversed junction, with a very different critical current, cannot locate the origin, trapped flux and interface effects are not excluded, and the authors' own cited preprint reports a zero-field diode in junctions without any intercalation. Separately, the upper points of the critical-field comparison (Fig. 2b) lie beyond what the 9 T data shown can give. No finding is rated Critical.

**In plain language.** The researchers made tiny superconducting contacts and found that current flows without resistance slightly more easily in one direction than the other, even with no magnet on. That observation looks real. The explanation they favour, an unusual kind of superconductivity tuned by the inserted molecules, is possible but not demonstrated.

## 2. What the paper establishes

- Intercalation expands TaS2 to about 1.1 nm layer spacing (A-01, A-02), and the interfacial oxide predates intercalation (A-04).
- The intercalated electrode behaves as decoupled, Ising-like layers: higher Tc and in-plane critical field above the Pauli limit near Tc (B-01, B-02).
- The junctions carry a field-modulated supercurrent up to 2.8 K (B-04, B-05, B-06), a working platform (F-04).
- A zero-applied-field diode effect of a few per cent in the main device, resolved by switching statistics at three temperatures with the magnet removed, and seen at under 1 % in two other junctions (C-01, D-02, D-03, D-05); currents are suppressed and the diode reverses at higher field (C-03).
- The reversed junction shows no difference, a good null for the measurement chain (E-01); after NbSe2 intercalation the same junction shows one (E-04).
- A time-reversal-breaking multiband state is compatible with the data and theory permits the effect (F-02).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The diode is not tied to the intercalation-modified electrode or its internal phase (E-02, E-05, E-08, F-01, F-06)

The diode is seen in three junctions of the original order (Fig. 3, ED Fig. 4), but the argument rests on a single reversed junction, whose critical current is about five times that of the main device, and then one junction before and after a second intercalation that also changes its critical current twenty-fold and can act on both crystals (Methods). No phase, gap or band is measured. The preprint cited as ref. [6], by overlapping authors, reports a zero-field diode (η ≈ 3 %) in junctions with unintercalated 2H-TaS2 below NbSe2, and a smaller one after TMA intercalation of the same devices [C-001]. The paper cites it for deviations from s-wave behaviour in thin TaS2 and for the s+is′ framework, and does not mention either result. Ref. [9] reports reciprocal lateral transport and no evidence of unconventional pairing in intercalated TaS2 superlattices [C-002]; that is a different geometry. What stands: intercalation changes the diode response of a junction, and a multiband time-reversal-breaking state is one possible source. Resolution: pristine-TaS2 baseline junctions, several junctions per configuration, and a current-phase-relation measurement.

#### I-2: Intrinsic time-reversal breaking is not yet isolated (D-04)

Removing the magnet (Fig. 3f) is a strong step against remanence. No shielding or field compensation is described; at an ambient 50 µT one flux quantum fits in about 40 µm², so a trapped perpendicular vortex is possible. The text reports repeated thermal cycles with both cooling protocols, but the one comparison shown (Fig. 3e) does not state the field direction and uses one polarity. Moments in the Ta-oxide interface layer (Fig. 1h, ED Fig. 2d) are not tested. Resolution: compensated cooldowns with small perpendicular fields of both signs, and histograms after each.

#### I-3: The comparison with monolayer critical fields rests on points beyond the measured range shown (B-03)

Fig. 2a stops at 9 T. With HP ≈ 1.86 Tc and any Tc from 2.65 to 3.35 K, 9 T is at most 1.8 HP. Fig. 2b shows TMA-TaS2 points at about 1.9, 2.8 and 3.9 HP (roughly 11, 17 and 23 T). No higher-field data are shown or described. The dashed curve follows 11.8 (1 − (T/Tc)²); a square-root law, as used by Yang et al. and in ref. [9], applied to the 9 T point gives about 5.5 HP at zero temperature [C-003, C-002], a criterion-sensitive estimate. The Pauli-limit violation itself stands (B-02). Resolution: the data and fields behind each point.

![Fig. 2a and 2b of the paper](figures/fig2ab.png)

*Compare the 9 T maximum in panel a with the red points above 1.8 in panel b. From Fig. 2 of Margineda et al., arXiv:2610.16483v1; cropped and resized.*

## 4. Minor and cosmetic points

- Methods formula sin(nφ(x) + φ0) gives no diode effect at all; presumably sin(n(φ(x) + φ0)) was used (C-06).
- Switching maxima are at −0.6 and +1.2 mT (Fig. 3a), not near B⋆ ≈ 2 mT, and the branches are linear only within about ±1 mT (C-02).
- The even-in-field component cannot be separated from a +0.5 mT offset using Fig. 3b alone (C-05).
- Only one field-cooling comparison, two traces, is shown (D-01).
- B⋆ is compared with bulk, differently oriented lower critical fields, with no numbers (C-04).
- W ≃ 6 µm uses the total thickness and is compared with dimensions that are not given (B-08); no Pearl length is estimated (B-07).
- NbSe2 spacing after treatment is not quantified (A-03).
- Tc ≃ 0.9 K matches CVD-grown monolayer NbSe2 (1.0 K) but not the 3 K quoted for exfoliated monolayers (E-03).
- The current-path explanation (E-06) and the common framework for other materials (F-05) are untested.
- Not evaluable: the restriction to thin flakes in ref. [45] (E-07) and the spectroscopic interband scattering of ref. [47] (F-03).
- ED Fig. 4 caption labels the histograms "d,e" instead of g,h. A sentence on bottom contacts is printed twice in Methods.
- Ref. [39], by its title a muon study of NbFe2, appears unrelated to the sentence it supports (source not read) [C-012].
- The 1L-TaS2 points are attributed to ref. [33], whose preprint shows no monolayer in-plane data [C-003]; de la Barrera et al. is a likely source to cite [C-013].

## 6. References

[46] supports its use [C-004]. [6] supports the framework it is cited for, but its experimental results limit the paper's intercalation argument. [9], [20], [44], [12], [40] support in part (different geometry, material form or regime) [C-002, C-005, C-008, C-006, C-009]. [33] supports the bilayer comparison; the monolayer attribution could not be checked in the published version. [37], [38] support the inhomogeneous-field point on their abstracts [C-014, C-015]. Not readable: [45] beyond its abstract [C-007], [47] [C-011], [39] [C-012].

## 7. Methods

Switching statistics are done well (1000 sweeps, reversed order, temperature control, magnet removed). Gaps: no shielding or offset calibration; no pristine baseline and a single reversed junction; critical-field criterion, range and fit law missing; a model equation that cannot produce its figures; NbSe2 structure not quantified; data on request only and no code.

## 8. What would settle the open questions

The first two would resolve most of the Major findings.

1. Several junctions each with pristine and intercalated TaS2, both stacking orders, same flakes where possible (I-1).
2. Compensated or shielded cooldowns with small out-of-plane fields of both signs (I-2).
3. The high-field data, Tc criterion and HP formula behind Fig. 2b (I-3).
4. A current-phase-relation (SQUID) measurement.
5. Corrected model equation, parameters and code.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: monolayer-like Ising superconductivity | established |
| B-05: coherent Josephson transport to 2.8 K | established |
| C-01: zero-field diode effect | established |
| E-01: no diode in the reversed junction | established (one junction) |
| E-04: diode appears after NbSe2 intercalation | established (one junction) |
| E-05: intercalation tunes internal phase structure | established in part |
| F-01: hybrid electrode hosts unconventional superconductivity | established in part |
| F-02: consistent with TRS-breaking multiband state | established (as compatibility) |
| F-04: platform for phase-sensitive study | established |
| F-06: junctions uncover complex multiband superconductivity | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | molecular intercalation is selectively confined to the TaS2 crystal | 1 | Supported | none | Medium |
| A-02 | highly ordered stacking with an increased interlayer periodicity of dint ≃… | 1 | Supported | none | High |
| A-03 | STEM and energy-dispersive X-ray spectroscopy further confirm selective… | 1 | Partially Supported | Minor | Medium |
| A-04 | The presence of the oxide in the unintercalated heterostructure indicates… | 1 | Supported | none | Medium |
| B-01 | Selective intercalation of the TaS2 electrode induces monolayer-like Ising… | 2 | Supported | none | Medium |
| B-02 | The critical fields substantially exceed the Pauli limit | 2 | Supported | none | High |
| B-03 | and approach those reported in the monolayer limit (Fig. 2b). | 2 | Unsupported | Major | Medium |
| B-04 | The current-voltage characteristics exhibit hysteretic switching between the… | 1 | Supported | none | Medium |
| B-05 | The switching current remains finite up to T≃ 2.8 K, well above the… | 2 | Supported | none | High |
| B-06 | The asymmetric lobes are consistent with a nonuniform phase distribution… | 1 | Supported | none | Medium |
| B-07 | because the micrometre-scale lateral dimensions exceed the Pearl length,… | 1 | Unsupported | Minor | Medium |
| B-08 | we estimate an effective junction width W = Φ0 /(B0 d) ≃ 6µm, … in good… | 1 | Unsupported | Minor | Medium |
| C-01 | the diode response remains finite at zero applied magnetic field | 2 | Supported | none | High |
| C-02 | the switching currents reach maxima near B = B ⋆ , with B ⋆ ≃ 2 mT, and… | 1 | Contradicted | Minor | High |
| C-03 | above B ⋆ , both switching currents are rapidly suppressed and the diode… | 1 | Supported | none | High |
| C-04 | The characteristic field B ⋆ , of the same order as the thermodynamic lower… | 1 | Unsupported | Minor | Medium |
| C-05 | In contrast, a finite even-in-B component emerges at low fields and remains… | 2 | Partially Supported | Minor | Medium |
| C-06 | The observed polarity reversal is reproduced only when both a non-sinusoidal… | 2 | Partially Supported | Minor | High |
| D-01 | neither the magnitude nor the sign of the diode effect changes appreciably,… | 2 | Partially Supported | Minor | Medium |
| D-02 | The distributions reveal a robust zero-field Josephson diode effect over the… | 2 | Supported | none | High |
| D-03 | Similar behaviour is observed across multiple devices (Extended Data Fig. 4) | 2 | Supported | none | Medium |
| D-04 | indicating that the zero-field Josephson diode arises from an intrinsic… | 3 | Partially Supported | Major | Medium |
| D-05 | No measurable variation of the nonreciprocal response was observed upon… | 1 | Supported | none | Medium |
| E-01 | Unlike the original configuration, the reversed junction shows no detectable… | 2 | Supported | none | Medium |
| E-02 | This comparison indicates that the anomalous phase originates within the… | 3 | Unsupported | Major | Medium |
| E-03 | its transition temperature decreases to Tc ≃ 0.9 K (Fig. 4c), as reported… | 1 | Partially Supported | Minor | Medium |
| E-04 | Crucially, the emergence of the zero-field diode response after NbSe2… | 2 | Supported | none | Medium |
| E-05 | molecular intercalation acts as a tuning knob for its internal phase structure. | 3 | Partially Supported | Major | Medium |
| E-06 | The diode response is therefore predominantly sensitive to the… | 2 | Unsupported | Minor | Low |
| E-07 | This interpretation is consistent with the field-free diode response… | 1 | Cannot Evaluate | Minor | Low |
| E-08 | This electrode-selective behavior disfavors a purely interfacial origin and… | 3 | Partially Supported | Major | Medium |
| F-01 | These findings indicate that the hybrid superconducting electrode hosts… | 3 | Partially Supported | Major | Medium |
| F-02 | This behavior is consistent with a time-reversal-symmetry-breaking multiband… | 3 | Supported | none | Medium |
| F-03 | interband scattering exceeding the superconducting gap scales has been… | 2 | Cannot Evaluate | Minor | Low |
| F-04 | Our results establish hybrid molecular Josephson junctions as a… | 2 | Supported | none | Medium |
| F-05 | The complex multiband scenario identified here provides a common framework… | 3 | Unsupported | Minor | Medium |
| F-06 | Molecule-intercalated van der Waals Josephson junctions uncover complex… | 3 | Partially Supported | Major | Medium |
| F-07 | intercalated compounds have rarely been integrated into phase-sensitive… | 1 | Supported | none | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Margineda et al., Signatures of time-reversal-symmetry breaking in multiband 2H-TaS2 revealed by zero-field Josephson nonreciprocity, arXiv (2026) | full_text | confirmed |
| C-002 | Margineda et al., Degenerate Monolayer Ising Superconductors via Chiral-Achiral Molecule Intercalation, Adv. Funct. Mater. 36, e27724 (2026) | full_text | confirmed |
| C-003 | Yang et al., Enhanced superconductivity upon weakening of charge density wave transport in 2H-TaS2 in the two-dimensional limit, Phys. Rev. B 98, 035203 (2018) | full_text | confirmed |
| C-004 | Yerin et al., Supercurrent rectification with time-reversal symmetry broken multiband superconductors, Phys. Rev. B 110, 054501 (2024) | full_text | confirmed |
| C-005 | Hou et al., Ubiquitous Superconducting Diode Effect in Superconductor Thin Films, Phys. Rev. Lett. 131, 027001 (2023) | full_text | confirmed |
| C-006 | Wan et al., Unconventional superconductivity in chiral molecule-TaS2 hybrid superlattices, Nature 632, 69 (2024) | full_text | confirmed |
| C-007 | Ma et al., Field-free Josephson diode effect in NbSe2 van der Waals junction, Commun. Phys. 8, 125 (2025) | abstract | confirmed |
| C-008 | Wang et al., High-quality monolayer superconductor NbSe2 grown by chemical vapour deposition, Nat. Commun. 8, 394 (2017) | full_text | confirmed |
| C-009 | Kvashnin et al., Coexistence of Superconductivity and Charge Density Waves in Tantalum Disulfide, Phys. Rev. Lett. 125, 186401 (2020) | full_text | confirmed |
| C-010 | Majumdar et al., Interplay of charge density wave and multiband superconductivity in layered quasi-two-dimensional materials: 2H-NbS2 and 2H-NbSe2, Phys. Rev. Mater. 4, 084005 (2020) | abstract | confirmed |
| C-011 | Simon et al., Two-band superconductivity in few-layer NbSe2 and TaS2, Phys. Rev. Lett. 137, 016001 (2026) | none | unverified |
| C-012 | Margineda et al., muSR study of stoichiometric NbFe2, Physica B 504, 121 (2017) | none | unverified |
| C-013 | de la Barrera et al., Tuning Ising superconductivity with layer and spin-orbit coupling in two-dimensional transition-metal dichalcogenides, Nat. Commun. 9, 1427 (2018) | abstract | confirmed |
| C-014 | Krasnov, Josephson junctions in a local inhomogeneous magnetic field, Phys. Rev. B 101, 144507 (2020) | abstract | confirmed |
| C-015 | Clem, Effect of nearby Pearl vortices upon the Ic versus B characteristics of planar Josephson junctions, Phys. Rev. B 84, 134502 (2011) | abstract | confirmed |

## Appendix C: Limits of this review

- Published versions of [9], [12], [20], [33], [40], [46] were not opened; arXiv copies were read.
- [45] read as abstract only (publisher returned HTTP 503); [47] not reached (APS refused; no arXiv copy found); [39] not reached; [37], [38], [2], C-013 abstracts only.
- Novelty (F-07) was not searched systematically.
- Values read from plots carry the stated reading uncertainties; no raw data were available.
- The geometry-based estimates (W, Λ) use assumed values and were not checked against a source.
