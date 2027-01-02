# Review of "Boundary-Bulk Interplay in Nonlinear Topological Transport"

| | |
|---|---|
| Paper | arXiv:2512.07017v1 (later published as doi:10.1038/s41467-026-75369-y) |
| Notices on the paper | none found on the arXiv listing or the published article's Crossref record (2027-01-02) |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports second-harmonic longitudinal and Hall voltages in a magnetic topological insulator trilayer tuned near its quantum anomalous Hall (QAH) and axion insulator states, and argues that boundary modes, helped by bulk carriers, are the dominant source. The observations are largely borne out: the signals are largest slightly away from the quantized states, vanish near Tc, and show a clear left/right pattern, and the symmetry relation the paper derives is correct. The attribution to boundary transport is not established. The lead-voltage relation offered as the diagnostic also holds for Joule-heating thermoelectric voltages and for any other source with the device's two-fold symmetry, and no thermal test is reported.

**In plain language.** The authors passed an alternating current through a thin magnetic film and measured a small voltage at twice the frequency. They conclude this voltage comes mainly from currents at the film's edges. The measurements show the voltage and its patterns, but the patterns would look the same if, for example, uneven warming by the current produced it. The experiment therefore does not yet say where the signal comes from.

## 2. What the paper establishes

- Zero-field QAH quantization and the gate plateau (A-01, A-03).
- A second-harmonic response largest slightly away from the quantized states, small at charge neutrality, reversing sign in the axion state, disappearing near Tc, with a near-zero C = ±1 plateau (B-02, B-04, B-06, B-08, B-09).
- Reproduction of the sign pattern in a second device (B-10).
- The C2z relation V_L = −V_R = −V_yx for an exactly symmetric device, and a simulation that shows the reported reversals (E-01, E-04).
- Done well, as shown: gate sweeps over a wide range, ground-swap, frequency, current and temperature checks (at 1.7 K), a gauge-invariant second-order formalism, and an open data deposit that allowed plotted values to be checked.

## 3. Main problems

### 3.1 Critical

#### I-1: The attribution to boundary transport is not demonstrated (D-02, F-02, E-03, D-01)

The abstract infers boundary-mode dominance from dependence on electrode, magnetization and carrier type. None of these separates boundary from other sources. By the paper's own analysis (p. 11), any second-order source respecting C2z gives V_L = −V_R = −V_yx. Joule heating is quadratic in current and C2z-symmetric, so the anomalous Nernst voltage it drives obeys the same relation, reverses with magnetization, can reverse with carrier type, and vanishes above Tc. **Derivation:** T(−r) = T(r), so ∇T(−r) = −∇T(r); with E ∝ m ẑ×∇T and uniform m, E(−r) = −E(r), hence V(r) = V(−r). Joule power follows ρxx, so such a source would also be small in the QAH plateau and large near the axion state. Whether it is large enough here is unknown (no thermopower data); it is an untested alternative, not a shown cause. The established chiral-edge-plus-surface mechanism in QAH insulators [C-002] makes an edge contribution plausible. Resolution: a geometry or control that predicts different results for the two (section 8).

### 3.2 Major

#### I-2: The excitation current strongly perturbs the state measured (C-01)

The text says 2 μA was chosen to "minimize heating effects and other higher-order contributions" (p. 6). The published supplement [C-010] shows, for the same sample, gate voltage and temperature, ρxx near 35-40 h/e² at 1 nA against about 4.4 h/e² at 2 μA (Fig. 1b, ED Fig. 1c). The change may be heating or field-driven breakdown; either way the response at 2 μA is far from linear, and the 25 mK and axion-insulator labels for the second-harmonic data need support (A-02 is the related Minor point).

#### I-3: Field processing leaves the parity of the signal partly untested (B-03; C-03 is Minor)

The deposit [C-012] holds only exactly antisymmetrized second-harmonic sweeps, so reversal with magnetization is partly built in, and field-even contributions are unseen. The large field-odd part does show a dependence on magnetic order; the size of the removed even part is unknown. Separately (C-03, Minor), the ground swap (1.7 K, 5 μA, −5 V) keeps all signs and changes V_L and V_yx peaks by about 15 %, which argues against gate oscillation as the main source there; it was not repeated at 25 mK or other gates, and the voltage-contact grounding test of [C-007] was not done.

#### I-4: The symmetric/antisymmetric split does not separate bulk from boundary (D-03, D-04)

Under the paper's own C2z argument S = (R+L)/2 must vanish; a nonzero S shows asymmetry, which also feeds A. |A| > |S| is therefore not evidence of boundary dominance, and in the C = 1 state |S| exceeds |A| at n-doping (about 2 against 0.4 μV).

#### I-5: Mechanism statements exceed the tests made (D-06, D-07, D-08, F-01, E-05)

Vanishing at neutrality and growth with doping are also expected from ordinary particle-hole-odd effects. In the QAH state the data are consistent with edge-plus-dissipative-carrier nonreciprocity [C-002, C-005]; for the axion state, and for topological materials generally, the interplay is not established. In-band boundary states and hinge currents are not isolated by any measurement or calculation shown.

#### I-6: Magnetic-order readout not demonstrated (F-04)

No unprocessed single-state voltage is shown, so a reader cannot tell whether a state can be identified from one measurement.

#### I-7: The γ comparison does not hold as stated (F-05)

The printed formula γ = √2 V_A/(R0·i²) has units m⁴/A for a volume current density. With √2 V_A/(R0·I·j), t = 10 nm, W = 0.5 mm, the value 1.22e-9 m²/A is reproduced for R0 = 146 kΩ (inferred; not stated). It exceeds the MnBi2Te4 preprint value (7e-11) [C-001], but WTe2 is quoted in different units [C-008] and a cited quantum-Hall work reports up to 2.26e5 A⁻¹, and gives about 1e3 A⁻¹ as typical of QAH-mediated nonreciprocity [C-005], against about 245 A⁻¹ here (per-current units depend on geometry).

## 4. Minor and cosmetic points

- A-02: axion-state σxx ≈ 0.22 e²/h holds at 2 μA only.
- B-01: in the n-doped C = 1 state left and right signals have the same sign.
- B-05: scaling and frequency tests are at 1.7 K, not at the 25 mK of the main data.
- C-03: the gate-oscillation control covers one setting (1.7 K, −5 V).
- B-07: field-sweep and gate-sweep values of A differ (−11.9 against −2.6 μV at −15 V).
- C-02: the domain argument does not exclude "scattering".
- D-05: the quantum-metric analogy rests on sign reversal alone.
- D-09: the spike's domain-scattering cause is untested.
- E-02: R and V_yx agree only approximately (factors of 1.5 or more in places).
- F-03: refs. 33, 34 and 43 already address boundary-mode nonreciprocity.
- F-06: no rectification figure of merit.
- Cosmetic, no claim: Methods M± definition; Fig. 4 top/bottom colour labels; Mb differs between a figure caption (S21) and the text of the published supplement.

## 6. References

Refs. 33, 34 and 40 support their use (33 read as abstract only). Ref. 28 supports the γ value compared but only partly the quantum-metric analogy. Ref. 43 supports the analogies but not "much larger than prior works". Refs. 46 and 47 name the gate artefact; the control performed does not cover their tests. Ref. 48 quotes a different quantity, so no like-with-like value was obtained. Of 66 references, 63 records match, two lack identifiers, one is a Zenodo DOI outside Crossref; ref. 26 has a correction notice that no claim depends on.

## 7. Methods

Sound: QAH characterization, symmetry derivation, self-consistent simulation, open deposit. Gaps: excitation current far from linear response; no thermoelectric control; parity processing not specified and raw data absent; artefact test at one operating point; no uncertainties; γ formula and R0; simulation parameters and scale.

## 8. What would settle the open questions

The first three form the smallest set that addresses the Critical issue.

1. Current and temperature dependence of ρxx and all 2ω voltages at 25 mK, down to the linear regime, with an electron thermometer reading and lock-in phase.
2. A heater-driven thermoelectric (Nernst) measurement on the same device, or geometry that separates thermal, bulk and edge sources (Corbino, non-local, width series).
3. Raw, unsymmetrized 2ω sweeps with the field-even part shown.
4. Ground-swap and voltage-contact-grounding tests at 25 mK across the gate range.
5. Boundary-removed simulation to size the hinge share.
6. R0, geometry, uncertainties and a like-with-like γ table.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-02: Maximum slightly away from quantized states | established |
| B-03: Dependence on electrode, magnetic order, carrier | established in part |
| D-02: Boundary modes dominant contributor | not established |
| D-08: Interplay governs nonlinear transport | established in part |
| E-01: C2z relation between lead voltages | established |
| E-03: Relation distinguishes boundary from bulk | not established |
| F-01: Interplay demonstrated | established in part |
| F-02: Boundary modes key origin of giant response | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Zero-field QAH quantization | 1 | Supported |  | High |
| A-02 | Two axion insulator states | 2 | Partially Supported | Minor | High |
| A-03 | Gate plateau and dip | 1 | Supported |  | High |
| B-01 | Opposite signs at left and right, carrier dependence | 2 | Partially Supported | Minor | High |
| B-02 | Maximum slightly away from quantized states | 2 | Supported |  | Medium |
| B-03 | Dependence on electrode, magnetic order, carrier | 2 | Partially Supported | Major | Medium |
| B-04 | Near-zero plateau in C = ±1 regime | 2 | Supported |  | Medium |
| B-05 | Quadratic and frequency independent | 2 | Partially Supported | Minor | High |
| B-06 | Vanishing near Tc | 1 | Supported |  | High |
| B-07 | Gate-dependent values | 2 | Partially Supported | Minor | High |
| B-08 | Vanishing at charge neutrality | 2 | Supported |  | Medium |
| B-09 | Sign reversal in Axion-II near Vg0 | 2 | Supported |  | High |
| B-10 | Reproducibility across samples | 2 | Supported |  | Medium |
| C-01 | Heating minimized at 2 μA | 2 | Contradicted | Major | Medium |
| C-02 | Random domains excluded | 2 | Unsupported | Minor | Medium |
| C-03 | Gate oscillation excluded | 3 | Partially Supported | Minor | Medium |
| D-01 | Electrode dependence suggests boundary dominance | 3 | Unsupported | Major | Medium |
| D-02 | Boundary modes dominant contributor | 3 | Unsupported | Critical | Medium |
| D-03 | A is boundary, S is electrode-independent | 3 | Unsupported | Major | High |
| D-04 | A dominates S | 3 | Unsupported | Major | High |
| D-05 | S sign consistent with quantum-metric bulk | 2 | Unsupported | Minor | Medium |
| D-06 | Bulk assistance required | 3 | Unsupported | Major | Medium |
| D-07 | In-band boundary states | 3 | Unsupported | Major | Medium |
| D-08 | Interplay governs nonlinear transport | 3 | Partially Supported | Major | Medium |
| D-09 | Spike from domain scattering | 1 | Unsupported | Minor | Medium |
| E-01 | C2z relation between lead voltages | 2 | Supported |  | High |
| E-02 | Data follow the approximate symmetry | 2 | Partially Supported | Minor | High |
| E-03 | Relation distinguishes boundary from bulk | 3 | Unsupported | Critical | High |
| E-04 | Simulation agreement | 2 | Supported |  | Medium |
| E-05 | Hinge current substantial | 3 | Unsupported | Major | Medium |
| F-01 | Interplay demonstrated | 3 | Partially Supported | Major | Medium |
| F-02 | Boundary modes key origin of giant response | 3 | Unsupported | Critical | Medium |
| F-03 | Role of boundary modes largely unexplored | 2 | Partially Supported | Minor | High |
| F-04 | Electrical readout of Néel order | 3 | Unsupported | Major | Medium |
| F-05 | γ much larger than prior works | 3 | Partially Supported | Major | Medium |
| F-06 | Rectifier applications | 1 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Wang et al., Quantum-metric-induced nonlinear transport in a topological antiferromagnet, Nature 621, 487 (2023) | full_text | confirmed |
| C-002 | Yasuda et al., Large non-reciprocal charge transport mediated by quantum anomalous Hall edge states, Nat. Nanotechnol. 15, 831 (2020) | abstract | confirmed |
| C-003 | Zhang et al., Controlled large non-reciprocal charge transport in an intrinsic magnetic topological insulator MnBi2Te4, Nat. Commun. 13, 6191 (2022) | full_text | confirmed |
| C-004 | Christen and Büttiker, Gauge-invariant nonlinear electric transport in mesoscopic conductors, Europhys. Lett. 35, 523 (1996) | full_text | confirmed |
| C-005 | Li et al., Observation of giant non-reciprocal charge transport from quantum Hall states in a topological insulator, Nat. Mater. 23, 1208 (2024) | full_text | confirmed |
| C-006 | Iwakiri et al., Nonlinear response of a two-dimensional electron gas in the quantum Hall regime, Phys. Rev. Res. 5, L032046 (2023) | full_text | confirmed |
| C-007 | Xu et al., Second harmonic generation induced by gate voltage oscillation in few layer MnBi2Te4, npj Quantum Mater. 9, 79 (2024) | full_text | corrected |
| C-008 | He et al., Nonlinear magnetotransport shaped by Fermi surface topology and convexity, Nat. Commun. 10, 1290 (2019) | full_text | confirmed |
| C-009 | Tokura and Nagaosa, Nonreciprocal responses from non-centrosymmetric quantum materials, Nat. Commun. 9, 3740 (2018) | full_text | confirmed |
| C-010 | Zhuo et al., Supplementary Information for Boundary-bulk interplay in nonlinear topological transport, Nat. Commun. (2026) | full_text | confirmed |
| C-011 | Zhuo et al., Boundary-bulk interplay in nonlinear topological transport, Nat. Commun. (2026), published article | full_text | confirmed |
| C-012 | Zhuo, Data for 'Boundary-Bulk Interplay in Nonlinear Topological Transport', Zenodo (2025) | full_text | confirmed |
| C-013 | Publisher Correction: Giant Berry curvature dipole density in a ferroelectric Weyl semimetal, npj Quantum Mater. (2022), notice on ref. 26 | metadata | unverified |

## Appendix C: Limits of this review

- Refs. 28, 34, 40, 43, 46, 47 and 48 were read as preprints only; ref. 33 as abstract only.
- The supplement read is the published version's; arXiv v1 has none.
- The journal's peer-review file was deliberately not opened, to keep this review independent.
- The deposited code archive was not downloaded and the simulation was not re-run.
- Values read from figures carry the reading uncertainty of the axes; deposited data were read with a parser written for this review.
- No estimate of the thermoelectric voltage size was possible.
- The ref. 26 correction notice was not opened; benchmarks listed inside the skill's checklist cards were not re-verified.
