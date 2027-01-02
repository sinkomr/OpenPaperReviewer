# Review of "Observation and Control of Moiré-Tailored Topological Dirac States"

| | |
|---|---|
| Paper | arXiv:2604.25598v1 |
| Notices on the paper | none found (abstract page, 2027-01-02) |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports ARPES on a one-dimensionally compressed AgTe monolayer on Ag(111) and argues that folded bands form massless Dirac nodal lines, protected by a glide symmetry of the superlattice and tunable through its period. The replica bands, the sizable gaps that show an initial-state superlattice potential, and the change of the spectra with preparation are well supported. The stronger statements are not: the data show no resolved gap at the crossings but set no upper limit; the protecting glide is a symmetry only of a model that keeps one Ag layer under the AgTe, and hcp and fcc sites are inequivalent on the real surface; and the velocity at the crossing is about that of the unfolded parent band. The most important reason is the symmetry point: "enforced and robustly protected" should read as approximate, with an unmeasured and uncalculated residual gap.

**In plain language.** The team stretched a repeating pattern across a one-atom-thick layer and saw copies of its electron bands, with gaps where the copies mix. Where two copies cross, no gap is visible. The measurements cannot yet tell a truly zero gap from a small one, and the argument that the gap must be zero leaves out the deeper layers of the silver crystal.

## 2. What the paper establishes

- Replica bands appear in the compressed phase and not in the √3 phase (B-01), with gaps of about 0.16 eV in the replica family (B-03), which show that the potential acts on the initial states (B-05). This argument is sound and has precedent [C-002].
- Crossing features sit where folding places them (C-01), and the two-level value |V(G2)| ≈ 80 meV follows from the gap (C-05).
- Preparations with different compression give crossings and gaps spanning about a factor of two (E-06).
- The √3 starting structure agrees with an earlier LEED-IV study [C-001] (A-01), and the glide-plus-time-reversal algebra is correct for the assumed symmetry (D-03).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The crossings are not shown to be gapless, so the nodal line is not measured (C-02, D-01)

No energy or momentum cuts, resolution or upper limit are given. In the embedded spectra the feature at the crossing is about 0.11 eV (Fig. 3c) to 0.16 eV (Fig. 1f) wide, against about 0.10 eV for the parent band at the same momentum (rough fits). A splitting below roughly 0.05–0.1 eV could be hidden. The data are consistent with a degeneracy; an EDC/MDC analysis with a stated bound would resolve this.

#### I-2: The protecting glide symmetry is approximate (D-02)

The glide of Fig. 2e exchanges hcp and fcc sites. These are equivalent only if the substrate is a single Ag layer, which the paper says it assumes. On fcc Ag(111) they differ, and the √3 phase of the same material is found in hcp and not fcc sites [C-001]. Then V(G_odd) need not vanish and a gap can open at the zone boundary. The size may well be small (the deeper layers are farther from Te), but no number is given. A full-slab DFT value of the boundary gap would settle it.

#### I-3: "Slow" electrons: the crossing velocity is not visibly reduced (C-03)

From Γ to the crossing momentum the moiré band drops 0.10 ± 0.02 eV and the parent α band 0.08 ± 0.02 eV (read from Figs. 1f and 1c). The minibands are narrow because the mini-zone is small; a reduced Fermi velocity of the kind reported for honeycomb moiré systems [C-007, C-008] is not shown. The paper defines "slow" through reduced kinetic energy, which narrow minibands meet, but presents this as evidence for that slow-Dirac paradigm. A fitted velocity for both phases would settle it.

#### I-4: The temperature series does not show a period change (E-02)

The crossing momenta at room temperature and 40 K, 0.082 ± 0.012 and 0.088 ± 0.010 Å⁻¹, agree within uncertainty. The two spectra are from the same sample and do differ: the bands move by about 70 meV on cooling and the gap appears larger. Neither fixes a change of period. LEED at both temperatures would decide it.

## 4. Minor and cosmetic points

- A-03: the Fig. 1 caption says the Fig. 1f data are those of Fig. 3a (sample A, room temperature); they match Fig. 3c (sample B, 40 K) instead, and (13×√3) fits sample B's momenta, not sample A's.
- C-06: with the paper's Fourier series the hollow–bridge difference is 4|V(G2)| ≈ 0.32 eV, not |V(G2)| = 80 meV.
- C-07: p. 5 writes V(r_hcp) = V(r_fcc) ⇔ V(G_odd) = 0; two-point equality only fixes the sum.
- C-08: the data bound V(G1) by about the linewidth; they do not make it zero.
- A-05: reduced charge transfer is offered without a measurement.
- B-04: W is undefined and the flat-layer bandwidth is not measured.
- C-04: model agreement is qualitative; parameters are not in the main text.
- D-04, F-03: the spin-orbit hourglass states and quantum metric rest on unshown or unpublished work.
- E-01: the A–B momentum difference is about 1.2σ.
- E-03: the gap appears larger at 40 K (≈0.155 against ≈0.09–0.12 eV, uncertain), which this pair cannot tie to a period change of about 7%; the link between gap and period rests on Fig. 3d.
- E-04: reversibility is stated without data.
- E-05: "universal" proportionality rests on three points below g = 0.14 Å⁻¹, a cluster, and a g = 0 anchor where no replica gap exists.
- F-01: [37] is an optical study, not transport.
- F-02: priority cannot be judged here.
- Cosmetic: the Fig. 3 caption labels panel d as "f"; the √3 layer is called "flat" though the cited structure study finds it buckled [C-001]; [41]'s year differs from its record.

## 5. Concerns raised at intake

None: standard review.

## 6. References

Records of refs. 1–48 match except the year of [41]; [48] has a published correction (background use). [44], [43] (abstract), [17], [14], [42] and [38] support their use. [37] supports the physics but not "transport". [45] is an analogy from Au(111). [46] could not be read beyond its abstract (publisher PDF refused), so its support is unverified. [49] and [50] are in preparation.

## 7. Methods

LEED and ARPES with a √3 control phase, and the gap-based initial-state argument, are sound. Gaps: no lineshape analysis or resolution; no period measurement per preparation; undescribed extraction for Fig. 3d; symmetry analysis for a truncated substrate; no supplement or data statement.

## 8. What would settle the open questions

1. EDC/MDC fits at the crossing and along the zone edge at stated resolution, giving an upper limit on the gap. (Resolves I-1.)
2. Full-slab DFT of the boundary gap and V(r_hcp) − V(r_fcc). (I-2.)
3. Fitted velocities of moiré and parent bands at the same momentum. (I-3.)
4. A table per preparation: LEED period, coverage, temperature, momenta, ΔE; LEED at both temperatures. (I-4 and Fig. 3d.)
5. The supplement and the raw spectra.

No finding is Critical; items 1 and 2 are the most decisive.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: replica bands | established |
| B-05: initial-state, moiré-dressed | established |
| C-01: Dirac-like crossings | established |
| C-02: gapless massless Dirac states | established in part |
| C-03: slow, superlattice-quenched | established in part |
| D-01: nodal lines at zone boundary | established in part |
| D-02: enforced, robust protection | established in part |
| E-06: control by moiré period | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | √3 structure at hcp sites | 1 | Supported | — | High |
| A-02 | One-dimensional compression | 1 | Supported | — | Medium |
| A-03 | Identity of the Fig. 1f data | 1 | Contradicted | Minor | High |
| A-04 | ≈400 meV shift | 1 | Supported | — | High |
| A-05 | Charge-transfer reading of the shift | 2 | Unsupported | Minor | Medium |
| B-01 | Replica bands | 2 | Supported | — | High |
| B-02 | Only α affected | 2 | Supported | — | Medium |
| B-03 | ΔE ≈ 160 meV | 2 | Supported | — | High |
| B-04 | Bandwidth 200 meV and tenfold quenching | 2 | Partially Supported | Minor | Medium |
| B-05 | Initial-state character of the crossings | 2 | Supported | — | Medium |
| C-01 | Crossings observed | 2 | Supported | — | Medium |
| C-02 | Gapless, massless Dirac states | 3 | Partially Supported | Major | Medium |
| C-03 | Slow electrons from superlattice quenching | 2 | Partially Supported | Major | Medium |
| C-04 | Model agreement | 1 | Partially Supported | Minor | Medium |
| C-05 | |V(G2)| ≈ 80 meV | 1 | Supported | — | High |
| C-06 | Hollow–bridge potential difference | 1 | Contradicted | Minor | High |
| C-07 | Eq. 1 | 1 | Supported | — | High |
| C-08 | Odd terms must vanish | 2 | Partially Supported | Minor | Medium |
| D-01 | Nodal lines at the zone boundary | 3 | Partially Supported | Major | Medium |
| D-02 | Enforced, robust symmetry protection | 3 | Partially Supported | Major | Medium |
| D-03 | (M̃yT)² phase | 1 | Supported | — | High |
| D-04 | Hourglass states with spin-orbit coupling | 2 | Cannot Evaluate | Minor | Medium |
| E-01 | Dirac momentum rises with coverage | 1 | Partially Supported | Minor | Medium |
| E-02 | Temperature-driven change of moiré phase | 2 | Partially Supported | Major | Medium |
| E-03 | Gap growth proves scaling with period | 2 | Partially Supported | Minor | Medium |
| E-04 | Reversibility | 1 | Cannot Evaluate | Minor | High |
| E-05 | Universal linear scaling | 2 | Partially Supported | Minor | Medium |
| E-06 | Control by moiré period | 2 | Supported | — | Medium |
| F-01 | Transport demonstration in [37, 38] | 1 | Partially Supported | Minor | High |
| F-02 | First momentum-resolved evidence | 2 | Cannot Evaluate | Minor | Low |
| F-03 | Quantum metric at the mini-gaps | 2 | Cannot Evaluate | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | M. Ünzelmann et al. (doi:10.1103/PhysRevLett.124.176401) | full_text | confirmed |
| C-002 | I. Pletikosić et al. (doi:10.1103/PhysRevLett.102.056808) | full_text | confirmed |
| C-003 | E. Wang et al. (doi:10.1038/nphys3856) | full_text | confirmed |
| C-004 | D. Marchenko et al. (doi:10.1103/PhysRevB.108.115155) | abstract | confirmed |
| C-005 | M. M. Hirschmann et al. (doi:10.1103/PhysRevMaterials.5.054202) | full_text | confirmed |
| C-006 | S. M. Young and C. L. Kane (doi:10.1103/PhysRevLett.115.126803) | full_text | confirmed |
| C-007 | D. Yang et al. (arXiv:2504.17970) | full_text | confirmed |
| C-008 | L. Ma et al. (doi:10.1038/s41563-025-02359-8) | full_text | confirmed |
| C-009 | M. El-Batanouny et al. (doi:10.1103/PhysRevLett.58.2762) | abstract | confirmed |
| C-010 | L. Hammer et al. (doi:10.1016/j.susc.2024.122589) | abstract | unverified |
| C-011 | A. Damascelli et al. (doi:10.1103/RevModPhys.75.473) | full_text | corrected |
| C-012 | Ref. [41], J. Biedermann and L. Janssen (arXiv:2509.04561) | metadata | unverified |
| C-013 | Ref. [48], B. Bradlyn et al. (doi:10.1038/nature23268) | metadata | unverified |
| C-014 | Correction to [48] (doi:10.1038/s41586-020-2305-x) | metadata | unverified |

## Appendix C: Limits of this review

- The supplementary material was not available (no ancillary files; no published version listed).
- Values read from embedded colour-mapped images carry about ±0.02 eV and depend on a colour-to-intensity inversion; widths are rough.
- Published versions of C-001, C-002, C-003, C-005, C-006, C-008, C-011 were not opened (preprints read).
- C-004, C-009, C-010 were read as abstracts only; C-010 does not settle the point it is cited for.
- C-012 to C-014 were checked as records only; no finding rests on them.
- Refs. 49 and 50 are unpublished. Background references were checked for record only.
- The literature search for the priority claim was limited.
