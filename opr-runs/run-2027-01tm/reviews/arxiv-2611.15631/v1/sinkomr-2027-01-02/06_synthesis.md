# Review of "Cation-intermixing driven evolution from a narrow avoided crossing to an enlarged inverted gap in Ge2Bi2Te5"

| | |
|---|---|
| Paper | arXiv:2611.15631v1 |
| Notices on the paper | none found |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | claude-sonnet-5-6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper grows Ge2Bi2Te5 from the melt and by vapour transport, refines the Ge/Bi site occupancies, measures the occupied bands by ARPES and uses DFT to argue that cation intermixing turns a several-meV avoided crossing into a much larger inverted gap within one strong topological phase. The intermixing is well established. The electronic-structure story is a calculated trend: the measurements do not see the gap, the comparison with calculation is qualitative (its one quantitative figure does not follow its own definitions), and the model used to build disorder into the calculation is not stated. The plotted gaps also show one band-edge gap closing to about 0.03 eV and reopening where the orbital character reverses, and no parity or Wannier-centre data are shown to rule out a change of topology there. No finding is rated Critical, because a narrower form of each headline claim survives.

**In plain language.** The crystals really do have germanium and bismuth atoms swapped between layers. Computer calculations suggest this swapping changes the electronic properties. The experiments shown cannot yet confirm that, and several figures and statements disagree with each other.

## 2. What the paper establishes

- Ge2Bi2Te5 crystals from both routes have strongly mixed Ge/Bi cation layers, with Bi favouring the outer layer (A-01, A-05, A-06). The occupancy tables are complete and Ge/Bi X-ray contrast is large.
- Layered nonuple structure with the expected step height (A-04).
- The Hall data reproduce on recomputation: in the Bridgman crystal the carrier density changes by about 30 % with temperature while the mobility barely changes (B-03).
- Within the calculation as reported, the gap along the chosen path grows as intermixing increases (D-04), with orbital inversion at Γ for all α and at Z for α ≤ 0.5 (E-04). The 25 % exchange at α = 0.5 is correct (D-09).
- ARPES measures photon-energy dependence as well as dispersion, and the upper valence bands qualitatively resemble the calculation at intermediate disorder (in narrowed form: D-02, C-04).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The measurements do not yet test the calculated disorder dependence (D-02, D-03, D-11)

The calculations are overlaid on ARPES after a rigid energy shift of about 0.3 eV that is not stated. Fig. 2S(a) defines Δ_I = max E(a) − min E(b1) and Δ_II = max E(b1) − min E(b1). From Fig. 2a these are about 0.64 and 0.24 eV, but Fig. 2S(b) plots about 0.16 and 0.41 eV as both experiment and calculation, so the stated quantitative agreement cannot be checked (the values may be correct under other definitions). The visible difference between the two samples is mainly an offset in E_F, consistent with their 4.3-fold difference in hole density (Table II), so a difference caused by α is not isolated. **Resolve:** corrected Fig. 2S with listed band positions; fitted dispersions against every α with one stated shift.

#### I-2: The gap evolution needs narrowing and evidence (D-07, D-08)

![Fig. 5g of the paper](figures/fig5g.png)

*The curve labelled Δ_Γ falls from 0.13 to 0.03 eV before rising. From Fig. 5g of Frolov et al., arXiv:2611.15631v1; cropped and resized.*

One of the two band-edge gaps does not grow gradually: it reads 0.132, 0.128, 0.03, 0.10, 0.195, 0.43 eV for α = 1 to 0 (calculation from the plot, about ±0.005 eV). Comparison with Figs. 4e and 5c shows that the Γ and Z labels in Fig. 5g are interchanged (D-06), so this is the gap at Z, where the orbital character reverses. The text's growth of the inverted gap "at both the Γ and Z points" does not hold at Z for α ≥ 0.75, where nothing is inverted (D-05, minor on its own). The ordering at Z flips between α = 0.75 and 0.41, and six α values do not exclude a closing there; linear extrapolation of either side reaches zero between about 0.42 and 0.54. The surface-projected gap at α = 0 (about 0.1 eV, Fig. 3a) is also well below the 0.35 eV path minimum, so the chosen path may not contain the global gap. The "several meV" ordered gap comes with no stated k sampling or van der Waals treatment, and an independent calculation for the ordered stacking finds about 50 meV [C-001]. **Resolve:** a fine α grid with signed, parity-resolved gaps over the whole zone, and the ordered gap checked against functional and structure.

#### I-3: The invariant across disorder is asserted (E-01, E-05)

(1;000) for every α is stated with no Wannier-centre plot or parity table, and the supplement's "Topological characterization" section is empty. The paper notes that the orbital colouring would suggest a transition and answers that the states at Z "apparently" share an irreducible representation. Parity eigenvalues can be computed directly and are not given. The listed TRIM points also treat two equivalent M points as distinct and omit (½,0,½) (E-03). For the ordered crystal the strong topological phase has independent support [C-001]. **Resolve:** parities at Γ, A, M, L and Wannier-centre evolution for each α.

#### I-4: The central evolution and its mechanism are calculated, not demonstrated (E-09, E-06)

Both measured crystals (α ≈ 0.41 and 0.32) lie on the same side of the stated crossover, and occupied-state ARPES cannot see the gap. How disorder was modelled is not stated, so the calculated trend cannot be reproduced. No Bi-resolved band-edge weight against α is shown, Fig. 4 covers α = 0.41 only, and moving Bi to M1 takes it from M2. **Resolve:** state and test the disorder model; Bi-projected weights against α; gaps with spin–orbit strength varied separately; a measurement of the gap.

#### I-5: Control of disorder by growth rests on two crystals (E-10)

The two routes differ in several conditions at once, one crystal each is refined, the difference in α is about 2.5 standard uncertainties, and neither crystal has α above 0.5. **Resolve:** a growth or annealing series with several crystals per condition.

## 4. Minor and cosmetic points

- The vapor crystal is the **more** hole-doped one (Table II, Fig. 2), not the less (B-01).
- The melt crystal has no Ge excess (Ge1.99Bi2.01), so Ge-on-Bi antisites cannot be its net hole source (B-02).
- Table 2S gives α = 0.32 ± 0.025 for CVT, not 0.31(1); the melt value is 0.41 ± 0.023 (A-08). The difference is modest (A-07), microscopy does not compare the samples (A-09) and attributing it to stoichiometry is not isolated (A-10).
- Fig. 1S is cited for composition homogeneity but shows transport (A-02). R_int ≈ 0.25 and S ≈ 6.5 do not support "high structural quality" (A-03).
- The resistivity rise in the melt crystal follows the carrier density, so the Bloch–Grüneisen fit does not measure phonon scattering there (B-04).
- P-3m1 has five Te atoms per cell, giving 30 Te p states, not 2·3·3 (C-03); subbands cannot be assigned one per layer (C-06).
- Threefold intensity does not show bulk origin (C-01); the a–b1 crossing is extrapolated (C-02); no bound is given on kz dispersion (C-04); TPP-2M is used below its 50 eV range (C-05) [C-002]; px,y placement is asserted (C-07).
- No overlay supports the failure of the ordered calculation (D-01); the Dirac-like evolution of the surface state is not visible (D-10).
- "Gradual growth of the inverted band gap at both the Γ and Z points" is contradicted by Fig. 5: the gap at Z shrinks from about 0.13 to 0.03 eV before growing, and is not inverted when ordered (D-05).
- Fig. 5g labels are interchanged and its axis is titled "Orbital contribution" (D-06). The text says the ordered case is the "left panel" of Fig. 3 (it is the right), cites "Fig. 3d,e" for overlays in c,d, and Fig. 4 panels e and f are swapped against the caption.
- The earlier identification of Ge2Bi2Te5 as a topological insulator [C-001] should be credited when saying its topological nature is established (E-07). Both crystals' phase rests on calculation (E-02). The Dirac/Weyl suggestion is uncalculated (E-08). The STM defect identity is tentative (A-11).

## 6. References

[21] (full text) supports the strong topological insulator phase of the compound, predating this work, and says nothing about disorder. [9] (abstract only) supports mixed Ge/Bi layers. [19], cited where the ordering parameter enters, could not be read; nothing rests on it. [17] is printed as ACS Nano 12; the record is volume 14 [C-005]. No retraction or correction was reported for any checked record. [15] was not checked.

## 7. Methods

Sound: growth conditions and refinement tables are reported in detail; ARPES includes photon-energy dependence; transport geometry uncertainties are estimated. Gaps: the disorder model, structures per α, van der Waals treatment and bulk k mesh are unstated; refinement statistics are poor; ARPES temperature, inner potential, overlay shift and band-extraction procedure are missing; Table II has no uncertainties; the surface-projected gap at α = 0 (about 0.1 eV in Fig. 3a) is smaller than the 0.35 eV of Fig. 5g; there is no data or code availability statement. The single-crystal method names an X-ray source as the detector (PhotonJet-S), while Table 1S names HyPix.

## 8. What would settle the open questions

1. State the disorder model and deposit inputs and CIFs. *(most decisive, with 2 and 3)*
2. Parity eigenvalues and signed gaps at all TRIM on a fine α grid.
3. Correct Fig. 2S and Fig. 5g, and compare data with every α using one stated shift.
4. Pump-probe or surface-doped ARPES of the gap and Dirac cone on both crystals.
5. Supercell checks at selected α.
6. A growth series with several crystals per condition, including α > 0.5.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: compound with pronounced intermixing | established |
| D-02: calculations at α = 0.41, 0.31 agree with ARPES | established in part |
| D-04: intermixing increases the calculated gap | established |
| D-07: several-meV gap for ordered structures | established in part |
| D-08: no closing and reopening of the gap | established in part |
| E-01: (1;000) for every α | established in part |
| E-06: Bi weight and spin–orbit mechanism | established in part |
| E-09: intermixing drives the evolution | established in part |
| E-10: disorder controllable in growth | established in part |

## Appendix A: Verdict for every claim

Counts: 8 Supported, 13 Partially Supported, 14 Unsupported, 7 Contradicted, 1 Cannot Evaluate.

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Synthesis; pronounced intermixing | 1 | Supported | – | High |
| A-02 | Homogeneous composition | 1 | Cannot Evaluate | Minor | High |
| A-03 | High structural quality | 1 | Unsupported | Minor | Medium |
| A-04 | Nonuple-layer structure | 1 | Supported | – | High |
| A-05 | All cation sites mixed | 1 | Supported | – | High |
| A-06 | Bi prefers outer layer | 1 | Supported | – | High |
| A-07 | More disorder in CVT crystal | 2 | Partially Supported | Minor | Medium |
| A-08 | α = 0.41(1), 0.31(1) | 1 | Contradicted | Minor | High |
| A-09 | Microscopy supports the difference | 2 | Unsupported | Minor | High |
| A-10 | Difference due to stoichiometry | 2 | Unsupported | Minor | High |
| A-11 | STM defects are antisites | 1 | Partially Supported | Minor | Medium |
| B-01 | Vapor crystal less doped | 1 | Contradicted | Minor | High |
| B-02 | Doping from excess Ge antisites | 2 | Contradicted | Minor | High |
| B-03 | p varies, µ constant | 1 | Supported | – | High |
| B-04 | Phonon scattering | 1 | Unsupported | Minor | Medium |
| C-01 | Threefold pattern means bulk | 2 | Unsupported | Minor | Medium |
| C-02 | a–b1 crossing at 0.28 Å^-1 | 1 | Unsupported | Cosmetic | Medium |
| C-03 | 2·3·l level counting | 1 | Contradicted | Minor | High |
| C-04 | No kz dispersion | 1 | Partially Supported | Minor | Medium |
| C-05 | Probing depth 21 Å | 1 | Partially Supported | Minor | Medium |
| C-06 | Subbands map to Te layers | 2 | Unsupported | Minor | High |
| C-07 | px,y below 1 eV | 1 | Unsupported | Cosmetic | High |
| D-01 | Ordered calculation fails | 2 | Unsupported | Minor | Medium |
| D-02 | Agreement at α = 0.41, 0.31 | 2 | Partially Supported | Major | Medium |
| D-03 | Quantitative separations agree | 2 | Unsupported | Major | High |
| D-04 | Gap grows with intermixing | 2 | Supported | – | Medium |
| D-05 | Growth at both Γ and Z | 2 | Contradicted | Minor | High |
| D-06 | Fig. 5g gap labels | 1 | Contradicted | Minor | High |
| D-07 | Several-meV gap when ordered | 2 | Partially Supported | Major | Medium |
| D-08 | No gap closing | 2 | Partially Supported | Major | Medium |
| D-09 | α = 0.5 is 25 % exchange | 1 | Supported | – | High |
| D-10 | Dirac-like cone emerges | 1 | Unsupported | Minor | Low |
| D-11 | Intermixing causes sample differences | 2 | Unsupported | Major | High |
| E-01 | (1;000) for every α | 2 | Partially Supported | Major | Medium |
| E-02 | Both crystals topological | 2 | Partially Supported | Minor | Medium |
| E-03 | All TRIM covered | 1 | Contradicted | Minor | High |
| E-04 | Order of orbital inversion | 1 | Supported | – | Medium |
| E-05 | No parity inversion at Z | 2 | Unsupported | Major | High |
| E-06 | Bi weight and SOC mechanism | 2 | Partially Supported | Major | Medium |
| E-07 | Topology established here | 2 | Partially Supported | Minor | High |
| E-08 | Route to Dirac/Weyl | 2 | Unsupported | Minor | High |
| E-09 | Disorder-driven evolution | 2 | Partially Supported | Major | High |
| E-10 | Disorder controlled in growth | 2 | Partially Supported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Tian et al., arXiv:2601.11339 | full_text | confirmed |
| C-002 | Tanuma, Powell, Penn, SIA 21, 165 (1994) | abstract | confirmed |
| C-003 | Matsunaga et al., Acta Cryst. B 63, 346 (2007) | abstract | confirmed |
| C-004 | Vladimirova et al., Surf. Interfaces 36, 102516 (2023) | metadata | unverified |
| C-005 | Frolov et al., ACS Nano 14, 16576 (2020) | metadata | unverified |

## Appendix C: Limits of this review

- Reference [19] was not read (open copy host not reachable; no arXiv copy found). [9] and the TPP-2M source were read as abstracts only.
- The IUCr validation pages and NIST documentation could not be reached, so the refinement-statistics judgement rests on the definition of the quantities and on reviewer judgement.
- Values read from plots carry the stated reading uncertainties; no raw data, CIFs or DFT inputs are available.
- No calculation was rerun.
