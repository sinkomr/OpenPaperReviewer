# Review of "Localized Majorana spintronics in the topological superconductor Fe(Te,Se)"

| | |
|---|---|
| Paper | arXiv:2612.34820, v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-25 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.4 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports spin-polarized tunnelling on a zero-bias state at interstitial Fe atoms in FeTe0.55Se0.45, and argues that it is a Majorana zero mode whose spin shows hysteresis. The measurements of spin contrast and field-history loops stand: a large contrast with a Ni tip, a butterfly-shaped loop, offset single loops with a Cr tip, and inversion of polarity and offset after the Cr apex is changed. The spin data give evidence for a Majorana mode, but its identity as stated, the claim to distinguish it from trivial states, the origin of the hysteresis and the use as a memory are established only in part. The single most important reason is that no measurement under the same protocol shows how a trivial zero-energy state, or history-dependent trapped flux, would behave.

**In plain language.** The authors watched the tunnelling signal at a single iron atom on a superconductor change depending on which way a magnetic field had previously been applied. That memory-like behaviour is visible in the data. Whether it comes from an exotic "Majorana" particle, or from a more ordinary magnetic state, is not settled by these measurements.

## 2. What the paper establishes

- A sharp, spatially unsplit zero-bias state sits at a four-fold symmetric interstitial site and is gone at 15 K (B-01, B-02).
- Its conductance depends strongly on tip spin orientation and field history, localized at the atom (C-01, C-05).
- History-dependent loops appear with both tip types, offset by about 0.1 T with Cr, with offset and polarity inverted after a voltage pulse (D-01, D-03, D-04, D-05, D-06).
- The experimental design includes useful guards: tip calibration on Fe1+xTe (A-05, A-06), clean-surface gap checks (A-04), a 15 K null spectrum (B-06), mapping at each field, and unsymmetrized loop data.
- Spin contrast at an unsplit zero-bias state, which adds evidence for a Majorana mode (F-02).
- The model calculation reproduces the expected spin selectivity of a vortex Majorana mode (E-03, E-04), and a finite-energy bound state measured as a control shows opposite polarizations (C-06).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The spin contrast adds evidence but does not settle the Majorana identity (F-01, F-03)

The diagnostic rests on the statement that a zero-energy Yu-Shiba-Rusinov (YSR) state gives no spin contrast (Fig. 1b). This follows in a spin-conserving quantum-impurity model with setpoint normalization [C-001], also when electron and hole weights differ, and an experiment on Fe adatoms on the same material saw no contrast for its zero-bias peaks [C-002]. The paper's data therefore count against a simple Shiba state, and the statement that they provide evidence for Majorana zero modes is supported (F-02). The model does not cover spin-orbit-coupled or multi-orbital impurity states, although the paper invokes strong spin-orbit coupling, and no trivial zero-energy state is measured; the YSR control (ED Fig. 5) lies at ±0.4 meV. Stating the hysteretic polarization as that "of the Majorana zero mode" (F-01), and distinguishing Majorana modes from trivial states in general (F-03), go further than this. To resolve it: the same field loops on a confirmed trivial zero-energy state, and an independent Majorana signature on the same atom.

#### I-2: The origin of the hysteresis, and its use as a memory, are not tested (E-05, F-04)

The paper assigns the hysteresis to a bistable local Fe moment. No sweep with a nonmagnetic tip, repeated cycle, or variation of sweep range or rate is shown, so flux trapped in the superconductor after 0.4-1.5 T excursions is not excluded as a contributor to the loop width; the tip-dependent sign of the offset argues against flux as the cause of the offset. The cited scanning SQUID study saw interstitial-Fe anomalous vortices reverse hysteretically near ±3 mT at 1.5 K [C-003], far below the roughly 0.2 T here; probe, temperature and sample differ, and the paper does not discuss it. For a memory claim, retention and repeated write-read cycles are also missing. To resolve it: nonmagnetic-tip sweeps, several sweep ranges and rates, sweeps on a non-magnetic site, and retention measurements.

## 4. Minor and cosmetic points

- C-04: "near-maximal" polarization is not established. The argument divides about 38% by a 46% limit taken from planar Ni-film junctions [C-008], not a measurement of this tip apex. The paper's own spectra give about 36% (Fig. 2g) and 31% (Fig. 2i), its loop 16-26% (Fig. 3b), and the Cr tip about 11%. The abstract and summary claim only "pronounced" polarization, which stands.
- C-02: 38% has no uncertainty and is at the top of the range in the paper's own data.

![Spectra of Fig. 2g and 2i](figures/fig2g_2i.png)

*Compare the two zero-bias peak heights in each panel: about 55.5 and 26 nS (top), 57 and 30 nS (bottom). From Fig. 2g and 2i of Deng et al., arXiv:2612.34820v1; cropped from the figure and rescaled.*

- E-01: the statement that a zero-energy YSR state gives no contrast needs its conditions (spin-conserving impurity, setpoint normalization).
- D-07, D-08: the Ni-tip transition is near 60-80 mT (fit 60 mT), not clearly "near ±100 mT"; "intrinsic" coercive field assumes the tip only shifts the loop. The loop half-width itself is about 0.2 T.
- D-09: locality of the tip exchange field is not tested by changing tip height.
- D-02: the normalization of the symmetrized data in Fig. 3c is not given.
- E-07: 1.29 T follows from applying g = 2 to a moment already in Bohr magnetons; a single-domain switching field from the same numbers is about 5.2 T. Spin-orbit coupling is not mentioned in the DFT methods.
- E-02: ref. 22 proposes, and does not establish, the Majorana assignment [C-004].
- E-06: ref. 40 does not establish an out-of-plane moment [C-005].
- A-07: the Dirac branches in ED Fig. 8 rest largely on guide curves.
- B-05: side-peak polarization is not "very weak" at -1 meV (about a third of the zero-energy contrast in ED Fig. 6).
- B-03: the occurrence rate cannot be evaluated; no counts are given.
- F-05: the two states are a classical magnetic bit; no Majorana parity is encoded.
- The two Ni-tip branches differ at B = 0 (about 41.5 and 35 nS, Fig. 3b), which is not discussed.

## 6. References

Refs. 32, 35 and 36 support their use. Ref. 23 supports the existence of anomalous vortices but reports a much smaller reversal field. Refs. 22, 34, 40 and 42 support their use in part (sections 3 and 4). Ref. 51 (Farhang) reports surface ferromagnetism and finds its Kerr remanence not dominated by trapped vortices. Ref. 42 was read as an abstract only. Refs. 44, 45, 48 and the other works listed as not checked in the triage were not opened.

## 7. Methods

Tip calibration and the setpoint control are sound for establishing that the contrast is spin-dependent. Mapping at each field guards against drift. Gaps: no apex polarization; no uncertainties or repeat cycles; no nonmagnetic-tip sweep; no counts of impurities; no trivial zero-energy comparison; incomplete description of normalization, model size and DFT settings; data only on request in this version.

## 8. What would settle the open questions

No finding is Critical. In order of weight:
1. The same field loops with a nonmagnetic tip, over several sweep ranges and rates (I-2).
2. The same protocol on a confirmed trivial zero-energy state (I-1).
3. Loops on several impurities and crystals, with counts and repeated cycles (I-1, I-2).
4. An independent Majorana signature on the same atom, such as conductance versus tip coupling (I-1).
5. Offset and width versus tip height, and retention time at zero field (I-2).
6. Apex polarization on a reference surface (C-04).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: pronounced spin contrast of the zero-bias state | established |
| D-01: butterfly loop with a Ni tip | established |
| D-04: single offset loop with a Cr tip | established |
| D-05: polarity and offset switched by the tip | established |
| F-01: hysteretic spin polarization of the Majorana mode | established in part |
| F-02: evidence for Majorana zero modes | established |
| F-03: trivial states distinguished for the first time | established in part |
| F-04: controllable memory bistability | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Transition temperature | 1 | Supported | none | Medium |
| A-02 | Electronic temperature | 1 | Supported | none | High |
| A-03 | Interstitial concentration | 1 | Supported | none | Medium |
| A-04 | Tips do not break pairs | 1 | Supported | none | High |
| A-05 | Ni tip follows the field | 2 | Supported | none | Medium |
| A-06 | Cr tip fixed within ±1.5 T | 2 | Supported | none | Medium |
| A-07 | Surface Dirac state in the same batch | 2 | Partially Supported | Minor | Medium |
| A-08 | Field-induced vortices move | 1 | Supported | none | High |
| B-01 | Non-split zero-bias state at a C4 site | 1 | Supported | none | High |
| B-02 | Peak gone above Tc | 1 | Supported | none | Medium |
| B-03 | Occurrence rate | 2 | Cannot Evaluate | Minor | Low |
| B-04 | Side peaks as vortex-core states | 2 | Supported | none | Medium |
| B-05 | Side peaks barely polarized | 2 | Partially Supported | Minor | High |
| B-06 | Normal-state contrast compensated | 2 | Supported | none | Medium |
| C-01 | Spin-dependent zero-bias conductance | 2 | Supported | none | High |
| C-02 | Polarization of about 38% | 2 | Partially Supported | Minor | High |
| C-03 | Larger than other platforms | 2 | Supported | none | Medium |
| C-04 | Near-maximal polarization | 3 | Unsupported | Minor | Medium |
| C-05 | Contrast strongest at zero energy | 1 | Supported | none | High |
| C-06 | Control on a finite-energy bound state | 2 | Supported | none | Medium |
| D-01 | Butterfly loop with the Ni tip | 3 | Supported | none | Medium |
| D-02 | Tanh-product fit | 1 | Partially Supported | Minor | High |
| D-03 | Switching scale of order 100 mT | 2 | Supported | none | Medium |
| D-04 | Single biased loop with the Cr tip | 3 | Supported | none | Medium |
| D-05 | Polarity and bias switch with the tip | 2 | Supported | none | Medium |
| D-06 | Offsets of about 100 mT, opposite signs | 2 | Supported | none | Medium |
| D-07 | Same midpoint in all three loops | 2 | Partially Supported | Minor | Medium |
| D-08 | Intrinsic coercive field of 200 mT | 3 | Partially Supported | Minor | Medium |
| D-09 | Local exchange bias from the tip | 2 | Partially Supported | Minor | Medium |
| E-01 | Zero-energy YSR states show no contrast | 2 | Partially Supported | Minor | Medium |
| E-02 | Earlier identification as a pure MZM | 2 | Partially Supported | Minor | High |
| E-03 | Polarization from the Dirac surface state | 2 | Supported | none | Medium |
| E-04 | Model: fully polarized at the core | 2 | Supported | none | Medium |
| E-05 | Hysteresis from a bistable impurity moment | 3 | Partially Supported | Major | Medium |
| E-06 | Neutron picture of the moment | 2 | Partially Supported | Minor | Medium |
| E-07 | Anisotropy gives an upper bound of 1.3 T | 2 | Partially Supported | Minor | High |
| E-08 | Te hollow site and moment | 1 | Supported | none | Medium |
| E-09 | Why an earlier experiment saw no contrast | 2 | Supported | none | Medium |
| E-10 | Other probes report TRSB | 2 | Supported | none | Medium |
| F-01 | Hysteretic spin polarization of the Majorana mode | 3 | Partially Supported | Major | Medium |
| F-02 | Evidence for Majorana zero modes | 3 | Supported | none | Medium |
| F-03 | Trivial states distinguished for the first time | 3 | Partially Supported | Major | Medium |
| F-04 | Controllable memory bistability | 3 | Partially Supported | Major | Medium |
| F-05 | A natural bit | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

Status as verified in Phase 7; `citations.json` holds the supporting quotations.

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Jeon et al., Science 358, 772 (2017), doi:10.1126/science.aan3670; https://arxiv.org/abs/1710.04662 | full_text | confirmed |
| C-002 | Wang et al., Spin-polarized Yu-Shiba-Rusinov states in an iron-based superconductor, Phys. Rev. Lett. 126, 076802 (2021), doi:10.1103/PhysRevLett.126.076802; https://arxiv.org/abs/2011.05470 | full_text | confirmed |
| C-003 | Lin et al., Phys. Rev. X 13, 011046 (2023), doi:10.1103/PhysRevX.13.011046; https://arxiv.org/abs/2208.00642 | full_text | confirmed |
| C-004 | Jiang, Dai and Wang, Phys. Rev. X 9, 011033 (2019), doi:10.1103/PhysRevX.9.011033; https://arxiv.org/abs/1808.07072 | full_text | confirmed |
| C-005 | Thampy et al., Phys. Rev. Lett. 108, 107002 (2012), doi:10.1103/PhysRevLett.108.107002; https://arxiv.org/abs/1109.5196 | full_text | confirmed |
| C-006 | Sun et al., Phys. Rev. Lett. 116, 257003 (2016), doi:10.1103/PhysRevLett.116.257003; https://arxiv.org/abs/1603.02549 | full_text | confirmed |
| C-007 | Jäck et al., Science 364, 1255 (2019), doi:10.1126/science.aax1444; https://arxiv.org/abs/1906.10133 | full_text | confirmed |
| C-008 | Kim and Moodera, Phys. Rev. B 69, 020403 (2004), doi:10.1103/PhysRevB.69.020403 | abstract | confirmed |
| C-009 | Farhang et al., Phys. Rev. Lett. 130, 046702 (2023), doi:10.1103/PhysRevLett.130.046702; https://arxiv.org/abs/2208.06905 | full_text | corrected |
| C-010 | Yin et al., Nat. Phys. 11, 543 (2015), doi:10.1038/nphys3371; https://arxiv.org/abs/1403.1027 | abstract | confirmed |
| C-011 | Wang et al., Science 362, 333 (2018), doi:10.1126/science.aao1797 | abstract | confirmed |
| C-012 | Fan et al., Nat. Commun. 12, 1348 (2021), doi:10.1038/s41467-021-21646-x | abstract | confirmed |
| C-014 | Qiu et al., Nat. Commun. 14, 6691 (2023), doi:10.1038/s41467-023-42447-4 | abstract | confirmed |
| C-015 | Roppongi et al., Nat. Commun. 16, 6573 (2025), doi:10.1038/s41467-025-61651-y (author-name correction: doi:10.1038/s41467-025-62773-z) | abstract | confirmed |
| C-016 | Zaki et al., PNAS 118, e2007241118 (2021), doi:10.1073/pnas.2007241118 (correction: doi:10.1073/pnas.2102165118, not read) | abstract | confirmed |
| C-017 | Zhang et al., Science 360, 182 (2018), doi:10.1126/science.aan4596; https://arxiv.org/abs/1706.05163 | abstract | confirmed |
| C-018 | He et al., Phys. Rev. Lett. 112, 037001 (2014), doi:10.1103/PhysRevLett.112.037001 | abstract | confirmed |
| C-019 | Kawakami and Hu, Phys. Rev. Lett. 115, 177001 (2015), doi:10.1103/PhysRevLett.115.177001 | abstract | confirmed |
| C-020 | Wiesendanger, Spin mapping at the nanoscale and atomic scale, Rev. Mod. Phys. 81, 1495 (2009), doi:10.1103/RevModPhys.81.1495 | abstract | corrected |
| C-021 | Stoner and Wohlfarth, A mechanism of magnetic hysteresis in heterogeneous alloys, Phil. Trans. R. Soc. A (1948), doi:10.1098/rsta.1948.0007 | abstract | confirmed |

## Appendix C: Limits of this review

- Source data announced by the paper were not available; values from plots are read from the figures.
- Kim and Moodera (C-008) and several others were read as abstracts only; the publisher page for C-008 refused access.
- The preprint versions of some references were read, not the published versions.
- The content of the correction to ref. 49 was not read.
- Refs. 43-45 and 48 were not opened. The search for prior demonstrations (F-03) was brief.
- The DFT and lattice-model calculations were not rerun.
