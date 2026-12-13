# Review of "Symmetry induced spin splitting of topological surface states at equal carrier density"

| | |
|---|---|
| Paper | arXiv:2611.18342, v1 (13 November 2026) |
| Notices on the paper | none found (arXiv landing page checked 2026-12-13) |
| Review | standard; 2026-12-13 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports a dual-gated 70 nm HgTe topological-insulator Hall bar in which, at 0.75 T, the map of Hall transitions is mirror-symmetric about a line of symmetric gating, and along that line every integer filling factor from 7 to 14 appears, with avoided crossings of the transitions, where two independent Dirac surfaces would give only odd values. These observations are well documented (B-04 to B-07), and they do show that the two surfaces cannot be treated as independent near symmetric gating in this device (F-05). The interpretation, a field-induced, symmetry-protected splitting between isoparity states that a two-level model "fits accurately", is established only in part: the splitting in the paper's own model is induced by the magnetic field, not by symmetry, and is a pseudospin, not a spin (F-02, F-04); the model's fit to the data rests on parameters partly fixed by the density calibration and is not tested against the field dependence, which is the measurement that would distinguish it from a constant coupling (D-03, D-08).

**In plain language.** A thin film of a topological insulator conducts along its top and bottom faces. Normally the two faces behave like two separate sheets, and with equal electron numbers on both, the Hall resistance only takes every other quantized value. In this device, when the two faces are tuned to be mirror images, all values appear, which shows the two faces are coupled. The authors explain the coupling with a symmetry of the film plus the magnetic field; the data agree with that picture, but the key test of how it changes with magnetic field has not been made.

## 2. What the paper establishes

- **Device and data quality (A-01 to A-04).** A high-mobility dual-gated HgTe Hall bar shows quantum Hall plateaus below 1 T; the raw Rxx, Rxy and σxy maps are shown (Figs. S2, S3), and the axis-scaling and symmetrisation procedure is described in full with its cost landscape (Fig. S5).
- **Mirror symmetry of the transition map (B-04, B-05).** The σxy map in the surface-state regime is mirror-symmetric about P–Q to 0.094 e²/h rms, and P–Q is reasonably identified as the symmetric electrostatic configuration.
- **Avoided crossings and the full integer sequence (B-06, B-07, B-08, B-10).** Along P–Q the transitions avoid each other and Rxy shows ν = 7–14 with even plateaus stronger than odd; lines parallel to P–Q show even-only and odd-only sequences, the in-paper control that matches independent surfaces away from symmetry.
- **The independent-surface picture fails at symmetric gating in this device (F-05).** A quantized region at the crossing needs a coupling of the two surface states; capacitive coupling between surfaces [C-004] does not provide one.
- **Symmetry analysis and k·p (C-02 to C-08).** The isoparity operator and its properties are taken correctly from [19] [C-001]; the k·p calculation shows isoparity eigenstates in the symmetric case and their breakdown with a 5 meV asymmetry; the two-level model reproduces the k·p levels and isoparity against ΔV.
- **Shape of the transitions and crossover density (D-01, D-05, D-06).** The transitions are quadratic near P–Q and linear far from it, and the half-width of the eyes is about 0.2 × 10¹¹ cm⁻² (∆Vtg ≈ 43 mV).
- **Region III (E-01 to E-04).** Steps of two in Vbg and near-vertical top-surface transitions are consistent with massive Volkov-Pankratov states at the bottom coexisting with the topological surface state at the top, as in [9], [10] [C-005, C-008].

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

**"Symmetry induced spin splitting" overstates the mechanism (F-02, F-04).** The paper's model (Eq. 5) puts the splitting in the symmetric term αjσz, which models the magnetic field, and the text says "The magnetic field induces a Zeeman-like splitting" (p. 2). Symmetry removes the antisymmetric term that would otherwise mix the states; it does not create the splitting. [19] says the same: the perpendicular field lifts the isoparity degeneracy [C-001]. The "spin" is isoparity, which the paper says is "not equal to proper spin or to total angular momentum" (p. 6). Equal density alone does not produce the effect in every 3D TI: BiSbTeSe2 at matched density showed only odd plateaus [C-003], although in a single-gated configuration. The narrower statement that stands: at symmetric gating, a field-induced splitting between opposite-isoparity Landau levels survives and gives the even plateaus. Resolution: rephrase, and test the field dependence (below).

**The model fit is less quantitative than "fits accurately" (D-08, D-03, D-07).** Of the three parameters per transition in Eq. (9), nj and α̃j are fixed by a density calibration that assigned n = (j + ½)eB/h to the same transitions (SI C, Fig. S6), so their agreement with "theoretical predictions" 12 eB/h and ½ eB/h is built in (D-03). Only s is fitted to the shape, with no uncertainty or residuals (D-02). No k·p prediction is compared with the data: s differs in units between the two fits, the energy scales differ by a factor of about 2.6 (1.0 vs 0.38 meV), and no ΔV–u mapping is given. The k·p gaps make the odd plateaus the robust ones, while the data show the reverse (B-09, Fig. 4a vs Fig. 2b). The isoparity values in Fig. 4(c) are model outputs, not measurements (D-07). A constant, field-independent coupling between the surfaces would give the same hyperbolic shape at one field. Resolution: analyse the 0.75, 1 and 2 T maps (Fig. S4) together and compare α̃(B) and u×(B) with k·p and with a constant coupling.

**The eigenstate structure is inferred, not observed (F-03).** That the eigenstates at P–Q are symmetric and antisymmetric top–bottom combinations follows from mirror symmetry once the levels are split, and is shown in k·p (Fig. 3b,c). The device measurement does not resolve layer character. Resolution: a layer-sensitive probe such as capacitance to each gate across an even plateau.

**The energy scale of the crossover is not established (D-09).** "∼ 1 meV, or equivalently ... ∼ 0.2 × 10¹¹ cm⁻²" equates the k·p ΔV = 1.1 meV, or a constant-DOS conversion the paper itself says cannot be compared, with a measured density imbalance, without a stated conversion. The density value stands.

**Scope: one device, one analysed field (F-04, Topic 6).** All results come from one device and cooldown, analysed at 0.75 T; at 2 T the eye pattern on P–Q is not evident in Fig. S4(b) and is not discussed.

## 4. Minor and cosmetic points

- B-09: the explanation of why even plateaus are stronger than odd ("different origins") runs against the paper's own k·p gaps (Unsupported, Minor).
- C-01: the main text says BIA is neglected ("we consider the inversion symmetric limit"), SI D says BIA was included; ∼ 1 meV BIA is larger than αj = 0.38 meV and anticommutes with isoparity [C-001].
- A-05: forcing the density fit through YCNP leaves nP ≈ 1.06 × 10¹¹ cm⁻² below the Hall value at P (≈ 1.2 × 10¹¹ cm⁻², Fig. S6, Fig. 2b).
- D-02, D-05: no uncertainty on s; the ±0.03 on u× cannot include it.
- F-06: the contrast with 2D systems compares a field-induced splitting here with zero-field Rashba splitting there.
- F-10: the "quantitative estimate of the effects of the gates given a certain potential difference" is not given (Unsupported, Minor).
- F-01 (cosmetic): the abstract's "For two independent Dirac carriers, one expects Hall plateaus only at odd-integer filling factors" needs "at equal density".
- F-08 (cosmetic): "a protected symmetry, i.e., structural inversion asymmetry" (p. 2) contradicts p. 4 ("not protected", "requires precise tuning") and should read "symmetry".
- Text vs caption: "ν = 7, 8, . . . , 14, 15" and "ν = 9, 11, 13, 15" (p. 3) vs "ν = 7, 8, 9, . . . , 14" and "ν = 9, 11, 13" (Fig. 2); Fig. 2(b) does not reach ν = 15.
- SI C gives Atg/Abg "≈ 40" and "≈ 38"; the main text "∼ 38".
- E-04: "coexistence ... at the top surface" should place the massive states at the bottom.
- Main text "virtual CdTe substrate [24]" vs SI "thick CdTe buffer layer"; strain state of the HgTe not given.
- Excitation current, electron temperature, gate hysteresis and leakage not stated; Rxx along P–Q not shown.
- Data set [27] has no identifier.

## 5. Concerns raised at intake

Not applicable: standard review, no concerns given.

## 6. References

- [19] Beugeling 2021 (full text): supports every symmetry statement taken from it, with identical matrices (C-001).
- [20] Beugeling et al. 2026 (abstract only): supports in part; the anticommutation property is supported by [19] (C-002).
- [4] Xu et al. 2014 (full text): supports the odd-only expectation at matched density, in BiSbTeSe2 with a single gate (C-003).
- [9] Mahler et al. 2021 (full text) and [10] Wang et al. 2024 (full text): support in part the Volkov-Pankratov interpretation of region III in related HgTe devices (C-005, C-008).
- Not read: [17], [18] (books; source of "BIA ∼ 1 meV") and [26] (regime classification); these are unverified (C-006, C-007).
- All 22 references with identifiers match their records; no notices found. Not cited but relevant: Fatemi et al. 2014 on capacitive coupling between TI surfaces (C-004).

## 7. Methods

- Measurement design (Topic 1): sound; gate grid fine compared with features; excitation, electron temperature, hysteresis and leakage not stated.
- Axis scaling and P–Q (Topic 2): transparent and well documented; the symmetry is the optimised quantity.
- Density calibration (Topic 3): reasonable, but it uses the transitions later compared with theory.
- Transition fitting (Topic 4): no extraction procedure, residuals or uncertainty on s; no alternative model.
- k·p (Topic 5): clear and internally consistent for the symmetry argument; BIA statement conflicts; strain and parameter sensitivity not given; no ΔV–u mapping.
- Replication and field dependence (Topic 6): one device; 1 and 2 T data not analysed.
- Availability (Topic 7): data set cited without identifier; kdotpy is public.

## 8. What would settle the open questions

1. Fit Eq. (9) to the existing 0.75, 1 and 2 T maps and compare α̃(B), u×(B) with the k·p prediction and with a B-independent coupling (D-08, F-02, F-04). Smallest set resolving the Major findings, with item 2.
2. A density calibration independent of the P–Q transitions, and residuals and uncertainties for the Eq. (9) fit (D-02, D-03, D-05).
3. Temperature dependence of even and odd plateaus along P–Q, to compare gap sizes with k·p (B-09).
4. A self-consistent electrostatic calculation mapping u× to ΔV (D-09, F-10).
5. k·p with and without BIA (C-01).
6. A second device (F-04).
7. A layer-sensitive measurement across an even plateau at P–Q (F-03).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-04: map symmetric about P–Q | established |
| B-05: P–Q is the equal-density line | established |
| B-06: avoided crossings on P–Q, lozenges elsewhere | established |
| B-07: odd and even plateaus at symmetric gating | established |
| D-05: u× = (0.23 ± 0.03) × 10¹¹ cm⁻² | established |
| D-08: perturbative model fits the conductance map accurately | established in part |
| D-09: crossover at ∼ 1 meV, or ∼ 0.2 × 10¹¹ cm⁻² | established in part |
| E-04: coexistence of massive and massless surface states | established |
| F-02: structural inversion symmetry induces a spin splitting | established in part |
| F-03: eigenstates are symmetric and antisymmetric combinations | established in part |
| F-04: observation of symmetry induced spin splitting | established in part |
| F-05: independent-carrier picture invalid at symmetric density | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | 70 nm HgTe heterostructure | 1 | Supported | none | Medium |
| A-02 | Quantization below 1 T | 1 | Supported | none | High |
| A-03 | Mobility 600 × 10³ cm²/Vs | 1 | Supported | none | Medium |
| A-04 | Axis scaling, Atg/Abg ≈ 38 | 1 | Supported | none | High |
| A-05 | Density calibration nP, nQ | 1 | Partially Supported | Minor | Medium |
| B-01 | Incomplete single-gate sequences | 1 | Supported | none | High |
| B-02 | Missing plateaus from two surfaces | 1 | Supported | none | Medium |
| B-03 | Region II is surface-state only | 2 | Supported | none | Medium |
| B-04 | Map symmetric about P–Q | 2 | Supported | none | High |
| B-05 | P–Q is equal-density line | 2 | Supported | none | Medium |
| B-06 | Avoided crossings on P–Q | 2 | Supported | none | High |
| B-07 | Odd and even plateaus at symmetric gating | 2 | Supported | none | Medium |
| B-08 | Odd plateaus weaker | 1 | Supported | none | High |
| B-09 | Even–odd difference from different origins | 2 | Unsupported | Minor | Medium |
| B-10 | Even-only and odd-only lines | 1 | Supported | none | High |
| B-11 | Sharper transitions from mobility | 1 | Supported | none | Medium |
| C-01 | BIA negligible | 2 | Partially Supported | Minor | Medium |
| C-02 | Isoparity definition | 1 | Supported | none | High |
| C-03 | B preserves isoparity, lifts degeneracy | 2 | Supported | none | High |
| C-04 | Starred states have isoparity ±1 | 1 | Supported | none | High |
| C-05 | Asymmetric potential breaks isoparity | 1 | Supported | none | High |
| C-06 | Electric field anticommutes with isoparity | 1 | Supported | none | High |
| C-07 | Two-level model fits k·p | 2 | Supported | none | High |
| C-08 | k·p crossover ΔV = 1.1 meV | 1 | Supported | none | High |
| D-01 | Quadratic then linear transitions | 2 | Supported | none | Medium |
| D-02 | Single s = 0.47 fits all | 2 | Partially Supported | Minor | Medium |
| D-03 | nj, α̃j agree with eB/h | 2 | Partially Supported | Minor | High |
| D-04 | α ≈ 1.0 meV with constant DOS | 2 | Supported | none | High |
| D-05 | u× = 0.23 × 10¹¹ cm⁻² | 2 | Supported | none | Medium |
| D-06 | ΔVtg = 43 mV, ΔVbg = 1.6 V | 1 | Supported | none | High |
| D-07 | Isoparity from experiment | 2 | Partially Supported | Major | High |
| D-08 | Model fits accurately | 2 | Partially Supported | Major | High |
| D-09 | Crossover ∼ 1 meV / ∼ 0.2 × 10¹¹ cm⁻² | 2 | Partially Supported | Major | High |
| E-01 | Steps of two in region III | 1 | Supported | none | High |
| E-02 | Pinning and VP states at bottom | 2 | Supported | none | Medium |
| E-03 | Vbg barely moves top transitions | 1 | Supported | none | Medium |
| E-04 | Coexistence of massive and massless states | 2 | Supported | none | Medium |
| F-01 | Independent carriers give only odd | 1 | Partially Supported | Cosmetic | High |
| F-02 | Symmetry induces spin splitting | 3 | Partially Supported | Major | Medium |
| F-03 | Symmetric/antisymmetric eigenstates | 3 | Partially Supported | Major | Medium |
| F-04 | Observation of symmetry induced spin splitting | 3 | Partially Supported | Major | Medium |
| F-05 | Independent picture invalid at symmetric density | 3 | Supported | none | Medium |
| F-06 | Contrast with 2D systems | 1 | Partially Supported | Minor | Medium |
| F-07 | No splitting at unequal density | 2 | Supported | none | Medium |
| F-08 | "protected symmetry, i.e., ... asymmetry" | 1 | Contradicted | Cosmetic | High |
| F-09 | No Rashba splitting of one surface state | 1 | Supported | none | Medium |
| F-10 | Useful for device design | 1 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Beugeling, PRB 104, 115428 (2021) [19] | full_text | confirmed |
| C-002 | Beugeling, Hankiewicz, Molenkamp, PRB 113, 139606 (2026) [20] | abstract | confirmed |
| C-003 | Xu et al., Nat. Phys. 10, 956 (2014) [4] | full_text | confirmed |
| C-004 | Fatemi et al., PRL 113, 206801 (2014) (not cited by the paper) | full_text | confirmed |
| C-005 | Mahler et al., Nano Lett. 21, 9869 (2021) [9] | full_text | confirmed |
| C-006 | Weiler (1981) [17]; Winkler (2003) [18] | none | unverified |
| C-007 | Hofer et al., PRB 113, 045303 (2026) [26] | metadata | unverified |
| C-008 | Wang et al., Adv. Sci. 11, 2307447 (2024) [10] | full_text | confirmed |

## Appendix C: Limits of this review

- [20] was read only as an abstract; [17], [18] (books) and [26] were not opened; claims leaning on them were judged on the paper's own evidence or on [19].
- The data set [27] could not be located; all figure readings are from the PDF at screen resolution, so values read from plots (e.g. Rxy at P, k·p level energies) carry reading error.
- Background references [1]–[3], [5]–[8], [11]–[16], [21]–[25] were checked only for their bibliographic records.
- The whole review was run by a single agent (no sub-agent tool available); Phase 7 verification was therefore done by the same agent, not by a fresh one.
