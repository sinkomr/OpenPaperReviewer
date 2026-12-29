# Review of "d-Spacing Distributions as a Probe of Nematoelastic Response in Iron-Based Superconductors"

| | |
|---|---|
| Paper | arXiv:2608.01264v1 |
| Notices on the paper | none found on the arXiv abstract page (checked 2026-12-26) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures the spread of lattice spacings with neutron Larmor diffraction in five Co-doped BaFe2As2 compositions, Ba0.83K0.17Fe2As2, FeSe and Fe1.07Te, and reads it through a mean-field nematoelastic model. The central observations hold: the in-plane width grows on cooling toward the structural transition, and the fitted temperature T* moves down with Co doping, broadly in step with elastoresistance. Several finer statements are weaker. The most consequential points are that the stated decrease of the enhancement with doping is not in the plotted data; that the c-axis control covers only 5–48 K; that the K-doped T* depends on points below the quoted Ts; and that over their shared temperatures the unloaded Fe1.07Te widths, at (2,0,0), coincide with the loaded widths at (0,2,0). No finding is rated Critical.

**In plain language.** The experiment shows that the crystal's atomic spacings become more uneven as these materials approach a change of crystal symmetry. That part is convincing. Some further statements, about how the strength of the effect changes with doping and what squeezing the crystal does, go further than the plots allow.

## 2. What the paper establishes

- The in-plane d-spacing width rises on cooling in Co-doped BaFe2As2 and a Curie–Weiss-like curve describes it (B-01). The x = 0.058 series is dense and smooth, and a refit of the plotted points gives the printed T* = 25 K.
- The orthorhombic distortion appears below Ts and is reduced by superconductivity (B-02).
- T* falls with Co doping and becomes negative near x = 0.067 (B-04), and this trend resembles that of elastoresistance (B-05).
- The mean-field model gives a sound qualitative account of the Curie–Weiss form (D-02).
- A rise is also present in Ba0.83K0.17Fe2As2 and FeSe (C-04).
- Under load, Fe1.07Te shows a steep temperature dependence below about 65 K (C-08).
- The Larmor relations and the Landau response are correct (A-01, D-01).
- Larmor diffraction is a useful bulk structural probe of this broadening, as earlier work had also proposed (E-01).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The enhancement does not shrink with doping as stated (B-03)

The text says the size of the enhancement is gradually reduced with Co concentration, and the Discussion uses this as mirroring the weakening of nematicity. From Figs. 2 and 3, the rise from about 150 K to the lowest tetragonal point is, in 10⁻⁴, 1.3, 3.6, 6.2, 5.6 and 4.1 for x = 0.034 to 0.0673 (the first is 3.3 if its 95 K open point is used). The fitted amplitude at the paper's own T* values is 13, 15, 88, 281 and 414 ×10⁻⁴ K. The rise falls only across the three highest dopings, all measured on one instrument. Fig. 3(e) offsets the curves by amounts that are not stated. A table of amplitudes and rises over a fixed window would resolve it.

#### I-2: Parallel doping trends are not yet quantitative evidence (D-04)

Larmor T* and elastoresistance both fall with doping and agree within the error bars of Fig. 3(f) at most points (B-05). The Discussion goes further and calls this strong evidence of quantitative information. In the paper's model (Eqs. 2–4) the width diverges at the coupled scale Ts^CW = T0 + λ²/(aC66,0), whereas constant-strain elastoresistance measures the bare T0 [C-001]; shear-modulus work puts the difference at 30–40 K [C-004]. The elastoresistance error bars (±20 to ±35 K) are as large as that offset, so the comparison does not test it. Larmor T* plotted against both T0 and Ts^CW would.

#### I-3: The c-axis control does not cover the effect (B-06, D-03)

Fig. 3(d) runs from 5 to 48 K for an unnamed sample, while the in-plane rise is followed up to 250 K. It cannot exclude a temperature-dependent instrumental or sample-wide effect there. The doping dependence and the peak at Ts still make a nematoelastic origin likely. c-axis data of a named crystal from Ts to 250 K would close this.

#### I-4: The K-doped T* rests on points below the quoted Ts (C-01)

For Ba0.83K0.17Fe2As2 the paper quotes Ts = 103 K, but the curve giving T* = 79 K runs through points at 94.5, 89.5 and 84.5 K. Points above 103 K alone do not determine T* (28 K, range −121 to 68 K). The measured Ts of this crystal and the fit window would resolve it.

#### I-5: The Fe1.07Te contrast is narrower than stated (C-05, C-07)

![Fig. 4(f): Fe1.07Te widths](figures/fig4f.png)

*What to look at: the blue open circles (no load, (2,0,0)) lie on the red squares and red curve (loaded, (0,2,0)), and above the green (loaded, (2,0,0)). From Fig. 4(f) of Zhang et al., arXiv:2608.01264v1; cropped, otherwise unchanged.*

Over 66–101 K the unloaded values differ from the loaded (0,2,0) values by −0.1×10⁻⁴ on average (r.m.s. 0.4×10⁻⁴), and they exceed the loaded (2,0,0) values by about 2×10⁻⁴. The strong enhancement under load is therefore shown only below 65 K, where no unloaded tetragonal data exist (C-06, Minor). "No steep divergence without load" stands (C-05). The anisotropy under load is real in its temperature-dependent part, but about 1.5×10⁻⁴ of it is constant and unloaded (0,2,0) data are absent (C-07). Unloaded and loaded runs on one crystal at both reflections would decide it.

## 4. Minor and cosmetic points

- P0 is said to be temperature independent without values, and φ is not given (A-02).
- A single Gaussian does not describe the scans near Ts; single-φ widths there likely include unresolved splitting (A-03).
- FeSe: refits of the plotted points give 73 K (unweighted) or 79 K (error-weighted), not 87.36 K (C-02).
- The FeSe transport reference, in the preprint version, fits T* for FeSe only for strain along [100], not the nematic [110] direction (C-03).
- Above 66 K the loaded Fe1.07Te widths are no larger than the unloaded ones (C-06).
- The first-order argument for Fe1.07Te explains only the missing steep divergence; its distortion is along the other in-plane axes from BaFe2As2, so the soft modulus is not C66 (D-05).
- Eq. (7) depends on |g| and so gives equal widths for (2,0,0) and (0,2,0) apart from an unspecified background; the anisotropy is explained only in the text (D-06).
- x = 0.0658–0.0673 is called the overdoped side, but these have the highest Tc quoted (B-04).
- The error bars on T* in Fig. 3(f) are not defined; Fig. 3(e) labels and Fig. 3(f) diamonds differ by up to 4 K; the two highest dopings are drawn at x ≈ 0.0665 and 0.068.
- Fig. 3(e) curves are offset without saying so.
- References [5] and [7] are the same paper; the Fig. 3(f) legend cites [5] and its caption [7].
- Ref. [38], cited for growth of x = 0.17 crystals, is titled as a study of overdoped Ba0.4K0.6Fe2As2 [C-007].
- No data or code statement.

## 6. References

Refs. [25], [31], [32] and [46] support their use. Ref. [7] supports the plotted elastoresistance scale but shows that it lies below the coupled lattice scale (supports in part). Ref. [45], a paper on pairing symmetry, gives no nematic-channel Curie–Weiss scale for FeSe in the version read (does not support the transport comparison). These six were read as arXiv versions; for Ref. [38] the abstract was read. The other references were checked by record only.

## 7. Methods

Sound: dense temperature sweeps at the in-plane reflection, a standard Larmor inversion, full scans with two-component fits below Ts, and coverage of four material families. Gaps: fit windows, weights and uncertainties; the background model; φ and P0; a temperature-matched control; description of the loading; crystal characterization; data availability.

## 8. What would settle the open questions

The smallest set that would resolve the main findings is items 1, 3 and 4; no finding is Critical.

1. A table of A, B, T*, fit windows and uncertainties, with linear and quadrature backgrounds, and the measured Ts of each crystal.
2. Larmor T*(x) against shear-modulus Ts^CW(x) and T0(x).
3. Unloaded and loaded Fe1.07Te at both reflections on one crystal.
4. c-axis, or overdoped non-nematic, widths from 5 to 250 K.
5. P0(T), φ, and one- against two-component fits just above Ts.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: width rises with Curie–Weiss-like form | established |
| B-04: T* decreases with Co doping | established |
| B-05: T* evolves like the elastoresistance diagram | established |
| C-04: K-doped Ba122 and FeSe extend the interpretation | established |
| C-05: Fe1.07Te has no extended regime without load | established in part |
| C-07: load gives strongly anisotropic broadening | established in part |
| D-02: the mean-field model explains the broadening | established, qualitatively |
| E-01: Larmor diffraction is a bulk probe | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Larmor phase encodes spacing distribution | 1 | Supported | none | High |
| A-02 | P0 temperature independent | 1 | Unsupported | Minor | High |
| A-03 | Single Gaussian valid | 1 | Partially Supported | Minor | Medium |
| B-01 | Curie–Weiss-like rise | 2 | Supported | none | High |
| B-02 | Distortion below Ts | 1 | Supported | none | High |
| B-03 | Enhancement shrinks with doping | 2 | Contradicted | Major | Medium |
| B-04 | T* falls with doping | 2 | Supported | none | Medium |
| B-05 | T* tracks elastoresistance | 2 | Supported | none | Medium |
| B-06 | c-axis excludes other broadening | 2 | Unsupported | Major | High |
| C-01 | K-doped T* 79 K | 2 | Partially Supported | Major | High |
| C-02 | FeSe T* 87 K | 2 | Partially Supported | Minor | Medium |
| C-03 | Consistent with transport | 2 | Partially Supported | Minor | Medium |
| C-04 | Extends to K-doped and FeSe | 2 | Supported | none | Medium |
| C-05 | No unloaded regime in Fe1.07Te | 2 | Partially Supported | Major | Medium |
| C-06 | Load strongly enhances width | 2 | Partially Supported | Minor | Medium |
| C-07 | Strongly anisotropic broadening | 2 | Partially Supported | Major | Medium |
| C-08 | Pronounced temperature dependence under load | 1 | Supported | none | High |
| D-01 | Strain response σ6/C66 | 1 | Supported | none | High |
| D-02 | Model explains broadening | 2 | Supported | none | Medium |
| D-03 | Width governed by nematoelasticity | 2 | Partially Supported | Major | Medium |
| D-04 | Parallel trends are strong evidence | 2 | Partially Supported | Major | Medium |
| D-05 | First-order explanation | 2 | Partially Supported | Minor | Medium |
| D-06 | Eq. (7) captures loaded data | 2 | Partially Supported | Minor | Medium |
| E-01 | Bulk probe of broadening | 2 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Chu et al., Science 337, 710 (2012) | full_text | confirmed |
| C-002 | Lu et al., Phys. Rev. B 93, 134519 (2016) | full_text | confirmed |
| C-003 | Wang et al., Nat. Commun. 9, 3128 (2018) | full_text | confirmed |
| C-004 | Böhmer et al., Phys. Rev. Lett. 112, 047001 (2014) | full_text | confirmed |
| C-005 | Liu et al., Phys. Rev. B 112, 094514 (2025) | full_text | corrected |
| C-006 | Li et al., Phys. Rev. B 79, 054503 (2009) | full_text | confirmed |
| C-007 | Li et al., Chin. Phys. Lett. 42, 067405 (2025) | abstract | confirmed |

## Appendix C: Limits of this review

- Six sources were read as arXiv versions, published versions not opened; Ref. [38] was read as an abstract.
- The benchmark sources listed on the method's checklist cards were not opened; no finding rests on them.
- The other references were checked against bibliographic records only.
- No data files exist. Values were read from the vector markers in the PDF figures; the elastoresistance stars, curve and error bars in Fig. 3(f) were read by eye.
- The refits are the review's own least-squares fits to plotted points and may differ from the authors' procedure.
- Supplementary material: none referred to.
- No person has checked this review.
