# Review of "Sub-cycle doublon-holon dynamics in one-dimensional Mott insulators revealed by two-color high-harmonic spectroscopy"

| | |
|---|---|
| Paper | arXiv:2609.11858v1 |
| Notices on the paper | none found on the arXiv abstract page (2026-12-22) |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports two-color high-harmonic measurements on the quasi-one-dimensional Mott insulator Ca0.4Sr0.6CuO2. The central observations hold: above-gap even harmonics beat four times per cycle, their optimum delay increases with order, and their delay envelopes peak earlier at higher order. The interpretation is less secure. The quoted model field (0.21 V/A) is not the one that reproduces the plotted theory (0.48 V/A). The skewness trend offered as a sign of late-pulse suppression is accounted for by the finite delay window. No measurement isolates dephasing. The chirp of 0.19 fs/eV is recovered from the first modulation maximum but depends on how the figure data are read (up to 0.33).

**In plain language.** The researchers shone strong infrared pulses on a copper-oxide crystal and watched the ultraviolet and visible light it gave off, timing it very finely. They clearly see that different colors respond at slightly different times. Their explanation that the excited charges lose step because they bump into other charges may be right, but the experiment does not yet show it, and some inputs stated in the paper do not match its calculations.

## 2. What the paper establishes

- H6-H12 intensity beats at a quarter of the 3.5 um period, and H4 does so much less (B-01, B-03).
- The optimum two-color delay increases with harmonic order, a positive modulation chirp (B-04). Two presentations of the data agree on this, which is a useful internal check. The quoted 0.19 fs/eV is recovered at the first modulation maximum (B-05).
- Yields scale far below the perturbative order (A-04).
- The delay envelopes move monotonically earlier with order, by about 25 fs from H4 to H12 (E-01), and the plotted skewness values are reproducible from the curves (E-02).
- The semiclassical equations are written out well enough to re-run; they give maximum separation rising with order (C-05), and only the positive-slope branch is seen (D-02).

## 3. Main problems

### 3.1 Critical

#### I-1: Dephasing is inferred, not demonstrated (E-04, E-05, E-06, E-03, F-01)

No dephasing rate or carrier density is measured, and no intensity or pre-pump dependence of the delay shift is shown. The traces are individually normalized, so late suppression and early enhancement look alike. The skewness trend (0.0045 to 0.26) disappears when each curve is analyzed in a window symmetric about its fitted center (-0.01 to 0.01), and a symmetric Gaussian plus constant sampled on the 0-200 fs window gives -0.01 to 0.28, close to the reported values (E-03). The "0.5 lattice site" length is the calculated spacing in excursion between neighboring orders, not a measured decay length. Longer excursions at higher order are a property of the model, which has no scattering. Offset between scans, reabsorption, and melting of the Mott state are not excluded. An intensity or pre-pump series, with unnormalized traces and longer scans, would settle it. The narrower statement that stands is the order-dependent timing shift.

### 3.2 Major

#### I-2: Model inputs and the theory-experiment agreement (C-01, C-04)

E0 = 6.3 with t_h = 0.3 eV and a = 3.9 A is 0.48 V/A. That field reproduces the plotted separations and delays (0.204 fs/eV); 0.21 V/A gives 0.36 fs/eV and an assumed internal field of 0.13 V/A gives 0.6. The close agreement of 0.206 with 0.19 is therefore not obtained at the stated conditions. Sign and order of magnitude agree. The field statement needs correcting and the comparison needs redoing across the internal-field range, with uncertainties on the data.

#### I-3: Modulation chirp is not emission chirp, and recombination dominance is untested (B-06, D-01)

In the paper's own model the recombination-time slope is about 0.61 fs/eV while the optimum-delay slope is 0.20. The measurement constrains emission times only through that model. The data are consistent with doublon-holon recombination, the channel theory expects, but no competing channel is calculated or tested.

## 4. Minor and cosmetic points

- A-01: cited material studies concern the parent or another compound; [86] formula printed as CuO2 where the record says CuO3.
- A-02: the Fig. S4 analysis does not locate a gap; SrCuO2 optics report lower gap values.
- A-03: even harmonics in Fig. S1 are far stronger than a simple estimate for a 1/173 field ratio; show their scaling with second-harmonic intensity.
- B-02: no odd-harmonic delay traces.
- B-05: no fit or uncertainty for the chirp; first-maximum positions give 0.18-0.23 fs/eV, whole-trace fits of the Fig. 2 images 0.25-0.33. The sign is unaffected.
- C-02: U = 2.1 eV in the caption, 3.0 eV in the supplement.
- C-03: 77.5 fs is the field half width.
- C-06: Bloch oscillation depends on a field likely larger than the internal one.
- C-07: order 12 is unreachable at 0.0525 V/A.
- F-02, F-03: hedged prospects that depend on the points above.
- The two delay axes (Figs. 2 and 4a) give periods differing by about 7%.

## 6. References

Murakami et al. 2021 supports the model, not the stated inputs. The material references support weak interchain coupling in the parent compound only. The dephasing references show the mechanism in band materials, where it was tested by controlling carrier density or disorder. Dudovich 2006 and Vampa 2015 support the two-color method (abstracts read); the correction to Vampa 2015 concerns a delay-axis legend and delay accuracy, not its conclusions.

## 7. Methods

The two-color measurement produces clear beating and a one-color control for even orders. Gaps: delay calibration and fits, window truncation in the envelope analysis, no carrier-density control, inconsistent model inputs, little sample characterization, and no uncertainties or data statement.

## 8. What would settle the open questions

1. (Critical) Delay-envelope shift against fundamental intensity or pre-pump, unnormalized, with scans covering both wings, all orders in one acquisition.
2. Delay traces I_q(tau) with fits and uncertainties.
3. Model at the internal field with a field sweep, and code.
4. A retrieval from optimum phase to emission time, and an intraband comparison.
5. Even-harmonic yield against second-harmonic intensity.
6. Sample composition and polarized optical data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-06: emission chirp is measured | established in part |
| B-04: positive chirp above the gap | established |
| D-01: recombination dominates | established in part |
| C-04: theory agrees with experiment | established in part |
| E-04: order-dependent dephasing shown | not established |
| E-05: excursion distance explains it | established in part |
| F-01: coherent dynamics and dephasing revealed | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | material structure and dimensionality | 1 | Partially Supported | Minor | Medium |
| A-02 | charge-transfer gap | 1 | Unsupported | Minor | Medium |
| A-03 | second harmonic is a weak probe | 1 | Partially Supported | Minor | Low |
| A-04 | non-perturbative driving | 1 | Supported | none | High |
| B-01 | quarter-cycle modulation | 1 | Supported | none | High |
| B-02 | odd harmonics unaffected | 1 | Unsupported | Minor | High |
| B-03 | no clear H4 modulation | 1 | Supported | none | Medium |
| B-04 | positive chirp above the gap | 2 | Supported | none | Medium |
| B-05 | chirp value 0.19 fs/eV | 2 | Partially Supported | Minor | Medium |
| B-06 | emission chirp is measured | 2 | Partially Supported | Major | Medium |
| C-01 | model field matches experiment | 1 | Contradicted | Major | High |
| C-02 | stated on-site repulsion | 1 | Contradicted | Minor | High |
| C-03 | stated pulse duration | 1 | Partially Supported | Minor | High |
| C-04 | theory agrees with experiment | 2 | Partially Supported | Major | Medium |
| C-05 | order grows with separation | 1 | Supported | none | High |
| C-06 | Bloch oscillations at experimental field | 2 | Partially Supported | Minor | Medium |
| C-07 | weak-field trajectories at 0.0525 V/Å | 1 | Contradicted | Minor | High |
| D-01 | recombination dominates | 2 | Partially Supported | Major | Medium |
| D-02 | only short trajectories observed | 1 | Supported | none | Medium |
| E-01 | shift to earlier delay with order | 2 | Supported | none | Medium |
| E-02 | skewness values | 1 | Supported | none | High |
| E-03 | skew shows concentration toward early times | 2 | Unsupported | Major | High |
| E-04 | order-dependent dephasing shown | 2 | Unsupported | Critical | Medium |
| E-05 | excursion distance explains dephasing | 2 | Partially Supported | Major | Medium |
| E-06 | dephasing length of 0.5 sites | 2 | Unsupported | Major | High |
| F-01 | coherent dynamics and dephasing revealed | 2 | Partially Supported | Major | Medium |
| F-02 | implication for Floquet engineering | 2 | Partially Supported | Minor | Medium |
| F-03 | chirp as a probe | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Y. Murakami, S. Takayoshi, A. Koga, P. Werner, High-harmonic generation in one-dimensional Mott insulators, Phys. Rev. B 103, 035110 (2021) | full_text | corrected |
| C-002 | G. Vampa et al., Generation of high harmonics from silicon, arXiv (2016) | full_text | confirmed |
| C-003 | Z. V. Popovic et al., Optical studies of gap, hopping energies and the Anderson-Hubbard parameter in SrCuO2, Phys. Rev. B 63, 165105 (2001) | full_text | confirmed |
| C-004 | I. A. Zaliznyak et al., Anisotropic Spin Freezing in the S=1/2 Zigzag Chain Compound SrCuO2, Phys. Rev. Lett. 83, 5370 (1999) | abstract | confirmed |
| C-005 | I. A. Zaliznyak et al., Spinons in the Strongly Correlated Copper Oxide Chains in SrCuO2, Phys. Rev. Lett. 93, 087202 (2004) | abstract | confirmed |
| C-006 | F. Hammerath et al., Spin gap in the single spin-1/2 chain cuprate Sr1.9Ca0.1CuO3, Phys. Rev. B 89, 184410 (2014) | abstract | confirmed |
| C-007 | Y. Murakami et al., Many-Body Effects on High-Harmonic Generation in Hubbard Ladders, Phys. Rev. Lett. 134, 096504 (2025) | full_text | confirmed |
| C-008 | G. G. Brown et al., Real-space perspective on dephasing in solid-state high harmonic generation, Phys. Rev. Res. 6, 043005 (2024) | full_text | confirmed |
| C-009 | C. Heide et al., Probing electron-hole coherence in strongly driven 2D materials using high-harmonic generation, Optica 9, 512 (2022) | abstract | confirmed |
| C-010 | Z. Wang et al., The roles of photo-carrier doping and driving wavelength in high harmonic generation from a semiconductor, Nat. Commun. 8, 1686 (2017) | abstract | confirmed |
| C-011 | D. N. Purschke et al., Giant Enhancement of Attosecond Tunnel Ionization Competes with Disorder-Driven Decoherence in Silicon, arXiv (2025) | abstract | confirmed |
| C-012 | T. T. Luu and H. J. Worner, Observing broken inversion symmetry in solids using two-color high-order harmonic spectroscopy, Phys. Rev. A 98, 041802 (2018) | abstract | confirmed |
| C-013 | N. Dudovich et al., Measuring and controlling the birth of attosecond XUV pulses, Nature Phys. 2, 781 (2006) | abstract | confirmed |
| C-014 | G. Vampa et al., Linking high harmonics from gases and solids, Nature 522, 462 (2015) | abstract | confirmed |
| C-015 | R. Ikeda et al., High-harmonic generation during ultrafast melting of a Mott insulating state, arXiv (2025) | full_text | confirmed |

## Appendix C: Limits of this review

No raw data or code were available. Chirp and envelope re-analyses use rendered figure data (raster images for Fig. 2, vector curves for Figs. 4a and S3). The model recalculation is an independent implementation, not the authors' code; the internal-field value assumes a refractive index of about 2.2 that was not verified. Dudovich 2006 and Vampa 2015 were read in abstract only. Several references were read only in part or by abstract. Background references were not individually checked. The second-harmonic strength estimate (A-03) is low confidence.
