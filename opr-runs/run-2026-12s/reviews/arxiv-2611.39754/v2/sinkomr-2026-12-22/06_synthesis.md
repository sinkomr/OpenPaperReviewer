# Review of "Reconciling γ-band Fermi-surface topologies in bilayer nickelate thin films: evidence for a three-dimensional Lifshitz transition"

| | |
|---|---|
| Paper | arXiv:2611.39754, v2 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports ARPES, transport and structural data on three-unit-cell La1.5Pr1.5Ni2O7 films on four substrates, plus one oxygen-deficient film, and argues that strain and oxygen content drive the dz² γ band through a three-dimensional Lifshitz transition. The growth characterisation, the superconducting transition on SrLaAlO4 only, the β-band trend with strain and the Hall signs stand. The Lifshitz transition does not. The two photon energies used as different kz sections, 75 and 153 eV, differ by about three whole periods of the crystal's kz repeat (2.97 to 3.07 with the paper's inner potential), so they sample nearly the same point of the band. The SrLaAlO4 film's γ crossing at 75 eV and its absence at 153 eV therefore cannot show a crossing that exists at some kz and not others, and the oxygen-deficiency comparison, made at 153 eV only, fails for the same reason.

**In plain language.** Changing the light energy in this experiment is meant to look at different depths of momentum inside the crystal. The two energies compared land on nearly equivalent spots, so seeing a feature with one and not the other says more about how strongly the light picks it up than about the band itself. The claimed change in the electrons' surface shape is not yet shown.

## 2. What the paper establishes

- The films are epitaxial and bilayer-like: in-plane coherence in reciprocal-space maps (A-01), 00l reflections (A-02), 2222 stacking in one STEM image (A-03), nominal strains (A-05).
- Superconducting onset near 30 K only for the SrLaAlO4 film (A-04); upturn and no transition for the oxygen-deficient film (D-01).
- The β band is nearly kz-independent (B-01), its crossing separation falls from tensile to compressive strain (C-01), and it barely changes with oxygen deficiency (D-02).
- The γ intensity is periodically modulated, as expected for bilayer interference (B-02, B-03).
- At 153 eV the SrLaAlO4 film shows no separate γ MDC peak, unlike the other films (C-06).
- The Hall coefficient is negative for the superconducting SrLaAlO4 film and positive for the other four (D-05), a clear and useful result.
- Literature statements on earlier thin-film and bulk results match the sources opened (E-03, E-04).
- Measuring resistance after ARPES on the films and cold vacuum transfer are good practice.

## 3. Main problems

### 3.1 Critical

#### I-1: The kz comparison cannot support a Lifshitz transition, by strain or by oxygen (C-09, C-11, D-04, E-01, B-04, B-05, C-10)

With kz = sqrt(0.2625(Ek + V0) − k∥²), V0 = 10 eV and Ek = hν − 4.4 eV (assumed work function), 75 and 153 eV sit at 4.59 and 6.44 Å⁻¹ at k∥ = 0.33 Å⁻¹. The crystal period at fixed k∥ is 4π/c = 0.60–0.62 Å⁻¹, which ref. [16] reports the γ dispersion follows [C-001]. The difference is 2.97 periods for STO and 3.07 for SrLaAlO4; over V0 = 5–20 eV it stays within 2.85–3.14. The residual offset is smaller than the expected final-state kz broadening [C-010] (assuming an escape depth near 5 Å). Using instead the 1.645 Å⁻¹ period drawn in Fig. 2a gives 1.13 periods, still nearly equivalent.

Consequences. The paper's own γ momenta agree at the two energies (0.31 and 0.33 Å⁻¹, Fig. 2g,h), so the stated "pronounced difference" is not there (B-04). Crossing at both does not show a crossing over the kz range (B-05, C-10). For SrLaAlO4, a crossing at 75 eV and none resolved at 153 eV is a difference between two near-equivalent points, so matrix element, background or lineshape effects are the live explanations (C-09, C-11). The oxygen-deficient film is compared with the superconducting film at 153 eV, although the latter already shows a γ crossing at the equivalent 75 eV (D-04). E-01 rests on these.

Independent reports on superconducting films on the same substrate find γ crossing at all kz [C-001], a γ pocket at 153 eV [C-003], or γ about 70 meV below EF [C-002]; none was made on these films.

What would resolve it: γ MDCs and EDCs at photon energies spread across one 4π/c period (for example within 65–90 eV), for each film with identical processing.

#### I-2: No downward shift of the γ band top with compression is measured (C-05)

The top lies above EF for the films that show crossings, so it is not measured there; the single value of about 50 meV below EF for SrLaAlO4 is in an unsupplied figure (C-07) and conflicts with the same film's 75 eV crossing. Slopes (Fig. 3f) do not fix a band energy, and the MDC positions show no steady trend: about 0.33 (STO), 0.32 (LSAT), 0.40 (LAO) and, in SrLaAlO4 at 75 eV, 0.33 Å⁻¹ (Figs. 2h, 3d, 3g). Because c differs between films, one photon energy is also not one reduced kz: at 153 eV STO and SrLaAlO4 are about 0.31 of a period apart. Needed: EDC-derived γ energies at equivalent kz for all films.

### 3.2 Major

#### I-3: γ kz dispersion is not quantified (B-07)

No γ kF or energy versus kz is extracted; the Fig. 2a contour is a guide following the intensity period. Dispersion itself is reported independently [C-001].

#### I-4: The Hall link to γ is a correlation (D-06)

RH is not monotonic with strain (LAO is highest), and in a multiband metal it depends on mobilities as well as carrier numbers. Needed: a multiband analysis or a controlled series.

#### I-5: The reconciliation of earlier reports is not shown (E-02)

Reports on superconducting films at the same strain disagree [C-001, C-002, C-003]. The paper notes that thin-film results differ and names strain, oxygen and kz, but does not compare reports at fixed strain or mention that ref. [16] finds a crossing at all kz. Strain and oxygen remain plausible sources of spread.

#### I-6: The 50 meV binding energy cannot be checked (C-07)

The figure holding it (S6) was not available.

## 4. Minor and cosmetic points

- C-02, C-03, C-12: rest on unsupplied supplementary figures.
- C-04: STO and LSAT slopes overlap; SrLaAlO4 slope comes from differently processed data.
- C-08: "clearly separated" overstates a broad shoulder.
- D-03: extra γ-like structure is visible, but fit components are not shown.
- B-06: the square α shape rests on a guide line.
- Refs. [6], [30], [39], [40] carry published corrections.

## 5. Concerns raised at intake

None (standard review).

## 6. References

Refs. [15], [29], [30], [31] support the literature spread they are cited for; [13], [14] (abstracts) support the bulk statement; [16] supports the γ kz dispersion but also reports an all-kz crossing that the paper does not discuss; [32] supports oxygen sensitivity and reports weight suppression, not a rigid shift. The published correction on [30] was not read.

## 7. Methods

Growth and structural characterisation are sound, with one caveat that replicate numbers are not given. The main gaps are the kz analysis (no reduction by the crystal period), MDC-only decisions on crossing with unequal background treatment, missing fit uncertainties, a single oxygen-deficient film without an oxygen measure, and single-carrier reading of Hall signs.

## 8. What would settle the open questions

1. γ spectra over one full kz period for each film (resolves I-1, with item 2 the minimum set).
2. EDC-derived γ energies at matched reduced kz for all films, with raw and background-subtracted data (I-2).
3. An oxygen series on one film.
4. Hall with magnetoresistance and a two-carrier fit.
5. Release of Figs. S1–S8 and data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-04: superconductivity only on SrLaAlO4 | established |
| B-07: γ has pronounced kz dispersion | established in part |
| C-01: β surface expands with compression | established |
| C-05: γ top shifts down with compression | not established |
| C-09: SrLaAlO4 γ crosses at only some kz | not established |
| C-10: other films cross at all kz | established in part |
| C-11: strain-driven 3D Lifshitz transition | not established |
| D-04: oxygen tunes across the same boundary | not established |
| D-06: Hall response linked to γ | established in part |
| E-01: two distinct tuning knobs for γ topology | not established |
| E-02: framework reconciles reports | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | films fully strained | 1 | Supported | none | Medium |
| A-02 | n = 2 phase only | 1 | Supported | none | Medium |
| A-03 | 2222 stacking | 1 | Supported | none | High |
| A-04 | SC only on SLAO | 1 | Supported | none | High |
| A-05 | nominal strains | 1 | Supported | none | Medium |
| B-01 | β quasi-2D | 2 | Supported | none | Medium |
| B-02 | 1.645 Å⁻¹ period | 2 | Supported | none | Medium |
| B-03 | bilayer interference | 2 | Supported | none | Medium |
| B-04 | γ kF differs 75 vs 153 eV | 2 | Contradicted | Major | High |
| B-05 | STO γ spans kz | 2 | Partially Supported | Major | High |
| B-06 | square α pocket | 1 | Partially Supported | Minor | Medium |
| B-07 | γ pronounced 3D | 2 | Partially Supported | Major | Medium |
| C-01 | β expands | 2 | Supported | none | Medium |
| C-02 | DFT agreement | 1 | Cannot Evaluate | Minor | High |
| C-03 | β not strictly 2D | 2 | Cannot Evaluate | Minor | High |
| C-04 | γ slope falls | 2 | Partially Supported | Minor | Medium |
| C-05 | γ top lowers | 2 | Unsupported | Critical | Medium |
| C-06 | no γ peak at 153 eV | 2 | Supported | none | Medium |
| C-07 | γ top −50 meV | 2 | Cannot Evaluate | Major | High |
| C-08 | γ crossing at 75 eV | 2 | Partially Supported | Minor | Medium |
| C-09 | γ crosses at some kz only | 3 | Unsupported | Critical | High |
| C-10 | others cross at all kz | 2 | Partially Supported | Major | High |
| C-11 | 3D Lifshitz transition | 3 | Unsupported | Critical | High |
| C-12 | LAO modulation | 1 | Cannot Evaluate | Minor | High |
| D-01 | O-def insulating upturn | 1 | Supported | none | High |
| D-02 | β kF similar | 1 | Supported | none | Medium |
| D-03 | O-def γ peaks | 2 | Partially Supported | Minor | Medium |
| D-04 | O tunes across boundary | 3 | Unsupported | Critical | High |
| D-05 | Hall signs | 2 | Supported | none | Medium |
| D-06 | Hall linked to γ | 2 | Partially Supported | Major | Medium |
| E-01 | two tuning knobs | 2 | Unsupported | Critical | High |
| E-02 | reconciles reports | 2 | Partially Supported | Major | Medium |
| E-03 | thin-film spread | 1 | Supported | none | High |
| E-04 | bulk below EF | 1 | Supported | none | Medium |
| E-05 | γ maybe relevant to SC | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Li, Y. et al., Three-Dimensional Electronic Structures in Superconducting Ruddlesden-Popper Bilayer Nickelate Films (2026) | full_text | confirmed |
| C-002 | Wang, B. Y. et al., Electronic structure of compressively strained thin film La2PrNi2O7 (2025) | full_text | confirmed |
| C-003 | Nie, Z. et al., Superconductivity and Electronic Structures of Nickelate Thin Film Superstructures (2025) | full_text | confirmed |
| C-004 | Li, P. et al., Angle-resolved photoemission spectroscopy of superconducting (La,Pr)3Ni2O7/SrLaAlO4 heterostructures (2025) | full_text | confirmed |
| C-005 | Sun, W. et al., Observation of superconductivity-induced leading-edge gap in Sr-doped La3Ni2O7 thin films (2025) | full_text | confirmed |
| C-006 | Miao, Y. et al., Electronic structures across superconductor-insulator transition in Ruddlesden-Popper bilayer nickelate films (2025) | full_text | confirmed |
| C-007 | Wang, Z. et al., Electron-like high-temperature superconductivity induced by compressive strain in La2PrNi2O7 thin films (2026) | full_text | confirmed |
| C-008 | Yang, J. et al., Orbital-dependent electron correlation in double-layer nickelate La3Ni2O7, Nat. Commun. 15, 4373 (2024) | abstract | confirmed |
| C-009 | Li, Y. et al., Electronic Correlation and Pseudogap-Like Behavior of High-Temperature Superconductor La3Ni2O7, Chin. Phys. Lett. 41, 087402 (2024) | abstract | confirmed |
| C-010 | Strocov, V. N., Intrinsic accuracy in 3-dimensional photoemission band mapping (2003) | full_text | confirmed |
| C-011 | Ryee, S. et al., Superconductivity Governed by Janus-Faced Fermiology in Strained Bilayer Nickelates, Phys. Rev. Lett. 135, 236003 (2025) | abstract | confirmed |
| C-012 | Le, C. et al., Opposite-Mirror-Parity Scattering as the Origin of Superconductivity in Strained Bilayer Nickelates (2025) | full_text | confirmed |

## Appendix C: Limits of this review

- Supplementary Figs. S1–S8 were not available; no raw data.
- Sources [C-001] to [C-007], [C-010], [C-012] were read from preprints in relevant passages only; [C-008], [C-009], [C-011] as abstracts. The published correction to the journal version of [C-002] was not read.
- The kz argument uses a free-electron final state and an assumed work function of 4.4 eV; no experimental kz periodicity was fitted from the paper's data.
- Values read from plots carry the stated reading uncertainties.
