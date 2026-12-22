# Review of "Metallic quantum anomalous Hall effect in a topological crystalline insulator"

| | |
|---|---|
| Paper | arXiv:2612.13135v1 |
| Notices on the paper | none found on the arXiv listing. The listing gives a journal version (Phys. Rev. B, doi:10.1103/gkrr-drnn), which was not reviewed |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper takes a spinless C4-symmetric tight-binding model of a topological crystalline insulator, breaks time reversal on the top surface only, and argues that the slab has one chiral hinge channel, set by a surface Chern number of 1, while the gapless bottom surface keeps it metallic. The central result holds for the model. The reviewer recomputed the layer Chern marker (sum 1.0000, top layer 0.832), the side gap, the decay length at the stated broadening (7.29) and the four-terminal asymmetry (magnitude 1.000 on a smaller device, all four mass configurations). No Critical or Major problem was found. The main limits are in what "quantized" means here and in reporting: the quantized quantity in the dephased device is a conductivity obtained by inverting resistivities that are not shown, using a geometry that is only partly stated; the Hall resistance itself is not quantized.

**In plain language.** The paper shows by computer simulation that a particular model crystal can carry a one-way current along its top edges even though its bottom face still conducts like a metal. Our own calculations agree with the main numbers. A measurement of Hall resistance on such a device would not show the familiar exact value, because the metallic surfaces also carry current. The paper's model is idealized and is not a specific real material.

## 2. What the paper establishes

- Breaking time reversal on one surface gaps that surface's quadratic node and leaves the other gapless (A-04), with the stated side gap and low-energy parameters (A-02, A-05, A-07), and potentials close to ∓1 align the two nodes (A-03).
- The top surface contributes an integer Hall response and the bottom none (B-01, B-02), so one chiral channel runs along the top hinges, decaying into the side facets (B-06, B-07, B-08).
- The coherent four-terminal asymmetry counts the channels: 2, 1, 0, −1 for the four surface-mass choices (C-01, C-02), and it stays at 1 for the thicker slabs tested (D-01).
- With dephasing probes, σxy approaches e²/h while σxx stays finite, over the plotted range (C-03, C-04, C-07), and σxy is insensitive to the tested detuning, disorder, thickness and probe density (D-02, D-03, D-05, D-06).
- For this model, an integer chiral response therefore coexists with a metallic surface (E-01).

Sound practice: a built-in null and a sign reversal in the transport test, two independent methods for the channel count, ten disorder realizations with their spread, and explicit statements that the continuum charge is not a lattice invariant and that the Chern-difference argument stops at the side-facet gap.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

None.

## 4. Minor and cosmetic points

- **Geometry and resistivities of the Hall bar (C-05).** The probe spacing L, probe positions and widths are not given, and ρxx and ρxy are not shown. From Fig. 4 at Γϕ = 1, ρxy = σxy/(σxy² + σxx²) is about 0.35 h/e² at E = 0.3 and 0.6 h/e² at E = 0.01 (derived by the reviewer from plotted values, about ±10%). Readers should not expect a quantized Hall resistance; a work the paper cites reports the same for its own model [C-003]. Using Ly instead of Weff would change σxy at E = 0.3 from about 1.04 to about 1.3, and at E = 0.01 from about 1.0 to about 1.15. Weff counts the side facets, which the paper says are gapped below |E| ≈ 0.1. The reviewer's smaller bars still favour Weff at E = 0.05, so no conclusion changes.
- **Side-facet test (D-07).** The slab behind Fig. 6b,c is periodic in plane and has no side facets, so it cannot show that side-facet states leave the response unchanged. The finite-device asymmetry (C-01) does support that.
- **σxx not shown (D-04)** for the probe-density, detuning and disorder tests.
- **Potentials (note on A-03, Supported).** At exactly ∓1 the nodes sit at ±0.015; ∓1.015 aligns them. State the values used.
- **Decay length (B-05).** ξ = 7.3 reproduces at η = 0.02 but is 8.3 at η = 0.005 and 7.7 for Lz = 60; the plotted |jy(z)| is not defined.
- **Not reproduced to the digit:** the integrated hinge current (0.90 recomputed, about 0.97 plotted; B-04) and the bulk-band value at E = 0.6 (0.795 recomputed at ∓1, closer with node-aligning potentials; 0.76 stated; D-09). Neither changes a verdict.
- **No data or code statement.**
- **Uncited related work:** chiral hinge states and a surface quantum anomalous Hall effect in a ferromagnetic axion insulator [C-009].

## 6. References

The opened sources support the uses the paper makes of them: the model [C-001], the dephasing method [C-002, C-003], the power-law current [C-004], the EuS/SnTe precedent [C-005], SnTe surface states and film predictions [C-006, C-007] and strain gapping [C-008]. The method reference for the layer marker and ΔT [C-011] could not be read; both quantities were recomputed instead. Corrections are on record for three background or material references (paper's [13], [39], [54]); the notices were not opened.

## 7. Methods

The model, the Chern marker and the four-terminal calculation are sound and reproducible from the text. The local-current numbers lack a broadening and size study. The six-terminal calculation lacks geometry. The reviewer's own version of it, with assumed geometry, on bars up to 192×24×7 and 144×48×7, gave σxy from 0.69 (short bar) to 0.95 (long, wide bar) at E = 0.3, Γϕ = 1, rising with size, and in narrow bars falling below 1 at stronger dephasing. This is consistent with the paper's result in the large-device limit but does not reproduce it, since the paper's device was too large to compute here.

## 8. What would settle the open questions

1. State L and the probe geometry and plot ρxx and ρxy for Fig. 4.
2. Plot σxy for Γϕ well above 1 and for two or three in-plane sizes.
3. Compute the response at E = 0.3 on a geometry with side facets.
4. Show σxx for the robustness tests, and ξ against η and Lz.

There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-04: top node gapped, bottom gapless, sides gapped | established |
| B-01: integer surface Hall response of 1 | established |
| B-06: exponentially localized chiral hinge channel | established |
| B-08: unit net chirality from Chern mismatch | established |
| C-01: ΔT = 1 | established |
| C-03: σxy approaches e²/h under dephasing | established |
| C-04: σxx stays finite | established |
| E-01: integer QAH response from surface-Chern mismatch in a metallic system | established |

"Established" means for the model studied.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Bulk gap and phase | 1 | Supported | none | High |
| A-02 | Side-facet gap | 1 | Supported | none | High |
| A-03 | Alignment of the two QBTs | 1 | Supported | none | High |
| A-04 | Facet-selective gapping | 2 | Supported | none | High |
| A-05 | Surface parameters | 1 | Supported | none | High |
| A-06 | Symmetry protection | 1 | Supported | none | High |
| A-07 | Continuum charge | 1 | Supported | none | High |
| B-01 | Integer surface Hall response | 2 | Supported | none | High |
| B-02 | Bottom surface is Hall neutral | 1 | Supported | none | High |
| B-03 | LDOS map | 1 | Supported | none | Medium |
| B-04 | Strip-integrated hinge current | 2 | Supported | none | Medium |
| B-05 | Side-facet decay length | 1 | Partially Supported | Minor | Medium |
| B-06 | Localized chiral channel | 2 | Supported | none | High |
| B-07 | Side Chern number | 1 | Supported | none | High |
| B-08 | Chern mismatch and chirality | 2 | Supported | none | High |
| B-09 | Semimagnetic contrast | 1 | Supported | none | Medium |
| C-01 | Four-terminal asymmetry | 2 | Supported | none | High |
| C-02 | Four mass configurations | 2 | Supported | none | High |
| C-03 | Hall conductivity under dephasing | 2 | Supported | none | Medium |
| C-04 | Finite longitudinal conductivity | 1 | Supported | none | High |
| C-05 | Conversion from voltages to conductivity | 1 | Partially Supported | Minor | High |
| C-06 | Role of dephasing | 2 | Supported | none | Medium |
| C-07 | Metallic QAH regime | 2 | Supported | none | High |
| D-01 | Thickness, asymmetry | 1 | Supported | none | High |
| D-02 | Thickness, conductivities | 1 | Supported | none | High |
| D-03 | Probe density | 1 | Supported | none | Medium |
| D-04 | σxx in the robustness tests | 1 | Unsupported | Minor | High |
| D-05 | Surface-potential detuning | 1 | Supported | none | High |
| D-06 | Bottom-surface disorder | 1 | Supported | none | High |
| D-07 | Intrinsic response with side-facet states | 2 | Partially Supported | Minor | High |
| D-08 | Partially occupied side bands | 1 | Supported | none | High |
| D-09 | Value in the bulk bands | 1 | Supported | none | Medium |
| D-10 | Perturbations of the bottom QBT | 1 | Supported | none | Medium |
| E-01 | Main conclusion | 2 | Supported | none | High |
| E-02 | Stated advance | 2 | Supported | none | Low |
| E-03 | Half-quantized starting point | 1 | Supported | none | High |
| E-04 | SnTe as platform | 2 | Supported | none | Medium |
| E-05 | Strain gapping | 1 | Supported | none | High |
| E-06 | EuS proximity | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Fu 2011 | full_text | confirmed |
| C-002 | Zhou et al. 2022 | full_text | confirmed |
| C-003 | Wan, Liu, Sun 2025 | abstract | confirmed |
| C-004 | Zou et al. 2022 | abstract | confirmed |
| C-005 | Assaf et al. 2015 | abstract | confirmed |
| C-006 | Hsieh et al. 2012 | abstract | confirmed |
| C-007 | Fang, Gilbert, Bernevig 2014 | abstract | confirmed |
| C-008 | Schindler et al. 2018 | full_text | confirmed |
| C-009 | Yue et al. 2019 | abstract | corrected |
| C-010 | Bai et al. 2023 | abstract | confirmed |
| C-011 | Wan et al. 2026 | metadata | unverified |

Preprint versions were read in place of the journal versions.

## Appendix C: Limits of this review

- The journal version was not compared with v1.
- The paper's [36] was not read; [26], [46]–[49], [23] and background references were checked as records only, or not beyond that.
- The 240×80×11 Hall bar, the LDOS maps, the disorder and detuning runs were not recomputed. The four-terminal check used 24×24×11 and 16×16×11, not 40×40×11.
- The reviewer's calculation scripts are not part of this folder.
- No person has checked this review.
