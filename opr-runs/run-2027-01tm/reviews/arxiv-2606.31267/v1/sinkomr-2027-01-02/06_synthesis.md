# Review of "Orientation-tunable correlated Chern insulating states in chiral twisted double bilayer graphene proximitized by WSe2"

| | |
|---|---|
| Paper | arXiv:2606.31267, v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper says the alignment angle Φ between WSe2 and chiral twisted double bilayer graphene decides whether the ν = −1 correlated state is a Chern insulator (C = +1 near 0°) or trivial (C = 0 near 15°), because Ising spin-orbit coupling dominates near 0° and Rashba at larger angle. The C = +1 state in one device (D1) is well supported. The control by Φ is not established. By the paper's own eq. (12) and parameters, Ising coupling at 15° is still 2.8 times the Rashba coupling, so "Rashba dominance" does not apply there. A rebuild by this review obtains the printed Chern numbers only for one reading of an incomplete model, through a very small gap, and not at the field where the fans were measured. The shown 15° device differs in twist angle from D1, and its Landau fan has no resolved ν = −1 feature.

**In plain language.** Two stacks of graphene were placed against a second material at different rotation angles, and their electrical behaviour was compared. One stack shows a clear signature of an unusual "topological" state. The paper does not yet show that the rotation angle is why another stack lacks it.

## 2. What the paper establishes

- Both nominally aligned devices D1 and D2 show a resistive state at ν = −1 that depends non-monotonically on displacement field (C-01, C-03).
- D1 shows a fan from ν = −1 with slope C = 1 and R_xy within about 5% of h/e² between roughly 2.4 and 4.5 T, with small R_xx (D-01, D-03, D-04). The slope read from the Fig. 4b markers is 2.41×10^10 cm^-2 T^-1 against e/h = 2.42×10^10.
- D3 has a zero-field resistance ridge near ν = −1 in its (n, D) map (E-01).
- A rebuilt continuum model gives the Chern numbers of Fig. 2j-m in magnitude at D = 0.5 V/nm and v_F = 1.0e6 m/s with WSe2 on the AB bilayer (B-04, B-07, in part).
- The adopted parameters, in line with published first-principles work, make Ising larger than Rashba at 0° (B-03); spin splitting shrinks toward 30° as the inputs require (B-02); AB-BA stacking allows finite valley Chern numbers (A-03); Rashba coupling is insensitive to angle in the cited work (A-02).
- The stated gap in knowledge was not contradicted by a limited search (A-06).

## 3. Main problems

### 3.1 Critical

#### I-1: Two devices do not show that Φ controls the topology (F-01, F-02, F-03)

The main text compares D1 (θ = 0.93°, Φ ≈ 0°) with D3 (θ = 0.83°, Φ ≈ 15°). The same-θ pair D2/D5 is only in the supplement. Twist angle is a competing variable: TDBG without WSe2 shows Chern insulators only in a narrow twist range [C-007]. The agreement with theory depends on the model values of I-3, computed at D = 0.5 V/nm while the fans are measured at 0.6 V/nm, where the rebuilt model (v_F = 1.0e6 m/s) gives no angle contrast. "Tuning knob" follows only if the first statement holds.

*What would resolve it:* D2 and D5 fans with R_xy shown side by side, more than one pair, and a checkable calculation at each device's θ and D.

### 3.2 Major

#### I-2: Rashba does not dominate at 15° (B-06, B-05)

Eqs. (12)-(13) and p. 16 give λI = 2.0 cos 3Φ meV and λR = 0.5 meV, constant. At 15°, λI = 1.41 meV. Ising exceeds Rashba for all Φ below 25.2°. The text's "enhanced Rashba SOC" at Φ ≈ 15° (p. 11) is contradicted by eq. (13); the abstract's statement holds only near 30°. Published first-principles results agree that Rashba is the weaker term away from 30° [C-002, C-003]. The paper's other explanation, that reduced Ising coupling makes the 15° bands trivial (p. 11), can still hold in the model.

*What would resolve it:* restate the cause and show the gap closing between 0° and 15°.

#### I-3: The calculated Chern numbers are fragile and incompletely documented (B-04, B-07, B-08, B-10)

v3 and v4 are not given, Δ' is missing from eqs. (2)-(3), the side carrying WSe2 is stated both ways, no code is available, and no gap or convergence is shown. This review rebuilt the model with Koshino's form and values [C-004]. For the first valence band as a whole it gets 2, 0, 0, 0 at 0°, 15°, 30° and without WSe2, as Fig. 2j-m prints, at D = 0.5 V/nm and v_F = 1.0e6 m/s with WSe2 on the AB bilayer. With WSe2 on the other side it gets 2 at 15°; at v_F = 0.87e6 it gets 0 at 0°; at 0.6 V/nm, the field of the fans, it gets 2 at all angles tried with v_F = 1.0e6. The gap that isolates the band at 0° is about 0.001 meV, and the two spin subbands carry 0 and 2, not +1 each. The rebuild does not reproduce the printed band energies, so this is a statement about the rebuilt model, not about the authors' code.

*What would resolve it:* the code and all hoppings; direct gaps and Chern numbers against Φ, λI, λR, D and v_F.

#### I-4: The 15° null result (E-02, E-03, E-04, E-05)

Only R_xx is shown for D3. Fig. 4f has no separate ν = −1 feature whose slope could be read, and at zero field it does not match Fig. 4e at the same D.

![Line cuts of D3 read back from Fig. 4e and Fig. 4f](figures/d3_zero_field_cuts.png)

*At D = 0.6 V/nm the zero-field map (solid blue) has a maximum near ν = −1 and a dip to about 27 kΩ near n = −0.3×10^12 cm^-2; the bottom of the fan (red) is a plateau near 55 kΩ with no dip. Redrawn by this review from the colour scales of Fig. 4e and 4f of Xie et al., arXiv:2606.31267v1; values carry about ±30% uncertainty, and points on the printed gridline at ν = −1 are omitted.*

What stands is that no C = +1 fan is visible in D3 up to 7 T. That the ν = −1 state is a correlated insulator with C = 0, and that this shows correlation independent of topology and a response set by single-particle topology, is not shown. *Resolve with:* R_xx(n) cuts at several fields, R_xy and R(T) for D3.

#### I-5: Only one aligned device's Chern data, and decisive controls unseen (D-05, F-04, F-05)

Chern data are shown for D1 alone among the aligned devices. D4-D7, including the same-θ partner D5 and the bare devices, are in supplementary material that is not on arXiv.

#### I-6: Alignment angle not measured (F-06, F-07)

Edges at 60° or 120° cannot distinguish zigzag from armchair, and graphite fractures include both [C-008]. A nominal 0° stack could be at 30°. Using the measured Chern numbers to confirm the alignment, and then the alignment to explain them, is circular. *Resolve with:* second-harmonic, Raman or diffraction measurement of each stack.

## 4. Minor and cosmetic points

- A-01: the "almost linear decrease from 0°" holds in one DFT study [C-003]; ref. [42], cited for it, peaks near 20° [C-001].
- A-04: the cited TDBG/WSe2 preprint does state its stacking, AB-AB [C-005].
- A-05: "exclusively in the conduction band" is uncited and too strong [C-006, C-011].
- B-01: λI = 2.0 meV is an input, not a result of the model.
- B-09, B-11: Φc ≈ 9° and the DFT robustness are only in the supplement.
- C-02, C-04: resistance is about 60 kΩ at 20 mK against 38 kΩ at 1.5 K; Δ = 0.78 meV describes a narrow range, and its fit and convention are not shown.
- C-05: SOC barely changes the valence bandwidth (10.9 to 11.4 meV in the rebuild); flattening is not shown.
- D-02: a C = +1 state at ν = −2 does not follow from two filled |C| = 1 subbands.
- D-03 (note, no verdict change): |R_xy| falls to about 60% of h/e² above 5 T without comment.
- D-06: flavour polarization is consistent with the data; zero-field time-reversal breaking is not tested.
- F-08: source data and code are named but not available with the preprint.
- Note: the dashed "C = +1" line drawn in Fig. 4a is steeper (C ≈ 1.2) than the data and the Fig. 4b line; Fig. 4c labels are (C, ν) while the caption gives (ν, C).

## 6. References

All 63 records match by DOI; [4] and [6] carry corrections that do not affect this paper's use. Of those read in depth: [57] [C-003] and [27] [C-004] support their use; [42] [C-001], [44] [C-002], [46] [C-009], [63] [C-008] and [35] [C-012] support it in part; [50] [C-005] contradicts the statement made about it. The other references were not read for content.

## 7. Methods

Sound: dual-gate control, θ from the full-filling density, and the D1 Chern assignment. Gaps: the model is incompletely specified with no gap or convergence; the Ising-to-Rashba ratio is misread at 15°; Φ is not measured; D3 lacks R_xy, cuts and temperature dependence; symmetrization, excitation current and contacts are not stated; data and code are not posted.

## 8. What would settle the open questions

The first two address the Critical findings.

1. Show R_xx and R_xy fans for D2 and D5 (same θ), and for D4.
2. Measure Φ independently on each stack.
3. Release the model code with all hoppings, and plot direct gaps and Chern numbers against Φ, λI, λR, D and θ, including the measured D.
4. For D3: line cuts, R_xy and R(T).
5. R(T) of D2 to base temperature with current dependence.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-03: Ising dominates near 0° | established (as an adopted, literature-consistent input) |
| B-04: this gives finite valley Chern numbers | established in part (one field and velocity, very small gap) |
| B-05: Rashba dominates at larger Φ | established in part (only near 30°) |
| B-06: enhanced Rashba makes 15° bands trivial | established in part (triviality in one reading of the model; the stated cause is contradicted) |
| B-07: C = +2 at 0°, 0 otherwise | established in part (one reading of the model) |
| D-05: aligned devices are C = +1 Chern insulators | established in part (one device shown) |
| E-03: 15° devices have C = 0 with similar insulator | established in part (no C = +1 fan in D3) |
| F-01: Φ determines the topological character | not established |
| F-02: transport confirms the model | not established |
| F-03: alignment is a tuning knob for topology | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Angle law of the Ising term | 1 | Partially Supported | Minor | High |
| A-02 | Rashba insensitive to angle | 1 | Supported | none | High |
| A-03 | Topology of cTDBG | 1 | Supported | none | High |
| A-04 | Stacking in the earlier TDBG/WSe2 study | 1 | Contradicted | Minor | Medium |
| A-05 | Valence-band correlations without SOC | 2 | Partially Supported | Minor | Medium |
| A-06 | Stated gap in knowledge | 1 | Supported | none | Low |
| B-01 | λI presented as a model result | 1 | Contradicted | Minor | High |
| B-02 | Spin splitting shrinks with Φ | 1 | Supported | none | High |
| B-03 | Ising dominates when aligned | 1 | Supported | none | High |
| B-04 | Ising term produces the valley Chern numbers | 2 | Partially Supported | Major | Medium |
| B-05 | Rashba dominates at larger Φ | 1 | Partially Supported | Major | High |
| B-06 | Rashba renders the 15° bands trivial | 2 | Partially Supported | Major | Medium |
| B-07 | Chern numbers of Fig. 2j-m | 2 | Partially Supported | Major | Medium |
| B-08 | Each spin subband carries C = +1 | 2 | Unsupported | Major | Medium |
| B-09 | Phase boundary near 9° | 2 | Cannot Evaluate | Minor | Medium |
| B-10 | Sublattice asymmetry is subleading | 2 | Cannot Evaluate | Major | Medium |
| B-11 | DFT robustness | 1 | Cannot Evaluate | Minor | Medium |
| C-01 | ν = −1 insulator in D1 and D2 | 1 | Supported | none | High |
| C-02 | Gapped behaviour on cooling | 2 | Partially Supported | Minor | High |
| C-03 | Non-monotonic D dependence | 1 | Supported | none | High |
| C-04 | Activation gap | 1 | Cannot Evaluate | Minor | Medium |
| C-05 | SOC flattens the valence band | 2 | Unsupported | Minor | Medium |
| D-01 | C = +1 fan from ν = −1 | 2 | Supported | none | High |
| D-02 | Fans from ν = −2 | 2 | Partially Supported | Minor | Medium |
| D-03 | Near-quantized Hall resistance | 1 | Supported | none | High |
| D-04 | C = +1 state under field | 2 | Supported | none | High |
| D-05 | Aligned devices are Chern insulators | 2 | Partially Supported | Major | High |
| D-06 | Single-valley flavour polarization | 2 | Partially Supported | Minor | Medium |
| E-01 | D3 has a similar zero-field insulator | 1 | Supported | none | Medium |
| E-02 | No dispersion means C = 0 | 2 | Unsupported | Major | Medium |
| E-03 | C = 0 at 15° with similar insulator | 2 | Partially Supported | Major | Medium |
| E-04 | Insulator independent of topology | 3 | Unsupported | Major | Medium |
| E-05 | Response governed by single-particle topology | 3 | Unsupported | Major | Medium |
| F-01 | Φ determines the topological character | 3 | Unsupported | Critical | Medium |
| F-02 | Transport confirms the model | 3 | Unsupported | Critical | Medium |
| F-03 | Deterministic tuning knob | 3 | Unsupported | Critical | Medium |
| F-04 | Controlled same-θ comparison | 2 | Cannot Evaluate | Major | Medium |
| F-05 | Seven-device reproducibility | 2 | Cannot Evaluate | Major | Medium |
| F-06 | Alignment known to ±2° | 2 | Unsupported | Major | High |
| F-07 | Chern numbers confirm alignment | 2 | Unsupported | Major | High |
| F-08 | Data and code provided | 1 | Cannot Evaluate | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Li & Koshino 2019 | full_text (arXiv copy) | confirmed |
| C-002 | Naimer et al. 2021 | full_text (arXiv copy) | confirmed |
| C-003 | Zollner et al. 2023 | full_text (arXiv copy) | confirmed |
| C-004 | Koshino 2019 | full_text (arXiv copy) | confirmed |
| C-005 | Su et al. 2023 | full_text (arXiv copy) | confirmed |
| C-006 | He et al. 2020/2021, Nat. Phys. | full_text (arXiv copy) | confirmed |
| C-007 | He et al., arXiv:2109.08255 | full_text (arXiv copy) | confirmed |
| C-008 | Kolumbus et al. 2018 | full_text (arXiv copy) | confirmed |
| C-009 | Zhang et al. 2025 | full_text (arXiv copy) | confirmed |
| C-011 | Shen et al. 2020 | full_text (arXiv copy) | confirmed |
| C-012 | Gmitra & Fabian 2017 | full_text (arXiv copy) | confirmed |

## Appendix C: Limits of this review

- The supplementary material (Table I, Figs. 1-11, Section XI, software, source data) was not available; seven claims are Cannot Evaluate, and others are limited by it.
- All outside sources were read as arXiv copies, in the passages relevant to the claims; published versions were not opened.
- The model rebuild uses v3, v4 and a matrix convention the paper does not give, and does not reproduce its band energies. Findings that use it are rated Medium confidence. It was extended in the verification phase, which changed B-04, B-06 and B-07.
- Resistance values read from colour maps are approximate.
- The novelty statement was checked by one web search only.
- No person has checked this review.
