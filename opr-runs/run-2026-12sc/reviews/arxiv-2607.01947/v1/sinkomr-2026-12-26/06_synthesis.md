# Review of "Fermiology and spin polarization of topological surface states in PtBi2"

| | |
|---|---|
| Paper | arXiv:2607.01947, v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports ARPES and spin-ARPES on the two cleavage faces of trigonal PtBi2. The data show arc-like states on the six ΓM lines, a flat dispersion on one face (DH) and a steep one on the other (KL), and strong photoelectron spin polarization that reverses its x component between opposite momenta. These stand. Four stronger statements need narrowing. Spin polarization does not by itself establish topology or single degeneracy. The calculated Fermi velocities are well below the measured ones. The measured spin vectors break a symmetry requirement, so they are not simply the spin of the initial state. The steep KL band is not reconciled with laser ARPES that the paper cites and that found a much flatter band on the same face, though at a different momentum. The main reason is that conclusions are drawn more strongly than the data and the comparison support.

**In plain language.** The authors shone light on a crystal and measured the energy, direction and spin of the electrons knocked out. The two faces of the crystal clearly behave differently, and the electrons are spin polarized. The data do not, on their own, prove the special "topological" nature claimed, and the match with computer predictions is looser than described.

## 2. What the paper establishes

- Six arc-like features on the ΓM lines on both faces, with momenta within a few percent of the calculation (B-01, B-02, B-04, B-05).
- On the measured spots, a DH band within about 10 meV of EF and a KL band crossing EF steeply (B-06; the measured contrast in B-10).
- Arc photoelectrons are spin polarized; Px asymmetry 0.3-0.75, reversing between +ky and -ky (D-01, D-03), with a counterclockwise sense matching the calculation (D-04, D-06). Measuring both members of each momentum pair is a good control.
- A calculated DOS peak on DH (B-13), and a DH bandwidth below the roughly 20 meV phonon scale of the cited theory (F-04). The hedged statement about ingredients for topological superconductivity holds (F-01).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Topology and single degeneracy are inferred from spin polarization (D-02, E-01, E-02)

Spin-orbit coupling without inversion symmetry spin-splits trivial states too. In these spectra the deeper states are as strongly polarized as the arcs (asymmetry up to 0.66, Fig. 4(c,d)), and earlier spin-ARPES found helically polarized Rashba-like bulk states in PtBi2 [C-006]. A polarized peak also does not count states: the paper's KL calculation has an arc and a surface resonance about 0.005 Å⁻¹ apart at EF (Fig. 3(d)), inside the spin momentum resolution of about 0.016 Å⁻¹, and even spin-degenerate states can emit polarized photoelectrons [C-009]. No Weyl-node projection is located, and the nodes lie about 47 meV above EF [C-001], [C-005], so "a single surface mode terminates at each projected Weyl node" is not observed. What stands: the contours agree with calculated Fermi arcs of a Weyl semimetal, and the spin data are consistent with that. A crossing count on a loop around a projected node, or data reaching the node energy, would settle it.

#### I-2: Measured and calculated velocities differ (C-01, C-02)

| Face | Calculated slope (traced from Fig. 3) | Measured (quoted) | Ratio |
|---|---|---|---|
| DH, at EF | ≈ 0.2 eV Å | 0.74 ± 0.1 eV Å | ≈ 3.7 |
| KL, at EF | ≈ 1.1-1.4 eV Å | 2.92 eV Å | ≈ 2.1-2.7 |
| KL, below -12 meV | ≈ 2.0-2.2 eV Å | 2.92 eV Å | ≈ 1.3-1.5 |

The calculated values are this review's readings (two traces, about ±20-25 %); the KL value at EF agrees with the 1.2 eV Å that [C-002] quotes from its own calculation. Against the DH EDC points alone (about 0.5 eV Å) the DH ratio would be about 2.5. The qualitative contrast and the momenta agree; "nearly quantitative agreement in dispersion" does not. Resolution may explain part of the DH difference (hypothesis). An overlay of fitted and calculated E(k), with resolution applied, would settle it.

![Calculated and measured cuts of Fig. 3](figures/fig3.png)

*Compare the slope of the calculated arc (b, d) with the dashed fits (a, c). From Fig. 3 of Mathisen et al., arXiv:2607.01947; resized, otherwise unchanged.*

#### I-3: The measured spin vectors break a symmetry requirement (D-05)

The KL layer has no mirror along ΓM, so the crystal mirrors lie along ΓK. Mirror combined with time reversal then maps (kx, ky) to (-kx, ky) with (Sx, Sy) to (Sx, -Sy). A non-degenerate state at kx = 0 must have Sy = 0, as the paper's own calculation shows. The measured Py asymmetry is +0.09 and +0.17 on DH (same sign at ±ky) and -0.09 and +0.33 on KL; at KL -ky the arrow is 49° from the x axis, and mirror-partner arrows differ by up to about 40°. The values near 0.1 are within this review's reading uncertainty (±0.08); the breach rests mainly on KL -ky and on the arrow directions the paper itself draws. The likely cause is photoemission matrix elements (hypothesis; a detector asymmetry or misalignment would contribute differently and is not excluded). The sense of the x component stands; the vector directions, and the "in-plane winding" read as a property of the Bloch states, are not determined. Data at several photon energies and light polarizations, with error bars, would settle it.

![Spin-resolved data of Fig. 4](figures/fig4.png)

*Compare Py (lower spectra) at ±ky, and the arrows at KL -ky in (d). From Fig. 4 of Mathisen et al., arXiv:2607.01947; resized, otherwise unchanged.*

#### I-4: The steep KL band and its bandwidth (B-10, B-11, F-05)

The paper assigns a single steep band (2.92 eV Å) to the KL arc and counts several hundred meV of bandwidth. Three things limit this. The preprint [C-002], cited by the paper, identified the faces by STM and found on the kagome face a renormalized velocity of 0.5 eV Å with an almost flat segment near -6 meV; the paper does not mention this. The comparison is not like for like: those 6 eV laser cuts cover only ±15 meV, and their arc lies near 0.34 Å⁻¹ against 0.45 Å⁻¹ here, so whether both see the same state is itself unsettled (the paper notes a momentum discrepancy with [12], without explaining it). No independent termination identification or number of cleaves is given. By the paper's own text the arc merges into bulk states 10-15 meV below EF, so deeper dispersion is not that of a Fermi arc, and the placement of KL in the large-bandwidth pairing regime does not follow. What stands: the two measured surfaces disperse very differently. Which of the two KL results holds is open; high-resolution data with STM identification on the same crystals would settle it.

## 4. Minor and cosmetic points

- B-07: MDC and EDC points give about 0.9 and 0.5 eV Å; the ±0.1 does not show this.
- B-08: no uncertainty on 2.92 eV Å.
- B-09, C-03: the -70 meV kink is not quantified, and the calculated slope change is near -12 meV, so it is not "reproduced".
- C-04, C-06, D-07: rest on supplementary material that was not available (placeholder link).
- C-05: the hybridization mechanism is a model attribution.
- F-02: chiral p-wave classification ignores the large calculated |Sz| near the KL tip and the distortions of I-3.
- F-03: the 50 % gap ratio was not located in the text of [12] that was read.
- F-06: an explicit both-or-neither constraint was not found in [12].
- F-07: [C-002] had already compared both faces.
- Methods: no temperature, resolution, light polarization, Sherman function or data statement.

## 6. References

[C-001] ([12]) supports the kF difference; the 50 % figure was not located. [C-002] ([47]) reports no steep band, as cited, but a flat one. [C-003], [C-004] support their theoretical use; [19] has an erratum that was not opened. [C-005], [C-007], [C-008] support their use; [29] has a listed correction that was not opened. [C-006] ([25]) matters for I-1.

## 7. Methods

Sound: the contrast between faces is visible in raw intensity; spin data are taken at time-reversed momenta; calculation and data are shown on matching axes. Gaps: dispersion fitting and uncertainties, termination identification, final-state spin tests, calculation details, and availability.

## 8. What would settle the open questions

1. Spin data versus photon energy and light polarization, three components, with errors (I-3; also strengthens I-1).
2. Few-meV ARPES on STM-identified KL and DH surfaces of the same crystals (I-4).
3. Overlay of fitted and resolution-convolved calculated dispersions (I-2).
4. A crossing count around a Weyl-node projection, or data reaching the node energy (I-1).
5. Release of the supplement and data.

There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| D-01: arcs are spin polarized | established |
| D-02: arcs are singly degenerate | established in part |
| E-01: this establishes nontrivial topology | established in part |
| B-10: flat versus linear dispersion by termination | established in part |
| C-01: agreement with first-principles calculations | established in part |
| D-05: helical spin-momentum locking | established in part |
| F-01: ingredients for topological superconductivity | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Two terminations | 1 | Supported | none | High |
| A-02 | DFT set-up | 1 | Supported | none | Medium |
| A-03 | Spin texture not previously shown | 1 | Supported | none | Medium |
| B-01 | Six arcs on DH | 1 | Supported | none | High |
| B-02 | Teardrop shape | 1 | Supported | none | High |
| B-03 | DH kF 0.39 and its difference from earlier work | 2 | Supported | none | Medium |
| B-04 | Six arcs on KL | 1 | Supported | none | Medium |
| B-05 | KL kF 0.45 | 2 | Supported | none | Medium |
| B-06 | DH arc within about 10 meV of EF | 2 | Supported | none | Medium |
| B-07 | DH Fermi velocity 0.74 eV Å | 2 | Partially Supported | Minor | Medium |
| B-08 | KL Fermi velocity 2.92 eV Å | 2 | Partially Supported | Minor | High |
| B-09 | Kink near -70 meV | 2 | Partially Supported | Minor | Low |
| B-10 | Termination-dependent dispersion, flat or linear | 2 | Partially Supported | Major | Medium |
| B-11 | KL arc bandwidth of several 100 meV | 2 | Partially Supported | Major | Medium |
| B-12 | Steep band not previously reported | 1 | Supported | none | Medium |
| B-13 | Calculated DOS peak favours pairing | 1 | Supported | none | Medium |
| C-01 | Agreement with first-principles calculations | 2 | Partially Supported | Major | High |
| C-02 | DH shape, position and dispersion match | 2 | Partially Supported | Major | High |
| C-03 | Kink reproduced by calculation | 2 | Unsupported | Minor | Medium |
| C-04 | Surface resonance seen off the symmetry line | 2 | Cannot Evaluate | Minor | High |
| C-05 | Coupling to bulk drives the difference | 2 | Partially Supported | Minor | Medium |
| C-06 | Orbital character | 1 | Cannot Evaluate | Minor | High |
| D-01 | Arc photoelectrons are spin polarized | 2 | Supported | none | High |
| D-02 | Arcs are singly degenerate | 2 | Partially Supported | Major | Medium |
| D-03 | DH spin mainly along x, opposite at ±ky | 2 | Supported | none | High |
| D-04 | Counterclockwise sense | 2 | Supported | none | Medium |
| D-05 | Helical spin-momentum locking of the arcs | 2 | Partially Supported | Major | High |
| D-06 | Calculation gives single, helical arcs | 1 | Supported | none | Medium |
| D-07 | Calculated energy, z and layer dependence | 1 | Cannot Evaluate | Minor | Medium |
| E-01 | Spin data establish nontrivial topology | 3 | Partially Supported | Major | High |
| E-02 | One mode ends at each projected Weyl node | 3 | Unsupported | Major | High |
| F-01 | Ingredients for topological superconductivity | 2 | Supported | none | Medium |
| F-02 | In-plane spin winding classified as chiral p-wave | 2 | Partially Supported | Minor | Medium |
| F-03 | 50 % larger gap predicted on DH | 2 | Cannot Evaluate | Minor | Medium |
| F-04 | DH is in the small-bandwidth regime | 2 | Supported | none | Medium |
| F-05 | KL is in the large-bandwidth regime | 2 | Unsupported | Major | Medium |
| F-06 | Both or neither surface superconducting | 2 | Partially Supported | Minor | Medium |
| F-07 | Unified picture previously lacking | 1 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | S. Changdar et al., Topological nodal i-wave superconductivity in PtBi2, Nature 647, 613 (2025) | full_text | confirmed |
| C-002 | A. Kuibarov et al., Three prerequisites for high-temperature superconductivity in t-PtBi2, arXiv:2509.02178 (2025) | full_text | confirmed |
| C-003 | K. Mæland, G. Sangiovanni, B. Trauzettel, Mechanism for nodal topological superconductivity on PtBi2 surface, arXiv:2512.09994 (2025) | full_text | confirmed |
| C-004 | K. Mæland, M. Bahari, B. Trauzettel, Phonon-mediated intrinsic topological superconductivity in Fermi arcs, Phys. Rev. B 112, 104507 (2025) | full_text | confirmed |
| C-005 | R. Vocaturo et al., Electronic structure of the surface-superconducting Weyl semimetal PtBi2, Phys. Rev. B 110, 054504 (2024) | full_text | confirmed |
| C-006 | Y. Feng et al., Rashba-like spin splitting along three momentum directions in trigonal layered PtBi2, Nat. Commun. 10, 4765 (2019) | full_text | confirmed |
| C-007 | A. Kuibarov et al., Evidence of superconducting Fermi arcs, Nature 626, 294 (2024) | full_text | confirmed |
| C-008 | A. Kuibarov et al., Measuring superconducting arcs by angle-resolved photoemission spectroscopy, Phys. Rev. B 112, 144518 (2025) | full_text | confirmed |
| C-009 | J. H. Dil, Spin- and angle-resolved photoemission on topological materials, arXiv:1812.04462 (2018) | full_text | confirmed |
| C-010 | C. Jozwiak et al., Photoelectron spin-flipping and texture manipulation in a topological insulator, Nat. Phys. 9, 293 (2013) | full_text | confirmed |
| C-011 | A. Damascelli, Z. Hussain, Z.-X. Shen, Angle-resolved photoemission studies of the cuprate superconductors, Rev. Mod. Phys. 75, 473 (2003) | full_text | confirmed |

## Appendix C: Limits of this review

- Supplementary material (Figs. S1-S5) was not available.
- Velocities, spin asymmetries and arrow angles are readings from the figures embedded in the PDF, not from data.
- Sources were read mostly as preprints; published versions, and the errata of [19] and [29], were not opened. The Methods of the published [12] were not read.
- [C-002] is a preprint; where I-4 rests on it, it shows disagreement, not which result is right.
- [C-009], [C-010], [C-011] were brought in by the review; [C-010] and [C-011] were checked only for the general point they are cited for.
- References not on the reading list were checked for their record at most.
