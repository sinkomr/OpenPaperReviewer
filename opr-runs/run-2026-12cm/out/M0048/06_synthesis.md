# Review of "Competing Double-Q Orders in a Frustrated Tetragonal Antiferromagnet EuGa2Al2"

| | |
|---|---|
| Paper | arXiv:2612.37230v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports small-angle neutron scattering (SANS), including polarized SANS, on EuGa2Al2 and proposes four magnetic structures, three of them double-Q, supported by a minimal spin model. The scattering observations largely stand: two orthogonal wavevectors with unequal intensity at low temperature and field that become equal on entering AFM1; no Q1+Q2 reflection or change of symmetry; and a clear out-of-plane moment component in the intermediate AFM2 phase. The structure assignments go further than these data. No measurement separates a coherent double-Q state from single-Q domains, and no measurement determines the structure of the field-induced A phase; the cycloid-fan state comes from the model. The most important reason is that the multi-Q character rests on theory, while the abstract and introduction say it was identified.

**In plain language.** Neutrons show that tiny magnetic waves run in two directions in this crystal. That can mean the two waves overlap everywhere, or that different patches of the crystal each carry one wave. The measurements cannot tell these apart, and a computer model is used to choose. The measurements do show that in one temperature range some magnets tip out of the crystal plane.

## 2. What the paper establishes

- Two orthogonal incommensurate modulations with |Q| near 0.28 to 0.29 Å^-1 (B-01, B-02).
- Unequal Q1 and Q2 intensities in AFM3 and AFM2 that become equal at the AFM1 boundary in temperature and field scans (B-04); no change of pattern symmetry (B-05) and no total-intensity anomaly inside the A phase (B-06).
- No Q1+Q2 reflection in any scan (B-08), hence no positive scattering evidence for a skyrmion lattice (E-08, E-09). This is worded with suitable care in the conclusion.
- A large non-spin-flip signal between about 11 and 15 K: the modulation along b has a c-axis component in at least part of the sample (C-02). Spin-flip dominance elsewhere agrees with in-plane order (C-04, C-05, C-06), and AFM3 as an ab cycloid agrees with earlier x-ray and powder neutron work (E-01).
- AFM2 is consistent with a chiral stripe, given both domain orientations (E-02); the single-Q to double-Q reading is stated as a consistency (E-07).
- Within the model: the instability at saturation, four magnon branches and the phason softening field of Eq. 2, which I checked numerically or by re-derivation (D-01, D-03, D-04, D-05, F-02), and a cycloid-fan phase in relaxation simulations with random-start tests (D-06).
- Imported facts and the moment size check out (A-03, A-04, E-10).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Double-Q order is not separated from single-Q domains (E-03, E-04, E-05)

SANS shows two wavevectors in every ordered phase. The paper states that equal intensities "alone cannot distinguish" a double-Q state from equally populated domains (p. 3) and relies on theory. No Q1+Q2 reflection is seen, the test that Refs. [10] and [16] use to establish multi-Q order [C-001, C-002]. Its absence does not refute a vortex lattice, whose predicted harmonic is tiny (Fig. 4b), but it leaves nothing that supports coherence. Ref. [24] assigns a single-wavevector spin-density wave to AFM1 and reads AFM2 as coexisting phases [C-005]; the paper does not mention the second point. Polarization analysis was done on Q2 only. The introduction does add "we argue" and "should be" (p. 3), but the abstract's "are identified", the summary's "are identified" and the introduction's "unambiguously identified" drop that caution and should read as proposals. Domain training by uniaxial strain or in-plane field, or a phase-sensitive probe, would resolve this.

#### I-2: No measurement determines the A-phase structure (E-06)

At 2 K, Q1 and Q2 change smoothly through the lower boundary of the A phase (about 1.1 T; at most a small step in Q2 near 1.2 T) and merge only at its upper boundary (Fig. 2b). The Q(H) maximum follows that upper boundary and also appears at 9.5 K, above the A phase (B-07). Polarized SANS at 1.5 T shows in-plane scattering only, which many structures give. Fig. 3b does change at the upper boundary: at 1.5 T the spin-flip intensity nearly triples between 4 and 6 K, where the sample leaves the A phase (Fig. 1a). This marks the boundary but does not fix the structure, since the non-spin-flip signal is zero on both sides. The cycloid-fan state is therefore a candidate from the model. Fig. 3b is not discussed and should be. Polarized SANS of both wavevectors across 0.8 to 1.9 T with a stated field history would help.

#### I-3: The phason mechanism is a model result (F-01)

Phason softening follows from the model under an exchange condition that is assumed, not measured (2J(Q1±Q2) > J(Q) + J(2Q)); no excitation spectrum of the material is measured. The summary says the spectrum is calculated and the instability arises "Under appropriate conditions" (p. 7), but the abstract states it of the material's states without either qualification. The model's cycloid-fan window also lies at 0.79 to 0.87 of the saturation field, the measured A phase at about 0.39 to 0.58 (my reading of Fig. 1a; calculation). The abstract should say "in a model", and a fitted parameter set or an inelastic measurement would test it.

## 4. Minor and cosmetic points

- C-01: the text says the non-spin-flip intensity in AFM3 vanishes; Fig. 3a shows about 0.2 units (about 8% of the total) at 2.5 to 9 K, against zero above 19 K. Please give the flipping ratio and the residual.

![Fig. 3a of the paper: non-spin-flip intensity stays near 0.2 at low temperature](figures/fig3a_nsf.png)

*Blue points at 2 to 9 K sit above zero; compare with the points above 19 K. From Fig. 3a of Ukleev et al., arXiv:2612.37230v1; cropped.*

- C-03: the non-spin-flip signal tails to about 8% at 16 K and vanishes near 19 K, not at 15 K.
- B-03: Q does not simply decrease with temperature; Fig. 2d gives 0.289 Å^-1 at 9.5 K against 0.283 at 2 K, and no 19 K data are shown.
- B-02 (note): peak radii read from Fig. 1d are 0.29 to 0.30 Å^-1, about 4% above the quoted value; please check the axis calibration. The 45° mounting is not stated.
- B-07: say which boundary the Q(H) maximum follows.
- B-09: give an upper limit for Q1+Q2 with its rocking coverage.
- A-02: the "one order of magnitude" harmonic is not a general constant.
- A-01: report that Ref. [24] reads AFM2 as coexistence.
- D-02: with E and F included, J0 and JQ imply a saturation field of 3.8 T, not 3 T; the Fig. 1b field axis could not be reproduced from the stated formulas.
- D-08: Model (1) "faithfully describes" the order of the observed phases, not their positions (window figures in I-3); parameters were chosen and differ between the two theory parts.
- D-07: harmonics are 1.5 to 2 orders below the principal peaks at cycloid-fan onset.
- F-03: "explaining" the phase diagram is qualitative.
- F-04: the spintronic outlook is too vague to test.

## 6. References

Takagi et al., Moya et al., Littlehales et al. (abstract only), Neubauer et al. and Utesov and Budylev support their use. Vibhakar et al. support it in part (AFM2 coexistence omitted). Khanh et al. and Hayami and Motome support the harmonic benchmark only in part. Zhang et al. supports the Hall anomaly; A-type order was not found in the parts read. Refs. [41] to [46] and other background references were not opened.

## 7. Methods

Dense SANS field scans, a detector panel placed for the harmonic, a correct polarization geometry and random-start checks of the simulation are strengths. Gaps: no domain or coherence test; integration and rocking details and the history of the polarized runs; polarization flipping ratio; analysis of Q1; independent model parameters; data only on request and no code.

## 8. What would settle the open questions

1. Domain training (strain or in-plane field) in AFM1, AFM2 and the A phase. (Smallest set for I-1.)
2. Polarized SANS of Q1 and Q2 across the A-phase field window with stated history. (I-2.)
3. Inelastic measurement or a fitted parameter set. (I-3.)
4. Flipping ratio, rocking curves, harmonic upper limit, Q calibration.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| E-02: AFM2 consistent with a chiral stripe | established (as consistency) |
| E-03: structures of all four phases identified | established in part |
| E-04: several double-Q states identified | established in part |
| E-05: AFM1 is a vortex lattice | established in part |
| E-06: A phase is a cycloid-fan state | established in part (a model candidate only) |
| E-08: no evidence for a skyrmion lattice | established |
| F-01: phason instability drives the transition | established in part (in the model) |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | REXS zero-field sequence | 1 | Partially Supported | Minor | High |
| A-02 | Harmonic benchmark for skyrmion lattices | 1 | Partially Supported | Minor | Medium |
| A-03 | Zero-field transition temperatures | 1 | Supported | — | High |
| A-04 | XMCD moment | 1 | Supported | — | Medium |
| B-01 | Satellites along the axes | 1 | Supported | — | High |
| B-02 | Propagation vector and period | 1 | Supported | — | Medium |
| B-03 | Temperature dependence of Q | 1 | Partially Supported | Minor | High |
| B-04 | Intensity imbalance and its loss | 1 | Supported | — | High |
| B-05 | Rotational symmetry unchanged | 1 | Supported | — | Medium |
| B-06 | No total-intensity anomaly in the A phase | 1 | Supported | — | High |
| B-07 | Q(H) maximum tied to the A phase | 1 | Partially Supported | Minor | High |
| B-08 | No Q1+Q2 reflection | 1 | Supported | — | High |
| B-09 | Harmonic limit of 1% | 2 | Partially Supported | Minor | Medium |
| C-01 | NSF vanishes in AFM3 | 1 | Contradicted | Minor | High |
| C-02 | Out-of-plane component in AFM2 | 2 | Supported | — | High |
| C-03 | NSF disappears above 15 K | 1 | Partially Supported | Minor | High |
| C-04 | AFM1 predominantly in plane | 1 | Supported | — | High |
| C-05 | PolSANS channel geometry | 1 | Supported | — | High |
| C-06 | Consistency with REXS | 1 | Supported | — | High |
| D-01 | Condition for a chiral stripe window | 1 | Supported | — | Medium |
| D-02 | Mean-field exchange parameters | 1 | Partially Supported | Minor | Medium |
| D-03 | Vortex-lattice instability at saturation | 1 | Supported | — | High |
| D-04 | Four low-energy magnon branches | 1 | Supported | — | High |
| D-05 | Phason softening field | 2 | Supported | — | High |
| D-06 | Numerical CF phase | 2 | Supported | — | Medium |
| D-07 | Weak harmonics in CF | 1 | Partially Supported | Minor | High |
| D-08 | Model describes the observed sequences | 2 | Partially Supported | Minor | High |
| E-01 | AFM3 single-Q cycloid | 1 | Supported | — | Medium |
| E-02 | AFM2 consistent with chiral stripe | 2 | Supported | — | Medium |
| E-03 | Structures of all four phases identified | 2 | Partially Supported | Major | High |
| E-04 | Several double-Q states identified | 2 | Partially Supported | Major | High |
| E-05 | AFM1 is a vortex lattice | 2 | Partially Supported | Major | Medium |
| E-06 | A phase is a cycloid-fan state | 2 | Partially Supported | Major | High |
| E-07 | Single-Q to double-Q through AFM2 | 2 | Supported | — | Medium |
| E-08 | No evidence for a skyrmion lattice | 2 | Supported | — | High |
| E-09 | Harmonic limit argues against skyrmion lattice | 2 | Supported | — | Medium |
| E-10 | Non-skyrmion origins of the Hall signal | 1 | Supported | — | Medium |
| F-01 | Phason instability drives the transition | 2 | Partially Supported | Major | High |
| F-02 | Competition governs stability | 1 | Supported | — | Medium |
| F-03 | Predictive framework | 2 | Partially Supported | Minor | Medium |
| F-04 | Spintronic route | 1 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | R. Takagi et al., Square and rhombic lattices of magnetic skyrmions in a centrosymmetric binary compound, Nature Communications 13, 1472 (2022) | full_text | confirmed |
| C-002 | N. D. Khanh et al., Nanometric square skyrmion lattice in a centrosymmetric tetragonal magnet, Nature Nanotechnology 15, 444 (2020) | full_text | confirmed |
| C-003 | S. Hayami and Y. Motome, Square skyrmion crystal in centrosymmetric itinerant magnets, Physical Review B 103, 024439 (2021) | full_text | confirmed |
| C-004 | J. M. Moya et al., Incommensurate magnetic orders and topological Hall effect in the square-net centrosymmetric EuGa2Al2 system, Physical Review Materials 6, 074201 (2022) | full_text | confirmed |
| C-005 | A. M. Vibhakar et al., Competing charge and magnetic order in the candidate centrosymmetric skyrmion host EuGa2Al2, Physical Review B 108, L100404 (2023) | full_text | confirmed |
| C-006 | M. Littlehales et al., Spin density waves and ground state helices in EuGa2.4Al1.6, Physical Review Research 6, L032015 (2024) | abstract | confirmed |
| C-007 | K. J. Neubauer et al., Correlation between complex spin textures and the magnetocaloric and Hall effects in Eu(Ga1-xAlx)4 (x = 0.9, 1), Physical Review B 111, 165136 (2025) | full_text | confirmed |
| C-008 | H. Zhang et al., Giant magnetoresistance and topological Hall effect in the EuGa4 antiferromagnet, Journal of Physics: Condensed Matter 34, 034005 (2022) | abstract | confirmed |
| C-009 | O. I. Utesov and D. P. Budylev, Thermodynamic theory of square skyrmion lattice in tetragonal frustrated antiferromagnets, Physical Review B 112, 224432 (2025) | full_text | confirmed |

## Appendix C: Limits of this review

- References were read mostly as arXiv versions; the supplements of Refs. [16] and [24] were not read. Ref. [16] was read through a fetch tool. Ref. [25] was read as abstract only, and Ref. [47] as abstract and keyword search.
- Background references were not opened or record-checked.
- Raw data are not available; values were read from figures with the stated uncertainties.
- The simulations were not rerun.
