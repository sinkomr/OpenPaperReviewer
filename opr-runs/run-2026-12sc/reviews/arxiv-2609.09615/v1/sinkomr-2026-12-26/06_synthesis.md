# Review of "Eight-unit-cell electronic modulations in cuprates originating from local molecular orbitals"

| | |
|---|---|
| Paper | arXiv:2609.09615v1 |
| Notices on the paper | none found on the arXiv abstract page (2026-12-26) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper uses spectroscopic-imaging STM on Ca2CuO2Cl2 at p = 0.10, 0.05 and 0.03 and argues that roughly 8a0 electronic modulations come from how 4a0 molecular-orbital plaquettes and vacancies are arranged, so that the 8a0 pair-density wave is a subharmonic of them. The maps show plaquettes, chains, dark pits and local spacings near 8a0, and a simple model with these ingredients produces correlations on that scale. The evidence for an 8a0 *periodicity* is much weaker than the wording: a modest, unfitted feature on a steep Fourier background, selected linecuts, and a masking test without a control. No measurement isolates a pair-density wave, so the statement about the 8a0 PDW is not established.

**In plain language.** The microscope images show small square patches of charge with gaps between them, and in places the patches repeat about every eight atoms. That this is a real repeating pattern, and that it explains a special superconducting state proposed for cuprates, has not been shown.

## 2. What the paper establishes

- Atomically resolved conductance maps of one compound at three dopings show short chains and dense networks of roughly 4a0 plaquettes with internal stripes, sparser at lower doping (D-04), with a gap and a pseudogap at p = 0.10 (B-01).
- Along chosen lines, bright units repeat about every 8a0 in the p = 0.10 and p = 0.05 samples (B-03, B-06).
- The marked plaquette densities are consistent with about two holes each (D-06); a reviewer dot count agrees with the quoted densities.
- Stripe orientation and the local 1/8 orientation are moderately correlated at both dopings (D-08).
- The plaquette Monte Carlo model produces correlations on an 8-10a0 scale that random placement does not (F-01), reproduced here by an independent re-implementation.

## 3. Main problems

### 3.1 Critical

#### I-1: The PDW reinterpretation is not tested (G-04)

The abstract says the 8a0 PDW is a spatial subharmonic that emerges at high doping. The only superconducting data are one p = 0.10 sample, the pair-density proxies do not separate pairing from overall spectral modulation (I-4), and "subharmonic" rests on 1/8 being half of 1/4. The paper's p. 5 reply, that the PDW is a subset of the broader 8a0 modulation, rests on the same proxies. The 8a0 gap modulations of its refs. 15 and 16 were measured in Bi2Sr2CaCu2O8 near p = 0.17, in vortex halos or with a superconducting tip [C-006, C-005]. What does stand, that gap-feature maps share the conductance structure, says nothing further about a PDW. Resolution: a pairing-sensitive measurement on CCOC across several superconducting dopings.

### 3.2 Major

#### I-2: The 8a0 periodicity is weakly established (B-02, B-07, G-01)

In Fig. 1(g) the 10 mV cut has a visible maximum near 0.13 and a smaller one near 0.09 on a background that climbs steeply towards q = 0 (only a small bump at 150 mV); the "1/4" feature is split at 0.23 and 0.28. In the only Fourier transform shown for p = 0.05 (a field about 49a0 wide, Fig. 2f) the maximum is at 0.10-0.12, and the other direction also has one at 0.12, rising about as far above its neighbouring dip. No transform of the large p = 0.05 maps is shown. No peak is fitted and no width is given. An earlier preprint from the same group assigned the p = 0.10 low-q feature to about 7a0 [C-001]. What the data support is short-range structure on a scale of roughly 7-11a0. Resolution: peak-plus-background fits for every full field, against a randomised-arrangement null.

#### I-3: The evidence that dark pits generate the signal does not isolate them (D-01, D-02)

The masked squares in Fig. S2 are about 5-16a0 on a side and cover at least 13 % of the field, although the pits are described as about 4a0. At 10 mV the 1/8 region falls by about 18 %, more than other features, as the paper says. At 150 mV the whole background below q = 0.2 falls, the 1/4 feature drops by about 18 %, and the 1/8 maximum above its neighbouring dips hardly changes. There is no control with random masks, and the figure does not give the FT scaling needed to say what area loss alone would do. Geometry shows that a pit between two plaquettes gives an 8a0 spacing; it does not show that such places account for the Fourier weight.

![Fig. S2(a) with a 4a0 square for scale](figures/figS2a_mask_size.png)

*What to look at: the flat masked squares against the yellow 4a0 square. From Fig. S2(a) of Yao et al., arXiv:2609.09615v1, CC BY 4.0; cropped, enlarged, and a 4a0 square added (scale from the Bragg peak of the corresponding map, ±10 %).*

#### I-4: The gap-feature maps do not isolate a pairing modulation (C-02)

H = g(V_SC) - g(0) and D are computed from unnormalised dI/dV. Any factor that rescales a whole spectrum rescales H and D, and the paper says the whole spectrum is modulated. Resolution: normalised spectra, gap-energy maps or Josephson STM.

#### I-5: Energy independence may include a setpoint factor (B-04)

No tunneling setpoint is stated. With a fixed constant-current setpoint at each point, a tip-height variation over dark or dopant-poor regions reappears at every bias [C-004]. Resolution: state setpoints and show ratio maps.

#### I-6: Molecular-orbital origin and generality go beyond the data (D-07, G-02, G-03)

The orbital reading is taken from an unrefereed preprint [C-001] and called "established". The maps and model support arrangement of about-4a0 units; they do not distinguish dopant-pair orbitals from a disordered 4a0 charge order. New data cover one compound below p = 0.11; "in cuprates" is not tested here, although two-hole plaquettes have been reported in Bi-2201 [C-007].

#### I-7: A distinct real-space origin is plausible, not shown (G-05)

Similar spacings in an insulating sample suggest a route that needs no superconductivity. That does not exclude a pairing-driven PDW, in this material or others.

## 4. Minor and cosmetic points

- G-07: "All prior PDW experiments on cuprates were performed near optimal doping" is contradicted by the paper's refs. 14 (p ≈ 0.06) and 17 (to strongly overdoped) [C-002, C-003].
- B-05: the dark-pit pattern of the "another independent field of view" (Fig. S3) matches Fig. 6 of Ref. 20 [C-001]; say that it was shown before.
- Ref. 16 is described as scanning Josephson tunnelling (twice on p. 2); it reports single-electron gap spectroscopy with a superconducting tip and contrasts this with Josephson imaging [C-005].
- A-02: no uncertainty on p.
- C-01: the H and D peaks are not quantified.
- D-03: no statistic ties the filtered signal to the pits.
- D-05: pit sizes vary; give a histogram.
- E-01: the p = 0.03 "genesis" rests on one linecut with spacings of about 10 and 7a0, at 23 K.
- F-02: no p = 0.05 topograph is shown to compare with Fig. 4(a).
- G-06: the energy argument carries the setpoint caveat.
- Wording: "2/8a0 wavevector" (p. 1); the supplement title says "originated from".
- Uncited: Kohsaka et al. (2012) reported about-4a0 unidirectional clusters emerging with doping in the same material [C-011].

## 6. References

Refs. 14-17, 20, 23, 28 and 29 were read (preprint versions). Refs. 15, 17 and 28 support their use; ref. 16 supports the 8a0 gap modulation but not the Josephson method the paper gives for it. Ref. 20 supports the patterns and proposes, without establishing, the orbital picture. Ref. 14 contradicts the "near optimal doping" sentence. Ref. 29 is a model, cited beside experiments. All records checked match or were found. Other references were checked only as records.

## 7. Methods

Sound: atomic-resolution mapping at three dopings; a model whose energies are written out, with a parameter scan. Gaps: no setpoint; no peak fits or nulls in the Fourier analysis; masking without a control; regions chosen without spacing statistics; unnormalised pair-density proxies; no uncertainty on p; data only on request and no code.

## 8. What would settle the open questions

1. Pairing-sensitive or gap-energy maps on CCOC at more than one superconducting doping (resolves I-1, I-4). *Needed for the Critical finding.*
2. Peak fits on every full-field transform, with a randomised-plaquette null (I-2).
3. Random-mask control and pit-amplitude cross-correlation (I-3).
4. Setpoints and ratio maps (I-5).
5. Histograms of chain spacings and pit sizes at each doping.
6. Raw maps and code in a repository.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-02: FT peaks at 1/4 and 1/8 at p = 0.10 | established in part |
| B-07: Unidirectional 8a0 field at p = 0.05 | established in part |
| D-01: 8a0 originates from 4a0 dark pits | established in part |
| G-01: 8a0 in both regimes | established in part |
| G-02: Patterns generated by molecular orbitals in plaquettes | established in part |
| G-03: Molecular orbital as fundamental block of cuprates | established in part |
| G-04: 8a0 PDW is a subharmonic emerging at high doping | not established |
| G-05: Origin distinct from pairing-driven PDW | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Tc and doping of the SC sample | 1 | Supported | none | Medium |
| A-02 | Doping levels from EDX | 1 | Partially Supported | Minor | Medium |
| B-01 | Gap and pseudogap in the average spectrum | 1 | Supported | none | High |
| B-02 | FT peaks at 1/4 and 1/8 at p = 0.10 | 2 | Partially Supported | Major | Medium |
| B-03 | 8a0 oscillation along the p = 0.10 linecut | 1 | Supported | none | Medium |
| B-04 | Modulation over a wide energy range | 2 | Partially Supported | Major | Medium |
| B-05 | Second field of view at p = 0.10 | 1 | Partially Supported | Minor | Medium |
| B-06 | 8a0 in the insulating sample from the linecut | 2 | Supported | none | Medium |
| B-07 | Unidirectional 8a0 field at p = 0.05 | 2 | Partially Supported | Major | Medium |
| C-01 | Gap depth and sharpness maps show 8a0 | 2 | Partially Supported | Minor | Medium |
| C-02 | Intrinsic modulation of pairing amplitude | 3 | Unsupported | Major | Medium |
| D-01 | 8a0 originates from 4a0 dark pits | 2 | Partially Supported | Major | Medium |
| D-02 | Masking suppresses the 1/8 peak selectively | 2 | Partially Supported | Major | Medium |
| D-03 | Filtered component concentrates at dark pits | 2 | Unsupported | Minor | Medium |
| D-04 | Plaquette chains at p = 0.05 | 1 | Supported | none | Medium |
| D-05 | Voids remove whole plaquettes | 2 | Partially Supported | Minor | Medium |
| D-06 | Two holes per plaquette | 2 | Supported | none | Medium |
| D-07 | Orbitals from two holes on neighbouring dopants | 3 | Partially Supported | Major | Medium |
| D-08 | Stripe and 8a0 directions correlate | 2 | Supported | none | Medium |
| E-01 | p = 0.03: genesis of 8a0 | 2 | Partially Supported | Minor | Medium |
| F-01 | Simulated 1/8 peak | 2 | Supported | none | Medium |
| F-02 | Simulated potential resembles topography | 1 | Unsupported | Minor | High |
| G-01 | 8a0 in both regimes | 2 | Partially Supported | Major | Medium |
| G-02 | Patterns generated by molecular orbitals in plaquettes | 2 | Partially Supported | Major | Medium |
| G-03 | Molecular orbital as fundamental block of cuprates | 3 | Partially Supported | Major | Medium |
| G-04 | 8a0 PDW is a subharmonic emerging at high doping | 3 | Unsupported | Critical | Medium |
| G-05 | Origin distinct from pairing-driven PDW | 3 | Partially Supported | Major | Medium |
| G-06 | 8a0 not directly tied to superconductivity | 2 | Partially Supported | Minor | Medium |
| G-07 | Earlier PDW experiments all near optimal doping | 1 | Contradicted | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | S. Ye et al., Visualizing the Zhang-Rice singlet, molecular orbitals and pair formation in cuprate, arXiv:2309.09260 (2023) | full_text | confirmed |
| C-002 | W. Ruan et al., Visualization of the periodic modulation of Cooper pairing in a cuprate superconductor, Nat. Phys. 14, 1178 (2018) | full_text | confirmed |
| C-003 | X. Li et al., Evolution of charge and pair density modulations in overdoped Bi2Sr2CuO6+δ, Phys. Rev. X 11, 011007 (2021) | full_text | confirmed |
| C-004 | Y. Kohsaka et al., An intrinsic bond-centered electronic glass with unidirectional domains in underdoped cuprates, Science 315, 1380 (2007) | full_text | confirmed |
| C-005 | Z. Du et al., Imaging the energy gap modulations of the cuprate pair-density-wave state, Nature 580, 65 (2020) | full_text | corrected |
| C-006 | S. D. Edkins et al., Magnetic field-induced pair density wave state in the cuprate vortex halo, Science 364, 976 (2019) | full_text | confirmed |
| C-007 | S. Ye et al., The emergence of global phase coherence from local pairing in underdoped cuprates, Nat. Phys. 19, 1301 (2023) | full_text | confirmed |
| C-008 | N. Xia, Y. Guo and S. Yang, Unveiling stripe-shaped charge density modulations in doped Mott insulators, Phys. Rev. Lett. 135, 116504 (2025) | full_text | confirmed |
| C-011 | Y. Kohsaka et al., Visualization of the emergence of the pseudogap state and the evolution to superconductivity in a lightly hole-doped Mott insulator, Nat. Phys. 8, 534 (2012) | full_text | confirmed |

## Appendix C: Limits of this review

- No raw data: values were read from the PDF's figures. Fourier checks on figure images (field sizes, Fig. 2 transforms) use compressed, colour-mapped pixels and are indicative.
- The masked-area fraction is a lower bound from pixel colour matching; line-cut values are ±0.1 a.u.
- Whether the FT line cuts are amplitude or power, and how they are scaled, is not stated.
- The Monte Carlo check used a lattice size, sweep number and rendering chosen by the reviewer.
- Published versions of refs. 14-17, 23, 28 and 29 were not opened; preprints were read. The published version of the paper (listed as to appear) was not looked up.
- The paper's other references were checked as records only; the review relies on none of them for a finding.
- The benchmark for checklist item P-11 is unverified judgement.
