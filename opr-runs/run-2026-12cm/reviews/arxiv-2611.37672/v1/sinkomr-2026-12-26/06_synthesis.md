# Review of "Tracking exciton diffusion across distance and time in rubrene microcrystals"

| | |
|---|---|
| Paper | arXiv:2611.37672v1 |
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

The paper images photoluminescence (PL) spreading in zone-sectored rubrene crystals. It reports fast, isotropic early diffusion (about 0.25 cm^2/s), anisotropic late diffusion, a 650 nm band as the fingerprint of geminate triplet-pair recombination, and quantum beats without a magnetic field. The images do show late-time spreading that is much stronger along the a axis, and a clear contrast between the two sector types. The quantitative and interpretive claims are weaker. The plotted diffusion fits include an offset that the stated equation does not have, several quoted numbers disagree with the paper's own figures, and neither the 650 nm assignment nor the beats are tested against ordinary explanations.

**In plain language.** Light from a laser spot in a crystal spreads out over time, and it spreads further in one crystal direction than the other; that part is well shown. The exact speeds are less certain than the paper states. The claims that a particular red glow identifies a paired excited state, and that quantum oscillations are seen, are not yet demonstrated.

## 2. What the paper establishes

- A decoupled excitation-detection scheme that images PL spreading from nanoseconds to microseconds (A-01).
- Late-time spreading is much further along a than along c, in both sector types (B-01).
- Sectors with a dominant 650 nm band differ from sectors dominated by 564/600 nm (B-03); the latter show no early exponential decay (D-01).
- Late-time decays diverge between a and c, and follow curves of the triplet-fusion form (B-04).
- In narrower form: an early near-exponential decay of a few ns in the bright sectors (B-02); much larger early broadening there than in dark sectors (D-03, E-02); late diffusion of order 1e-3 to 1e-2 cm^2/s along a (C-03) and about one order of magnitude anisotropy (C-04).

## 3. Main problems

### 3.1 Critical

#### I-1: The 650 nm band is not shown to be triplet-pair emission (E-01, E-05)

The evidence is that bright sectors have a dominant 650 nm band and a ns-scale exponential decay. No kinetics of the 650 nm light alone and no magnetic-field test are reported here. Other work attributes a dominant 650 nm band to disorder that traps and fuses triplets (C-008, abstract), and finds triplet-pair-like emission only at defect-like sites (C-009, abstract). Crystals without the band show a 4 ns decay (C-005). The authors' earlier preprint reports the exponential decay for >600 nm light in both sector types and offers the assignment tentatively (C-001).

#### I-2: Quantum beats without a field, and the role of diffusion, are not demonstrated (F-01, F-04)

One decay, described as occasional, is shown with no noise level, repeat or control trace. The 0.63 GHz bar in the Fourier transform has neighbours of 0.57-0.7 of its height. A cited experiment saw no beats without a field (C-005). No on-spot trace or offset dependence supports the statement that diffusion preserves coherence.

### 3.2 Major

#### I-3: The curve labelled 3.5 ns in Fig. 2a decays faster than that (B-02)

The curve drawn and labelled 3.5 ns falls from 0.69 at 1 ns to 0.14 at 5 ns: tau = 4 ns / ln(0.687/0.144) = 2.56 ns; a second reading gave 2.4 ns. The a-axis points are not one exponential: fits give about 2 to 3 ns for windows up to 9 ns with the long-lived plateau removed, and up to 3.7 ns for a late window without removing it. No window or background is stated. Fig. 4a, a different decay, is consistent with a longer time.

![Digitized curve against the labelled time constant](figures/fig2a_decay.png)

*Dots are values digitized from the curve drawn in Fig. 2a of Naeimi et al., arXiv:2611.37672v1 (not the measured points). They follow 2.56 ns (dashed), not the labelled 3.5 ns (solid red). Redrawn; the original image is not reproduced.*

#### I-4: Diffusion coefficients depend on an unstated offset in the fits (C-03, C-04)

Eq. (2) is L = sqrt(2Dt), but the plotted curves are L0 + sqrt(2Dt). Adding variances, sigma^2 = sigma0^2 + 2Dt, changes the bright-zone values from 3.5e-3 to about 5.6e-3 (a) and from 1.2e-4 to about 4.6e-4 (c), and the anisotropy from 29 to about 12. Because fusion PL goes as the square of the triplet density (C-003), the PL width is also not the triplet width; in the dilute Gaussian case this alone is a factor of two (reviewer's derivation). "Orders of magnitude" should read about one order.

#### I-5: Early fast isotropic diffusion is not separated from other causes (E-02)

The width grows to 0.6-0.7 um by about 6 ns and then stalls. No pulse energy is given. Annihilation can flatten profiles and raise the apparent D (C-010), and a changing mix of narrow short-lived and broad long-lived emission would also widen the second moment.

#### I-6: The random-walk reading of the dark-zone power laws is not established (D-02)

The second exponent is -1.0 to -1.35 as plotted and reaches -1.45 only with an unstated background subtraction. The authors earlier read a -1.5 slope as geminate fusion with three-dimensional diffusion (C-001), an explanation that needs no energetic disorder.

#### I-7: The cited simulations do not reproduce the observed beats (F-03)

They allow zero-field beats for very fast or very slow hopping, so beats without a field are not ruled out. The frequencies in those limits differ from 0.63 GHz, and near 100-200 ps they give no beats or decay within 1 ns (C-006).

## 4. Minor and cosmetic points

- C-02: the early D values are assigned to the wrong axes (Fig. 2b puts 3.3e-1 on a).
- C-07: sqrt(0.26 cm^2/s x 3.5 ns) = 302 nm, not 118 nm.
- D-04: the dark-zone c-axis value is about 0.7e-4, not 0.67e-3, as plotted.
- B-05: the bright-zone T0 gamma values (0.90 and 3.10 per us) do not reproduce the plotted points, which need about 1.4-2 and about 4 or more. The orderings between axes and between zones survive.
- D-05: late diffusion is comparable in the two zones, not identical: c-axis values differ by 5.6 as quoted and about 2-3 as plotted.
- E-03: Förster-like hopping of a triplet pair is a hypothesis; no rate estimate or test is given.
- A-02: no data repository is identified. A-03: excitation width, window and background are not given.
- C-01: widths at 10 ns are 0.70 and 0.61 um; "~0.5 um" fits only the increase.
- B-06, B-07: the explanation of unequal T0 gamma and the region robustness check are not shown.
- C-05, C-06: literature agreement rests on sources not read in full; 250 ps was not found in the one hopping-time source read.
- D-03: dark-zone early broadening is small but not zero. D-06: earlier T0 gamma values agree in ordering only.
- E-04: the thermal-expansion explanation has no estimate. F-02: 0.48 GHz is one of several zero-field frequencies.
- Wording: the diffusion equation on p. 3 has D on the wrong side; "D~ ... along both a- and c-axis)" has a stray parenthesis; Fig. 1f is cited as 1e in the text.

## 6. References

[10] supports the sector contrast but not the exact T0 gamma values, and reports an exponential decay in both sector types. [40] supports the ns lifetime and reports no zero-field beats. [42] does not support agreement with the observed beats. [32] supports 3 ps and 2.6 us but not 250 ps. [21] supports the introduction's use and is an untested alternative for the 650 nm band. [22] reports no triplet-pair emission in pristine crystals, which the paper does not mention. [5], [17] and [31] could not be judged from abstracts.

## 7. Methods

Imaging with a second-moment width is a sound, profile-free way to show anisotropy, and the two sector types give a useful internal comparison. Gaps: fluence, response functions, excitation width, background, fit windows, number of crystals and a repository are all missing; the fit law differs from the stated one; beat extraction has no noise estimate or control.

## 8. What would settle the open questions

1. Spectrally resolved kinetics of the 650 nm light alone, with field on and off (I-1; smallest set for the Critical findings, with item 2).
2. Repeated beat traces with counting-noise band, control spot, on- and off-spot, field on and off (I-2).
3. Fluence series of the early width with the instrument response (I-5).
4. Variance-additive fits to unsmoothed widths and a diffusion-annihilation model (I-4, D-05).
5. Deposit raw data and fit windows (I-3, I-6, B-05).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: Late-time anisotropy | established |
| B-02: The 3.5 ns decay time | established in part |
| C-03: Late-time D along a | established in part |
| C-04: Size of the anisotropy | established in part |
| E-01: 650 nm band and geminate recombination | not established |
| E-02: Fast isotropic early mobility | established in part |
| E-05: 650 nm as a fingerprint | not established |
| F-01: Zero-field quantum beats | not established |
| F-04: Diffusion preserving coherence | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Decoupled TCSPC imaging | 1 | Supported | none | High |
| A-02 | Raw-data availability | 1 | Cannot Evaluate | Minor | High |
| A-03 | Second-moment width | 1 | Partially Supported | Minor | High |
| B-01 | Late-time anisotropy | 1 | Supported | none | High |
| B-02 | The 3.5 ns decay time | 1 | Partially Supported | Major | Medium |
| B-03 | Spectral sectoring | 1 | Supported | none | High |
| B-04 | Late-time kinetics | 1 | Supported | none | High |
| B-05 | T0 gamma in the bright zone | 2 | Contradicted | Minor | Medium |
| B-06 | Why T0 gamma differs | 2 | Unsupported | Minor | Medium |
| B-07 | Robustness to region choice | 1 | Unsupported | Minor | High |
| C-01 | Width at 10 ns | 1 | Partially Supported | Minor | High |
| C-02 | Early-time D values and axes | 2 | Contradicted | Minor | High |
| C-03 | Late-time D along a | 2 | Partially Supported | Major | High |
| C-04 | Size of the anisotropy | 2 | Partially Supported | Major | High |
| C-05 | Agreement with literature D | 1 | Partially Supported | Minor | Low |
| C-06 | Hopping times used | 1 | Cannot Evaluate | Minor | Medium |
| C-07 | Triplet-pair diffusion length | 1 | Contradicted | Minor | High |
| D-01 | No early exponential in dark zones | 1 | Supported | none | Medium |
| D-02 | Power laws as a random-walk signature | 3 | Unsupported | Major | Medium |
| D-03 | Early spreading in dark zones | 2 | Partially Supported | Minor | High |
| D-04 | Dark-zone c-axis D | 1 | Contradicted | Minor | High |
| D-05 | Same late diffusion in both zones | 2 | Partially Supported | Minor | High |
| D-06 | Comparison with earlier T0 gamma | 1 | Partially Supported | Minor | High |
| E-01 | 650 nm band and geminate recombination | 3 | Unsupported | Critical | Medium |
| E-02 | Fast isotropic early mobility | 3 | Partially Supported | Major | Medium |
| E-03 | Förster-like hopping of the pair | 3 | Unsupported | Minor | Medium |
| E-04 | Thermal-expansion explanation | 2 | Unsupported | Minor | Medium |
| E-05 | 650 nm as a fingerprint | 3 | Unsupported | Critical | Medium |
| F-01 | Zero-field quantum beats | 3 | Unsupported | Critical | Medium |
| F-02 | Predicted beat frequencies | 1 | Partially Supported | Minor | High |
| F-03 | Support from simulations | 2 | Partially Supported | Major | Medium |
| F-04 | Diffusion preserving coherence | 3 | Unsupported | Critical | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Naeimi et al., Zone-sectored organic crystals with spatially resolved exciton dynamics, Advanced Optical Materials 14 (2025/2026) | full_text | confirmed |
| C-002 | Irkhin and Biaggio, Direct imaging of anisotropic exciton diffusion and triplet diffusion length in rubrene single crystals, Phys. Rev. Lett. 107, 017402 (2011) | abstract | confirmed |
| C-003 | Ryasnyanskiy and Biaggio, Triplet exciton dynamics in rubrene single crystals, Phys. Rev. B 84, 193203 (2011) | abstract | confirmed |
| C-004 | Wolf and Biaggio, Geminate exciton fusion fluorescence as a probe of triplet exciton transport after singlet fission, Phys. Rev. B 103, L201201 (2021) | full_text | confirmed |
| C-005 | Wolf et al., Quantum beats of a multiexciton state in rubrene single crystals, Appl. Phys. Lett. 112, 083301 (2018) | full_text | confirmed |
| C-006 | Curran et al., Transport-induced decoherence of the entangled triplet exciton pair, Phys. Rev. B 112 (2025) | full_text | confirmed |
| C-007 | Curran et al., Persistence of spin coherence in a crystalline environment, Phys. Rev. Lett. 133, 056901 (2024) | full_text | confirmed |
| C-008 | Chen et al., The origin of a 650 nm photoluminescence band in rubrene, Advanced Materials 23, 5370 (2011) | abstract | confirmed |
| C-009 | Bossanyi et al., Singlet fission is incoherent in pristine orthorhombic single crystals of rubrene: no evidence of triplet-pair emission, Faraday Discussions 250, 162 (2024) | abstract | confirmed |
| C-010 | Kulig et al., Exciton diffusion and halo effects in monolayer semiconductors, Phys. Rev. Lett. 120, 207401 (2018) | full_text | confirmed |
| C-011 | Zhu and Huang, Exciton transport in singlet fission materials: a new hare and tortoise story, J. Phys. Chem. Lett. 9, 6502 (2018) | abstract | unverified |
| C-012 | Zhu et al., Two birds with one stone: tailoring singlet fission for both triplet yield and exciton diffusion length, Advanced Materials 28, 7539 (2016) | abstract | unverified |
| C-013 | Biaggio, What rubrene taught us: from optical absorption and emission to exciton dynamics in a model organic semiconductor, J. Mater. Chem. C 14, 17106 (2026) | abstract | unverified |

## Appendix C: Limits of this review

- Numbers marked as digitized or refitted come from the plotted, smoothed and binned points in the figure images, not from raw data. They carry perhaps 10-20 % uncertainty, more for small c-axis widths and for late-time decay constants. Those behind the main findings were read a second time, independently, in verification.
- Sources read only as abstracts: C-002, C-003, C-008, C-009, C-011, C-012, C-013. Publisher or repository pages for some were refused or blocked.
- Findings resting on arXiv preprints rather than published versions: C-001, C-004, C-005, C-006, C-007, C-010.
- C-010 concerns a different material and is used only for the general effect of annihilation.
- No raw data or repository was available. Fig. 4 was judged by eye, not refitted.
