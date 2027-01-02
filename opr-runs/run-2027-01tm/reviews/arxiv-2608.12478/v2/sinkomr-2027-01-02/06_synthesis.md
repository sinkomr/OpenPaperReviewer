# Review of "Emergent trans-moiré orbitals and topology in rhombohedral graphene"

| | |
|---|---|
| Paper | arXiv:2608.12478v2 |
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

The paper reports STM/STS on rhombohedral hexalayer graphene aligned with hBN: at twist angles of 0.28–0.52° the surface far from the moiré interface shows a moiré-periodic shift of the flat band of several meV, with energy-dependent spatial patterns, and at 1.22–1.78° it does not. That observation is well supported, including by a same-tip null. The interpretation goes further than the data. The mechanism (interaction-driven charge redistribution) is not tested against a corrugation deformation potential, the model neglects an interlayer Coulomb decay that is not small (factor about 0.42 at 0.28°), the "topological" character comes only from a Hartree calculation that is trivial for one stacking at two of three fields shown, and the link to the quantum anomalous Hall effect rests on a shared twist-angle dependence with no STM device between 0.52° and 1.22°. No claim was judged Critical.

**In plain language.** The team imaged the top of a six-layer graphene stack sitting on a patterned substrate and found that electrons there still feel the pattern when the layers are nearly aligned. That result looks solid. Why it happens, and whether it explains the unusual electrical behaviour seen in other devices, remains a proposal.

## 2. What the paper establishes

- A moiré-periodic modulation of the flat band on the moiré-distant surface for θ ≤ 0.52°, on three devices, visible in raw spectra (C-01, C-09, D-01), with spatial patterns that change from cage-like to pancake-like with energy (D-03, D-04).
- Its absence, to within about 1.5 meV, at θ ≥ 1.22° on the devices and gate values measured (B-01, B-02).
- Well-executed controls: off-band maps without moiré contrast (D-05), the same microtip on D6 and D3 (D-06), and no charging peaks in gate maps (D-07).
- Uniform devices with visible lattice relaxation that upper layers follow (A-01, A-02, A-04, A-05).
- Background statements on the transport work (A-06, F-01, F-08), and a model result of weak modulation at 1.40° (E-06).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The mechanism is not established and the model omits a sizeable factor (E-01, E-02, E-03, E-12)

Methods (p. 28) neglects the decay of the Coulomb potential across the stack because 1.7 nm is "small". The scale is 1/G: exp(−G·d) is 0.42 at λ = 14.1 nm and 0.23 at 8.4 nm, and other theory papers keep it [C-003] [C-004] [C-005]. The amplitude match uses parameters partly set by the measured amplitude (SI 5, p. 64). No measurement separates Coulomb imprinting from a deformation potential due to the corrugation the topographs show, which a concurrent STM study on four and five layers favours [C-002]. The imaging therefore cannot decide which reference field a theory should use. Resolution: layer-resolved calculation with independently fixed parameters, and a quantitative deformation-potential estimate, both compared with the measured amplitude against θ.

#### I-2: Topology is a partial model result, not an observation (E-09, F-04, F-05)

In SI Fig. 4 the ξ = 1 stacking gives C = −1 at all three fields, while ξ = 0 gives C = 0 at −0.63 and −0.42 V/nm and C = −1 only at −0.84 V/nm. The calculation is Hartree only, assumes valley polarization and has a very small band separation; the text says a Fock term reverses the Chern sign (leaving |C| unchanged) but shows no result. ξ = 0 does reach |C| = 1 at −0.84 V/nm, inside the transport field range, but transport reports C = 1 in both stackings already near |D| ≈ 0.63–0.66 V/nm [C-001]. Nothing measured here probes topology. The transport study cited for the twist-angle threshold reports that its mean-field calculations give the opposite trend [C-001]. Resolution: a Chern-number and gap phase diagram over D, θ and ξ with layer-resolved Hartree–Fock, and ideally a measurement sensitive to topology in the imaged regime.

#### I-3: The twist-angle threshold and the transport link are loosely constrained (B-03, F-02, F-03)

STM has modulation at ≤ 0.52° and none at ≥ 1.22°, with no device between. Transport has a Chern insulator at 0.92° and none at 1.10° [C-001]. The two are compatible, but any STM boundary in a 0.7° window would "agree", and the devices differ in gating, field and temperature. Resolution: STM at 0.6–1.1°.

#### I-4: A hierarchy of distinct orbitals is not demonstrated (D-02)

The patterns are constant-energy cuts. A single broadened peak whose energy shifts by about 12 meV across the cell produces a cage below the band and its negative above it: for a 10 meV Lorentzian and shifts of ∓6 meV the site contrast is about 7:1 and inverts. The maps vary bias, not filling. Resolution: compare with cuts of one fitted shifting lineshape, and follow the local density of states with gate.

## 4. Minor and cosmetic points

- C-03: text gives up to 27.1 meV for D1; ED Fig. 9a tops out at 16.6 meV.
- E-04: the cited SET work reports about 60 mV, not 40–50 meV [C-008].
- A-03: the Methods lattice mismatch would put D1 near 0.40° rather than 0.28°.
- C-02: "hundreds of times stronger" has no stated estimate.
- C-04, C-05: fitted strengths vary more with gate and tip than the wording suggests.
- C-06: tips are said to give consistent results. All see the modulation, but on D3 one tip line gives 11.6 ± 0.7 meV and another 4.29 ± 0.43 meV at similar filling and field (ED Fig. 9c); Fig. 5b plots 4.8 meV. The spread should be carried into Fig. 5b.
- C-07, C-08: fit residuals exceed quoted errors; the 15.5 K gate voltage is given as 55 V and 0 V.
- D-08: the current-setpoint series changes tip height by under 1 Å.
- E-05, E-07, E-08, E-10, E-11: model statements stronger than what is shown; no Fock result appears.
- F-06, F-07: extrapolation to other layer numbers and platforms.
- Also: ED Fig. 5 panel says 4 pA and its caption 5 pA; SI Fig. 5 filling values differ from ED Fig. 9; some SI figure numbers cited in ED Table 1 and ED Fig. 9 are off by one; the arXiv listing abstract differs from the PDF.

## 6. References

References 11 and 56 support their use [C-009] [C-010]. Reference 30 supports the threshold but not the inference drawn from it, and reports a mean-field discrepancy the paper does not mention [C-001]. Reference 59 reports about 60 mV against the quoted 40–50 meV [C-008]. References 28 and 78 support the background and keep the interlayer Coulomb dependence the paper drops [C-004] [C-003]. Reference 60 does not isolate a negligible direct potential [C-007]. References 69 and 77 support their use [C-006] [C-005]. The concurrent study arXiv:2608.24684, added by this review, offers a competing origin [C-002].

## 7. Methods

Sound: same-tip null, off-band maps, raw line-cut shifts, replication on several devices on each side of the twist-angle contrast. Gaps: fit residuals and uncertainty budget; no device between 0.52° and 1.22°; a Hartree model without layer-dependent Coulomb decay and with parameters tied to the data; STM and transport compared in different regimes; data on request only and no code.

## 8. What would settle the open questions

1. Layer-resolved self-consistent (Hartree–Fock) calculations with fixed parameters, plus a deformation-potential estimate, against measured amplitude versus θ (I-1, I-2).
2. STM devices at 0.6–1.1° (I-3).
3. Repeat line cuts with two tips on one D3 line (C-06, Minor).
4. Maps compared with a shifting-peak model, and gate-resolved local density of states (I-4).
5. Deposited spectra, fit scripts and simulation code.

No Critical findings, so no minimal set is marked for them.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-03: Orbitals and modulation vanish beyond a threshold angle | established in part |
| C-01: 10-meV-scale flat-band renormalization at θ ≤ 0.52° | established |
| D-01: Moiré periodicity on the distant surface at all fillings measured | established |
| D-02: Hierarchy of distinct orbitals filled sequentially | established in part |
| E-01: Interaction-driven charge-redistribution mechanism | established in part |
| E-09: |C| = 1 miniband for both stackings | established in part |
| F-02: STM on/off agrees with QAH plateaus | established in part |
| F-04: Topology without translational symmetry breaking | established in part |
| F-05: Electrons forced into topological trans-moiré orbitals | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | uniform moiré superlattice | 1 | Supported | — | High |
| A-02 | strain range | 1 | Supported | — | High |
| A-03 | D1 twist angle | 1 | Partially Supported | Minor | Medium |
| A-04 | lattice relaxation | 1 | Supported | — | High |
| A-05 | upper layers conform | 1 | Supported | — | High |
| A-06 | transport QAH in D8 | 1 | Supported | — | High |
| B-01 | D6 homogeneous | 2 | Supported | — | High |
| B-02 | D4, D5, D7 homogeneous | 2 | Supported | — | Medium |
| B-03 | vanishing beyond a threshold | 2 | Partially Supported | Major | High |
| C-01 | large renormalization at small angle | 2 | Supported | — | High |
| C-02 | comparison with single-particle estimates | 2 | Unsupported | Minor | Medium |
| C-03 | range of D1 strengths | 1 | Contradicted | Minor | High |
| C-04 | gate robustness | 2 | Partially Supported | Minor | High |
| C-05 | D2 and D3 similar to D1 | 1 | Partially Supported | Minor | High |
| C-06 | consistency between tips | 1 | Partially Supported | Minor | Medium |
| C-07 | validity of fits | 1 | Partially Supported | Minor | High |
| C-08 | temperature robustness | 1 | Partially Supported | Minor | Medium |
| C-09 | persistence at large D | 2 | Supported | — | High |
| D-01 | periodicity at all fillings | 2 | Supported | — | High |
| D-02 | hierarchy filled sequentially | 3 | Partially Supported | Major | Medium |
| D-03 | hollow-cage shape | 2 | Supported | — | High |
| D-04 | robust across ν and D | 2 | Supported | — | Medium |
| D-05 | setpoint effects negligible | 1 | Supported | — | Medium |
| D-06 | same-tip control | 1 | Supported | — | High |
| D-07 | no charging peaks | 1 | Supported | — | Medium |
| D-08 | charging excluded | 2 | Partially Supported | Minor | Medium |
| E-01 | interaction-driven mechanism | 3 | Partially Supported | Major | Medium |
| E-02 | neglect of Coulomb decay | 1 | Contradicted | Major | High |
| E-03 | theory reproduces experiment | 2 | Partially Supported | Major | High |
| E-04 | size of hBN potential | 1 | Contradicted | Minor | High |
| E-05 | direct potential negligible | 1 | Partially Supported | Minor | Medium |
| E-06 | weak modulation at 1.40° | 1 | Supported | — | Medium |
| E-07 | nesting explanation of θ dependence | 2 | Partially Supported | Minor | Medium |
| E-08 | relaxation required | 2 | Partially Supported | Minor | Medium |
| E-09 | Chern miniband in both stackings | 3 | Partially Supported | Major | Medium |
| E-10 | large-D amplitude in theory | 2 | Partially Supported | Minor | Medium |
| E-11 | effect of Fock term | 2 | Cannot Evaluate | Minor | High |
| E-12 | evidence on reference field | 3 | Unsupported | Major | Medium |
| F-01 | FQAHE background | 1 | Supported | — | Medium |
| F-02 | coincidence of thresholds | 2 | Partially Supported | Major | High |
| F-03 | intimate linkage | 3 | Partially Supported | Major | Medium |
| F-04 | topology without symmetry breaking | 3 | Partially Supported | Major | Medium |
| F-05 | forced into topological orbitals | 3 | Partially Supported | Major | Medium |
| F-06 | other layer numbers | 2 | Partially Supported | Minor | Medium |
| F-07 | synthetic platforms | 3 | Unsupported | Minor | High |
| F-08 | open origin | 1 | Supported | — | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Huo et al., arXiv:2510.15309 (ref. 30) | full_text | confirmed |
| C-002 | Pan et al., arXiv:2608.24684 (review-added) | full_text | confirmed |
| C-003 | Regnault et al., arXiv:2608.12452 (ref. 78) | full_text | confirmed |
| C-004 | Kwan et al., PRB 112, 075109 (ref. 28) | full_text | confirmed |
| C-005 | Qiao et al., arXiv:2606.20377 (ref. 77) | full_text | confirmed |
| C-006 | Seewald et al., arXiv:2510.09548 (ref. 69) | full_text | confirmed |
| C-007 | Zhang et al., Nat. Mater. (ref. 60) | full_text | confirmed |
| C-008 | Klein et al., Nature (ref. 59) | full_text | confirmed |
| C-009 | Xie et al., Nat. Mater. 24, 1042 (ref. 11) | full_text | confirmed |
| C-010 | Herzog-Arbeitman et al., PRB 109, 205122 (ref. 56) | full_text | confirmed |

## Appendix C: Limits of this review

- Supplementary Movies 1 and 2 were not available; raw data and code were not obtainable.
- References 11, 28, 56 and 60 were read as arXiv preprints; published versions were not opened. "All" in the citation line means every outside source the review relies on was opened, some only in that preprint version. E-02 rests partly on preprints (refs. 28, 77, 78) and on elementary electrostatics that can be recomputed.
- arXiv:2608.24684 was read in its main parts only.
- Background references were record-checked where they had identifiers but not read; reference 64 is "In preparation".
- Values read from plots come from 300 dpi renders of the PDF.
- The recomputations (twist angle, decay factor, tip height, lineshape contrast) are simple estimates by this review, not a rerun of the paper's models. The tip discrepancy on D3 may reflect a difference in sample area.
