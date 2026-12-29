# Review of "Anomalous metal and superconducting phases in rhombohedral graphene"

| | |
|---|---|
| Paper | arXiv:2607.28425v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports gate-tuned transport in eight-layer rhombohedral graphene on WSe2, with regions of zero resistance next to regions where the resistance stops falling at a finite value (the anomalous metal, AM). The main observations stand: both kinds of region exist, at zero field they form separate pockets with similar temperature, field and current thresholds, an in-plane field merges them, and the finite-resistance state shows the usual anomalous-metal phenomenology. Three conclusions go further than the data. The boundary between zero and finite resistance is a gradual ramp, not sharp. External radiation is argued against but not tested. The difference in critical fields does not show that the two states have different pairing. No finding was rated Critical.

**In plain language.** At very low temperatures some settings of this graphene device carry current with no resistance, and neighbouring settings keep a small leftover resistance. The measurements showing this are clear. The paper is on weaker ground when it says the change between the two is abrupt, and that stray outside noise cannot be the cause of the leftover resistance.

## 2. What the paper establishes

- Zero-resistance and finite-saturation regions both occur, seen on three probe pairs (A-02, A-03, F-02).
- Both show temperature, perpendicular-field and current thresholds (A-04), which persist and grow under a small in-plane field (A-06, B-01).
- The finite-resistance state matches anomalous-metal phenomenology, including a plateau over a factor of about eight in temperature at the Fig. 1 point (F-01, F-02).
- Two critical-current features, and at some points a fall of dV/dI to near zero under bias (C-01, C-02).
- No extended BKT regime in the AM (C-04); the AM effect is far larger than Aslamazov-Larkin corrections (F-03, recomputed).
- The silicon-gate sweep and several probe pairs are useful controls against contact artefacts (E-05), and the second device reproduces the footprint and much of the behaviour (E-07, E-08 in part).
- Plateaus starting near 110 mK, beside a lower-Tc point that reaches zero, argue well against a simple electron-temperature floor.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The boundary between zero and finite resistance is not shown to be sharp (B-02)

At Vt = 2.30 V the resistance drops from the normal value to a plateau near 9 Ω, then ramps to zero over about 0.07 ± 0.02 V of bottom gate, about as wide as the zero-resistance stretch itself. The superconductor-to-normal edge on the other side takes about 0.02 V (ED Fig. 1b; the same shape appears in Fig. 2c). In the second device there is no plateau: the resistance falls continuously from about 25 Ω to zero over about 0.11 V (ED Fig. 9c). The superconductor-to-normal edge is sharp; the zero-to-finite change is not. (The fall from the normal value to the plateau at Vt = 2.30 V, about 0.08 V, is not especially sharp either.) This also weakens the p. 3 argument that abruptness favours two distinct states over a crossover.

![Resistance against bottom gate voltage at several silicon gate voltages](figures/ed1b.png)

*Compare the gradual fall to zero between about -3.30 and -3.23 V with the step at -3.14 V. From Extended Data Fig. 1b of Okounkova et al., arXiv:2607.28425v1; cropped.*

Resolution: R(T) at closely spaced gate voltages across the ramp, with the saturation value and onset plotted against gate.

#### I-2: External radiation is not excluded (E-02, E-09)

The argument is that noise should affect two regions of similar Tc alike. Tc does not fix how easily phase coherence is disturbed. The authors could answer that the superconductor, with the far smaller field scale, is the one that reaches zero; but field, current and temperature thresholds show where the resistance drop disappears, not how strongly coherence is coupled. Tamir et al. [C-002, read as preprint] removed a metallic saturation by adding filters and found that different superconductors respond very differently to the same radiation. The paper describes one 10 kΩ / 1 nF low-pass stage (nominal cut-off near 16 kHz), shows no filtered-versus-unfiltered comparison, and shows no data for the stated independence from ac excitation (E-01). Contact artefacts, a common heating floor and probe-specific percolation are well constrained; radiation, weak-link networks and fine-scale inhomogeneity remain open. A related device reported by overlapping authors shows saturation with Fraunhofer oscillations read as a weak link [C-003].

Resolution: repeat paired SC and AM R(T) with added microwave filtering.

#### I-3: Different critical fields do not show different paired states (D-03)

Both field scales occur at one gate point (Fig. 4a-b): zero resistance is lost near 4 mT and a dissipative state survives to about 300 mT. In the anomalous-metal literature one superconducting condensate can behave this way when phase coherence is lost well below the mean-field critical field [C-001, read as preprint]. The paper also points to the in-plane field, which does not directly add vortices; but it breaks pairs, which weakens coupling and can likewise end coherence before pairing. The inference that the AM is unlikely to be a phase-disordered version of the adjacent superconductor therefore does not follow. It may still be true.

Resolution: a probe of the gap or superfluid stiffness on both sides, or proof that both fields are depairing fields.

## 4. Minor and cosmetic points

- The AM point used in Fig. 3e-g (Vb = -3.23 V) does not saturate: its resistance falls to about 25 Ω near 38 mK and rises to about 50 Ω at 14 mK (Fig. 2e pink, Fig. 3f). The text mentions an unexplained overshoot but not that the value is still rising at base temperature (C-05).

![Resistance against temperature at three bottom gate voltages](figures/fig2e.png)

*The pink trace turns upward on cooling instead of levelling off. From Fig. 2e of Okounkova et al., arXiv:2607.28425v1; cropped.*

- "Roughly four times" for the in-plane field is about three in Fig. 4d and in the Methods values (D-02).
- The perpendicular-field ratio ranges from about 5 to 75 across the figures, not simply "an order of magnitude" (D-01).
- The 300 nm SC "coherence length" comes from a zero-resistance field, not an upper critical field (D-04).
- The Pauli-limit inputs for the Fig. 1 pockets are not shown; ED Fig. 7 has no low-resistance state at the Fig. 1 AM point at 3.5 T, so 3.93 T appears to belong to another gate point (D-06).
- The cited review says anomalous metals occur ubiquitously in films much more conducting than e2/h, so "typically of order RQ" covers only part of the range (F-08).
- The saturation ratio falls to zero on the ramp; no comparison systems are named (F-04).
- "Standard BKT transition" rests on an exponent crossing 3; the Methods caveat is absent from the main text (C-03).
- Silicon-gate independence is shown for one line cut (A-07).
- Parent-metal assignment rests on one Landau fan (B-03); the anomalous-Hall null is not shown (B-04).
- Electron temperature from earlier devices is asserted without reference (A-01); ac-excitation data are not shown (E-01).
- The second device has no (n, D) axes (E-06), and not all current-response features repeat there (E-07).
- The percolation and SNS arguments are qualitative (E-03, E-04); the nested dome does not single out vortices (F-07).

## 6. References

References 45, 51, 6 and 20 support the use made of them; 8 and 52 support it in part (8 not for the normal-resistance statement; 52 in a different material). All were read as arXiv versions. References 21-23 were not opened.

## 7. Methods

- Thermometry and filtering: nominal temperature only at the sample; one RC low-pass stage and no dedicated microwave filtering described.
- Definitions: "zero" is a noise-limited bound of a few ohms; one field threshold is not used for all quoted fields.
- Replication: sound for the pockets' existence across probes and two devices; second device lacks (n, D) calibration and W/L is unstated.
- Derived quantities: arithmetic recomputes; no uncertainties; some inputs are not shown.
- BKT: adequate for the negative AM result only.
- Data: "source data are available" without a location.

## 8. What would settle the open questions

1. Filtered versus unfiltered R(T) at one SC and one AM point (I-2). This is the most decisive.
2. A dense gate series of R(T) across the ramp (I-1), which also tests whether points such as Vb = -3.23 V saturate.
3. Gap or stiffness measurements, or at least Hc2(T) on both sides (I-3).
4. Non-local transport at a two-step point; an (n, D) overlay of the two devices; a table of critical fields with gate point and criterion.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: zero-resistance and finite-saturation regions | established |
| A-03: isolated pockets at zero field | established |
| A-04: similar threshold phenomenology | established |
| B-01: in-plane field expands and merges them | established |
| B-02: sharp zero/finite boundary | established in part |
| E-09: strong constraints on extrinsic explanations | established in part |
| F-01: anomalous-metal phenomenology | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Electron temperature | 1 | Cannot Evaluate | Minor | High |
| A-02 | new phase-diagram result | 2 | Supported | none | High |
| A-03 | phase-diagram topology | 2 | Supported | none | High |
| A-04 | superconducting-like phenomenology in both states | 2 | Supported | none | Medium |
| A-05 | Hall resistance | 1 | Supported | none | Medium |
| A-06 | Small in-plane field | 1 | Supported | none | High |
| A-07 | Silicon-gate independence | 1 | Partially Supported | Minor | High |
| B-01 | field evolution of the phase diagram | 2 | Supported | none | Medium |
| B-02 | Sharpness of the SC-AM boundary | 2 | Partially Supported | Major | Medium |
| B-03 | Parent metals | 2 | Partially Supported | Minor | Medium |
| B-04 | Half-metal ground state | 2 | Cannot Evaluate | Minor | Medium |
| B-05 | Spin-triplet context | 2 | Supported | none | Medium |
| C-01 | Two critical currents | 2 | Supported | none | High |
| C-02 | dV/dI reduced to zero by bias | 2 | Supported | none | High |
| C-03 | BKT in the SC state | 2 | Partially Supported | Minor | Medium |
| C-04 | No BKT in the AM | 1 | Supported | none | High |
| C-05 | AM identification at Vb = -3.23 V | 2 | Partially Supported | Minor | High |
| D-01 | Perpendicular-field hierarchy | 2 | Partially Supported | Minor | Medium |
| D-02 | In-plane ratio | 2 | Partially Supported | Minor | High |
| D-03 | Are the paired states different? | 2 | Unsupported | Major | Medium |
| D-04 | Length scales | 1 | Partially Supported | Minor | High |
| D-05 | Clean limit | 1 | Supported | none | Medium |
| D-06 | Pauli-limit numbers | 2 | Unsupported | Minor | Medium |
| E-01 | ac excitation | 2 | Cannot Evaluate | Minor | High |
| E-02 | Noise argument | 2 | Unsupported | Major | Medium |
| E-03 | Percolation | 2 | Partially Supported | Minor | Medium |
| E-04 | SNS junctions | 2 | Partially Supported | Minor | Medium |
| E-05 | Contacts | 2 | Supported | none | Medium |
| E-06 | Same (n, D) region | 1 | Cannot Evaluate | Minor | High |
| E-07 | Second-device behaviour | 1 | Partially Supported | Minor | High |
| E-08 | Intrinsic boundaries | 2 | Partially Supported | Minor | Medium |
| E-09 | Constraints on extrinsic causes | 2 | Partially Supported | Major | Medium |
| F-01 | identification with the anomalous metal | 2 | Supported | none | Medium |
| F-02 | Temperature-independent range | 2 | Supported | none | High |
| F-03 | Size versus fluctuation corrections | 2 | Supported | none | High |
| F-04 | Saturation ratio | 2 | Partially Supported | Minor | Medium |
| F-05 | Highly conducting normal state | 2 | Supported | none | Medium |
| F-06 | Quantum fluctuations | 3 | Supported | none | Medium |
| F-07 | Vortex picture | 2 | Unsupported | Minor | Medium |
| F-08 | Normal resistance in other systems | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Kapitulnik, Kivelson, Spivak, Rev. Mod. Phys. 91, 011002 (2019) | full_text (preprint) | confirmed |
| C-002 | Tamir et al., Sci. Adv. 5, eaau3826 (2019) | full_text (preprint) | confirmed |
| C-003 | Kumar et al., arXiv:2511.16578 | full_text | confirmed |
| C-004 | Spivak, Oreto, Kivelson, Phys. Rev. B 77, 214523 (2008) | full_text (preprint) | confirmed |
| C-005 | Benyamini et al., Nat. Phys. 15, 947 (2019) | full_text (preprint) | confirmed |
| C-006 | Kumar et al., arXiv:2507.18598 | full_text | confirmed |
| C-007 | Halperin and Nelson, J. Low Temp. Phys. 36, 599 (1979) | metadata | unverified |

## Appendix C: Limits of this review

- Only the arXiv v1 PDF was used. No source data were available. Values from plots carry the reading uncertainties given.
- Gate-width and field readings are from rendered colour maps and line cuts, not numerical data.
- Published versions of C-001, C-002, C-004 and C-005 were not opened.
- C-007 was not opened; the BKT criteria in P-15 and C-03 are unverified judgement.
- References 21-23 and the background references were not opened.
