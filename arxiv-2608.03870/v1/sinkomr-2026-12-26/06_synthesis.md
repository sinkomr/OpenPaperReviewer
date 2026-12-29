# Review of "Surface-Selective Probe of Spin-Triplet Superconductivity in Rhombohedral Graphene"

| | |
|---|---|
| Paper | arXiv:2608.03870v1 |
| Notices on the paper | none found (https://arxiv.org/abs/2608.03870v1) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports three superconducting pockets in one rhombohedral pentalayer graphene device with monolayer WS2 on one face, and argues that their arrangement under reversal of the displacement field D shows spin-triplet pairing. The pockets and the asymmetry are well shown. The pairing conclusion is established only as compatibility: the induced spin-orbit coupling is not measured, the model's coupling term as written has no layer dependence, no bare control is measured and the parent-state premises rest on data not shown, and the pairing carriers of SC1 are assigned rather than determined. The single most important reason is that loss of a pocket at one sign of D does not by itself separate a triplet state being broken from a change of the parent metal, a possibility the paper itself raises.

**In plain language.** The team cooled a five-layer graphene sheet with a special one-sided coating and found three small regions where it conducts without measurable resistance. Flipping an electric field changes which regions appear. That observation is solid. The conclusion about how the electrons pair up is a reasonable idea that the measurements do not yet prove.

## 2. What the paper establishes

- Three superconducting pockets with dome-shaped dV/dI, field and temperature suppression (A-01), with SC3 the weakest (A-05).
- The two stronger pockets occur at opposite signs of D, with nothing comparable at the mirrored points (B-01, B-03).
- A bulk full metal at high density, gate-tracking regime boundaries, fringe rotation and the single-surface location of SC2 and SC3 (C-01 to C-05).
- The symmetry statement that Ising coupling leaves time-reversed singlet partners degenerate but splits same-spin intervalley partners (D-05), and that SC2's behaviour is consistent with a hole-like same-spin triplet (E-03).

Well done: quantum-oscillation maps at many D values in the Extended Data, a dual-graphite-gate design giving independent control of n and D, and a discussion that states two candidate parent states for SC1.

## 3. Main problems

### 3.1 Critical

None. Each headline claim survives in a narrower form.

### 3.2 Major

#### I-1: The asymmetry does not discriminate pairing symmetry (E-05, E-06)

The argument is that Ising coupling breaks same-spin intervalley pairs but not singlets. That holds at a fixed parent state. SOC or the interface can also change which parent metal forms, which removes a superconductor of either symmetry; the paper says the suppression "may therefore reflect more than pair breaking of an otherwise unchanged parent state" (Conclusions). In related TMD-proximitized rhombohedral graphene, pockets are suppressed, weakened and created, attributed in part to changes of isospin order [C-001, C-003]. No observable that separates singlet from triplet (in-plane critical field, for example) is measured. The data show compatibility, not "strong evidence". Resolution: compare normal-state fermiology at mirrored points quantitatively, and measure in-plane critical fields.

#### I-2: The induced spin-orbit coupling is assumed, not measured (D-02, F-02)

No weak localization, Landau-level or oscillation-splitting determination of λ_I appears, and no WS2 twist angle (in calculations the valley-Zeeman coupling varies little with angle but vanishes at 30° [C-008]). A probe whose perturbation is uncalibrated cannot yet be called established. Earlier one-sided TMD devices exist in rhombohedral trilayer and tetralayer graphene [C-001, C-003], and the published Ref. [16] reports one in R5G/WS2 itself [C-001]; the method needs to be stated against them. Resolution: measure λ_I in this device and compare with these results.

#### I-3: The model does not yet show that SOC leaves the parent state alone (D-03)

Eq. (12), H = (λ_I/2)(−1)^f Σ d†d, has no layer index or projector, so as written it splits all active-band states equally. Fig. 3b shows that 1 meV changes the flavor-polarization map only modestly, but not layer polarization or Fermi surfaces, nor couplings up to the "few meV" the text mentions. Its 1 meV map is slightly less symmetric in D than the 0 meV one, which suggests the computed term may have been layer-weighted and the equation incomplete. Resolution: state the term used and show layer densities and Fermi surfaces with and without it.

#### I-4: Which carriers pair in SC1 is assigned by the rule being tested (E-01, E-02, C-09)

In the SC1 region both surfaces are occupied and the hole-like surface pocket faces WS2 (Fig. 3g). The rule holds only if the electron-like pocket pairs. Ref. [12] suggests a primary conduction-band role in thicker stacks [C-007], not in R5G/WS2. Bare R5G has a pocket at a nearby density and D with T_BKT ≈ 130 mK, close to SC1's 120 mK, while Ref. [16] reports it weak in its R5G/WS2 device [C-001]. These cross-device comparisons at somewhat different D do not decide the question, but they call for discussion.

#### I-5: Parent-state spin and valley polarization rest on unshown data (C-07, C-08)

The absence of a large anomalous Hall response is used to exclude a valley-polarized parent, but no Rxy data appear anywhere in the paper. Oscillation frequencies fix degeneracy, not which flavor is lifted. Showing Rxy field sweeps would settle the first point.

## 4. Minor and cosmetic points

- A-02: "exceeding Bcrit ≃ 26 mT" while Fig. 1h ends near 25 mT; SC2 shows a modulated field response (central lobe about ±2.5 mT, revivals near ±4.7 and ±7.8 mT) that is not discussed.
- A-03: quoted Ic (24, 16, 10 nA) sit where dV/dI has recovered; peaks are at about 19, 12, 8 nA.
- A-04: quoted Tc (120, 55, 35 mK) are onset-like; half-resistance values from the curves are about 100, 43, 27 mK. No criteria are given.
- A-06: no Rxy shown although its vanishing is claimed; no Rxx(T).
- C-06: SC1 parent preference lacks quoted frequencies.
- B-02: Ref. [15] concerns electron doping. Ref. [16]'s bare map shows the main pocket at both signs of D only up to 0.1 V/nm, and the pocket nearest SC1 at positive D only [C-001, C-002]. Mirror symmetry makes the baseline expected.
- E-04: SC3 lies near the extension of the bare pocket's boundary [C-001], so a weakened remnant is a reasonable reading, but nothing appears at the mirrored unexposed point, which the paper should explain.
- D-04: λ_I = 1 meV is a WSe2 bilayer model value; that work estimates 0.7 meV [C-004].
- D-06 (cosmetic): Methods say "SC2 point"; Fig. 3i,j are at position 5 (SC1).
- E-07: a prediction about in-plane field that was not measured (Cannot Evaluate).
- E-08: SC3 canting scenario is speculative.
- F-01: Refs. [47, 48] concern intrinsic TMD superconductors [C-005, C-006]; [28-30] are the works that show the stated effect.
- F-04 (cosmetic): Fig. 1 caption panel letters a-d do not match the figure.
- D at which Fig. 1e-m were taken is not stated; SC2 densities differ between panels f and l.

## 5. Concerns raised at intake

None (standard review; the run was automated).

## 6. References

[15] concerns electron-doped superconductivity and does not bear on the ±D symmetry it is cited for; [16] shows it only for the main bare pocket at small |D|. [47] and [48] do not concern TMD-induced coupling. [28] supports the order of magnitude of λ_I in a different system; [12] supports the SC1 assignment only in part; [33] supports the general SOC statement. [16] and [33] are closer precedents than the text indicates. [41] was also opened.

## 7. Methods

Superconductivity identification is sound in kind, without stated criteria. Fermiology is extensive and sound for the regime structure, without quoted frequencies. SOC calibration and a bare control are missing. The electrostatic model supports the layer assignment; the SOC term as written needs a layer projector. Data are on request only.

## 8. What would settle the open questions

1. In-device measurement of λ_I, with WS2 twist angle. *(smallest set, with 2 and 3)*
2. Same-process bare R5G over both signs of D and |D| up to 0.45 V/nm, and a second one-sided device.
3. In-plane critical fields of SC1 and SC2 against the Pauli limit and against the SOC scale.
4. Recalculation with layer-projected SOC, showing layer densities at ±D.
5. Rxy sweeps and FFT frequency sum rules at the parent states.
6. Rxx(T) traces and stated criteria; data deposit.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: three superconducting pockets | established |
| A-05: SC3 is the weakest | established |
| B-01: SC1 and SC2 at opposite signs of D | established |
| C-09: layer polarization and Fermi surfaces identified | established in part |
| E-01: suppression when active carriers face WS2 | established in part |
| E-05: evidence for spin-triplet pairing with hole- and electron-like carriers | established in part (compatibility only, for SC2) |
| F-02: one-sided TMD established as a probe of spin structure | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Three superconducting pockets | 2 | Supported | — | High |
| A-02 | Perpendicular critical fields | 1 | Partially Supported | Minor | High |
| A-03 | Critical currents | 1 | Partially Supported | Minor | High |
| A-04 | Transition temperatures | 1 | Partially Supported | Minor | Medium |
| A-05 | SC3 is the weakest pocket | 1 | Supported | — | High |
| A-06 | Zero resistance and Hall signal | 2 | Partially Supported | Minor | High |
| B-01 | Opposite-D robust pockets | 2 | Supported | — | High |
| B-02 | Pristine R5G symmetry from citations | 1 | Partially Supported | Minor | Medium |
| B-03 | Mirrored counterparts absent | 2 | Supported | — | Medium |
| C-01 | Bulk full metal | 1 | Supported | — | High |
| C-02 | Gate-tracking boundaries | 1 | Supported | — | High |
| C-03 | Fringe rotation in Region II | 1 | Supported | — | Medium |
| C-04 | SC2 and SC3 are single-surface | 2 | Supported | — | Medium |
| C-05 | Parent phases of SC2 and SC3 | 2 | Supported | — | Medium |
| C-06 | SC1 parent: electron-hole semimetal | 2 | Partially Supported | Minor | Medium |
| C-07 | No large anomalous Hall response | 2 | Unsupported | Major | High |
| C-08 | Spin-polarized two-valley parent | 2 | Unsupported | Major | Medium |
| C-09 | Layer polarization and Fermi surfaces identified | 2 | Partially Supported | Major | Medium |
| D-01 | Proximity SOC is surface-selective | 1 | Supported | — | High |
| D-02 | WS2 used as spin-orbit probe | 2 | Partially Supported | Major | High |
| D-03 | SOC does not reorganize fermiology | 2 | Partially Supported | Major | Medium |
| D-04 | Value of the SOC strength | 1 | Partially Supported | Minor | High |
| D-05 | Ising SOC and pairing symmetry | 1 | Supported | — | High |
| D-06 | Fock calculation location | 1 | Partially Supported | Cosmetic | Medium |
| E-01 | Suppression when carriers face WS2 | 2 | Partially Supported | Major | Medium |
| E-02 | Electron-like pocket pairs in SC1 | 2 | Unsupported | Major | Medium |
| E-03 | SC2 consistent with hole-like triplet | 2 | Supported | — | Medium |
| E-04 | SC3 fits the hierarchy | 2 | Partially Supported | Minor | Medium |
| E-05 | Evidence for spin-triplet pairing | 3 | Partially Supported | Major | Medium |
| E-06 | Conventional singlet hard to reconcile; strong evidence | 3 | Unsupported | Major | Medium |
| E-07 | Field-induced river absent or modified | 2 | Cannot Evaluate | Minor | Medium |
| E-08 | SC3 as intermediate canted regime | 2 | Unsupported | Minor | Medium |
| F-01 | Citations for SOC-enhanced superconductivity | 1 | Partially Supported | Minor | High |
| F-02 | Established probe of spin structure | 2 | Partially Supported | Major | Medium |
| F-03 | Earlier triplet evidence relied on field | 1 | Supported | — | Medium |
| F-04 | Figure 1 caption | 1 | Contradicted | Cosmetic | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | J. Seo, A. A. Cotten et al., Family of magnetic field-boosted superconductors in rhombohedral graphene, Nature (2026) | full_text | corrected |
| C-002 | T. Han, Z. Lu, Z. Hadjri et al., Signatures of chiral superconductivity in rhombohedral graphene, Nature 643, 654 (2025) | full_text | confirmed |
| C-003 | J. Yang et al., Impact of spin-orbit coupling on superconductivity in rhombohedral graphene, Nat. Mater. 24, 1058 (2025) | full_text | confirmed |
| C-004 | Y. Zhang et al., Enhanced superconductivity in spin-orbit proximitized bilayer graphene, Nature 613, 268 (2023) | full_text | confirmed |
| C-005 | S. C. de la Barrera et al., Tuning Ising superconductivity with layer and spin-orbit coupling in two-dimensional transition-metal dichalcogenides, Nat. Commun. 9 (2018) | full_text | confirmed |
| C-006 | J. M. Lu et al., Evidence for two-dimensional Ising superconductivity in gated MoS2, Science 350, 1353 (2015) | full_text | confirmed |
| C-007 | M. Kumar et al., Superconductivity from dual-surface carriers in rhombohedral graphene, Nat. Phys. 22, 862 (2026) | full_text | confirmed |
| C-008 | T. Naimer, K. Zollner, M. Gmitra, J. Fabian, Twist-angle dependent proximity induced spin-orbit coupling in graphene/transition metal dichalcogenide heterostructures, Phys. Rev. B 104, 195156 (2021) | full_text | confirmed |
| C-009 | A. Okounkova et al., Anomalous metal and superconducting phases in rhombohedral graphene (2026) | full_text | confirmed |
| C-010 | M. Kumar et al., Pervasive spin-triplet superconductivity in rhombohedral graphene (2025) | full_text | confirmed |

## Appendix C: Limits of this review

- [15], [28], [33], [47], [48], [12] were read as arXiv preprints; F-01 rests on preprint versions. For [16], figures were read in the preprint; the published text was opened but its figure images were not reachable. The R5G/WS2 device appears in the published text only and its data were not seen.
- [10], [13], [27], [45], [46] were not deep-read; no negative verdict rests on them.
- Values read from plots carry the reading uncertainties stated; curve temperatures were matched to colour bars.
- Raw data were not available. The Hartree-Fock calculations were not reproduced.
