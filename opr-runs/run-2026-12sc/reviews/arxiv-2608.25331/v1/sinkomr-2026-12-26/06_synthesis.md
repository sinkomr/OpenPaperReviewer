# Review of "Realization of Air-Stable Two-Dimensional Superconductor Nb2Pd3Te5 With Quasi-One-Dimensional Pair Density Modulation"

| | |
|---|---|
| Paper | arXiv:2608.25331v1 (listing: Advanced Materials e74711, doi:10.1002/adma.74711) |
| Notices on the paper | none found on the arXiv listing or Crossref; publisher page not accessible |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports molecular-beam-epitaxy growth of monolayer and bilayer Nb2Pd3Te5 on HOPG, chain-dependent electronic states, a superconducting gap below about 0.6 K, a quasi-1D pair density modulation and strong air stability. The film growth, the stripe structure and electronic anisotropy, and a temperature-dependent gap on bilayer are reasonably shown. The title's pair density modulation is not: it rests on one 2.5 nm linecut, and the values plotted in Fig. 3f barely correlate with the topography over the whole line and are anticorrelated over its first 1 nm, contrary to the stated alignment. The air-stability case is weakened because two Raman traces labelled as different exposure times share data over much of their range, the STM images were taken after a 523 K anneal, and neither superconductivity nor any bilayer was tested after exposure.

**In plain language.** The authors made an ultrathin crystal that becomes superconducting very close to absolute zero. The evidence that its superconducting strength rises and falls in step with the atomic stripes is not convincing, and the figure partly shows the opposite. The evidence that it survives in air is narrower than the wording suggests, and one graph needs to be checked against the raw data.

## 2. What the paper establishes

- Islands one and two layers thick with stripe periods matching the expected lattice (A-01, A-04).
- Chain-dependent local density of states and a stripe-like electronic pattern, plus added intensity at a 1L–2L step (B-03, B-05, B-06).
- A gap-like, particle–hole symmetric feature on bilayer that shrinks with temperature and vanishes near 0.6 K (C-01). The electronic temperature (~138 mK) was calibrated and reported.
- The gap is measured on bilayer; no monolayer spectrum is reported (C-02, supported as written for an atomically thin film).
- Monolayer islands keep their stripes after about a day in air followed by annealing (E-04, in part).

## 3. Main problems

### 3.1 Critical

#### I-1: The pair density modulation and its link to the lattice are not shown (D-03, D-05, D-02, D-04)

Review calculation from values read off Fig. 3f (20 points, reading uncertainty about ±2 pm and ±2 µeV): the Pearson correlation between height and gap is +0.26 over the whole line, −0.75 over the first nine points (0–1.04 nm; −0.36 after detrending) and +0.60 over the rest; between about 1.3 and 2.2 nm several maxima and minima do coincide. The split point was chosen after seeing the data. At 0.52 nm (height minimum) Δ ≈ 69 µeV, while at 0.78 nm (height maximum) Δ ≈ 53 µeV. Taken as a statement about the line, that gap maxima and minima follow the topography is contradicted by the plotted data (D-03, Medium confidence). The line is 2.5 nm long, about 1.3 unit cells of c = 1.87 nm, so periodicity cannot be established (D-05). The fitted gaps themselves depend on unreported Dynes broadening and background, and several fits do not reach the data's outer maxima (D-02). The NbTe2 comparison is in a missing supplementary figure and in a different material (D-04). Lattice-scale gap modulation exists elsewhere [C-008, C-009], so the effect is possible; it has not been demonstrated here.

![Fig. 3f: height and fitted gap along one linecut](figures/fig3f.png)

*What to look at: between about 0.5 and 1.0 nm the height is high while the gap is at its minimum. From Fig. 3f of Wang et al., arXiv:2608.25331v1; cropped.*

### 3.2 Major

#### I-2: Two Raman traces share data, so the air-exposure series cannot be read as shown (E-03, E-07)

After a single vertical shift, the "1 hour" and "3 days" traces of Fig. 4e coincide point for point below about 100 cm⁻¹ and above about 180 cm⁻¹, noise included, and differ between. Separate acquisitions would not do this. The review does not know how this arose; raw files would show which trace is which. No unexposed monolayer spectrum is given, and the caption names a 1-day spectrum that is not plotted. The conclusion that the material is more stable than most 2D superconductors has no comparison behind it (E-07).

![Fig. 4e traces overlaid](figures/fig4e_overlay.png)

*What to look at: purple marks where the two traces coincide. From Fig. 4e of Wang et al., arXiv:2608.25331v1; cropped, the "3 days" trace (red) shifted vertically onto the "1 hour" trace (blue) and recoloured.*

#### I-3: Air stability is shown only for annealed monolayer structure (E-01, E-04, E-05, E-06)

Methods (p. 13) state that exposed samples were degassed at about 523 K before STM, which the results and captions omit; the "clean" surfaces are therefore not the as-exposed ones (E-01, E-04). No bilayer exposure data are shown, although the abstract names both (E-05). The paper itself says superconductivity after exposure was not verified (p. 11) but still calls the material an air-stable superconductor (E-06). Imaging without anneal, XPS, and gap spectroscopy after exposure would settle it.

## 4. Minor and cosmetic points

- A spectrum on a monolayer would show whether superconductivity reaches single layers; all millikelvin data are on bilayer.
- "Clean condensate and high sample homogeneity" is not established: zero-bias conductance ≈0.56 and peaks ≈1.11 need Γ ≈ 80 µeV against Δ = 121 µeV in an s-wave Dynes estimate at 138 mK (a nodal gap or modulation broadening could also contribute), and fitted gaps span 46–107 µeV (C-04).
- Fig. 3b fits have differently sloped backgrounds and miss data outside the dip, so a one-parameter description is not shown (C-05).
- The NbTe2 comparison could not be checked (D-04).
- The text says P2 and P4 are enhanced on T-chains; Fig. 2b shows them on H-chains (B-02).
- LEED shows rings, not sharp spots (A-02), and cannot exclude a CDW (B-04).
- Step height does not establish weak substrate coupling (A-03); the substrate is called both graphene and HOPG.
- The image simulation is not described and there is no composition measurement (A-05).
- 1L/2L spectral identity holds only at large energy scale (B-01).
- Δ = 121 µeV and Tc ≈ 613 mK lack uncertainties; Tc is better read as 0.5–0.6 K (C-03, C-06).
- 2Δ/kBTc = 4.58 follows from the quoted values but ranges from 1.7 to 4.1 with the linecut gaps; no phonon evidence (C-07). Dimensional suppression of Tc is untested (C-08).
- Gaps are seen at all 20 positions, but one short line does not show global uniformity (D-01).
- Fig. 4b stripes measure 2.26 ± 0.06 nm against 1.87 nm; check the scale bar or calibration (E-02).
- Ref. [40] reports no anisotropic properties (F-01); ref. [38] shows non-bulk quasi-1D samples (F-02); the platform claim is untestable as worded (F-04).
- Cosmetic: the lowest temperature is 10 mK in text and caption and 5 mK in Fig. 3b; text gives Raman modes at 83 and 193 cm⁻¹ while the figure guides sit near 85 and 196; error bars are attributed to "BCS fitting".

## 6. References

Ref. [40] supports the bulk Tc and structure but not the anisotropy wording (C-001). Ref. [36] supports the NbTe2 gap and stripe order, not the unshown null (C-003). Refs. [45], [46] do not establish phonon coupling in this material (C-005, C-006). Ref. [47] supports the stripe phase and the pair-density-wave suggestion (C-004). Ref. [49] concerns the sister compound (C-007). All were read as preprints or open copies.

## 7. Methods

Sound: calibrated electronic temperature, matching lattice periodicities, temperature dependence of the gap. Gaps: unreported fit parameters and setpoints, a single linecut, annealing before air-stability imaging, no composition analysis, data only on request.

## 8. What would settle the open questions

1. **(Resolves I-1)** Gap maps over many unit cells, several areas and tips, with peak-position gaps, Fourier analysis and setpoint tests.
2. Raw Raman files for every exposure time and an unexposed reference.
3. Gap spectroscopy and XPS after air exposure without annealing, on monolayer and bilayer.
4. Millikelvin spectra on monolayer; magnetic-field dependence.
5. All Dynes parameters and residuals.

Item 1 is the smallest set resolving the Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: 1L and 2L films grown | established |
| B-06: quasi-1D electronic anisotropy | established |
| C-01: superconducting gap on bilayer closing near 0.6 K | established |
| C-02: superconductivity in the atomically thin material | established (bilayer) |
| D-03: gap maxima and minima follow topography | contradicted |
| D-05: quasi-1D pair density modulation state | not established |
| E-04: monolayer undamaged by air | established in part |
| E-06: air-stable atomically thin superconductor | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Growth of 1L and 2L films | 2 | Supported | none | Medium |
| A-02 | LEED sharpness and crystal quality | 1 | Partially Supported | Minor | High |
| A-03 | Height and substrate coupling | 2 | Unsupported | Minor | Medium |
| A-04 | Stripe period of 1.87 nm | 1 | Supported | none | High |
| A-05 | Simulation confirms the phase | 2 | Partially Supported | Minor | Medium |
| B-01 | 1L and 2L spectra nearly identical | 2 | Partially Supported | Minor | Medium |
| B-02 | Which chain carries P2 and P4 | 1 | Contradicted | Minor | High |
| B-03 | Unoccupied states on H chains | 1 | Supported | none | Medium |
| B-04 | No CDW spots in LEED | 2 | Unsupported | Minor | Medium |
| B-05 | Edge state at the 1L–2L step | 1 | Supported | none | Medium |
| B-06 | Quasi-1D electronic anisotropy | 2 | Supported | none | Medium |
| C-01 | Gap closing with temperature | 2 | Supported | none | Medium |
| C-02 | Superconductivity "in the atomically-thin" material | 2 | Supported | none | Medium |
| C-03 | Δ ≈ 121 µeV from a Dynes fit | 1 | Partially Supported | Minor | Medium |
| C-04 | Clean condensate and homogeneity | 2 | Unsupported | Minor | Medium |
| C-05 | Single-parameter Dynes fits at all temperatures | 2 | Unsupported | Minor | Medium |
| C-06 | Tc ≈ 613 mK | 1 | Partially Supported | Minor | High |
| C-07 | Coupling strength from 2Δ/kBTc | 2 | Unsupported | Minor | High |
| C-08 | Tc suppression from dimensionality | 2 | Unsupported | Minor | Medium |
| D-01 | Gaps at all positions | 2 | Partially Supported | Minor | High |
| D-02 | Gap magnitude varies in space | 2 | Partially Supported | Major | Medium |
| D-03 | Gap follows topography | 3 | Contradicted | Critical | Medium |
| D-04 | No modulation in NbTe2 | 2 | Cannot Evaluate | Minor | Medium |
| D-05 | Quasi-1D pair density modulation state | 3 | Unsupported | Critical | Medium |
| E-01 | Clean surface after 1 h in air | 2 | Partially Supported | Major | High |
| E-02 | Stripes identical after air | 1 | Contradicted | Minor | Medium |
| E-03 | Raman unchanged in air | 2 | Unsupported | Major | High |
| E-04 | Monolayer undamaged by air | 2 | Partially Supported | Major | High |
| E-05 | Bilayer air stability | 2 | Unsupported | Major | High |
| E-06 | Air-stable atomically thin superconductor | 2 | Partially Supported | Major | High |
| E-07 | More stable than most 2D superconductors | 2 | Unsupported | Major | Medium |
| F-01 | Bulk reference | 1 | Partially Supported | Minor | High |
| F-02 | Previous work limited to bulk | 2 | Partially Supported | Minor | Medium |
| F-03 | KTaO3 stripe phase and PDW | 1 | Supported | none | Medium |
| F-04 | Robust and versatile platform | 1 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Higashihara et al. 2021 | full text (preprint/open copy) | confirmed |
| C-002 | Zhang et al. 2018 | full text (preprint/open copy) | confirmed |
| C-003 | Zhang et al. 2025 | full text (preprint/open copy) | confirmed |
| C-004 | Liu et al. 2021 | full text (preprint/open copy) | corrected |
| C-005 | Chen et al. 2021 | full text (preprint/open copy) | confirmed |
| C-006 | Lanzara et al. 2001 | full text (preprint/open copy) | confirmed |
| C-007 | Sun et al. 2023 | full text (preprint/open copy) | confirmed |
| C-008 | Kong et al. 2025 | full text (preprint/open copy) | confirmed |
| C-009 | Cheng et al. 2025 | full text (preprint/open copy) | confirmed |

## Appendix C: Limits of this review

- Supplementary Figures S1–S7 were not obtained: none on arXiv, and the publisher page returned HTTP 403. D-04 is Cannot Evaluate; the growth, map and NbTe2 statements are judged without them.
- The published Advanced Materials text was not read; it may differ from arXiv v1, including in the figures.
- Values from figures were read from rendered panels; the correlation, stripe-spacing and trace-overlay results are the review's own image measurements.
- The Dynes estimate assumes an isotropic s-wave form, unit normal-state level and 138 mK thermal smearing.
- Most sources were read as preprints. Core-checklist benchmark sources are the method's own and were not re-opened, and no claim or finding rests on them.
