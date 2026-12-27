# Review of "Electrically tunable superconducting dimensionality in stripe-ordered monolayer MoTe2"

| | |
|---|---|
| Paper | arXiv:2611.07302v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

The version reviewed has no Methods section and no supplementary material, although it refers to both (Methods, Figs. S1-S10, Notes 1-5).

## 1. Summary

The paper says that a stripe charge-density wave (CDW) in exfoliated monolayer 1T′-MoTe2 confines superconductivity to one in-plane direction, and that gating restores two-dimensional (2D) superconductivity. The stripe order (Raman and STM), a strongly direction-dependent resistance, and gate-induced superconductivity with low resistance in both directions are well shown. That superconducting correlations are confined to the stripe direction, that the electrons form quasi-1D channels, and that the CDW is the cause are only partly shown. The most important reason: the transport uses non-collinear radial contacts whose resistance ratios are geometry-amplified, and in Device 2 two of the four pairs of configurations that should agree do not.

**In plain language.** The material does develop a striped pattern when cooled, and electricity does flow much more easily in some arrangements of the contacts than in others. Applying a voltage to a nearby electrode does make it superconduct well. But the measurements cannot yet say how large the directional difference really is, or that the stripes are what causes it.

## 2. What the paper establishes

- A unidirectional stripe order with a period of about five lattice cells, with monolayer-only Raman modes (A-01, A-03, A-06). The STM and Raman probes are independent, and the period agrees with the atomic lattice in the same images and with an epitaxial-film report [C-005].
- A resistance that rises on cooling in one contact configuration and drops below about 7 K in the other (B-01, B-08), with superconducting signatures in I-V and dV/dI (C-01, C-03).
- At maximum hole doping, low resistance in both configurations and BKT-like I-V along the nominal a direction (D-01, D-02, D-03).
- A tunneling gap that opens below about 7 K (in part, E-02).
- DFT pocket topology (F-01).

## 3. Main problems

### 3.1 Critical

None. Every headline claim stands at least in a narrower form.

### 3.2 Major

#### I-1: Device 2 configurations that should agree do not (B-05, B-06)

Rotating the contact scheme of Fig. 2d by 180° exchanges the current and voltage pairs on the same four contacts. Zero-field, linear-response reciprocity [C-001] then requires equal resistance for any sample shape, and the two-fold symmetry the paper reports means the same. At 2 K, read from Fig. 2e: 0° 0.16 and 180° 0.85 kOhm (ratio about 5); 135° 5.6 and 315° 0.043 kOhm (ratio about 130). At 200 K, 135° and 315° still differ by about 2 (0.68, 1.45). The pairs 45°/225° and 90°/270° agree. So "a clear twofold symmetry" is contradicted by the figure, and "R90/R0 exceeding 200" holds against the 0° value (90° or 270°: about 210-230) but not against its reciprocal 180° value (about 40-44). The high 90°/270° against low 0°/180° resistance remains. Possible causes (non-ohmic contacts, current-dependent response, changes between runs, or a configuration that differs from the inset) are not distinguished by the paper. Resolution: per-contact I-V, stated currents, and repeated reciprocal pairs.

#### I-2: Resistance ratios are not resistivity anisotropy (B-02, B-06)

S and D are not opposite and the probes are not in line with the current, so each resistance mixes both resistivities. In Montgomery-type geometry the ratio grows roughly exponentially with sqrt(rho_b/rho_a) [C-002]. Model estimates made for this review (a axis along the source-drain line of the 0° configuration) give a measured ratio of 200 for rho_b/rho_a of about 4.5 (square) to 6 (disk, Fig. 2d contacts). The real geometry is unknown, so these set the scale only. Resolution: a resistivity tensor from the real geometry, or bars along a and b.

#### I-3: Confinement to the stripe direction and quasi-1D channels are not shown (C-04, F-07)

The a-type configuration of Device 1 shows a partial superconducting transition and the b-type one does not reach zero. But the b-type trace has features near 5-7 K, no b-type I-V is shown, and in an anisotropic or inhomogeneous conductor a partial transition can appear in one configuration only. Tunneling is out of plane and cannot indicate an in-plane direction. For the electronic states, there is no momentum- or real-space probe of channels; the model Fermi surface after gapping still has a closed contour (Fig. 4c), its stiffness ratio is about 5.7 (70%), and the text finds no clean Luttinger-liquid regime and leaves a reconstruction that keeps gapless quasi-1D channels to future work (p. 6). What stands: strongly anisotropic, incompletely superconducting transport in the stripe-ordered state.

#### I-4: The CDW is not isolated as the cause of the tunable dimensionality (D-06)

Gating changes the transport, but no measurement shows what the CDW does under gating, and the bilayer control is not supplied. Monolayer 1T′-MoTe2 near neutrality has been reported insulating with a gap of about 7.3 meV, and superconducting when doped, without reference to stripes [C-003]. Device 2 is also already anisotropic at 200 K, with upturns starting near 100 K, above the stated 80 K (B-04). Resolution: CDW strength and resistivity anisotropy against gate voltage on one device.

## 4. Minor and cosmetic points

- A-02 (Cannot Evaluate): The mode count and symmetry assignment are in Fig. S1, which is not supplied.
- A-04 (Partially Supported): Consistent with an amplitude mode and a folded phonon, but the fits that would identify them are in Fig. S2.
- A-05 (Partially Supported): A transition between 52 K and about 80 K is shown; the fit giving 80 K is not.
- A-07 (Cannot Evaluate): The bilayer STM control is only in Fig. S5.
- B-03 (Partially Supported): True in absolute ohms only; in relative terms the 0° map also changes by a large factor.
- B-04 (Partially Supported): Largest near zero doping at low T, but Device 2 is already anisotropic at 200 K and turns up near 100 K.
- B-07 (Partially Supported): "Exceeds related systems" holds as a difference in kind between configurations, not as a shown magnitude; for scale, an iron-arsenide resistivity ratio is about 2 [C-009], and KTaO3(111) shows large sheet-resistance anisotropy [C-008].
- B-09 (Unsupported): Ref. 32 sees both states in the same devices by changing density, so current direction is not shown to be the reason.
- B-10 (Cannot Evaluate): The bilayer transport control is only in Fig. S6.
- B-11 (Cannot Evaluate): The simulation is only in Supplementary Note 1.
- B-12 (Cannot Evaluate): Fig. S7 is not supplied.
- C-02 (Partially Supported): α saturates, but at about 3.3, above the BKT value of 3 below about 2.3 K.
- D-04 (Cannot Evaluate): Only in Fig. S9; the main-text electron side of Device 1 keeps finite resistance.
- D-05 (Partially Supported): Onset temperature is nearly unchanged in transport; the tunneling gate range is narrower and the split of causes is inferred.
- E-01 (Partially Supported): A V-shaped suppression is seen; nothing ties it to the CDW.
- E-02 (Partially Supported): The gap is clear; 1.6 meV rests on Note 2 and peaks sit at about 1.75-2.2 meV.
- E-03 (Partially Supported): Weak zero-bias change is shown; an onset Tc cannot come from single-temperature spectra.
- F-02 (Partially Supported): Partial nesting is illustrated; no susceptibility or energy calculation is shown.
- F-03 (Partially Supported): This pairing carries finite momentum (2Qe), which the text does not say.
- F-04 (Cannot Evaluate): Fig. 4d shows the curve; the calculation behind it is not supplied.
- F-05 (Partially Supported): A stiffness ratio near 6 is not compared quantitatively with any measured quantity.
- F-06 (Partially Supported): Ref. 44 gives one transition but also an apparent double Tc in transport, which is omitted.
- F-08 (Cannot Evaluate): Disorder evidence is in Note 4; the cited theory concerns organic chains.
- F-09 (Cannot Evaluate): The analysis is in Note 5.
- G-02 (Unsupported): No measurement here is sensitive to pair-density modulation.

## 6. References

- Tang et al. [32] support the insulating report but attribute it to a density-dependent gap, not current direction [C-003].
- Cheng et al. [34] treat the intrapocket channel as finite-momentum pairing, which the paper does not state [C-006].
- Cai and Zhou [44] support a single transition but also report apparent double Tc from anisotropy in transport [C-007].
- [31] and [33] support their use as far as read [C-004, C-005]; so does a related preprint read in place of [48] [C-009]; [21] and [45] in part [C-008, C-010].
- [36] could not be opened. [22] was not read. Sources were read as arXiv preprints.

## 7. Methods

Sound: CDW identification with two probes and an internal reference; several independent superconducting signatures; raw and filtered STM images. Gaps: non-collinear transport geometry without conversion; no reciprocity or contact check; no fit ranges or uncertainties for BKT; possible series resistance in tunneling; no Methods, supplement or data statement.

## 8. What would settle the open questions

1. Device 2 contact I-Vs and reciprocal pairs at stated currents (I-1).
2. rho_a(T) and rho_b(T) from real geometry, or Hall bars along both axes, with I-V for both (I-2, I-3).
3. CDW strength against gate on the same device as the transport (I-4).
4. Momentum-resolved or quasiparticle-interference evidence for quasi-1D states (I-3).
5. Release of Methods, supplement and data.

No finding is Critical; items 1 and 2 address most of the Major ones.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: stripe CDW develops | established |
| F-07: reorganizes states into quasi-1D channels | established in part |
| C-04: superconducting correlations confined to stripe direction | established in part |
| B-08: insulating behaviour perpendicular | established |
| D-03: doping drives 2D superconductivity | established |
| D-06: stripe order makes dimensionality tunable | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Monolayer-only Raman modes and a unidirectional STM superlattice that vanishes by 78 K. | 2 | Supported | none | High |
| A-02 | The mode count and symmetry assignment are in Fig. S1, which is not supplied. | 1 | Cannot Evaluate | Minor | Medium |
| A-03 | Both peaks are visible in the 1L spectrum and absent from 2L at 5 K. | 1 | Supported | none | High |
| A-04 | Consistent with an amplitude mode and a folded phonon, but the fits that would identify them are in Fig. S2. | 2 | Partially Supported | Minor | Medium |
| A-05 | A transition between 52 K and about 80 K is shown; the fit giving 80 K is not. | 2 | Partially Supported | Minor | Medium |
| A-06 | Period read from the figure agrees with about 5b within reading error. | 1 | Supported | none | High |
| A-07 | The bilayer STM control is only in Fig. S5. | 2 | Cannot Evaluate | Minor | Medium |
| B-01 | Both behaviours are plain in the Device 1 traces. | 1 | Supported | none | High |
| B-02 | Non-collinear four-probe configurations mix both resistivity components, so R is not a directional resistivity. | 2 | Partially Supported | Major | High |
| B-03 | True in absolute ohms only; in relative terms the 0° map also changes by a large factor. | 1 | Partially Supported | Minor | High |
| B-04 | Largest near zero doping at low T, but Device 2 is already anisotropic at 200 K and turns up near 100 K. | 2 | Partially Supported | Minor | Medium |
| B-05 | Device 2 gives 0°/180° differing by about 5 and 135°/315° by about 130 at 2 K. | 2 | Contradicted | Major | High |
| B-06 | True against the 0° value (about 210-230); against its reciprocal 180° value the ratio is about 40-44, and it is not a resistivity ratio. | 2 | Partially Supported | Major | High |
| B-07 | The comparison holds only as a difference in kind between resistance configurations; no resistivity anisotropy shows that the magnitude is larger. | 3 | Partially Supported | Minor | Medium |
| B-08 | The perpendicular-configuration resistance rises on cooling and saturates, an insulating-like response. The confinement half is C-04. | 2 | Supported | none | Medium |
| B-09 | Ref. 32 sees both states in the same devices by changing density, so current direction is not shown to be the reason. | 2 | Unsupported | Minor | Medium |
| B-10 | The bilayer transport control is only in Fig. S6. | 2 | Cannot Evaluate | Minor | Medium |
| B-11 | The simulation is only in Supplementary Note 1. | 1 | Cannot Evaluate | Minor | Medium |
| B-12 | Fig. S7 is not supplied. | 1 | Cannot Evaluate | Minor | Medium |
| C-01 | Resistance drop, nonlinear I-V and field suppression all set in below about 7 K. | 1 | Supported | none | High |
| C-02 | α saturates, but at about 3.3, above the BKT value of 3 below about 2.3 K. | 2 | Partially Supported | Minor | High |
| C-03 | Both limits are visible in the dV/dI maps. | 1 | Supported | none | High |
| C-04 | Superconducting-like signals are seen in a-type configurations; confinement to one direction is not shown, and tunneling has no in-plane direction. | 3 | Partially Supported | Major | Medium |
| D-01 | Both dotted traces are metallic and fall toward zero. | 1 | Supported | none | High |
| D-02 | α reaches about 5.6, crossing 3 near 3.9 K, and R falls to about 5 Ohm. | 2 | Supported | none | Medium |
| D-03 | At maximum hole doping both configurations approach zero resistance, with BKT-like I-V along a. | 2 | Supported | none | Medium |
| D-04 | Only in Fig. S9; the main-text electron side of Device 1 keeps finite resistance. | 2 | Cannot Evaluate | Minor | Medium |
| D-05 | Onset temperature is nearly unchanged in transport; the tunneling gate range is narrower and the split of causes is inferred. | 2 | Partially Supported | Minor | Medium |
| D-06 | Gate-tunable anisotropic superconductivity is shown; that stripe order causes the reduced dimensionality is not. | 3 | Partially Supported | Major | Medium |
| E-01 | A V-shaped suppression is seen; nothing ties it to the CDW. | 2 | Partially Supported | Minor | Medium |
| E-02 | The gap is clear; 1.6 meV rests on Note 2 and peaks sit at about 1.75-2.2 meV. | 2 | Partially Supported | Minor | Medium |
| E-03 | Weak zero-bias change is shown; an onset Tc cannot come from single-temperature spectra. | 1 | Partially Supported | Minor | High |
| F-01 | Fig. 4a shows the stated pockets. | 1 | Supported | none | Medium |
| F-02 | Partial nesting is illustrated; no susceptibility or energy calculation is shown. | 2 | Partially Supported | Minor | Medium |
| F-03 | This pairing carries finite momentum (2Qe), which the text does not say. | 2 | Partially Supported | Minor | Medium |
| F-04 | Fig. 4d shows the curve; the calculation behind it is not supplied. | 2 | Cannot Evaluate | Minor | Medium |
| F-05 | A stiffness ratio near 6 is not compared quantitatively with any measured quantity. | 2 | Partially Supported | Minor | Medium |
| F-06 | Ref. 44 gives one transition but also an apparent double Tc in transport, which is omitted. | 1 | Partially Supported | Minor | High |
| F-07 | Anisotropy is shown and modelled; quasi-1D electronic channels are not. | 3 | Partially Supported | Major | Medium |
| F-08 | Disorder evidence is in Note 4; the cited theory concerns organic chains. | 2 | Cannot Evaluate | Minor | Medium |
| F-09 | The analysis is in Note 5. | 1 | Cannot Evaluate | Minor | Medium |
| G-01 | A search for this review found no earlier transport demonstration. | 1 | Supported | none | Low |
| G-02 | No measurement here is sensitive to pair-density modulation. | 3 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Peled, E. et al., Symmetries of the Resistance of Mesoscopic Samples in the Quantum Hall Regime, arXiv (2004) | full_text | confirmed |
| C-002 | Bartlett, J. et al., The relationship between transport anisotropy and nematicity in FeSe, arXiv (2021) | full_text | confirmed |
| C-003 | Tang, F. et al., Gate-tuned ambipolar superconductivity with strong pairing interaction in intrinsic gapped monolayer 1T'-MoTe2, arXiv (2023) | full_text | confirmed |
| C-004 | Rhodes, D. A. et al., Enhanced Superconductivity in Monolayer Td-MoTe2 with Tilted Ising Spin Texture, arXiv (2019) | full_text | confirmed |
| C-005 | Wei, L.-X. et al., Discovery of smectic charge and pair-density-wave orders in topological monolayer 1T'-MoTe2, arXiv (2023) | full_text | confirmed |
| C-006 | Cheng, F.-J. et al., Imaging half-unit-cell Cooper-pair density waves in monolayer 1T'-MoTe2, arXiv (2024) | full_text | confirmed |
| C-007 | Cai, P.-Y. and Zhou, Y., Apparent double-Tc from a single BKT transition in anisotropic phase-only models, arXiv (2026) | full_text | confirmed |
| C-008 | Liu, C. et al., Discovery of two-dimensional anisotropic superconductivity at KTaO3 (111) interfaces, arXiv (2020) | full_text | confirmed |
| C-009 | Chu, J.-H. et al., Evidence for an electron nematic phase transition in underdoped iron pnictide superconductors, arXiv (2010) | full_text | confirmed |
| C-010 | Nakhmedov, E. and Oppermann, R., Disorder-driven superconductor-normal metal phase transition in quasi-one-dimensional organic conductors, arXiv (2011) | full_text | confirmed |

## Appendix C: Limits of this review

- Methods, Figs. S1-S10 and Notes 1-5 were not available.
- Sources were read as preprints, not journal versions; [36] was not reached and other background references were checked as records only.
- Plot values were read from rendered figures (about ± 15% on log axes).
- The geometry estimates use idealized shapes, not the devices.
- Two ad hoc checklist items (tunneling, CDW) rest on unverified judgement.
- No DFT or mean-field calculation was repeated.
