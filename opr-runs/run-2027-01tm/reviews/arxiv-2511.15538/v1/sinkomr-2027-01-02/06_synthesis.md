# Review of "Atomic Visualization of Bulk and Surface Superconductivity in Weyl Semimetal γ-PtBi2"

| | |
|---|---|
| Paper | arXiv:2511.15538v1 (listing gives Chin. Phys. Lett. 42, 120708; published text not opened) |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | claude-sonnet-5-6; effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports two tunnelling gaps on cleaved γ-PtBi2: a small one (0.053 meV, gone by 10 mT) and, in some areas, a hard gap of 0.42 meV that persists to about 3 K and 2 T. The spectra support the large gap, its temperature and field scales, and the presence of a small gap. Several statements built around them go further than the data: one vortex is shown, not a lattice; no vortex-bound-state feature is resolved; the small gap is assigned to the bulk by agreement with transport, although bulk-crystal resistive fields are two to six times the STM bound; and the absence of vortices on large-gap areas is reported without maps. No headline claim fails outright.

**In plain language.** The authors used a very cold scanning tunnelling microscope and found two kinds of superconducting signature on this crystal's surface. The measurements of the stronger one look solid. That the weaker one belongs to the inside of the crystal, and some details about magnetic vortices, are not yet shown.

## 2. What the paper establishes

- Both cleavage terminations are imaged with atomic resolution (A-05).
- A small gap near 0.05 meV (B-01), closing below 0.52 K with a BCS-like form (B-03) and gone at 10 mT (B-04). The value is compatible with thermal broadening at the stated 138 mK electron temperature.
- A hard gap of 0.42 meV in some areas (D-01), with a temperature series consistent with BCS closing near 3 K (D-02, reviewer's model check) and closing between 1.5 and 2 T (D-03). An independent preprint reports similar values [C-001].
- The large gap cannot be induced by the small one (D-04), and is unchanged across one step between terminations (E-03).
- One round region of filled-in gap, consistent with a single vortex (C-01), and a coherence length of order 200 nm (C-04).
- No STM work opened for this review reports both gap scales (A-04).
- Sound practice: dilution-refrigerator STM with an electron temperature calibrated on a known superconductor, and a high-conductance series and a same-tip comparison aimed at the tip artefact.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The small gap is not shown to be the bulk gap (B-05, F-01)

The argument is agreement of Tc and Hc2 with transport. The cited bulk-crystal study reports Tc = 600 mK and a half-resistance field of 60 mT at 100 mK [C-002]; the crystal in the supplement of [31] gives roughly 20-45 mT (read from its figure) [C-003], against 0.35 K and below 10 mT here. The millitesla fields match exfoliated flakes, whose superconductivity [31] calls two-dimensional [C-003]. Another cited study argues that the resistive transition is not a bulk one, though its specific heat stops at 0.4 K [C-005]. A resistive critical field can exceed the bulk one through filaments or surfaces, so this does not exclude a bulk origin; it weakens the agreement offered as "direct evidence". The title claim stands as two gap scales in different surface areas. Resolve with specific heat, penetration depth or magnetization on the same crystals below 0.35 K.

#### I-2: Tc of the small gap is quoted as about 0.5 K; the paper's fit gives 0.35 K (B-02)

Fig. 1d has the gap at 0.307 K and none at 0.516 K; Fig. 1e and p. 4 give Tc = 0.35 K. The abstract, introduction and summary quote about 0.5 K.

#### I-3: One vortex, no lattice and no resolved bound state (C-02, C-03)

The abstract says "a vortex lattice and bound states". Fig. 2b shows one vortex in an unmeasured remnant field. Its core spectrum (Fig. 2d) is a shallower dip with no peak or splitting. Resolve with maps at a few millitesla and core spectra with structure, or reword.

#### I-5: The missing vortices on large-gap areas are reported without data (E-01)

No zero-bias map under field is shown for these areas, and Fig. 3f varies from point to point as a disordered static lattice would. An independent preprint, cited only for its gap, also found no vortices on atomically flat terraces but a lattice on nanometre-sized flakes, and attributes the difference to vortices dragged by the tip [C-001]. The observation is credible for flat areas; "lacking a static vortex lattice" as a property of the phase is not shown.

#### I-7: Two spatially distinct phases rest on overlaid point spectra (D-07)

No gap map, boundary, count of areas or positions is given. Resolve with a line cut or map from one kind of area into the other.

## 4. Minor and cosmetic points

- A-02: the ARPES gaps are 1.4 and 2 meV in the preprint read, not about 1 meV [C-004] (cosmetic).
- A-03: one of the two studies cited for inhomogeneity reports a homogeneous gap [C-006].
- A-06: flat areas are shown; "unambiguously confirming their high quality" needs bulk data.
- B-06: the narrow gap is not seen "across the entire surface" if large-gap areas exist (Fig. 3d).
- B-07: 5 mK is the mixing chamber; electrons are at about 138 mK.
- B-08: the priority claim for a "bulk" gap depends on I-1.
- D-06 (was I-6, lowered in Phase 7): the same-tip contrast between areas (p. 8, Fig. 3d) does argue against a superconducting tip, but the Josephson test cannot exclude one over a normal area, and the peaks of Fig. 3c move from about ±0.43 mV at 1 nA to about ±0.70 mV at 100 nA without comment. A series voltage drop, a second junction or a contact-induced change of the gap (3 K point-contact superconductivity is reported [C-011] [C-012]) are hypotheses; Δ against junction conductance would separate them.
- E-04 (was I-8, lowered in Phase 7): robustness to disorder rests on one defect, which stays fully gapped (Fig. 4d); the reference point is about 1.4 nm away, within ξ ≈ 13 nm, and the field was 0.5 T.
- C-04 (was I-4, now Supported): ξ of order 200 nm holds, but the ± 14 nm of Fig. 2e depends on an unstated fit model and baseline.
- D-05: 2Δ/kTc of 3.2 against 3.5 does not indicate a distinct origin.
- E-02: tip-activated vortices have no data here, and the cited work reports thermal creep [C-008].
- E-05, E-06: interference data are at one energy with arcs drawn over the features.
- E-07: 0.42 meV is 3-5 times below the cited ARPES gaps, not clearly "comparable".
- E-08: the related preprint's Tc 2.9 K, Hc2 1.8 T and vortex lattice are not mentioned.
- Wording: p. 12 "a feature not observed in earlier studies[35] or in the present work" does not parse; Fig. 3f caption speaks of "vortex bound states" where no vortex is seen; [5] names the journal "Thin Films Science".

![Conductance series of Fig. 3c](figures/fig3c.png)

*The peaks move outward as the setpoint current rises (D-06). From Fig. 3c of Zhang et al., arXiv:2511.15538v1; CC BY 4.0; cropped.*

## 6. References

[30] and [31] support a low transport Tc but only partly the use made of them (I-1). [47] does not support tip-activated vortex states. [49] overlaps much more than described. [29] attributes point-contact enhancement to interface states or pressure, not doping. [45] could not be judged for the criterion it is cited for. [28] was read as an abstract only.

## 7. Methods

Gap spectroscopy is sound in outline but omits fit parameters and uncertainties. Junction conditions, vortex imaging, spatial sampling and interference analysis each lack a control or disclosure noted above. No data or code statement is given.

## 8. What would settle the open questions

No Critical findings. In order of weight:

1. Bulk-sensitive measurement below 0.35 K on the same crystals.
2. Gap map or line cut across a small-gap/large-gap boundary.
3. Δ against junction conductance (D-06, minor).
4. Zero-bias maps under field for both gap types.
5. Unmarked Fourier transforms at several energies; raw data in a repository.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| F-01: coexisting surface and bulk superconductivity, a platform | established in part |
| B-01: small gap 0.053 meV | established |
| B-02: its Tc about 0.5 K | established in part |
| B-04: its critical field below 0.01 T | established |
| B-05: it is the bulk gap | established in part |
| C-02: vortex lattice | established in part |
| C-03: vortex bound states | established in part |
| C-04: coherence length 200 nm | established |
| D-01: surface gap 0.42 meV | established |
| D-02: Tc about 3 K | established |
| D-03: survives to 2 T | established |
| E-01: no static vortex lattice | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Transport Tc below 1 K | 1 | Supported | none | High |
| A-02 | ARPES surface superconductivity | 1 | Partially Supported | Cosmetic | High |
| A-03 | Earlier STM gaps inhomogeneous | 1 | Partially Supported | Minor | High |
| A-04 | Coexistence not yet imaged | 2 | Supported | none | Medium |
| A-05 | Two terminations resolved | 1 | Supported | none | High |
| A-06 | Crystal quality | 1 | Partially Supported | Minor | Medium |
| B-01 | Narrow gap of 0.053 meV | 2 | Supported | none | Medium |
| B-02 | Tc of the narrow gap | 2 | Partially Supported | Major | High |
| B-03 | BCS-like temperature dependence | 2 | Supported | none | Medium |
| B-04 | Critical field below 10 mT | 2 | Supported | none | High |
| B-05 | Narrow gap is the bulk gap | 2 | Partially Supported | Major | Medium |
| B-06 | Gap across the entire surface | 1 | Contradicted | Minor | High |
| B-07 | Measurement at 5 mK | 1 | Partially Supported | Minor | High |
| B-08 | First real-space bulk gap | 2 | Partially Supported | Minor | Medium |
| C-01 | One isotropic vortex | 2 | Supported | none | Medium |
| C-02 | Vortex lattice | 2 | Partially Supported | Major | High |
| C-03 | Vortex bound states | 2 | Partially Supported | Major | High |
| C-04 | Coherence length 200 nm | 2 | Supported | none | Medium |
| D-01 | Large gap of 0.42 meV | 2 | Supported | none | High |
| D-02 | Surface Tc of 3 K | 2 | Supported | none | Medium |
| D-03 | Survives to 2 T | 2 | Supported | none | Medium |
| D-04 | Not proximity from the small gap | 2 | Supported | none | High |
| D-05 | Gap ratio supports distinct origin | 2 | Unsupported | Minor | High |
| D-06 | Superconducting tip ruled out | 2 | Partially Supported | Minor | Medium |
| D-07 | Two distinct uniform phases | 2 | Partially Supported | Major | Medium |
| E-01 | No static vortex lattice on large-gap areas | 2 | Partially Supported | Major | Medium |
| E-02 | Tip-activated dynamic vortices | 3 | Unsupported | Minor | High |
| E-03 | Same gap on both terminations | 2 | Supported | none | Medium |
| E-04 | Robust against defects | 2 | Partially Supported | Minor | Medium |
| E-05 | Fermi arcs unchanged | 2 | Partially Supported | Minor | Medium |
| E-06 | Arcs alone do not explain it | 2 | Partially Supported | Minor | Medium |
| E-07 | Comparable to ARPES, below earlier STM | 1 | Partially Supported | Minor | High |
| E-08 | Description of the independent work | 1 | Partially Supported | Minor | High |
| F-01 | Platform with coexisting superconductivity | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Moreno J A, Talavera P G, Herrera E et al., Robust surface superconductivity and vortex lattice in the Weyl semimetal γ-PtBi2, arXiv:2508.04867 (2025) | full_text | corrected |
| C-002 | Shipunov G et al., Polymorphic PtBi2: Growth, structure, and superconducting properties, Phys. Rev. Mater. 4, 124202 (2020) | full_text | confirmed |
| C-003 | Veyrat A et al., Berezinskii-Kosterlitz-Thouless Transition in the Type-I Weyl Semimetal PtBi2, Nano Lett. 23, 1229 (2023) | full_text | corrected |
| C-004 | Kuibarov A et al., Evidence of superconducting Fermi arcs, Nature 626, 294 (2024) | full_text | confirmed |
| C-005 | Schimmel S et al., Surface superconductivity in the topological Weyl semimetal t-PtBi2, Nat. Commun. 15, 9895 (2024) | full_text | confirmed |
| C-006 | Huang X et al., Surface-extended Andreev bound states emerging from intrinsic surface superconductivity of PtBi2, arXiv:2507.13843 (2025) | full_text | confirmed |
| C-007 | Hoffmann S et al., Fermi Arcs Dominating the Electronic Surface Properties of Trigonal PtBi2, Adv. Phys. Res. 4, 2400150 (2025) | full_text | confirmed |
| C-008 | Herrera E et al., Vortex creep at very low temperatures in single crystals of the extreme type-II superconductor Rh9In4S4, Phys. Rev. B 95, 134505 (2017) | full_text | confirmed |
| C-009 | Hoffman J E, Spectroscopic scanning tunneling microscopy insights into Fe-based superconductors, Rep. Prog. Phys. 74, 124513 (2011) | full_text | confirmed |
| C-010 | Bagchi M, Brede J, Ando Y, Observability of superconductivity in Sr-doped Bi2Se3 at the surface using scanning tunneling microscope, Phys. Rev. Mater. 6, 034201 (2022) | full_text | confirmed |
| C-011 | Bashlakov D L et al., Electron-phonon interaction and point contact enhanced superconductivity in trigonal PtBi2, Low Temp. Phys. 48, 747 (2022) | full_text | confirmed |
| C-012 | Di X et al., Interface superconductivity in the point contact between topological semimetals polymorphic PtBi2 and normal metals, Quantum Front. 3, 18 (2024) | abstract | confirmed |
| C-013 | Besproswanny J et al., Temperature dependence of surface superconductivity in t-PtBi2, arXiv:2507.10187 (2025) | full_text | confirmed |
| C-014 | Kuibarov A et al., Measuring superconducting arcs by ARPES, arXiv:2505.09347 (2025) | full_text | confirmed |
| C-015 | Changdar S et al., Topological nodal i-wave superconductivity in PtBi2, arXiv:2507.01774 (2025) | full_text | confirmed |
| C-016 | Guo Y et al., Topological surface states in γ-PtBi2 evidenced by scanning tunneling microscopy, Sci. Bull. 70, 2228 (2025) | full_text | confirmed |

## Appendix C: Limits of this review

- The published CPL version was not opened.
- Most sources were read as arXiv preprints, including [30], [31] and [32], on which findings rest.
- [28] was read as an abstract; [45] only in keyword-matched passages; supplements of cited works were not read, except the crystal data in the supplement of [31].
- [41], [48], [51] were not confirmed against a registry.
- Values from figures were read by eye from 300-600 dpi renderings; the refits and model checks are the reviewer's own, on digitized or read values, and are approximate.
- Issue numbers I-4, I-6 and I-8 were moved out of the Major list in verification and are not reused.
- No raw data are available. No priority search beyond the cited and opened works was made.
