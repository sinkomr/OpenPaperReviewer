# Review of "From band reconstruction to Bogoliubov dispersion: How dz2-band enhances iron-based superconductivity"

| | |
|---|---|
| Paper | arXiv:2610.11484v1, with the publisher's supplement |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper says that pressing monolayer FeSe/SrTiO3 with an STM tip raises a deep dz2 band until it hybridizes with the pairing bands, which enlarges the superconducting gap, and that Bogoliubov quasiparticle interference (BQPI) shows this in momentum space. The measured spectroscopic trend stands: as the tip approaches, a dz2-associated feature moves toward the Fermi level and the gap grows, reversibly and on more than one sample and tip. The two steps beyond that do not stand in the evidence shown. No panel shows bands hybridizing. The BQPI maps show a broad gap-like envelope at positive energy, but not the resolved q1 and q2 dispersions, end points or gap values read from them. The stated agreement with ARPES is contradicted by the cited fit. The single most important reason is that what the momentum-space data are said to add to the group's earlier work, hybridization and independently measured gap values, is not demonstrated.

**In plain language.** Bringing a very sharp needle closer to a one-atom-thick superconductor makes its superconductivity gap bigger, and the measurements showing this look repeatable. The paper says a particular hidden electron band causes it, but the data show the two things happening together, not one causing the other. The pictures meant to show the effect in detail show only a blurred version of the expected pattern, not clear enough for the numbers read from it.

## 2. What the paper establishes

- Film growth and topography are adequate (A-04).
- Under tip approach a dz2-associated dI/dV feature rises and meets the features assigned to dxz/yz and dxy (B-01).
- The coherence peaks move to higher energy with current (B-04), while the gap minimum stays near 6.4 meV (D-08). This was repeated on a second sample and tip, several locations and an approach-retract cycle, and topographs show no damage.
- Normal-state QPI shows the expected electron pocket at M (C-01), with a Fermi wave vector, and so doping, that does not change measurably (C-05).
- The gap is absent at 77 K (E-01), and so are the in-gap QPI features (E-03).
- The paper states that dz2 energy and gap size do not correlate from point to point, and shows the common trend with current (F-07).

## 3. Main problems

### 3.1 Critical

#### I-1: The gap values from BQPI are not independently established (D-06, D-02, D-03)

Fig. 3(d)-(f) show, at positive energy and on the unmarked side too, a broad ridge that falls and rises with q, consistent with BQPI. They do not show separate q1 and q2 peaks or where these end, so the Δ1 and Δ2 said to come from them cannot be read from the maps. In (e) and (f) the lower-branch circles mirror the upper ones exactly, although the maps differ between positive and negative energy, and on the unmarked side parts of the lower branch fall in dark regions. The about 40 points at each energy sign are spaced more finely (about 0.012 Å⁻¹) than the FFT resolution of a 30 nm field (0.021 Å⁻¹). No extraction rule is given. The conversion to angle uses a circular Fermi surface, and q2 reaches 0.51 Å⁻¹ while 2kF from the paper's own fits is about 0.46 Å⁻¹, where the conversion has no solution. Supplementary Note III builds the Bogoliubov dispersion from ARPES normal-state and gap inputs. The agreement of BQPI and STS gap values therefore cannot be treated as two independent measurements. The method precedent extracts intensity maxima from data [C-009]. Releasing dI/dV(r,E), with a peak-finding procedure and error bars, would decide this.

![Fig. 3(e) beside its unmarked half mirrored](figures/fig3e_mirrored.png)

*Left: the panel as published (circles on q > 0). Right: the unmarked q < 0 half mirrored onto both sides; a broad envelope remains at positive energy, much less at the lower-branch circles. From Fig. 3(e) of Yan et al., arXiv:2610.11484v1; published version CC BY 4.0; cropped, one half mirrored, resized.*

#### I-2: The gap function does not agree with the cited ARPES result (D-05)

The ARPES fit of ref. [21] is Δ(θ) = 9.98 − 1.24 cos2θ + 1.15 cos4θ meV [C-001]: largest gap about 12.4 meV, smallest about 8.7 meV, ratio 1.43. The paper's profiles run from 6.3 meV to 17.6-21.15 meV, ratio 2.8 to 3.3. Only the functional form is shared. The paper would need to withdraw the agreement or explain the difference.

#### I-3: Hybridization of dz2 with the pairing bands is not shown (B-02, C-08, B-03, C-04, C-06, C-07)

The spectroscopic evidence is hand-drawn guide lines that drift outward (Fig. 1(h), (i); fig. S4); no splitting is fitted, and overlapping peaks, background or tip-induced band bending would move them too (B-02). The momentum-space evidence is a change in the fitted mass of an M-point pocket and a hole band said to vanish, which is not visible in either panel of Fig. 2(g) (C-07, C-08). The inferences built on it, that hybridization enlarges the gap (B-03), that the mass drop is a local dxy pull-down (C-04) and that reconstruction is therefore the main cause (C-06), do not follow; unchanged doping does not select among the remaining causes. The group's earlier paper states that direct dz2 involvement was unclear [C-002]. A measured anticrossing would resolve this.

#### I-4: The causal and general conclusions exceed the evidence (F-01, F-02, F-08)

Height, force, field and current change together. The gap rises well before any merger and, in fig. S19, without a jump through it. The data give a correlation under one control parameter, not proof that the dz2 band enhances pairing, nor an established materials-design route. An independent handle on the dz2 energy, or a measured splitting that predicts the gap, is needed. Studies of bands below EF in other settings [C-007, C-008] make the idea reasonable to test.

### 3.2 Major

#### I-5: Lattice expansion is inferred and alternatives are only partly excluded (A-02, F-06)

The strain under the tip is not measured. Supplementary Note V excludes damage, a single tip state and dominant heating, but not a height-dependent electric field or matrix element.

#### I-6: The kink onsets, a change at I3 and a dz2 trigger are not shown (B-05, B-06, F-04)

The kI stripe near −9.5 mV in Fig. 1(k) is present from a few hundred pA, far below I3 = 2 nA (B-05). The faster gap growth above 4 nA is visible in figs. S3(b), (c), but those show no change at I3, the text says Fig. 5(b) has none there, and fig. S19 has none either (B-06). A change of slope near I4 does not show that dz2-dxy coupling triggers it (F-04). Fits of Δ against tip height, comparing smooth and broken forms, would sharpen the I4 point.

![Fig. 1(k)](figures/fig1k_crop.png)

*Follow the stripe near −9.5 mV below the lower dashed lines. From Fig. 1(k) of Yan et al., arXiv:2610.11484v1; published version CC BY 4.0; cropped and resized.*

#### I-7: The normal-state fits include in-gap points and the I4 step depends on the window (C-02, C-03)

Points from |E| = 6 meV are fitted with a normal-state parabola although the gap reaches 21 meV, without error bars. With the −46.5 to 30 mV window of fig. S9 the step in E0 at I4 disappears, leaving a steeper trend.

#### I-8: Superconducting origin is likely but not proven as stated (D-07, E-02, E-04, E-05)

The 77 K null supports it. The 11 T test adds little: spectrum positions relative to vortices are not given, the outer STS peak does not move, the 0 T and 11 T maps look alike, and earlier work found the gap size unchanged away from vortex cores [C-003]. "Unambiguous" and "definitive" are too strong. A temperature series at high current is the direct test.

#### I-9: The calculation does not show hybridization near M (F-05)

In fig. S15(c) the shifted dz2 band at M stays roughly 0.2 eV below the electron bands. The calculation is for bulk FeSe with an unstated renormalization.

## 4. Minor and cosmetic points

- Incipient-band pairing literature is not discussed (A-01).
- The 4.24 Å (8.7% strain) estimate is a long linear extrapolation; the paper calls it approximate (A-03).
- In-gap intensity is consistent with BQPI, but "distinct new sets" is strong (D-01).
- The upturn at I4 rests in Fig. 5(b) on about four points without error bars; the STS values of fig. S3 support it (D-09).
- Δ2/Δmin grows from 2.79 to 3.32, so the anisotropy is not unchanged (D-10).
- The JDOS simulation takes the extracted gap as input and is a consistency check (D-11).
- Thirteen currents are stated; eleven are shown (D-12).
- "Driven by correlations" for the first stage is a hypothesis without a measurement (F-03).
- The Fig. 4 caption's assignment of panels (d)-(g) to fields disagrees with the panel labels.
- Refs. [30] and [31] are listed but not cited; the bias axes of fig. S3(a), (f) read mV where the values are in V.

## 6. References

Ref. [21] contradicts the agreement claimed for it [C-001]. Ref. [26] supports the reported spectroscopy but presents its mechanism as not settled [C-002]. Ref. [23] does not support the statement about dz2 sensitivity to the lattice constant; it is about Dirac cones [C-005]. The supplement's ref. [1] supports a lattice-constant dependence of the Γ bands in part; the 50 meV figure was not found in the preprint [C-006]. Refs. [13], [31] and [36] support their general use [C-003, C-004, C-009]. All were read as arXiv preprints.

## 7. Methods

Reversibility, repetition across tips, samples and locations, topography checks, the fit-window test of fig. S9 and the 77 K null are sound practice. The gaps are: force, strain and field are not separated; second-derivative processing and feature onsets are not specified; normal-state fits reach into the gap; BQPI extraction is not described; the field test lacks vortex positions; the DFT models bulk FeSe; and no fitted quantity carries an uncertainty. Data are available on request only.

## 8. What would settle the open questions

The first three form the smallest set addressing the Critical findings.

1. Raw dI/dV(r,E) and the q1, q2 extraction, with independent points and errors at both energy signs.
2. Δ(θ) fit coefficients for every current, with kF, set beside the ARPES values.
3. A resolved anticrossing between dz2 and dxz/yz or dxy, with a splitting tied to the gap.
4. Separation of force from field (fixed-height bias series or combined AFM).
5. Δ(I) and Δ(z) with errors and a smooth-versus-broken fit.
6. Δ(T) at high current and vortex-resolved spectra.
7. A monolayer-on-SrTiO3 calculation with a stated renormalization.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: tip force expands the lattice and shifts dz2 | established in part |
| B-01: dz2 feature rises and merges with d-band features | established |
| B-02: bending shows hybridization | not established |
| B-04: gap increases with current | established |
| C-08: QPI visualizes hybridization and enhanced gap | not established |
| D-02: q1 and q2 dispersions resolved | established in part |
| D-05: full agreement with ARPES | contradicted |
| D-06: BQPI and STS gaps agree quantitatively | not established |
| D-07: enhanced gap is superconducting | established in part |
| F-01: dz2 band can enhance pairing | not established |
| F-02: conclusive evidence for deep-band engineering | not established |
| F-08: hybridization as an optimization route | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Deeper bands overlooked | 1 | Partially Supported | Minor | Medium |
| A-02 | Tip force expands lattice, shifts dz2 | 3 | Partially Supported | Major | Medium |
| A-03 | Estimate of local lattice expansion | 2 | Unsupported | Minor | High |
| A-04 | Film growth | 1 | Supported | none | High |
| B-01 | Bands shift; dz2 feature merges | 2 | Supported | none | High |
| B-02 | Band bending shows hybridization | 3 | Unsupported | Critical | Medium |
| B-03 | Hybridization enlarges gap | 3 | Unsupported | Major | Medium |
| B-04 | Coherence peaks move out | 2 | Supported | none | High |
| B-05 | Kinks appear at I3 and I4 | 2 | Contradicted | Major | Medium |
| B-06 | Gap-growth slope rises at I3 and I4 | 3 | Contradicted | Major | Medium |
| C-01 | Rings are intra-pocket scattering | 2 | Supported | none | High |
| C-02 | Parabolic fits give E0 and m* | 2 | Partially Supported | Major | Medium |
| C-03 | Transition in E0, m* near I4 | 2 | Partially Supported | Major | Medium |
| C-04 | Mass drop is local dxy pull-down | 3 | Unsupported | Major | High |
| C-05 | Doping unchanged | 2 | Supported | none | Medium |
| C-06 | Reconstruction is primary cause | 3 | Unsupported | Major | High |
| C-07 | dxy hole band disappears at I3 | 2 | Unsupported | Major | Medium |
| C-08 | QPI visualizes hybridization | 3 | Unsupported | Critical | Medium |
| D-01 | In-gap signals are BQPI | 2 | Partially Supported | Minor | Medium |
| D-02 | q1, q2 dispersions clearly resolved | 3 | Partially Supported | Major | Medium |
| D-03 | Gap function reconstructed | 3 | Unsupported | Major | High |
| D-05 | Full agreement with ARPES | 2 | Contradicted | Critical | High |
| D-06 | BQPI gaps agree with STS | 3 | Unsupported | Critical | Medium |
| D-07 | Unambiguous superconducting proof | 3 | Partially Supported | Major | Medium |
| D-08 | Gap minimum constant | 2 | Supported | none | Medium |
| D-09 | Slope upturn at I4 | 2 | Partially Supported | Minor | Medium |
| D-10 | Anisotropy nearly unchanged | 2 | Contradicted | Minor | High |
| D-11 | JDOS reproduces dispersion | 2 | Partially Supported | Minor | Medium |
| D-12 | 13 currents analysed | 1 | Cannot Evaluate | Minor | High |
| E-01 | Gap gone at 77 K | 1 | Supported | none | High |
| E-02 | 11 T reduces gap | 2 | Partially Supported | Major | Medium |
| E-03 | BQPI gone at 77 K | 2 | Supported | none | Medium |
| E-04 | 11 T suppresses BQPI | 2 | Unsupported | Major | Medium |
| E-05 | Definitive Bogoliubov evidence | 3 | Partially Supported | Major | Medium |
| F-01 | dz2 band can enhance pairing | 3 | Unsupported | Critical | Medium |
| F-02 | Conclusive deep-band mechanism | 3 | Unsupported | Critical | High |
| F-03 | First stage from correlations | 3 | Unsupported | Minor | Medium |
| F-04 | Second stage from dz2-dxy coupling | 3 | Unsupported | Major | Medium |
| F-05 | Calculations show hybridization near M | 3 | Contradicted | Major | Medium |
| F-06 | Alternatives ruled out | 3 | Partially Supported | Major | Medium |
| F-07 | No spatial correlation; common trend | 2 | Supported | none | High |
| F-08 | Hybridization as optimization route | 3 | Unsupported | Critical | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Zhang Y et al., PRL 117, 117001 (2016) | full text (arXiv) | contradicts its use |
| C-002 | Jia G H et al., PNAS 123, e2602209123 (2026) | full text (arXiv) | supports in part |
| C-003 | Wang Q-Y et al., CPL 29, 037402 (2012) | full text (arXiv) | supports |
| C-004 | Fan Q et al., Nat. Phys. 11, 946 (2015) | full text (arXiv) | supports |
| C-005 | Tan S Y et al., PRB 93, 104513 (2016) | full text (arXiv) | does not support |
| C-006 | Peng R et al., Nat. Commun. 5, 5044 (2014) | full text (arXiv) | supports in part |
| C-007 | Miao H et al., Nat. Commun. 6, 6056 (2015) | abstract and opening pages (arXiv) | supports |
| C-008 | Linscheid A et al., PRL 117, 077003 (2016) | abstract and opening pages (arXiv) | supports |
| C-009 | Allan M P et al., Science 336, 563 (2012) | full text (arXiv) | supports |

## Appendix C: Limits of this review

- Raw data were not available. Figure readings and pixel analysis come from the images embedded in the arXiv PDF and supplement; they carry reading uncertainty of roughly 1 meV in energy and cannot replace the underlying data.
- Every source was read as an arXiv preprint; published versions were not opened. I-2 rests on the preprint of ref. [21].
- Most references in the paper's list were not opened; only those on the reading list and a few record checks.
- Orbital assignments and the DFT were not reproduced.
- The Phase 7 check found the BQPI ridge at positive energy by eye and by a luminance test on the published images; how much it shows is a judgement an expert might weigh differently.
- No person checked this review.
