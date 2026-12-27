# Review of "Electrically tunable superconducting dimensionality in stripe-ordered monolayer MoTe2"

| | |
|---|---|
| Paper | arXiv:2611.07302, v1 (5 Nov 2026) |
| Notices on the paper | none found (arXiv abstract page checked 2026-12-12) |
| Review | standard; 2026-12-12 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that exfoliated monolayer 1T′-MoTe2 develops a unidirectional (5b) charge-density wave below roughly 50–80 K, that in-plane transport then becomes extremely anisotropic — insulating along one axis and superconducting below ~7 K without zero resistance along the other — and that gate doping, especially hole doping, turns this into zero-resistance, BKT-like 2D superconductivity. The observations hold up well: the Raman and STM signatures of a stripe order, the transport dichotomy in two devices with a resistance ratio above 200, the 1.6 meV tunneling gap and the hole-doped BKT transition are all shown in the main figures. What does not yet hold is the interpretation that ties them together. The stripe order, the crystal axis and the anisotropic transport were measured on different samples. And nothing in the paper separates "quasi-1D superconducting correlations" from anisotropic or inhomogeneous 2D superconductivity. The authors' own mean-field model predicts only a ~5.7-fold stiffness anisotropy and 2D coherence. The single most important gap is the missing link between the CDW and the transport devices, together with the missing test of quasi-one-dimensionality.

**In plain language.** The authors find that a one-atom-thick crystal of MoTe2 forms a striped pattern of electrons when cooled, and that electricity then flows very differently in two directions: along one it becomes superconducting, along the other it gets blocked. Adding charge with a gate makes the whole sheet superconduct. These measurements are convincing. The paper's explanation, that the stripes split the superconductor into nearly one-dimensional wires, is plausible but not yet proven, because the stripes were not measured on the same devices and other explanations were not ruled out.

## 2. What the paper establishes

- **A stripe charge order in exfoliated monolayers (narrower form).** Monolayer-only low-temperature Raman lines (A-01) and a sharp unidirectional 5b modulation in STM at 31 K, absent at 78 K (A-05, A-06), agree with the 5b order seen by STM in epitaxial monolayers [C-003]. Two independent techniques support the order (A-07, Partially Supported only because the bilayer STM control and the transition analysis are in missing supplementary figures and the samples differ from the devices).
- **A striking transport dichotomy, reproduced.** In Device 1 the resistance along one axis rises from ~0.65 to ~3.1 kΩ below ~65 K while the orthogonal axis drops below ~7 K (B-01); a second device reproduces it with R90/R0 ≈ 225 at 2 K (B-07). The dichotomy vanishes at high hole doping, where both directions are metallic and superconducting (B-06), and gating suppresses the insulating axis on both sides of neutrality (B-05).
- **Superconducting correlations without global coherence in the undoped state.** Non-linear I–V and dV/dI to ~7 K and ~4 T (C-01, C-03); α rises only slightly above 3 and saturates, and resistance remains at ~4% of the normal state down to ~1.6 K (C-02).
- **A BKT-like transition at high hole doping.** α crosses 3 at ~3.6 K and the resistance reaches ~0 at ~3.3 K, consistent with each other (C-06); both directions are near zero (C-07); the abstract statement that doping drives the system into phase-coherent 2D superconductivity holds for hole doping (F-03).
- **A superconducting gap of ~1.6 meV** with coherence peaks, in the range of earlier STM and point-contact results [C-002], [C-003] (D-02); the onset temperature changes little with doping (D-03, D-04 narrower form).
- **Candid treatment of the model's limits.** The Discussion states that the mean-field model predicts 2D coherence in the undoped state, contrary to experiment, and does not hide the discrepancy (E-06, E-08).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

**M1. The CDW, the crystal axis and the transport anisotropy are measured on different samples (A-07, A-08, B-02, B-11, F-01, F-04).** Raman (Sample M1) gives the CDW modes and the b axis; STM (graphene-capped Sample M2) gives the 5b stripes; Devices 1–2 give the anisotropy. The axis of Device 1 is assigned "using polarization-resolved Raman measurements (Fig. 1b)", which is Sample M1 (Fig. 1 caption). The b-axis upturn starting near 65 K coincides with the CDW disappearing between 52 and 78 K (Fig. 1l), which supports a link. But neither the CDW nor its orientation is shown on a transport device. Extrinsic one-directional structure, or a density-dependent gap such as the ~7 meV gap reported in [C-002], is not excluded by measurement. *Would resolve it:* temperature- and polarization-dependent Raman (PA, PZ) on Devices 1 and 2 with the contacts registered, and AFM of the channels (05_methods.md, Topic 1).

**M2. "Quasi-1D" is not distinguished from anisotropic or inhomogeneous 2D superconductivity (C-04, C-05, C-09, D-04, F-01, F-04, F-09).** The evidence for quasi-one-dimensionality is an insulating transverse resistance plus incomplete coherence along the other axis. The same pattern was reported at KTaO3(111) interfaces and interpreted as weakly coupled superconducting regions arranged as stripes, without charge order [C-005]. The paper's own model gives at most ρs,xx/ρs,yy ≈ 5.7 and "predicts phase-coherent 2D superconductivity in the undoped state" (p. 5). The tunneling spectra above Tc "do not support a clean symmetric Luttinger-liquid regime" (p. 6). No measurement specific to 1D (fluctuation scaling, Hc2 angle dependence, width dependence, direction-resolved stiffness) is shown. *Would resolve it:* one such measurement (C-05).

**M3. Controls and replications sit in missing supplementary material (A-02, A-03, A-04, B-04, B-09, B-10, C-08, F-07).** The bilayer transport control (S6), the third device (S7), the b-axis doping series (S8), the Hall bar with zero resistance on the electron side (S9), the TCDW analysis (S2) and the stripe-network simulation (Note 1) could not be evaluated. On the electron side, Device 1 does not reach zero resistance (Fig. 3f). *Would resolve it:* supplying the Supplementary Information and Methods.

**M4. "Establish", "electronically driven" and "confined to the stripe direction" overstate the evidence (F-02, F-09).** "Confined to the stripe direction" needs the stripe axis on the transport devices (M1). Planar tunneling, which the abstract pairs with transport, is not direction-resolved. "Electronically driven" rests only on a nesting picture, with QCDW taken from experiment and no susceptibility or energy calculation (E-03, [C-011]).

## 4. Minor and cosmetic points

- C-02 and C-04: the pristine α crosses 3 at ~2.3–2.5 K and saturates at ~3.4 (Fig. 3a inset). By the α = 3 criterion [C-007], a weak BKT crossing broadened by inhomogeneity [C-010] is not excluded, so the contrast with the hole-doped state (α ≈ 5.5, R → 0) is one of degree within the measured range (≥ 1.6 K). The claim as worded ("pronounced increase") is accurate.
- B-08: "clear two-fold symmetry" holds for 45°/225° and 90°/270° but not for 0°/180° (×5) or 135°/315° (×120 at 2 K, ×2 at 200 K) (Fig. 2e). The contact assignment per angle should be given.
- B-03: [32] itself reports both superconducting and insulating behaviour, depending on density, and attributes the differences to density, band gap and degradation [C-002]. The "directional dichotomy" explanation is untested.
- D-01: the ±50 mV suppression is shown only up to 9 K; it is not tied to the CDW by temperature dependence.
- D-03: the density range of the single-gated tunneling device is not given, so the comparison with transport is not on equal terms.
- E-02, E-03: "maximizes their overlap" is asserted without a q-scan; nesting alone does not establish an electronic instability [C-011].
- E-06: "captures the strong anisotropy" is qualitative; the model's ×5.7 is far from the observed >200.
- F-06: the comparison mixes a radial-geometry resistance ratio, with one direction partly superconducting, against resistivity ratios [C-008]; [21] also reports a transverse resistance rise in a stripe-like superconducting regime [C-005]. The conclusion "exceeds" still holds by an order of magnitude even in the normal state (~40 at 10 K).
- The weak a-axis resistance peak just above Tc (Fig. 2a, ~10 K) resembles a known geometric effect of van der Pauw-type configurations [C-006].
- A-06: no STM points between 52 and 78 K, so the vanishing temperature is bracketed, not determined.
- F-08: the PDW remark is speculative and untested.
- No uncertainties are given for TCDW, Tc, Δ or R90/R0; no data or code statement.
- The Fig. 1 caption refers to a Methods section that is not in the PDF.

## 6. References

Nine references were read in full (arXiv versions; 04_references/).

- Support their use: [31] Rhodes 2021 (C-001), [33] Wei 2025 (C-003), [22] Hua 2024 (C-006), [44] Cai & Zhou 2026 (C-007), [48] Chu 2010 (C-008).
- Support in part: [32] Tang 2023 (C-002): accurate on p. 2, incomplete as the "insulating" report on p. 3. [34] Cheng 2025 (C-004): pairing within electron pockets, but in electron-doped epitaxial films. [21] Liu 2021 (C-005): smaller anisotropy, but including a transverse resistance rise. [45] Nakhmedov & Oppermann 2010 (C-009): mechanism shown for quasi-1D wire arrays.
- None was found not to support its use. All 47 references with a DOI matched their Crossref records, with no correction or retraction notices. Three references without identifiers ([5], [8], [11]) were not checked.

## 7. Methods

- Samples (Topic 1): the CDW, the axis and the transport were measured on different samples. This is the central gap.
- STM (Topic 2): sound in part. The stripes are visible before filtering and are absent at 78 K. Only one sample and field of view per temperature were imaged, and the setpoints are not given.
- Transport geometry (Topic 3): there is no contact list, excitation current or Hall-bar confirmation in the PDF, and the two-fold symmetry is incomplete. The qualitative dichotomy is robust.
- BKT (Topic 4): sound for hole doping. For the pristine state, the paper's own α = 3 criterion gives a weak crossing near 2.3 K, which the interpretation does not discuss.
- Gating (Topic 5): the qualitative effect is clear; calibration is not given.
- Tunneling (Topic 6): the superconducting gap is sound. The ±50 mV feature is not followed through TCDW.
- Theory (Topic 7): settings are undisclosed, and the model illustrates the picture rather than testing it. Its discrepancy with experiment is stated plainly.
- Replication and availability (Topic 8): two devices in the main text; no uncertainties; no data or code statement.

## 8. What would settle the open questions

1. **(Smallest set for the Major findings M1–M2; there are no Critical findings.)** Raman (PA, PZ, polarization) on the transport devices themselves, ideally also under gate voltage. Add one measurement that distinguishes quasi-1D from anisotropic 2D superconductivity, such as the angle dependence of Hc2, a direction-resolved superfluid stiffness, or paraconductivity scaling.
2. The Supplementary Information and Methods (Figs. S1–S10, Notes 1–5), especially S2, S5, S6, S8 and S9.
3. Transport below 1.6 K with Halperin–Nelson analysis for the pristine and doped states (C-02, C-04).
4. The contact assignment per angle for Device 2, with R(T) at two excitation currents, and Hall-bar devices along a and b.
5. Tunneling spectra through TCDW, and the density range of the tunneling device.
6. A susceptibility or electron–phonon calculation for the CDW mechanism.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-07: monolayer-specific stripe CDW in pristine monolayer | established in part |
| B-02: stripe CDW suppresses transverse transport, allows SC along stripes | established in part |
| B-07: Device 2 reproduces; R90/R0 > 200 at 2 K | established |
| B-11: anisotropy intrinsic to the stripe-ordered monolayer | established in part |
| C-02: pristine α does not rise robustly beyond 3; no zero resistance | established |
| C-05: quasi-1D superconducting correlations | established in part |
| C-06: hole doping gives zero resistance and α well above 3 | established |
| C-09: doping drives quasi-1D correlations to phase-coherent 2D SC | established in part |
| D-04: doping restores coherence rather than changing pairing scale | established in part |
| F-01: CDW reorganizes low-energy states into quasi-1D channels | established in part |
| F-02: Raman/STM identify order; transport/tunneling reveal confinement | established in part |
| F-03: doping weakens transverse insulating response, gives coherent 2D SC | established |
| F-04: stripe order reconfigures SC dimensionality, electrically tunable | established in part |
| F-09: electronically driven stripe order reorganizes SC dimensionality | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Monolayer-only Raman modes PA, PZ | 2 | Supported | none | Medium |
| A-02 | PA amplitude mode, PZ zone-folded | 2 | Cannot Evaluate | Minor | Medium |
| A-03 | TCDW ≈ 80 K | 2 | Cannot Evaluate | Minor | Medium |
| A-04 | Graphene cap preserves CDW | 1 | Cannot Evaluate | Minor | Medium |
| A-05 | 5b modulation at 31 K, absent at 78 K | 2 | Supported | none | Medium |
| A-06 | STM intensity vanishes by 78 K | 2 | Partially Supported | Minor | Medium |
| A-07 | Monolayer-specific stripe CDW | 2 | Partially Supported | Major | Medium |
| A-08 | 90° assigned to b by Raman | 1 | Partially Supported | Major | Medium |
| B-01 | b-axis upturn, a-axis drop | 2 | Supported | none | High |
| B-02 | CDW suppresses transverse transport | 2 | Partially Supported | Major | Medium |
| B-03 | Dichotomy explains earlier reports | 2 | Unsupported | Minor | Medium |
| B-04 | Bilayer isotropic (S6) | 2 | Cannot Evaluate | Major | Medium |
| B-05 | Doping suppresses b-axis insulating response | 1 | Supported | none | High |
| B-06 | High hole doping: both directions SC | 2 | Supported | none | High |
| B-07 | Device 2; R90/R0 > 200 | 2 | Supported | none | Medium |
| B-08 | Clear two-fold symmetry | 2 | Partially Supported | Minor | High |
| B-09 | Another device (S7) | 1 | Cannot Evaluate | Minor | Medium |
| B-10 | Stripe simulations (Note 1) | 2 | Cannot Evaluate | Minor | Medium |
| B-11 | Anisotropy intrinsic | 2 | Partially Supported | Major | Medium |
| C-01 | Pristine I–V: SC correlations below 7 K | 2 | Supported | none | High |
| C-02 | α saturates; no zero resistance | 2 | Supported | none | Medium |
| C-03 | SC response to 7 K and 4 T | 1 | Supported | none | High |
| C-04 | Pairing along stripes, weak transverse stiffness | 2 | Partially Supported | Major | Medium |
| C-05 | Quasi-1D SC correlations | 3 | Partially Supported | Major | Medium |
| C-06 | Hole doping: R → 0, α > 3 | 2 | Supported | none | Medium |
| C-07 | b-axis resistance nearly zero with doping | 2 | Supported | none | Medium |
| C-08 | Hall bar zero R both sides (S9) | 2 | Cannot Evaluate | Minor | Medium |
| C-09 | Doping drives quasi-1D to 2D coherence | 2 | Partially Supported | Major | Medium |
| D-01 | ±50 mV partial gap consistent with CDW | 2 | Partially Supported | Minor | Medium |
| D-02 | 1.6 meV SC gap | 2 | Supported | none | Medium |
| D-03 | Weak gate dependence, like transport | 2 | Partially Supported | Minor | Medium |
| D-04 | Doping restores coherence, not pairing scale | 2 | Partially Supported | Major | Medium |
| E-01 | DFT pockets | 1 | Supported | none | Medium |
| E-02 | QCDW nests pockets, maximizes overlap | 2 | Partially Supported | Minor | Medium |
| E-03 | CDW as electron–hole instability | 2 | Unsupported | Minor | Medium |
| E-04 | CDW gapping constrains intrapocket pairing | 2 | Supported | none | Medium |
| E-05 | ηs up to ~70% | 2 | Supported | none | Medium |
| E-06 | Model captures anisotropy, predicts 2D | 2 | Partially Supported | Minor | Medium |
| E-07 | Disorder as plausible mechanism | 2 | Partially Supported | Minor | Medium |
| E-08 | Phase-only model gives single transition | 1 | Supported | none | High |
| F-01 | CDW reorganizes states into quasi-1D channels | 3 | Partially Supported | Major | Medium |
| F-02 | Raman/STM order; transport/tunneling confinement | 2 | Partially Supported | Major | High |
| F-03 | Doping gives phase-coherent 2D SC | 2 | Supported | none | Medium |
| F-04 | Stripe order makes SC dimensionality tunable | 3 | Partially Supported | Major | Medium |
| F-05 | Prior direct evidence elusive | 2 | Supported | none | Medium |
| F-06 | Anisotropy exceeds related systems | 2 | Partially Supported | Minor | Medium |
| F-07 | No Luttinger-liquid regime (Note 5) | 2 | Cannot Evaluate | Minor | Medium |
| F-08 | Possible PDW transport signature | 2 | Unsupported | Minor | Medium |
| F-09 | Electronically driven stripe order reorganizes dimensionality | 3 | Partially Supported | Major | Medium |

Totals: 18 Supported, 20 Partially Supported, 3 Unsupported, 0 Contradicted, 8 Cannot Evaluate (49 claims).

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Rhodes et al., Nano Lett. 21, 2505 (2021) [31] | full_text (arXiv) | confirmed |
| C-002 | Tang et al., Nano Lett. 23, 7516 (2023) [32] | full_text (arXiv) | confirmed |
| C-003 | Wei et al., PRB 112, L060503 (2025) [33] | full_text (arXiv) | confirmed |
| C-004 | Cheng et al., PRL 135, 166201 (2025) [34] | full_text (arXiv) | confirmed |
| C-005 | Liu et al., Science 371, 716 (2021) [21] | full_text (arXiv) | confirmed |
| C-006 | Hua et al., Nat. Phys. 20, 957 (2024) [22] | full_text (arXiv) | confirmed |
| C-007 | Cai & Zhou, PRB 114, 034505 (2026) [44] | full_text (arXiv) | confirmed |
| C-008 | Chu et al., Science 329, 824 (2010) [48] | full_text (arXiv preprint, earlier title) | confirmed |
| C-009 | Nakhmedov & Oppermann, PRB 81, 134511 (2010) [45] | full_text (arXiv) | confirmed |
| C-010 | Benfatto, Castellani & Giamarchi, PRB 80, 214506 (2009) | full_text (arXiv) | confirmed |
| C-011 | Johannes & Mazin, PRB 77, 165135 (2008) | full_text (arXiv) | confirmed |

The paper's other references are used only for their bibliographic record (verify_citations.py) and are not cited as evidence in this review.

## Appendix C: Limits of this review

- No supplementary material and no Methods section were available, and arXiv lists no ancillary files. Figs. S1–S10 and Supplementary Notes 1–5 are missing; eight claims are Cannot Evaluate for this reason.
- All outside sources were read as arXiv preprints, not the published versions. For [48], the preprint carries an earlier title.
- References [5], [8] and [11] have no identifier, and their records were not checked. References other than the nine on the reading list were not read beyond their records.
- Values read from figures (resistances, α, temperatures) are estimates from log- or linear-scale plots rendered at 300 dpi. They carry an error of roughly 10–20%.
- One judgement is recorded as unverified, because no source was opened for it: that 180°-rotated configurations in a radial contact layout may be reciprocal (B-08).
- The whole review was run by a single agent; no sub-agent tool was available in this session (see 07_verification.md).
