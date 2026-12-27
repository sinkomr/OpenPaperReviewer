# Review of "Imaging atomic-scale surface structure and superconducting gap of the misfit layered compound (SnS)1.17NbS2"

| | |
|---|---|
| Paper | arXiv:2610.17879v1 |
| Notices on the paper | none found (arXiv abstract page, 2026-12-22) |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports STM/STS on cleaved (SnS)1.17NbS2: two terminations, a surface lattice said to differ from the bulk, nearly equal superconducting gaps of 0.33 meV, and no gap modulation from the misfit. The terminations, the similarity of the two spectra and the absence of a visible modulation stand. The structural headline does not: the paper's own FFT peak ratios and angles match the bulk subcells and registry to within about 5 %. The apparent new registry is most simply explained by a hexagonal peak radius read as a lattice constant and a length scale about 14 % long (inferred, not measured), with a second set of peaks left unindexed.

**In plain language.** The authors looked at the atoms on a freshly split crystal and concluded that the top layer had rearranged itself. Their own pictures instead appear to show the same arrangement as inside the crystal. The finding that both kinds of surface superconduct in nearly the same way holds up, though the exact size of the energy gap is less certain than quoted.

## 2. What the paper establishes

- The crystals have the expected alternating layered structure (A-01, A-02, A-03).
- Cleaving exposes both a square SnS and a hexagonal NbS2 termination (B-01), and the two lattices match along one direction (B-05).
- A resistive transition with onset 2.7 K (C-01).
- At 2.0 K both terminations give nearly the same broadened gap-like spectrum (C-02), consistent with coherence across the layers (E-01).
- The gap map on SnS shows no relation to topography and no visible misfit modulation (D-02, D-03).

## 3. Main problems

### 3.1 Critical

#### I-1: The FFT data fit the bulk lattice, so a new surface registry is not shown (B-03, B-04, B-06, B-07)

Peak radii read from Fig. 2 and from FFTs of its real-space panels (mine, ±3 %) are about 3.05 nm⁻¹ for the hexagonal lattice and 3.07 nm⁻¹ for the square set. For a hexagonal lattice this means a = 2/(√3|g|) = 0.38 nm, not 0.33 nm. Because the two radii are equal, the square period is 0.866 of the hexagonal constant, so the two cannot both be 0.33 nm; the model in Fig. 2(b), which draws them equal, would put the sixfold peaks 1.155 times farther out than the square ones. A further square set at 2.17 nm⁻¹, rotated 45°, weaker but present in each quadrant of the image, shows a repeating cell of twice the blue square's area. These index as the SnS (020)/(200) and (110) reflections of the bulk subcell (a = 0.567, b = 0.575 nm [C-001]) with the shared b reflection on the NbS2 first order, ratio 1.00 predicted and 1.01 observed. The one discrepancy is a common scale of about 1.14 in both layers. The abstract's statement that the registry differs from the bulk, the conclusion's "different misfit structure", and the relaxation explanation do not stand. A relaxation of a few percent is not excluded. Resolution: calibrated peak coordinates and an indexing of all peaks against the bulk reciprocal lattices.

### 3.2 Major

#### I-2: The absolute gap value is model dependent (C-03)

Γ and the fit temperature are not given. In my re-fit of the digitised spectra at 2.0 K, Γ is about as large as Δ; a plain Dynes fit prefers about 0.30 meV, and adding a flat non-superconducting background of non-negative weight admits 0.30–0.41 meV at similar residual. The quoted ±0.012 meV cannot include this. The equality of the two terminations is much less affected. Report all fit parameters, or measure at lower temperature.

#### I-3: The summary claim includes the structural result (E-04)

The "atomic-scale picture" holds for imaging and spectroscopy, not for the stated surface structure (I-1).

## 4. Minor and cosmetic points

- The BCS comparison uses the onset Tc; midpoint or zero-resistance Tc give 0.25 or 0.19 meV against about 0.32 (C-04).
- Fitted gap scatter (standard deviation ≈0.022 meV) is not shown to exceed fit noise; the histogram peaks near 0.32, not 0.33 meV (D-01).
- The identification of adsorbates as sulfur is speculation (B-02).
- The proximity scenario rests on a bulk coherence length I could not verify; alternatives are open (E-02).
- Absence of a CDW is inferred from bulk 2H-NbS2 (E-03).
- XRD is called "powder" in text and Methods and "single crystal" in the caption (A-02).
- Ref. [16]'s DOI ends in a stray character.
- Related STM work on (MS)1+δTaS2 is not cited: [C-002], [C-009].

## 6. References

All 30 records match. The structural reference [15] supports its use and undermines the paper's surface conclusion [C-001]. [18] supports the Tc [C-003]. [19] concerns bulk rocksalt SnS, not a surface slab [C-004]. [20] and [25] could not be confirmed from their abstracts for the specific statements cited [C-005, C-006]. [17] supports the monolayer-like character but its abstract gives no Tc [C-007]. [22] supports the absence of a CDW in bulk 2H-NbS2 [C-008].

## 7. Methods

STM length calibration and FFT analysis are the weak point and drive the Critical finding. The Dynes analysis is adequate for comparing terminations and not for absolute values. The gap-map null is visually sound without a quantified limit. Counts of crystals, areas and spectra are missing. The XRD, STEM and transport work is adequate for the claims made of it. A data deposit is named; its contents were not checked.

## 8. What would settle the open questions

1. **(Resolves the Critical issue.)** Release calibrated FFT peak coordinates for both layers, with the scanner calibration reference, and overlay the bulk reciprocal lattices including SnS (110).
2. **(Also resolves it.)** Drift-corrected topographs measuring a and b of each layer separately.
3. Report Δ, Γ, T and background for every fit; take spectra below 1 K or with a superconducting tip.
4. Field or temperature dependence on each termination.
5. Repeat gap maps over a larger area with a stated limit at the misfit wavevectors.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: XRD and STEM confirm bulk misfit structure | established |
| B-01: SnS and NbS2 terraces | established |
| B-04: 0.33 nm square unit commensurate with NbS2 | contradicted |
| B-06: surface registry differs from bulk | contradicted |
| B-07: surface relaxation | not established |
| C-02: nearly identical gaps | established |
| C-03: Δ = 0.33 meV with ±0.012 | established in part |
| D-03: no misfit modulation visible | established |
| E-04: atomic-scale picture established | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Bulk misfit structure | 1 | Supported | none | Medium |
| A-02 | (00l) orientation | 1 | Supported | none | High |
| A-03 | No stacking faults | 1 | Supported | none | High |
| B-01 | Two terminations | 1 | Supported | none | High |
| B-02 | Adsorbates are sulfur | 1 | Unsupported | Minor | High |
| B-03 | NbS2 0.33 nm | 1 | Contradicted | Major | High |
| B-04 | 0.33 nm square unit | 2 | Contradicted | Critical | High |
| B-05 | Shared Bragg pair | 1 | Supported | none | High |
| B-06 | Registry differs from bulk | 2 | Contradicted | Critical | Medium |
| B-07 | Surface relaxation | 2 | Unsupported | Critical | Medium |
| C-01 | Resistive transition | 1 | Supported | none | High |
| C-02 | Identical gaps | 2 | Supported | none | Medium |
| C-03 | Fitted Δ values | 2 | Partially Supported | Major | Medium |
| C-04 | BCS consistency | 1 | Partially Supported | Minor | High |
| D-01 | Gap variations | 2 | Partially Supported | Minor | Medium |
| D-02 | No relation to topography | 1 | Supported | none | Medium |
| D-03 | No misfit modulation | 2 | Supported | none | Medium |
| E-01 | Coherence across layers | 1 | Supported | none | Medium |
| E-02 | Proximity effect | 2 | Partially Supported | Minor | Medium |
| E-03 | No CDW complication | 2 | Partially Supported | Minor | Medium |
| E-04 | Atomic-scale picture | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Meetsma et al. 1989 | abstract | confirmed |
| C-002 | Sajan et al., arXiv:2603.05759 | full_text | confirmed |
| C-003 | Li et al. 2022 | full_text | confirmed |
| C-004 | Skelton et al. 2017 | abstract | confirmed |
| C-005 | Fang 2024 | abstract | confirmed for charge transfer and the scope of the study only |
| C-006 | Ivanova et al. 2026 | abstract | unverified for the coherence length |
| C-007 | Bai et al. 2018 | abstract | confirmed |
| C-008 | Guillamón et al. 2008 | abstract | confirmed |
| C-009 | (SnS)1.15TaS2 STS study, 2025/2026 | full_text | confirmed |
| C-010 | van Smaalen 1989 | abstract | confirmed |
| C-011 | Dynes et al. 1978 | metadata | unverified |

## Appendix C: Limits of this review

- Publisher pages for refs. [15], [20] were blocked; abstracts came from OpenAlex. Ref. [21] was checked for its record only; the coherence length in ref. [25] is unverified; ref. [14] was not opened.
- Checklist-card benchmark sources were not opened.
- The Edmond data deposit was not downloaded. No raw spectra or images were available.
- FFT radii, spectrum fits and map statistics are my re-analysis of figure bitmaps (about ±3 % in |g|); the fit assumes thermal broadening at 2.0 K and 0.042 mV rms modulation broadening.
- No supplementary material exists for this version.
- The bulk lattice constants (C-001) were read from the abstract, not the full paper.
- Sources read as abstracts only could not be checked for statements made in their bodies.
