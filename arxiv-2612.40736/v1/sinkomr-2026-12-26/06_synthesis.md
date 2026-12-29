# Review of "Stacking- and twist-tunable electronic structure of transition metal dichalcogenide semiconductors"

| | |
|---|---|
| Paper | arXiv:2612.40736v1 |
| Notices on the paper | none found on the arXiv listing (2026-12-26) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper surveys the valence bands of four monolayer TMDs and 14 twisted bilayers by microARPES, and reports Γ-valley splittings, K-Γ offsets and linewidths. The monolayer trends, the hybridization-induced Γ doubling, the splittings themselves, the linewidth range and the absence of resolved minigaps are supported. Three things need repair. The K-Γ values in Fig. 6b disagree with the band positions marked on the spectra of Figs. 4 and 5 in four of nine panels, by 0.04-0.08 eV against quoted errors of 0.01-0.025 eV. For heterobilayers the Γ splitting is not the hybridization strength, because it includes the offset between the two monolayers. The conclusions about twist, composition and the cause of sample variability rest on one sample per condition. The most consequential single problem for the paper's value as a reference set is the first.

**In plain language.** The authors stacked atom-thin semiconductor sheets and measured the energies of their electrons. The measurements show clearly that the two sheets interact. Some of the summary numbers do not match the pictures they should come from, and there are too few samples to say why samples differ.

## 2. What the paper establishes

- Monolayer band shapes, spin-orbit splittings and K-Γ offsets with the expected trends (B-01, B-02, B-03).
- A second Γ band in bilayers, with homobilayer splittings of 0.62 to 0.45 eV that reproduce from the plotted fits (C-01, C-03), and heterobilayer splittings larger than monolayer offsets explain (D-01).
- K-valley intensity follows the top layer (D-03); no bilayer shows band inversion (D-05); K-Γ offsets depend on composition (E-05).
- Fitted Γ linewidths of 0.165-0.333 eV (E-02), with no clear correlation to splitting (E-08).
- No resolved minigaps, and linewidths large enough to hide 20 meV features (F-01, F-04).
- The preparation is described in useful detail, and core-level spectra are used to screen out a contaminated sample.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Fig. 6b conflicts with the spectra (E-04)

Tick differences in Figs. 4a and 5a against Fig. 6b: WSe2/WSe2 7°: 0.235 against 0.156 eV; WS2/WSe2 0.6°: 0.19 against 0.249; WS2/MoSe2 13°: 0.025 against 0.076; MoSe2/WS2 2°: 0.12 against 0.162 (reading uncertainty ±0.015 eV). Γ ticks agree with the EDC peaks, and the other five panels agree with Fig. 6b. Showing the fits at each photon energy would settle which is right.

#### I-2: Heterobilayer splitting is read as hybridization strength (E-01)

For two coupled states, ΔE² = Δ0² + (2t)². Δ0 is the offset between the monolayer Γ states, estimated from Fig. 3a at 0.03 eV (MoSe2/WS2) to 0.44 eV (WSe2/WS2), uncertain by about 0.2 eV. With the central values WSe2/WS2 (ΔE 0.63) gives 2t ≈ 0.45 eV and MoSe2/WS2 (0.55) gives 0.55 eV, reversing the ranking of the splittings; within the uncertainty on Δ0 the ranking is not determined. Trends with angle within one composition are not affected. The result is most sensitive to Δ0 when Δ0 approaches ΔE, and the model fails if other bands mix appreciably.

#### I-3: Twist, composition and variability are not separated (C-06, E-11, E-10)

One sample per composition and angle. The homobilayer splitting is monotonic in four samples, but layer separation is not measured. For heterobilayers the offset depends on composition; the splitting does so only weakly (permutation p ≈ 0.1). The attribution of scatter to PDMS residue and strain has no test behind it. Replicates, and a fabrication without the gel step, would resolve this.

#### I-4: The survey is not yet usable as a reference set (E-03)

There is no numerical table, Fig. 6 merges the two stacking orders, one set of values conflicts with the spectra (I-1) and the data DOI is not registered.

## 4. Minor and cosmetic points

- C-07: Fig. 6 plots homobilayers at 11° and 28°; Fig. 4 and the text give 22° as the largest angle, and the 11° spectrum is not shown.
- A-04: the error bars are not defined.
- A-02: flake yield is not quantified. A-03: the Si source is inferred.
- B-04, B-05, B-06: MoSe2 masses differ from published values, and MoSe2 is not separated from MoS2 within the plotted errors.
- C-02, D-02: "same" and "identical" spin-orbit splittings are given without numbers. C-04: bilayer masses are not shown. C-05: the separation mechanism is not tested.
- D-04: ref. [57] is a Raman study and was not found to give a mean free path (cosmetic). D-06: the "very similar" K offsets span about 0.3 eV.
- E-06, E-07, E-09: a two-point trend, and two untested explanations.
- F-05: linewidth supports the difficulty of resolving moiré bands; reconstruction was not imaged and should be stated as a possibility, as p. 6 does.
- E-12: the Zenodo DOI returned "not registered".
- F-02: the replica position is compatible with a moiré vector by my estimate (0.65 against about 0.6 Å⁻¹), which the paper does not show.
- F-03: the statement that minigaps were seen only in homobilayers is too narrow, given ref. [31].
- Citation form: ref. [68], whose title concerns reconstruction, is cited for orbital character (title only, not opened); ref. [60] is a graphene/hBN study used for TMD moiré vectors.

## 6. References

Refs [31], [37] and [42] support their use. Refs [56], [30], [34], [38] and [60] support a narrower statement. Ref. [57] does not give the quantity it is cited beside. Ref. [29] could not be read. The dataset record [78] does not exist yet. All arXiv copies are preprint versions.

## 7. Methods

Acquisition and screening are sound for a band survey. The weak points are undefined error bars, a K-Γ inconsistency, no replicates, no gel-free control and unavailable data.

## 8. What would settle the open questions

1. Publish K and Γ EDC fits per sample and photon energy, with the error definition (resolves I-1).
2. Decompose heterobilayer splittings using monolayer Γ energies on a common reference (I-2).
3. Replicate at fixed composition and angle, with and without the gel step (I-3).
4. Register the dataset with a per-sample table (I-4).
5. Image reconstruction on the measured samples (F-05).

No finding is Critical. Items 1 and 2 are the smallest set that changes what a reader can use.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| E-01: hybridization strengths from Γ bands | established in part |
| E-02: linewidths 0.16-0.33 eV | established |
| E-03: overview for selecting heterostructures | established in part |
| C-06: homobilayer trend with twist angle | established in part |
| E-11: composition controls heterobilayers | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | ARPES access to moiré bands is hard | 1 | Supported | none | High |
| A-02 | High-yield exfoliation | 1 | Partially Supported | Minor | High |
| A-03 | Si 2p from the exfoliation gel | 2 | Partially Supported | Minor | Medium |
| A-04 | Definition of the error bars | 1 | Unsupported | Minor | High |
| B-01 | Single-layer dispersion | 1 | Supported | none | High |
| B-02 | Chalcogen dominates the K-Γ offset | 1 | Supported | none | High |
| B-03 | WS2 spin-orbit splitting exceeds the offset | 1 | Supported | none | Medium |
| B-04 | Masses agree with previous reports | 1 | Partially Supported | Minor | Medium |
| B-05 | MoSe2 as outlier | 2 | Unsupported | Minor | High |
| B-06 | Mo 4d / Se 4p explanation and moiré prediction | 2 | Unsupported | Minor | Medium |
| C-01 | Two bands at Γ from hybridization | 1 | Supported | none | High |
| C-02 | K-valley splitting unchanged | 1 | Partially Supported | Minor | Medium |
| C-03 | Splitting range 0.61 to 0.45 eV | 2 | Supported | none | High |
| C-04 | Γ mass of the homobilayers | 2 | Partially Supported | Minor | Medium |
| C-05 | Layer separation as cause | 2 | Partially Supported | Minor | Low |
| C-06 | Homobilayer trend with twist angle | 2 | Partially Supported | Major | Medium |
| C-07 | Homobilayer angle range | 1 | Contradicted | Minor | High |
| D-01 | Not a superposition of monolayer bands | 2 | Supported | none | High |
| D-02 | Top-layer spin-orbit splitting unchanged | 1 | Partially Supported | Minor | Medium |
| D-03 | Stacking order inverts K contrast | 1 | Supported | none | Medium |
| D-04 | Mean free path and its citations | 1 | Partially Supported | Cosmetic | Medium |
| D-05 | No band inversion | 2 | Supported | none | Medium |
| D-06 | K offsets similar, so changes come from Γ | 2 | Partially Supported | Minor | Medium |
| E-01 | Hybridization strength from Γ splitting | 2 | Partially Supported | Major | High |
| E-02 | Linewidths 0.16 to 0.33 eV | 1 | Supported | none | Medium |
| E-03 | Overview for selecting heterostructures | 2 | Partially Supported | Major | Medium |
| E-04 | Fig. 6b values against the spectra | 2 | Contradicted | Major | High |
| E-05 | Composition effect on K-Γ offset | 2 | Supported | none | Medium |
| E-06 | MoSe2/MoS2 splitting rises with angle | 2 | Unsupported | Minor | High |
| E-07 | Reconstruction explains small-angle scatter | 2 | Unsupported | Minor | Medium |
| E-08 | No splitting-linewidth correlation | 2 | Supported | none | Medium |
| E-09 | Impurity scattering as linewidth source | 2 | Unsupported | Minor | Medium |
| E-10 | Variability due to PDMS and strain | 2 | Unsupported | Major | Medium |
| E-11 | Composition controls heterobilayers | 2 | Partially Supported | Major | Medium |
| E-12 | Data on Zenodo | 1 | Unsupported | Minor | High |
| F-01 | No minigaps or flat bands seen | 1 | Supported | none | Medium |
| F-02 | Replica matches a moiré vector | 2 | Partially Supported | Minor | Low |
| F-03 | Where minigaps have been observed | 2 | Partially Supported | Minor | Medium |
| F-04 | Linewidth hides minigaps | 1 | Supported | none | High |
| F-05 | Reconstruction and linewidth impede observation | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Nguyen et al. (doi:10.1038/s41586-019-1402-1) | full_text | confirmed |
| C-002 | Wilson et al. (doi:10.1126/sciadv.1601832) | full_text | confirmed |
| C-003 | Stansbury et al. (doi:10.1126/sciadv.abf4387) | full_text | confirmed |
| C-004 | Pei et al. (doi:10.1103/PhysRevX.12.021065) | full_text | confirmed |
| C-005 | Gatti et al. (doi:10.1103/PhysRevLett.131.046401) | full_text | confirmed |
| C-006 | Graham et al. (doi:10.1021/acs.nanolett.3c04866) | full_text | confirmed |
| C-007 | Gatti et al. (arXiv:2612.18296) | full_text | confirmed |
| C-008 | Yankowitz et al. (doi:10.1038/nphys2272) | full_text | confirmed |
| C-009 | Lee et al. (doi:10.1021/nn1003937) | full_text | confirmed |
| C-010 | Seah and Dench (doi:10.1002/sia.740010103) | metadata | unverified |
| C-011 | Zenodo API reply for record 25522498 (doi:10.5281/zenodo.25522498) | full_text | confirmed |
| C-012 | Damascelli (doi:10.1103/RevModPhys.75.473) | full_text | confirmed |
| C-013 | Yeh et al. (doi:10.1021/acs.nanolett.5b03883) | metadata | unverified |

## Appendix C: Limits of this review

- Refs [29] and [68], and the mean-free-path source [C-010], were not read. Refs [58] and [59] were not opened.
- Preprint versions were read for [30], [34], [37], [38], [56], [57], [60].
- The raw data are not available. Energies were read from rendered figures (±0.015 eV for ticks, about ±0.05 eV for monolayer Γ maxima).
- Optical images of the reported defects are not shown.
