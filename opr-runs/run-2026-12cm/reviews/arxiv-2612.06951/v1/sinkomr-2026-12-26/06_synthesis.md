# Review of "Suppression of Charge Density Wave in Single Layer TiSe2 by Interfacial Effect"

| | |
|---|---|
| Paper | arXiv:2612.06951v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports STM/STS of MBE-grown TiSe2 and says the 2×2 charge density wave (CDW) seen in a single layer on bilayer graphene (BLG) is suppressed in a single layer on SrTiO3(111), returns in the bilayer, and is suppressed because of strong interfacial bonding. The 2×2 order on BLG and in the bilayer on SrTiO3 is well shown, and the as-grown single layer on SrTiO3 shows no 2×2 order in the images given. The attribution to interfacial bonding is not established: bonding and its effect are not measured, and defects are not excluded. Two panel-level problems matter most. At its printed scale, the image of the film annealed at 530 °C (Fig. 4h) has a period of twice the lattice constant, although the text says no 2×2 order appears after annealing; otherwise its scale bar is wrong. One image serves both as the first-layer film of Fig. 3d and as the 480 °C film of Fig. 4g.

**In plain language.** The study looks at a one-atom-sandwich-thick material in which electrons form a repeating pattern. On one support the pattern is there; on another it mostly is not. The paper's explanation for why has not been tested, and one of its own pictures either shows the pattern where the text says it is missing or carries a wrong scale.

## 2. What the paper establishes

- A single layer of TiSe2 on BLG shows 2×2 order in real space and in FFT (B-01), continuing across a substrate step (B-04), consistent with earlier work [C-005].
- On SrTiO3(111) the first layer nearly closes before second-layer islands form (A-03).
- A bilayer on SrTiO3(111) shows clear 2×2 order (C-02).
- The unoccupied dI/dV peak lies at 0.66 eV on BLG and 0.43 eV on SrTiO3, and moves to 0.29 eV with annealing (D-02).
- The step height of 6.0 Å agrees with a single TiSe2 layer (A-02).

The growth and measurement in one ultrahigh-vacuum system at 4.5 K, the multi-bias imaging and the side-by-side bilayer comparison are useful.

## 3. Main problems

### 3.1 Critical

#### I-1: The cause of the suppression is not established (F-02, F-01)

The case rests on growth mode, decomposition temperature and dI/dV peak shifts. None measures bonding. Growth morphology suggests TiSe2 wets SrTiO3 better, but nearly layer-by-layer growth has also been reported for TiSe2 on BLG [C-005]. Point defects are plentiful in the SrTiO3 films, and defects shorten CDW correlation [C-005]; off-stoichiometry suppresses the bulk transition [C-004]; on TiO2, CDW loss was traced to Se vacancies [C-007]. The discussion also names electron overdoping and, at 480 °C, defects. An experiment holding disorder fixed while varying doping or interface coupling would decide.

### 3.2 Major

#### I-2: As scaled, the 530 °C panel shows a 2×2 period (C-04, C-01, D-06)

The text says no 2×2 signature appears as grown or after annealing (p. 6). A Fourier transform of the embedded Fig. 4h made for this review has three peaks at half the Bragg wave vector, in amplitude 11–37 times the local background. With the panel's 2.0 nm scale bar the hexagonal period is 0.71–0.72 nm, twice the 0.356 nm lattice constant. The 1×1 peaks of Fig. 4e, at the same scale, give 0.36 nm. The other reading is a wrong scale bar (a field of about 5 nm): 4h would then show the atomic lattice without 2×2 order. The very weak signal at the 1×1 positions, unlike the paper's other CDW images, leaves that open. So the panel either contradicts the sentence or is mislabelled, and the raw file would decide. Separately, there is no "annealing-induced suppression" for the carrier density to correlate with (D-06), since suppression is reported already as grown.

![Fig. 4e and 4h with their Fourier transforms; blue ring at the 1×1 radius, orange ring at half of it](figures/fig4h_fft.png)

*What to look at: in the 4e transform the spots sit on the blue ring; in the 4h transform the strong spots sit on the orange ring. From Figs. 4e and 4h of Cai et al., arXiv:2612.06951v1, CC BY 4.0; panels cropped and enlarged, Fourier transforms and rings added by this review.*

#### I-3: One image appears under two preparations, and defect panels do not match the text (C-05)

The −0.1 V panel of Fig. 3d and Fig. 4g are the same image (normalised cross-correlation 0.97 at zero offset), and the other three panels of Fig. 3d show the same field at other biases. Page 6 presents Fig. 3d as the first-layer film before annealing is discussed; the caption of Fig. 4 gives 4g as annealed at 480 °C. The text also places "plentiful" three-lobe defects in Fig. 4e, which shows few, while Fig. 4g shows many. Exchanging the labels of 4e and 4g would explain both, but that cannot be decided from the paper. Neither image shows 2×2 order. The raw files and their preparation history would settle it.

![Fig. 3d at -0.1 V beside Fig. 4g](figures/fig3d_vs_fig4g.png)

*What to look at: the same defects in the same places. From Figs. 3d and 4g of Cai et al., arXiv:2612.06951v1, CC BY 4.0; panels cropped and resized.*

#### I-4: The band-alignment argument does not give the contrast it is used for (E-02, E-03, E-04)

The paper's work functions are 5.3 (TiSe2), 4.5 (SrTiO3) and 4.3 eV (BLG). The driving difference is 1.0 eV on BLG and 0.8 eV on SrTiO3, so this model predicts at least as much donation from BLG, where the CDW survives. The 0.8 eV band bending is the full difference, drawn and not measured; the cited FeSe/SrTiO3 study measured about 0.3 eV [C-010]. The 5.3 eV value is a calculation for a free-standing monolayer [C-009]. No spectrum of the bilayer is shown, so the screening explanation for its recovery is untested.

#### I-5: Supporting statements without data (D-01, D-05, C-08)

The decomposition temperatures of 550 and 350 °C are given without any data. The statement that annealing strengthens bonding and so transfer has no measurement; the cited precedent attributed annealing-induced doping mainly to film stoichiometry; the Ti–O bond strengthening it also reports is tied to electron–phonon coupling, not to charge transfer [C-010]. The moiré in Fig. 4h has no stated period, and a moiré would not by itself show strong coupling.

#### I-6: Tunability is shown as substrate dependence, not as a control mechanism (F-04)

Substrate and thickness change what is seen (B-01, C-02). That this comes from a controllable interface effect, and not from growth-induced defects, is not shown.

## 4. Minor and cosmetic points

- F-03: page 9 says ref. 21 showed suppression by electron doping in single-layer TiSe2/SrTiO3 films; its abstract reports monolayers on van der Waals substrates, MoS2 and graphite [C-001]. Only the abstract could be read. The general doping result it reports still applies.
- B-06: the introduction says the CDW is suppressed on MoS2 (ref. 21); ref. 21 reports a transition about 45 K higher there [C-001].
- B-05: ref. 15, cited with ref. 14 for 232 K, reports about 200 K [C-002].
- B-03: ref. 24 is the same work as ref. 19 and is not a bulk study [C-005]. Refs. 30 and 33 are also one work.
- B-02: the chirality evidence is in Fig. S3, not supplied; chirality in TiSe2 is disputed [C-011].
- A-01: one image supports the Volmer–Weber assignment; a published study reports nearly layer-by-layer growth [C-005].
- C-03: "fully restored" has no measured degree.
- C-06, C-07: crystal quality and stoichiometry are not measured.
- D-03, D-04: one feature moving does not show a rigid Fermi-level shift.
- E-01: state the origin of each work function; ref. 31 could not be opened.
- Fig. 2 caption swaps the orange and cyan assignments. Fig. 4f is captioned as an atomic image at 4.0 V. The lock-in modulation is a voltage, not "20 meV". Growth temperature is given as ~200 and 208 °C.

## 5. Concerns raised at intake

None; standard review.

## 6. References

Ref. 21 contradicts its use for MoS2 and does not support it for SrTiO3. Ref. 19/24 supports in part (not bulk). Refs. 14/15 disagree on the monolayer transition. Ref. 29 supports the TiSe2 number only as a calculation. Ref. 30 supports its numbers, and its annealing result differs from the mechanism proposed here. Refs. 16, 20, 22, 23 support their use (abstracts). Ref. 25 supports in part. Ref. 31 could not be accessed.

## 7. Methods

STM detection of CDW presence is sound and has a positive control. Demonstrating absence needs more than one small, defect-rich field per state. Panel provenance needs checking. Spectroscopy lacks statistics. Fluxes, annealing environment, composition and the supplement are missing.

## 8. What would settle the open questions

1. Raw topographs for Figs. 3d and 4e–h with preparation records, and FFTs (settles I-2 and I-3).
2. Defect-poor single layers on SrTiO3(111) with carrier density and lattice constant measured, then doping varied alone (**the smallest set for the Critical finding**).
3. More 530 °C regions and samples at several biases.
4. XPS/UPS of work functions, band bending and composition; bilayer dI/dV.
5. Decomposition series for both substrates.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: 2×2 CDW persists on BLG | established |
| C-01: suppressed in single layer on SrTiO3(111) | established in part |
| C-02: restored in the bilayer | established |
| F-02: suppression due to interfacial bonding | not established |
| F-04: tunable by interfacial engineering | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Volmer–Weber growth on BLG | 1 | Partially Supported | Minor | Medium |
| A-02 | step height | 1 | Supported | none | High |
| A-03 | growth mode on STO(111) | 1 | Supported | none | High |
| A-04 | new substrate | 1 | Supported | none | Medium |
| B-01 | 2×2 CDW in TiSe2/BLG | 1 | Supported | none | High |
| B-02 | two chiralities | 2 | Cannot Evaluate | Minor | Medium |
| B-03 | consistent with bulk | 1 | Unsupported | Minor | High |
| B-04 | CDW across a step | 1 | Supported | none | Medium |
| B-05 | Tc = 232 K | 1 | Partially Supported | Minor | Medium |
| B-06 | suppression on MoS2 and TiO2 | 1 | Contradicted | Minor | Medium |
| C-01 | suppression on STO(111) | 2 | Partially Supported | Major | Medium |
| C-02 | CDW in bilayer | 2 | Supported | none | High |
| C-03 | fully restored | 2 | Unsupported | Minor | High |
| C-04 | no 2×2 before or after annealing | 2 | Contradicted | Major | Medium |
| C-05 | three-lobe defects as grown | 1 | Contradicted | Major | Medium |
| C-06 | quality and voids with annealing | 1 | Partially Supported | Minor | Medium |
| C-07 | stoichiometric after 530 °C | 2 | Unsupported | Minor | High |
| C-08 | moiré implies strong coupling | 2 | Unsupported | Major | High |
| D-01 | decomposition temperatures | 2 | Unsupported | Major | High |
| D-02 | Ti 3d peak positions | 1 | Supported | none | Medium |
| D-03 | Fermi level shift of 0.14 eV | 2 | Partially Supported | Minor | Medium |
| D-04 | more doping on STO than BLG | 2 | Partially Supported | Minor | Medium |
| D-05 | annealing strengthens interfacial bonding and transfer | 2 | Unsupported | Major | High |
| D-06 | correlates with annealing-induced suppression | 2 | Contradicted | Major | High |
| E-01 | work functions | 1 | Partially Supported | Minor | Medium |
| E-02 | 0.8 eV upward band bending | 2 | Unsupported | Major | High |
| E-03 | contrast of transfer between BLG and STO | 2 | Contradicted | Major | Medium |
| E-04 | bilayer screening blocks transfer | 2 | Unsupported | Major | High |
| F-01 | growth mode indicates stronger bonding | 2 | Partially Supported | Major | Medium |
| F-02 | suppression attributed to interfacial bonding | 2 | Unsupported | Critical | High |
| F-03 | earlier TiSe2/STO ARPES | 2 | Contradicted | Minor | Medium |
| F-04 | tunability by interfacial engineering | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Kolekar et al. 2018 (ref. 21) | abstract | confirmed |
| C-002 | Sugawara et al. 2016 (ref. 15) | abstract | confirmed |
| C-003 | Chen et al. 2015 (ref. 14) | abstract | confirmed |
| C-004 | Di Salvo et al. 1976 (ref. 16) | abstract | confirmed |
| C-005 | Peng et al. 2015 (refs. 19, 24) | full_text | confirmed |
| C-006 | Kolekar et al. 2017 (ref. 20) | abstract | confirmed |
| C-007 | Jia et al. 2019 (ref. 23) | abstract | confirmed |
| C-008 | Buchberger et al. 2025 (ref. 22) | abstract | confirmed |
| C-009 | Liu et al. 2016 (ref. 29) | full_text | confirmed |
| C-010 | Zhang et al. 2017 (refs. 30, 33) | full_text | confirmed |
| C-011 | Hildebrand et al. 2018 (ref. 25) | full_text | confirmed |
| C-012 | Shtepliuk et al. 2017 (ref. 31) | metadata | unverified |
| C-013 | Jia et al. 2018, preprint related to ref. 23 | full_text | confirmed |

## Appendix C: Limits of this review

- Supplementary figures were not available.
- Refs. 14, 15, 16, 20, 21, 23 were read as abstracts; ref. 22 abstract of its preprint; refs. 19, 25, 29, 30 as preprints. Ref. 31 was not opened.
- C-002 had a misquoted supporting sentence, corrected in verification.
- Image analysis used the compressed images embedded in the PDF, not raw data. The Fourier results for Fig. 4h depend on its scale bar.
- A search found no earlier TiSe2/SrTiO3(111) study; it was not exhaustive.
