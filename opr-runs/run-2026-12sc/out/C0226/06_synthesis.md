# Review of "Incipient superconductivity and tunable Chern insulators in twisted bilayer-trilayer graphene"

| | |
|---|---|
| Paper | arXiv:2609.30202v2 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports transport on twisted bilayer-trilayer graphene: Chern insulators on the electron side and, in one 1.18° device, a low-resistance pocket next to a ν = −2 insulator that behaves in many ways like a superconductor but keeps finite resistance. The zero-field quantized Hall states at ν = 1/2, 1 and 3, the displacement-field-driven insulator-to-pocket sequence, the critical-current peaks and the Tc maximum facing the insulator are all visible in the data. The main problems are in the in-plane-field and coherence statements. The paper's own maps (Fig. S14) show the zero-field pocket shrinking at high field where the text says it expands, and the panel cited for a Fraunhofer pattern (Fig. 4h) shows only faint steps, not distinct lobes. The figure cited for reproducibility over four cooldowns (Fig. S15) does not compare them. Pairing is a reasonable reading of the data but not a demonstrated one.

**In plain language.** Stacked, slightly twisted sheets of carbon show quantized electrical behaviour and, elsewhere, a sharp drop in resistance that looks like the start of superconductivity. The quantized behaviour is convincing. The superconductivity is suggestive, since the resistance never reaches zero. Two statements about how it responds to a magnetic field go further than the figures shown.

## 2. What the paper establishes

- Zero-field quantized Hall response at ν = 1/2, 1, 3 in device D1, with Středa trajectories (B-01, B-02); trivial insulators at ν = 2 in five of six devices (B-07); ν = 1/2 consistent with a doubled unit cell (B-06).
- A ν = −2 insulator inside a resistive, hysteretic halo, and a displacement-field path from it into a low-resistance region (C-01, C-03, D-05).
- Critical-current peaks (C-05), a maximum Tc near 160 mK by the 50% rule (C-06), a maximum facing the insulator (D-01, D-03), and nonlinearity across the halo (D-06).
- The finite resistance is reported openly (C-07), the pocket appears on a second probe pair (C-08), a second low-resistance region appears under in-plane field (E-02), and part of the first survives to 1.35 T (E-03).
- The possibility of gating both kinds of state in one device (F-04).

Done well: Tc fits are shown (Fig. S10), nonlinearity is compared inside and outside the halo, B⊥ is nulled in B∥ runs, and uncertain Chern assignments are marked in Table S1.

## 3. Main problems

### 3.1 Critical

None. No headline claim fails in every form.

### 3.2 Major

#### I-1: The zero-field pocket shrinks at high in-plane field (E-01, E-09)

The text says the zero-field pocket "expands slightly and shifts toward higher ν and D up to B∥ ≈ 1.35 T", and the abstract that the field expands the pocket. The shift is visible, and up to 0.55 T the pocket is as large or slightly larger. At higher field it shrinks. In Fig. S14, on one colour scale, its low-resistance area (thresholds up to about 80 Ω) is about 0.043–0.047 ν·V/nm at 0 T, 0.024–0.037 at 1.1 T and 0.018–0.028 at 1.35 T, and it no longer reaches ν = −2. Fig. 4c,d shows the dome narrowing from about 1.45 V to 0.8–1.3 V in Vt between 0 and 1.1 T. The schematic Fig. 4b does not match S14d. Area against field at a stated resistance criterion would settle it.

![Fig. S14 maps at four parallel fields](figures/figS14_parallel_field.jpg)

*Compare the dark region near ν = −1.7 in panel a with panel d. From Fig. S14 of Waleffe et al., arXiv:2609.30202v2; cropped and rescaled.*

#### I-2: The Fraunhofer pattern is faint at best (E-07)

The text says the field-stabilized pocket shows a Fraunhofer-like pattern of side lobes with spacing about 10 mT that appears clearly in Fig. 4h, and calls this strong evidence of phase coherence. In Fig. 4h the low-dV/dI region narrows from 0 to ±30 mT with weak shoulders near ±11 and ±19 mT. These may be side lobes filled in by a background, but there are no nodes or revivals. The effective area of 0.2 µm² (E-08) rests on the same faint structure. Extracted Ic(B⊥) showing minima and revivals would settle it.

![Fig. 4g and 4h](figures/fig4gh_dvdi.png)

*Look for the faint steps on the edge of the blue region in h. From Fig. 4 of Waleffe et al., arXiv:2609.30202v2; cropped.*

#### I-3: Pairing and its spin character are not yet demonstrated (C-12, E-06)

The summary states "Cooper pairing" without the qualifier "incipient". Base resistance stays at about 0.07–0.3 of the normal value. A symmetry-broken metal can give resistivity drops and nonlinear I–V [C-001], and finite-resistance states can be anomalous metals [C-012]. In the same device the electron-side region of Figs. S17–S18 has low ρxx, a dV/dI dip and field suppression together with a large Hall resistance. The spin-triplet reading is worded cautiously and rests on survival above the Pauli estimate and growth of the halo, both visible. But in Fig. 4e the base resistance above the offset rises from about 22 to 48 to 65 Ω at 0, 0.55, 1.1 T, which the text does not mention; near the former Tc maximum the suppression is largely lost by 1.1 T (Fig. S14); and the reduced-degeneracy evidence comes from one bottom-gate voltage (C-02). What survives: superconducting-like correlations, and a low-resistance region that outlasts the Pauli estimate, for which spin polarization is one allowed explanation.

#### I-4: Fractional states and twist-angle control are narrower than the abstract (B-04, B-05)

Developed integer and fractional Chern states from this work are at 1.18°; the 1.50° data are earlier work [C-002]. In Table S1 every non-zero Chern entry at 1.05° and 1.33° is marked underdeveloped. With one or two devices per angle, "|C| set by twist angle" is not separated from device-to-device variation.

## 4. Minor and cosmetic points

- A-01: fractional insulators are not listed for 0.72° or 1.05°.
- A-02, A-03, C-11: stacking, cycle agreement and zero-field interference hints cannot be checked from what is shown.
- A-04: the 30% and 90% Tc maps are asserted, not shown.
- B-03: ν = 1/2 is quantized for one training sign only, as stated.
- C-02: the FFT supports reduced degeneracy inside the halo at one bottom-gate voltage, not a quantitative statement for both sides of the insulator.
- C-04: the transition is broad (ΔT/Tc about 0.65), not sharp.
- C-09: the cited Fig. S15 compares temperatures and fields in one refrigerator. Figs. S14a and S15a, from different magnet systems, agree in gate space; residual resistance over four cycles is not shown.
- C-10: ξ ≈ 64 nm recomputes, but no figure shows Bc⊥ = 80 mT.
- D-02: at ν = −1.60 and −1.53 the low-D maximum is weak or absent.
- D-04: the link between pairing and the insulator is a gate-space association.
- E-04: "Tc has not begun to fall" refers to an optimum that moves with field; survival at 1.35 T (Fig. S14d) still supports the conclusion.
- E-05: the two pockets' Tc differ by about 20 mK at 1.1 T.
- E-08: depends on the faint structure of I-2.
- F-01: the concurrent report cited as [38] already qualifies the novelty sentence [C-003].
- F-02: the priority claim for a band-tuned transition was not checked.
- F-03: a halo at 1.05° is hard to see in Fig. S6d, and [18] shows its halo at half filling [C-007].

## 6. References

The deep-dives support the use of [21], [32], [34], [35], [36], [37] and [38]; [18] and [20] support a narrower statement. Most were read as preprints. He et al. (arXiv:2002.08904), not cited, is relevant to the interpretation of the halo nonlinearity [C-001].

## 7. Methods

Sound: dual-gate conversion, Středa analysis for D1, B⊥ nulling, a second probe pair. Gaps: no uncertainties on Tc, no electron-temperature statement, no criterion for pocket boundaries or Bc⊥, no cycle-resolved data, no data repository (the paper states that source data are available, and other data on request).

## 8. What would settle the open questions

No finding is Critical. In order of decisiveness:

1. Fixed-gate ρ(T, B∥) and pocket contours at stated resistance for all four fields (I-1, I-3).
2. Ic(B⊥) extracted with finer steps in both pockets, with the data behind "10 mT" (I-2).
3. Zero resistance or a phase-sensitive measurement in a more uniform device (I-3).
4. Developed states and more devices per angle (I-4).
5. FFT peaks at identifiable fractions on both sides of the insulator, and cycle-resolved traces (C-02, C-09).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-04: Chern insulators across 1.05 to 1.50 degrees | established in part |
| B-05: |C| set by twist angle, tuned by doping | established in part |
| C-01: Trivial insulator inside a halo | established |
| C-03: D drives insulator into pocket | established |
| C-05: Critical current | established |
| C-12: Incipient superconductivity and pairing | established in part |
| D-01: Tc peaks near insulating boundary | established |
| E-01: Field expands the pocket | established in part |
| E-02: Second pocket stabilized | established |
| E-03: Survival beyond the Pauli limit | established |
| E-07: Fraunhofer-like pattern in second pocket | established in part |
| F-04: One platform for pairing and tunable topology | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Insulators across six devices | 1 | Partially Supported | Minor | High |
| A-02 | Bernal stacking assumed | 1 | Cannot Evaluate | Minor | Medium |
| A-03 | Cycles 1 and 3 agree | 1 | Cannot Evaluate | Minor | High |
| A-04 | Tc map robust to threshold | 2 | Unsupported | Minor | High |
| B-01 | Zero-field quantization | 2 | Supported | none | Medium |
| B-02 | Fans follow Středa slopes | 2 | Supported | none | High |
| B-03 | Closed quantized hysteresis | 2 | Partially Supported | Minor | High |
| B-04 | Chern insulators across 1.05 to 1.50 degrees | 2 | Partially Supported | Major | High |
| B-05 | |C| set by twist angle, tuned by doping | 2 | Partially Supported | Major | Medium |
| B-06 | ν = 1/2 as doubled cell | 2 | Supported | none | Medium |
| B-07 | Trivial insulators in five of six devices | 1 | Supported | none | Medium |
| C-01 | Trivial insulator inside a halo | 1 | Supported | none | High |
| C-02 | Reduced degeneracy on both sides | 2 | Partially Supported | Minor | Medium |
| C-03 | D drives insulator into pocket | 2 | Supported | none | High |
| C-04 | Sharp transition | 2 | Partially Supported | Minor | High |
| C-05 | Critical current | 2 | Supported | none | High |
| C-06 | Maximum Tc | 2 | Supported | none | Medium |
| C-07 | Resistance never vanishes | 1 | Supported | none | High |
| C-08 | Second contact pair | 2 | Supported | none | Medium |
| C-09 | Four thermal cycles | 2 | Partially Supported | Minor | Medium |
| C-10 | Coherence length | 2 | Partially Supported | Minor | Medium |
| C-11 | Zero-field interference hints | 2 | Cannot Evaluate | Minor | Medium |
| C-12 | Incipient superconductivity and pairing | 3 | Partially Supported | Major | Medium |
| D-01 | Tc peaks near insulating boundary | 2 | Supported | none | High |
| D-02 | Low-D maximum at every filling | 2 | Partially Supported | Minor | Medium |
| D-03 | Maximum coincides with insulator range | 2 | Supported | none | Medium |
| D-04 | Pairing tracks insulator, not polarization | 2 | Partially Supported | Minor | Medium |
| D-05 | First-order halo boundary | 2 | Supported | none | High |
| D-06 | Nonlinearity across the halo | 2 | Supported | none | High |
| E-01 | Field expands the pocket | 2 | Partially Supported | Major | High |
| E-02 | Second pocket stabilized | 2 | Supported | none | High |
| E-03 | Survival beyond the Pauli limit | 3 | Supported | none | Medium |
| E-04 | Critical field lies beyond range | 2 | Partially Supported | Minor | High |
| E-05 | Field-pocket Tc converges | 2 | Partially Supported | Minor | High |
| E-06 | Spin-triplet interpretation | 3 | Partially Supported | Major | Medium |
| E-07 | Fraunhofer-like pattern in second pocket | 3 | Partially Supported | Major | Medium |
| E-08 | Weak-link area | 2 | Partially Supported | Minor | Medium |
| E-09 | Zero-field pocket grows to 1.35 T | 2 | Contradicted | Major | High |
| F-01 | No superconductivity without a TMD | 2 | Partially Supported | Minor | Medium |
| F-02 | Band-tuned transition not seen before | 2 | Cannot Evaluate | Minor | Low |
| F-03 | Halo across angles and family | 2 | Partially Supported | Minor | Medium |
| F-04 | One platform for pairing and tunable topology | 2 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | He, M. et al., Symmetry breaking in twisted double bilayer graphene, Nature Physics 17, 26-30 (2021) | full_text | confirmed |
| C-002 | Su, R. et al., Moiré-driven topological electronic crystals in twisted graphene, Nature 637, 1084-1089 (2025) | full_text | confirmed |
| C-003 | Huo, Z. et al., Spin-polarized superconductivity and high-Chern insulators in twisted rhombohedral graphene family, arXiv:2609.12504 (2026) | full_text | confirmed |
| C-004 | Xia, Y. et al., Superconductivity in twisted bilayer WSe2, Nature 637, 833-838 (2025) | full_text | confirmed |
| C-005 | Xia, Y. et al., Bandwidth-tuned Mott transition and superconductivity in moiré WSe2, Nature 650, 585-591 (2026) | full_text | confirmed |
| C-006 | Guo, Y. et al., Angle evolution of the superconducting phase diagram in twisted bilayer WSe2, arXiv preprint (2025); Nature 652, 622-627 | full_text | confirmed |
| C-007 | Chen, S. et al., Electrically tunable correlated and topological states in twisted monolayer-bilayer graphene, Nature Physics 17, 374-380 (2021) | full_text | confirmed |
| C-008 | Waters, D. et al., Topological flat bands in a family of multilayer graphene moiré lattices, Nature Communications 15, 10552 (2024) | full_text | confirmed |
| C-009 | Li, Z. et al., Fractional high-Chern insulator in twisted rhombohedral graphene, arXiv preprint (2025); Nature 655, 892-898 | full_text | confirmed |
| C-010 | Okounkova, A. et al., Anomalous metal and superconducting phases in rhombohedral graphene (2026) | full_text | confirmed |
| C-011 | Shen, C. et al., Correlated states in twisted double bilayer graphene, arXiv preprint (2019) | full_text | confirmed |
| C-012 | Kapitulnik, A., Kivelson, S. A. and Spivak, B., Colloquium: Anomalous metals: Failed superconductors, Reviews of Modern Physics 91, 011002 (2019) | full_text | confirmed |

## Appendix C: Limits of this review

- Verification (Phase 7) was done in a fresh context. It corrected several figure readings and lowered some verdicts and severities; see 07_verification.md.
- Values from figures were read from rendered or embedded images; areas and resistances taken from colour maps depend on the colour thresholds and clip at the colour-bar ends. No source data were available.
- The supplementary material was in the same PDF and was read.
- Sources were read as arXiv preprints, not published versions; no finding of this review rests only on a preprint's omission.
- The paper's references not on the reading list were checked for their records at most, and several without identifiers were not checked. "Citation verification: all" refers to the sources this review relies on.
- The novelty statements were not searched exhaustively.
- Electron temperature, filtering and measurement temperature of the B∥ maps are unknown.
