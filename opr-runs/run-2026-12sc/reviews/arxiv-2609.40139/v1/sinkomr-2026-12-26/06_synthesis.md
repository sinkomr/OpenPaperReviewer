# Review of "Electronic Reconstruction across the Tilt-Free Transition in La3Ni2O7"

| | |
|---|---|
| Paper | arXiv:2609.40139v1 |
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

The paper reports ab-plane reflectivity of La3Ni2O7 from 296 to 723 K, across the structural transition near 544 K, plus Raman spectra. The measured changes are large and visible in the raw reflectivity: a minimum near 1900 cm⁻¹ fills in, and weight moves from above about 1 eV to below it. What does not hold is the interpretation. The "merging" of two interband excitations exists in a seven-component fit that misses the data on the low-frequency side of those two, and the two components become numerically identical at high temperature. Their assignment to bonding-to-antibonding Ni 3dz2 transitions conflicts with the in-plane selection rule of the bilayer. So the conclusion that the 3dz2 states are reconstructed is not shown.

**In plain language.** The researchers heated a nickel oxide crystal and watched how it reflects light. The reflection clearly changes. The explanation given in terms of particular electron states does not follow from the measurement. Some numbers also disagree between figures and with an earlier study.

## 2. What the paper establishes

- Temperature-dependent reflectivity changes from the mid-infrared to 3.2 eV, with a crossing near 8000 cm⁻¹ (A-04, A-05, A-07, B-01).
- Weight moves from 1–3.2 eV toward below 1 eV (B-02). The transfer is partial, as the paper says: 33 of the 72 meV lost reappear.
- Within the measured range, weight below 8000 cm⁻¹ rises and weight above it falls, the latter smoothly; the pattern does not depend on the 8000 cm⁻¹ boundary (B-04, B-06).
- The low-frequency (below 1000 cm⁻¹) weight changes little compared with the finite-energy changes (C-04).
- Raman modes of the tilted phase soften and vanish near 540 K, an in-situ marker that the transition was crossed (A-09).
- The fitted L5 weight falls by a factor of 1.65 within the model (C-03), and the red-region change matches the reported colour change (A-08).
- Taking references at every temperature is a sound practice for tracking changes.

## 3. Main problems

### 3.1 Critical

#### I-1: The two-excitation merging and the 3dz2 reconstruction are not shown (C-01, D-04, D-02)

**Data versus model.** At 296 K the data have one peak near 4000 cm⁻¹; L2 is a small component under L3. The fit gives R = 0.22 at its minimum against 0.15 measured, and σ1 ≈ 0.12 against ≈ 0 kS/cm near 2300 cm⁻¹ (Fig. S4). At high temperature L2 and L3 have identical ω0, ωp and Γ; only ωp,2² + ωp,3² is then fixed by data, so their equal values and small error bars need a constraint or explanation that is not given. No alternative model is tested. The paper calls the decomposition phenomenological (p.4), but its Abstract and Summary state the merging without that caveat.

**Selection rule (derivation by this review).** All three candidate structures keep a mirror plane through the inner apical oxygen. Bonding dz2 is even, antibonding odd, and an in-plane electric field is even, so the in-plane transition between them vanishes on the mirror-invariant k planes. A DFT+U study [C-002] puts these transitions in the c-axis response and assigns the main in-plane peaks to dx2−y2 ↔ dz2. The argument would weaken if strong parity mixing (disorder) or c-axis leakage were shown.

**To resolve.** Refit with parameter correlations and a 5-oscillator alternative; compute in-plane σ1 with matrix elements for both structures.

### 3.2 Major

#### I-2: Band assignments without a calculation, and a bonding splitting in a one-band cell (D-01, D-03)

The six assignments are arrows placed on a band structure, with no calculated σ1 or matrix elements; a computed decomposition [C-002] gives mixed-orbital transitions instead (D-01).

Fmmm and I4/mmm hold one bilayer per primitive cell, so one bonding and one antibonding dz2 band. The doubled bands of the tilted cell are folded copies that merge. L1 cannot be a transition between two bonding branches that split further above the transition, yet it persists and grows. An unfolded calculation would settle what L1 is.

#### I-3: How much of the change belongs to the transition (B-05)

The loss above 8000 cm⁻¹ is smooth through 544 K, as the paper says, and about 42 of its 72 meV accumulate below 530 K. The low-energy rise does accelerate between about 470 and 620 K, so part of the change can be tied to the transition, but not the whole multi-eV reorganization. A thermal baseline would separate the two.

#### I-4: Measurement reliability (A-03, A-06)

No cycling or before/after data are shown for crystals heated to 723 K in N2 (oxygen loss is this review's untested hypothesis). The spectrum also differs from an independent ab-plane study of the same compound, not cited [C-008, read as preprint]. At 300 K it has about 0.25 kS/cm at 1600 cm⁻¹ (about 0.1 here) and 2 mΩ·cm resistivity (about 0.47 mΩ·cm implied by the Drude fit here). At 150 K it has no near-zero σ1 near 2300 cm⁻¹ and only a weak shoulder, not a 0.5 kS/cm peak, near 4000 cm⁻¹. Sample differences could explain this; nothing in the paper decides.

#### I-5: Significance statements (E-01, E-02)

With the orbital identification not shown, the link to pairing-relevant states is a possibility rather than a result. The paper also reports behaviour opposite to high pressure, so the high-temperature phase is a comparison point, not a reference for the superconducting state.

## 4. Minor and cosmetic points

- A-01: 15 meV is 83 µm wavelength on 40–50 µm crystals; Γ_D = 93 cm⁻¹ is below the lowest frequency.
- A-02: no correction for aluminum's 1.5 eV absorption [C-009, abstract only] is described.
- A-10, A-11: ref [8] does not assign the 360 and 565 cm⁻¹ modes as tilt modes; no Fano fits are shown.
- B-03: the "step" is a broad rise over about 150 K. B-07: no UV enhancement is observed.
- C-02: "5 times" for L2 follows from Fig. 3(b) only with a reference near 450 K, which is not stated (7 from 296 K), and Fig. S6(b) plots about 1.0 and 0.1 meV for L2 at 296 and 373 K where Fig. 3(b) implies 3.6 and 4.6. L2 and L3 gain most in either case.
- D-05: the pressure/temperature Drude explanation builds on the scheme of I-1 and I-2.
- F-05: a larger antibonding splitting was not found in the cited sources.
- F-07: [18] is a cuprate study and does not give the La3Ni2O7 spacing; its journal is Phys. Rev. Research.
- "Four" spectral ranges (p.1) against "three" setups (SI B); reference [15] has a placeholder URL.

## 6. References

[9] supports its uses. [20] supports its statement. [10], [11], [1], [7] support in part. [8] does not support the mode assignment as worded. [18] supports only the formula. [19] is the fitting software's source. The other references were checked by DOI record only, without reading.

## 7. Methods

Reference spectra at each temperature and windowed spectral-weight integration are sound. Gaps: reference correction, aperture and surface details; stability data; extrapolation sensitivity; fit uniqueness and parameter tables; selection rules; Raman fits; no data statement.

## 8. What would settle the open questions

Smallest set for the Critical findings: (1) and (2).

1. Refit with residuals, correlations, phonon terms and a 5-oscillator alternative; publish parameter tables and correct Fig. S6.
2. Calculated in-plane σ1 with matrix elements, tilted and tilt-free; or c-axis polarized spectra.
3. Heating/cooling and before/after overlays; transport on the same batch.
4. Corrected or in-situ-evaporated reference on a larger crystal.
5. Ellipsometry to 5–6 eV versus temperature.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: broad redistribution of spectral weight | established |
| B-02: transfer from 1–3 eV to below 1 eV | established (partial transfer, as the paper states) |
| B-05: the transition drives the reorganization | established in part |
| C-01: two interband excitations merge | not established |
| D-04: reconstruction of 3dz2 states | not established |
| E-01: route to reorganizing pairing-relevant states | established in part |
| E-02: ambient-pressure reference for the superconducting state | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Spectral coverage | 1 | Partially Supported | Minor | Medium |
| A-02 | Reference calibration | 1 | Partially Supported | Minor | Medium |
| A-03 | Reproducibility and no degradation | 2 | Unsupported | Major | High |
| A-04 | Metallic low-frequency limit | 1 | Supported | — | Medium |
| A-05 | Low-temperature depletion fills on heating | 2 | Supported | — | Medium |
| A-06 | Structures in the room-temperature conductivity | 2 | Partially Supported | Major | Medium |
| A-07 | Crossing near 8000 cm-1 | 1 | Supported | — | High |
| A-08 | Red-region variation and colour change | 1 | Supported | — | Medium |
| A-09 | Raman redshift | 1 | Supported | — | High |
| A-10 | Tilt modes vanish at Tst | 2 | Partially Supported | Minor | Medium |
| A-11 | Fano asymmetry | 2 | Partially Supported | Minor | Medium |
| B-01 | Broad redistribution | 2 | Supported | — | Medium |
| B-02 | Transfer from 1-3 eV to below 1 eV | 2 | Supported | — | Medium |
| B-03 | Step-like enhancement | 2 | Partially Supported | Minor | High |
| B-04 | Smooth high-energy loss | 2 | Supported | — | High |
| B-05 | Transition drives the reorganization | 2 | Partially Supported | Major | High |
| B-06 | Robust to the 8000 cm-1 boundary | 1 | Supported | — | High |
| B-07 | Extends beyond 3.2 eV | 2 | Partially Supported | Minor | Medium |
| C-01 | Two excitations converge and merge | 2 | Unsupported | Critical | Medium |
| C-02 | L2 and L3 spectral-weight factors | 2 | Partially Supported | Minor | High |
| C-03 | L5 loses weight | 2 | Supported | — | Medium |
| C-04 | Finite-energy rather than Drude | 2 | Supported | — | Medium |
| D-01 | Six Lorentzians assigned | 2 | Unsupported | Major | Medium |
| D-02 | Merging means antibonding degeneracy | 2 | Contradicted | Major | Medium |
| D-03 | Bonding splitting grows | 2 | Contradicted | Major | High |
| D-04 | Reconstruction of 3dz2 states | 2 | Unsupported | Critical | Medium |
| D-05 | Contrast with pressure explained | 2 | Unsupported | Minor | Medium |
| D-06 | Pressure contracts, heating expands | 1 | Supported | — | Medium |
| E-01 | Route to reorganizing relevant degrees of freedom | 2 | Partially Supported | Major | Medium |
| E-02 | Ambient-pressure reference | 2 | Partially Supported | Major | Medium |
| F-01 | Phase boundaries | 1 | Supported | — | High |
| F-02 | Pressure Drude enhancement | 1 | Supported | — | High |
| F-03 | Hundred-fold rise | 1 | Supported | — | High |
| F-04 | DFT+U bonding states | 1 | Supported | — | Medium |
| F-05 | High-pressure band calculations | 2 | Partially Supported | Minor | Medium |
| F-06 | Theory of J⊥ | 1 | Supported | — | High |
| F-07 | Interlayer spacing | 1 | Partially Supported | Cosmetic | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | B. Michon et al., doi:10.1103/832c-p7qj | full_text | confirmed |
| C-002 | B. Geisler et al., doi:10.1038/s41535-024-00690-y | full_text | confirmed |
| C-003 | J. Yang et al., doi:10.1038/s41467-024-48701-7 | full_text | confirmed |
| C-004 | H. Zhang et al., arXiv:2511.15265 | full_text | confirmed |
| C-005 | H. Sun et al., doi:10.1038/s41586-023-06408-7 | full_text | confirmed |
| C-006 | B. Geisler et al., doi:10.1038/s41535-024-00648-0 | full_text | confirmed |
| C-007 | H. Yang and Y.-H. Zhang, doi:10.1103/btb3-gww3 | full_text | confirmed |
| C-008 | Z. Liu et al., doi:10.1038/s41467-024-52001-5 | full_text | confirmed |
| C-009 | D. Y. Smith and B. Segall, doi:10.1103/PhysRevB.34.5191 | abstract | confirmed |
| C-010 | B. Michon et al., doi:10.1103/PhysRevResearch.3.043125 | full_text | confirmed |
| C-011 | A. B. Kuzmenko, doi:10.1063/1.1979470 | full_text | confirmed |

## Appendix C: Limits of this review

- No raw spectra or fit files; values were read from figures (±100 cm⁻¹ on ωp, about ±0.5–1 meV on weights). The fit was not repeated.
- Published versions of the sources were not opened; preprints were read, several only in the relevant passages.
- [C-009] abstract only; [2]–[6], [12]–[14], [16], [17] checked as records only (no finding rests on them).
- No source on oxygen loss in N2 was found; that point is a hypothesis.
- No high-temperature optics from another group was found (limited search).
