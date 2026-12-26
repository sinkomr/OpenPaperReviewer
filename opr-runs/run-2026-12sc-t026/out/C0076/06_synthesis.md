# Review of "Graphene as a Backbone for Global Phase Coherence in Disordered Superconductors"

| | |
|---|---|
| Paper | arXiv:2612.02399v1 |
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

The paper measures the superfluid stiffness and current relaxation of amorphous indium oxide rings, 50, 80 and 150 nm thick, with and without a graphene underlayer. The measured contrasts hold: in all three pairs the ring on graphene keeps stiffness to a higher temperature (B-01), the low-temperature stiffnesses are similar (B-02), hybrid rings hold currents where pristine rings at the same temperature do not (C-03), and their fitted activation scales are larger (E-03, E-06). What goes further than the evidence is the interpretation: suppression of phase fluctuations (F-03) and graphene as a coherent "backbone" (F-04) are plausible hypotheses that no measurement isolates from a difference in how the film grew. Nothing switches the proposed mechanism off: no gate, spacer or film characterization.

**In plain language.** Putting a one-atom-thick carbon sheet under a disordered superconducting film lets it stay superconducting to a slightly higher temperature. The measurements show this in three pairs of samples. They do not yet show why.

## 2. What the paper establishes

- Each hybrid ring keeps finite stiffness to a higher temperature than its co-deposited pristine partner, by about 0.07, 0.20 and 0.17 K at the zero-stiffness point for 50, 80 and 150 nm (B-01; read from Fig. 2, ±0.03 K each end).
- Within one cryostat setup, the low-temperature stiffnesses of each pair agree within 8% or better (B-02).
- At 2.25 and 2.8 K the hybrid rings carry currents for hours where the pristine rings have almost none (C-01, C-03). Most of these currents decay slowly.
- Fitted activation scales, measured from the critical state, are larger in every hybrid ring at every shared temperature (E-03, E-06), including at 1.8 K where the 50 and 150 nm pairs have equal stiffness (E-04). Relaxation is compatible with thermal activation (E-05).
- The measurement applies a vector potential with no applied field on the film (A-02). The graphene was good monolayer material after transfer (A-01).
- The quoted literature value from Khvalyuk et al. and the prior gated result of Daptary et al. are represented correctly (B-04, F-01). The contrast with metal shunts and the background statement are supported (D-03, F-06).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The mechanism is not isolated (F-03, F-04)

The only variable is graphene versus SiO2 under the film. A different oxygen content, morphology or local gap from growth on graphene would also raise Tc. The paper argues that a uniform change through a thick film is unlikely, but reports no resistance, tunnelling or structural data. Equal low-temperature stiffness does not exclude it: the Tc shifts are about 3–9% and the stiffness uncertainties 4–6% per ring. The persistent currents and larger barriers occur at temperatures measured from a shifted Tc, so they do not add an independent argument. The cited theories concern islands on graphene and tunnel-coupled junction arrays, not 50–150 nm films. **Resolve by** gating the graphene, or placing a thin insulator between graphene and film.

## 4. Minor and cosmetic points

- A-03: by the coil model of the SM, the flux at the ring (radius 0.5–2.5 mm) exceeds 2πRpl·Aec(Rpl) by about 14% for the 30 mm coil and 4% for the 60 mm coil, and Eq. A1 does not include this. Absolute stiffness is biased high, more in ³He. Comparisons within one setup are unaffected.
- A-04: the protocol check covers one pair. For the 80 nm pristine ring the ³He and ⁴He data do not join smoothly near 1.8 K (a step from 1.41 to 1.13 nH⁻¹ in Fig. 2b), by more than the coil geometry explains; a ³He temperature error would account for the pattern. An overlap run on each ring would settle it.
- A-05: the slope-window rule is not stated.
- B-03: Λ = 0.625 mm has no uncertainty.
- C-02: a decay of tens of percent at 0.2 pWb cannot be excluded.
- D-01, D-02: the model is flexible; ℓh > ℓp is marginal at 50 nm.
- E-01: with μ ≈ −1 (Table S2) Eq. 6 is a straight line in ln t, so no later curvature is predicted for the ring shown.
- E-02: two μ values are −1.01(1), outside the stated range; the plastic-creep source has μ = −1/2 for vortices.
- F-02: the theories apply to other geometries. F-05: no microwave loss was measured.
- Caveats on supported claims: "persistent" currents mostly decay by 20–60% in 3 h (C-03); Φec and Φc are not listed per ring for the relaxation runs (E-03); "collective" is the name of the fitted framework, not a measured property (E-06).
- Not tied to a claim: Tc is not defined; error bars in Fig. 2 are not defined; the SM text writes I(D)/I(G) while naming the D and 2D peaks; data are on request only.

## 6. References

[11], [17], [18], [22] and [37] support their use. [15], [16], [40] and [12] support it in part: the theories treat other geometries, and the plastic-creep source has a specific exponent for vortices. All were read as arXiv versions. [45], [10], [41] and [36] were not opened; no negative finding rests on them.

## 7. Methods

Sound: zero-field measurement, a calibration chain that reproduces its stated constant, co-deposited pairs, relaxation started from the critical state, and a creep derivation that is algebraically consistent. Gaps: finite-coil geometry, merged setups without overlap for each ring, no film characterization or mechanism control, a flexible model, data only on request.

## 8. What would settle the open questions

1. A spacer or gate control for the graphene (I-1).
2. Resistance and tunnelling data for both films of each pair (I-1).
3. Currents and relaxation compared at matched T/Tc (I-1).
4. Overlapped ³He and ⁴He runs on each ring (A-04).
5. Inversion with the finite-coil vector potential (A-03).

There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: Tc higher with graphene | established |
| B-02: equal low-temperature stiffness | established |
| C-03: persistent currents where pristine films cannot | established |
| E-03: Ueff larger in hybrids | established |
| E-06: increased barriers to collective phase slips | established |
| F-03: suppression of phase fluctuations | established in part |
| F-04: graphene as coherence backbone | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Graphene transfer quality | 1 | Supported | none | High |
| A-02 | Stiffnessometer as thermodynamic probe | 1 | Supported | none | Medium |
| A-03 | Vector potential and flux at the ring | 1 | Contradicted | Minor | Medium |
| A-04 | GFC and ZGFC give similar stiffness | 1 | Partially Supported | Minor | High |
| A-05 | Residual coil signal isolated at high flux | 1 | Partially Supported | Minor | Medium |
| B-01 | Higher Tc with graphene | 2 | Supported | none | High |
| B-02 | Equal low-temperature stiffness | 2 | Supported | none | Medium |
| B-03 | Pearl length of the 50 nm pristine ring | 1 | Partially Supported | Minor | Medium |
| B-04 | Comparison with Khvalyuk et al. | 1 | Supported | none | High |
| C-01 | Hybrid signals where pristine rings have almost none | 2 | Supported | none | High |
| C-02 | No detectable decay; current exclusive to hybrid | 2 | Partially Supported | Minor | High |
| C-03 | Persistent currents where pristine films cannot sustain them | 2 | Supported | none | Medium |
| D-01 | Weak-link description and phase fluctuations | 2 | Partially Supported | Minor | Medium |
| D-02 | Longer coherence length in hybrids | 1 | Partially Supported | Minor | High |
| D-03 | Unlike metal-shunted hybrids | 1 | Supported | none | Medium |
| E-01 | Curvature expected at longer times | 1 | Contradicted | Minor | High |
| E-02 | Glassy exponent and plastic creep | 1 | Partially Supported | Minor | Medium |
| E-03 | Ueff larger in hybrids | 2 | Supported | none | Medium |
| E-04 | Difference at matched stiffness at 1.8 K | 1 | Supported | none | Medium |
| E-05 | Consistent with thermally activated phase slips | 1 | Supported | none | Medium |
| E-06 | Increased barriers to collective phase slips | 2 | Supported | none | Medium |
| F-01 | Prior gated aInO–graphene result | 1 | Supported | none | High |
| F-02 | Theory on graphene stabilizing superconductivity | 1 | Partially Supported | Minor | High |
| F-03 | Suppression of phase fluctuations | 2 | Partially Supported | Major | Medium |
| F-04 | Graphene as a two-dimensional backbone | 3 | Partially Supported | Major | Medium |
| F-05 | Route to better high-impedance materials | 2 | Partially Supported | Minor | Medium |
| F-06 | Fragile coherence near the SIT | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | A. V. Khvalyuk, T. Charpentier, N. Roch, B. Sacépé, M. V. Feigel'man, Near-power-law temperature dependence of the superfluid stiffness in strongly disordered superconductors, Phys. Rev. B 109, 144501 (2024) | full_text | confirmed |
| C-002 | G. N. Daptary, U. Khanna, E. Walach, A. Roy, E. Shimshoni, A. Frydman, Enhancement of superconductivity upon reduction of carrier density in proximitized graphene, Phys. Rev. B 105, L100507 (2022) | full_text | confirmed |
| C-003 | M. V. Feigel'man, M. A. Skvortsov, K. S. Tikhonov, Proximity-induced superconductivity in graphene, JETP Letters 88, 747 (2008) | full_text | confirmed |
| C-004 | R. M. Lutchyn, V. Galitski, G. Refael, S. Das Sarma, Dissipation-driven quantum phase transition in superconductor-graphene systems, Phys. Rev. Lett. 101, 106402 (2008) | full_text | confirmed |
| C-005 | Y. Yeshurun, A. P. Malozemoff, A. Shaulov, Magnetic relaxation in high-temperature superconductors, Rev. Mod. Phys. 68, 911 (1996) | metadata | unverified |
| C-006 | T. Charpentier et al., First-order quantum breakdown of superconductivity in an amorphous superconductor, Nature Physics 21, 104 (2025) | full_text | corrected |
| C-007 | I. Mangel, I. Kapon, N. Blau, K. Golubkov, N. Gavish, A. Keren, Stiffnessometer: a magnetic-field-free superconducting stiffness meter and its application, Phys. Rev. B 102, 024502 (2020) | full_text | confirmed |
| C-008 | A. Khanukov, I. Mangel, S. Wissberg, A. Keren, B. Kalisky, Mixed superconducting state without applied magnetic field, Phys. Rev. B 106, 144510 (2022) | full_text | confirmed |
| C-009 | O. Bourgeois, A. Frydman, R. C. Dynes, Proximity effect in ultrathin Pb/Ag multilayers within the Cooper limit, Phys. Rev. B 68, 092509 (2003) | full_text | confirmed |
| C-010 | V. J. Emery, S. A. Kivelson, Importance of phase fluctuations in superconductors with small superfluid density, Nature 374, 434 (1995) | metadata | unverified |
| C-011 | Y. Abulafia, A. Shaulov, Y. Wolfus, R. Prozorov, L. Burlachkov, Y. Yeshurun et al., Plastic vortex creep in YBa2Cu3O7-x crystals, Phys. Rev. Lett. 77, 1596 (1996) | full_text | confirmed |

## Appendix C: Limits of this review

- All opened sources were read as arXiv versions, not the published ones.
- [45], [10], [36], [41] were not opened. Statements about the Anderson–Kim barrier form (E-02) are from recollection.
- Raw data are not available; values were read from the figures.
- The finite-coil estimate (A-03) assumes a coil thin compared with the ring; its diameter is not stated.
- No human has checked this review; Phase 7 was done by an AI agent in a fresh context.
