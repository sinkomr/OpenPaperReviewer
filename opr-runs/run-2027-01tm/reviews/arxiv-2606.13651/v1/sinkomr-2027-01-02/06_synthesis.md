# Review of "Engineering electrically-switchable quantum anomalous Hall states by spin-orbit coupling"

| | |
|---|---|
| Paper | arXiv:2606.13651v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports transport in twisted monolayer-bilayer graphene (tMBG) on WSe2 (five devices) and in one device without it. The central observation holds: WSe2 devices show a magnetization reversal in the metal between fillings ν = 1 and 2, with gate-driven, field-assisted switching. The step from observation to "WSe2, through spin-orbit coupling, engineers this" is weaker than written. The panel cited as showing no such reversal without WSe2 does not exist, and only one single-direction map bears on it. The loss of the ν = 3 reversal is shown with two sweep directions in one device, whose twist angle lies just outside the window where the paper's own reference [2] finds that reversal. The supporting calculation has its orbital magnetization changing sign even without the spin term that spin-orbit coupling adds. The two gate-tuning claims (F-01, F-03) hold on the hysteresis shown, though no round-trip sweep is given.

**In plain language.** Stacking graphene sheets with a twist makes a material whose magnetism can be flipped with a voltage. Adding a neighbouring layer of another crystal seems to change where that flipping happens. The flipping itself is convincingly shown; the explanation for why it moved is plausible but not yet pinned down.

## 2. What the paper establishes

- Proximity spin-orbit coupling is present in the WSe2 devices and absent in the control (A-01).
- D2 is a homogeneous device (A-02) with a well-quantized ν = 3 state and edge-state transport (B-03, B-06), better than the earlier tMBG reports opened here (B-05); onset temperatures are as stated (B-04).
- A magnetization reversal at 1 < ν < 2 in WSe2 devices (C-01), persisting where integer-filling gaps are weak (C-04).
- Sweep-direction-controlled switching of the ν = 1 state at a small bias field (C-02).
- A near-quantized |C| = 1 state at ν = 3.5 in the pristine device (F-02).
- Gate tuning of a magnetic state between QAH and metallic regimes (F-01) and between |C| = 2 and 1 (F-03) without resetting.
- Rashba coupling does not undo spin-valley locking in the single-particle model (E-04).

Done well: several contact pairs and devices, a no-WSe2 SdH control, and loop-sense reversal combined with density hysteresis.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The comparison with pristine tMBG does not isolate WSe2 (D-01, D-02, D-04, D-05)

The text cites "Fig. 4c,d" for the pristine device D6 lacking switching near ν = 1. There is no Fig. 4d, and Fig. 4 covers only ν ≈ 2.8-3.6; no two-direction D6 data near 1 < ν < 2 appear anywhere. One D6 map at 0.3 T (Fig. E3f) shows no switching jump there, which is some support but one direction and one field. The loss of the ν = 3 reversal is shown with two sweep directions for D2 only (Fig. E6); D3 has a single consistent map (Fig. E3c). Reference [2] reports gate switching at ν = 3 in pristine tMBG only for twist angles 1.25-1.28° and low strain [C-005]. D2 (1.23°) and D3 (1.32°) lie outside; D6 (1.27°) lies inside. The difference at ν = 3 may therefore come from twist angle or strain. [2] is a local probe, so the window need not apply exactly to transport, but it shows that the paper's "robust" pristine behaviour is conditional. The twist-angle objection applies less to the new reversal: D2 and D3 bracket the pristine angles.

Resolution: show the D6 maps over 0.8 < ν < 2; compare pristine and WSe2 devices at matched angle; show ν = 3 two-direction sweeps for D3.

#### I-2: The spin-orbit mechanism is argued, not demonstrated (E-01, E-02, E-03, E-06)

No spin-orbit parameter is varied against the switching. Removal of the ν = 3 reversal rests on a schematic (Fig. 2f,g), called a possible scenario in the text, with an assumed sign of the coupling; no ν = 3 calculation is shown. In Fig. S3 the orbital magnetization alone already changes sign between ν ≈ 1.4 and 1.7 in all seven parameter sets. By the paper's own criterion for pristine tMBG, that is a reversal without spin-orbit coupling; adding the spin term only moves it lower by 0.06-0.18 in ν (values interpolated from the plot, ±0.03 μB), toward the observed ν ≈ 1.25. This assumes the plotted orbital moment also holds without coupling; the SI does not state the coupling used. As shown, the model does not explain why pristine devices should lack the reversal. A different ground state without spin-orbit coupling could, but none is computed. A narrower statement survives: spin-orbit coupling is a plausible contributor.

Resolution: Hartree-Fock at zero coupling and across ν = 3; a device with WSe2 on the monolayer side or with another measured coupling strength.

## 4. Minor and cosmetic points

- D3 reaches only 32-55 % of h/2e² (B-01); "well-quantized" is shown for D2 only (B-02).
- No return (minor) loop is shown for either "without resetting" claim; the surviving hysteresis (Figs. 2d,e, 4a,c) answers this for F-01 and F-03, and loops would test it directly.
- In Fig. 4c the |C| = 2 branches reach only 0.32-0.47 h/e² against 0.5, and no longitudinal trace accompanies the D6 plateaus.
- The peak spacing gives roughly 25-160 electrons per period for the region between probes, not "a few" (B-07; area estimated from Fig. E1b).
- D3 has no density-sweep data and D1 is not discussed in the reversal analysis (C-03).
- Fig. E8 is cited for contact dependence but compares no contacts (C-05).
- The |B|^-1 law rests on guide lines, with no fit (C-06).
- The pristine references report no reversal at 1 < ν < 2 more than they test for it; at 0.89°, outside the quoted window, doping switching near ν = 1 was reported (D-03, [C-003]).
- [51] measures the magnitude of the coupling, not its sign (E-05).
- Cosmetic: Fig. E2 caption says D > 0 where D < 0 is meant; p. 6 cites Fig. 2f for guide lines drawn in Fig. 2d; the Fig. E8 caption swaps ΔRyx and ΔRxx; [3] and [27] lack volume and page.

## 6. References

[1], [2], [3], [15] support their uses in part (ν = 3 switching is conditional on angle and strain; absence of a metallic reversal is not directly tested). [12], [13], [33] support their uses. [51] supports magnitude tuning only. Uncited and relevant: quantum anomalous Hall effect in spin-orbit proximitized rhombohedral graphene [C-008]; a Hartree-Fock study of tMBG with and without proximity coupling [C-009].

## 7. Methods

Sound: low-temperature filtered lock-in transport, multiple contacts, SdH test with control, stated symmetrization. Gaps: one unmatched pristine control; no direct return sweeps, sweep rates or repeat counts; no calibration uncertainty; calculation without a zero-coupling control; data only on request, no code.

## 8. What would settle the open questions

1. D6 maps over 0.8 < ν < 2 in both sweep directions (may already exist).
2. Hartree-Fock magnetization at zero coupling and across ν = 3.
3. Matched-angle pristine and WSe2 devices.
4. A device that varies the coupling (WSe2 side or angle).
5. Round-trip sweeps, as a direct test of the two tuning claims.

No finding is Critical. Items 1-3 address the Major findings on the WSe2 attribution.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: new reversal at 1<ν<2 in tMBG/WSe2 | established |
| C-02: nonvolatile switching of the ν = 1 state | established |
| D-02: no reversal near ν = 3 with WSe2 | established in part |
| D-05: WSe2 removes one reversal and induces another | established in part |
| E-01: SOC is the likely mechanism | established in part |
| E-06: SOC as a new engineering route | established in part |
| F-01: QAH to metal without resetting | established |
| F-03: \|C\| = 2 to 1 without resetting | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | SOC detected by quantum oscillations | 2 | Supported |  | High |
| A-02 | twist homogeneity of D2 | 1 | Supported |  | High |
| B-01 | QAH at ν = 1 and 3 in D2 and D3 | 2 | Partially Supported | Minor | High |
| B-02 | well-quantized QAH as a distinct feature of tMBG/WSe2 | 2 | Partially Supported | Minor | High |
| B-03 | ν = 3 quantization within 0.5 % | 2 | Supported |  | Medium |
| B-04 | onset temperatures | 1 | Supported |  | Medium |
| B-05 | not previously observed | 2 | Supported |  | Medium |
| B-06 | edge-state transport | 1 | Supported |  | High |
| B-07 | electrons per peak | 2 | Contradicted | Minor | Medium |
| C-01 | reversal in the metallic regime | 2 | Supported |  | High |
| C-02 | nonvolatile switching of the ν = 1 state | 2 | Supported |  | Medium |
| C-03 | the same switching in D2 to D5 | 2 | Partially Supported | Minor | High |
| C-04 | robustness of the mechanism | 2 | Supported |  | Medium |
| C-05 | domain wall and contact dependence | 2 | Partially Supported | Minor | Medium |
| C-06 | inverse-field scaling | 2 | Partially Supported | Minor | High |
| D-01 | pristine tMBG switches within the ν = 3 plateau | 1 | Partially Supported | Major | Medium |
| D-02 | no reversal near ν = 3 with WSe2 | 2 | Partially Supported | Major | Medium |
| D-03 | no reversal at 1 < ν < 2 in pristine tMBG | 2 | Partially Supported | Minor | Medium |
| D-04 | D6 shows no switching near ν = 1 | 2 | Partially Supported | Major | Medium |
| D-05 | WSe2 removes one reversal and induces another | 2 | Partially Supported | Major | Medium |
| E-01 | SOC is the dominant mechanism | 2 | Partially Supported | Major | Medium |
| E-02 | SOC removes the ν = 3 reversal | 2 | Unsupported | Major | High |
| E-03 | calculations support the scenario | 2 | Partially Supported | Major | Medium |
| E-04 | spin polarization with Rashba SOC | 1 | Supported |  | Medium |
| E-05 | SOC sign and magnitude tunable by alignment | 1 | Partially Supported | Minor | Medium |
| E-06 | a new way to engineer switchable states | 3 | Partially Supported | Major | Medium |
| F-01 | tuning between QAH and metallic regimes without resetting | 2 | Supported |  | Medium |
| F-02 | C = ±1 state at ν = 3.5 | 2 | Supported |  | Medium |
| F-03 | tuning between \|C\| = 2 and 1 without resetting | 2 | Supported |  | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Polshyn et al. 2020 | full_text (arXiv) | confirmed |
| C-002 | Polshyn et al. 2022 | full_text (arXiv) | confirmed |
| C-003 | Chen et al. 2021 | full_text (arXiv) | confirmed |
| C-004 | He et al. 2021 | full_text (arXiv) | confirmed |
| C-005 | Zhang et al. 2023 | full_text (arXiv) | confirmed |
| C-006 | Zhu, Su, MacDonald 2020 | full_text (arXiv) | confirmed |
| C-007 | Zhang et al. 2025 | full_text (arXiv) | confirmed |
| C-008 | Han et al. 2024 | full_text (arXiv) | confirmed |
| C-009 | Park et al. 2026 | full_text (arXiv) | confirmed |
| C-010 | Zhang et al. 2024 | full_text (arXiv) | confirmed |

## Appendix C: Limits of this review

- Sources were read as arXiv versions; published versions were not opened. "Full text" means the text was extracted and searched and the relevant passages read.
- References not listed in Appendix B were checked for their bibliographic record at most; their content is unverified.
- Values read from plots carry about the stated uncertainties; the D2 area estimate comes from an optical image.
- No raw data or code were available.
