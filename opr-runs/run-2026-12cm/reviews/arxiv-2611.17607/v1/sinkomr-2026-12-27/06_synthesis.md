# Review of "Selective coupling and spectral evolution of topological domain-wall states under local perturbations"

| | |
|---|---|
| Paper | arXiv:2611.17607v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-27 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper puts a local potential on the domain wall (DW) of an SSH chain, follows the spectrum and conductance, and measures node impedances of a 27-node RLC circuit. The calculated spectra and most of the circuit data hold up: this review's independent diagonalisation and circuit simulation reproduce them. The interpretation does not hold as written. Which states respond at the DW is fixed by the mirror symmetry of the chain, not by topology, and a detached localised state appears under the same potential on an interior site of a chain with no DW. So the data show a symmetry selection rule and an impurity bound state, not a demonstrated topology-specific "bulk-topological coupling". One DW-node trace also departs from the model, and several printed statements conflict with the paper's own equations.

**In plain language.** The authors built a chain of electrical resonators and changed one capacitor in the middle. The circuit responds much as their mathematics says it should. The explanation offered, that a special "topological" state is what drives the effect, is not shown: ordinary symmetry and an ordinary local defect do the same thing.

## 2. What the paper establishes

- The calculated spectrum of the gated chain: three gap states for one DW, states with a node on the DW that do not move, no crossings, and a top state that becomes DW-localised (A-01, A-02, A-03, A-05, A-09, A-10).
- In the large-potential limit the added trace ends up in the outermost state (A-04), and the DW-localised character passes from a gap state to a state split off beyond the band (A-11).
- Conductance ridges lie on spectral branches, and long chains show none in the gap (B-01, B-02).
- The circuit maps onto the chain through C3 with E = 1/(omega^2 L) (C-02, C-06).
- The circuit shows gap resonances at end and DW nodes but not at the bulk node, separate end and DW peaks at C3 = 10 nF, bulk-node peaks 4 to 9% from the model, and one DW peak near 5 kHz at C3 = 1 µF (D-01, D-02, D-03, D-07).
- At C3 = 10 nF the DW node picks out the mirror-even modes (D-05). Measuring three well-chosen nodes, one of them a null for gap states, is a good design.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The selection seen is mirror parity, not evidence of topological coupling (A-06, D-06)

In a chain symmetric about the DW, states odd about it have zero amplitude there. A potential on that site cannot move them and an impedance probe there cannot excite them, whatever the topology and at any eps_G. The potential couples all the other states to one another, bulk to bulk as well as to the gap state. With unequal domains only one state stays exactly fixed. The alternation in Fig. 6(c) is real and predicted, but it cannot tell a topological mechanism from symmetry. A circuit with unequal domains or uniform couplings would.

#### I-2: The detached state does not need topology (A-07, D-08)

The paper argues from the absence of detached states at the gated ends. An end has one neighbour and a different threshold. Recomputed at eps_G = 1.3, a mid-chain site of a dimerised chain without a DW gives a state at E = 2.83 (47% on the site), a uniform chain E = 2.82, the DW E = 2.64 (34%). At C3 = 1 µF the observed 5 kHz peak is 1/(2 pi sqrt(L (C3 + 2 C1))) = 4.98 kHz, the DW node's own LC resonance. It shows a localised defect resonance, not how it develops from the band. The C3 = 10 nF peak near 215 kHz is consistent with a split-off state.

#### I-3: Agreement with theory is approximate and one trace departs (D-09)

No simulated curve is overlaid on the data and no uncertainty is given. Peaks lie mostly 0 to 9% above the model. In Fig. 6(a), the DW-node peaks sit 12 to 17% high, barely move from their C3 = 10 nF positions although the model predicts shifts up to 12%, and the predicted peak near 199 kHz (about 340 ohm in the lossy simulation) is not seen; only a weak maximum of about 31 ohm appears near 221 kHz. The related non-headline statement is D-04. The cause cannot be determined from the paper.

![Digitised DW-node impedance against simulation for both C3 values](figures/dw_node_model_vs_measured.png)

*What to look at: the lower panel follows the simulation closely up to about 110 kHz (its top peak sits a few percent low); the upper one is shifted upward and lacks the strong peak near 200 kHz. Redrawn from Fig. 6a,c of Díaz-Bonifaz et al., arXiv:2611.17607v1: red traces digitised from 35 to 240 kHz, replotted on a logarithmic scale and overlaid with this review's simulation.*

## 4. Minor and cosmetic points

- The text on Fig. 3 (and the marker colours in Fig. 3a) has the gap groups reversed: the five DW states are at E = 0.34, the two end states at 0.45 (A-08).
- The accumulation of the shift in the top state is a large-potential result: its share is only 13% at eps_G = 1.3, where a gap state moves twice as far (note to A-04).
- Fig. 5 interchanges C1 and C2 relative to the text; the data agree with the text (C-01).
- eps_R = i/(omega R) is wrong; a series resistor gives a term of size R/(omega^3 L^2) (C-03).
- The measured losses correspond to roughly 9 to 14 ohm per inductor branch, not 1 ohm (C-04).
- eta = 1e-8 does not reproduce Fig. 6(b, d); about 1e-10 F does (C-05).
- The zero-energy branch is missing from the conductance map, and t_C is not given (B-03).
- Fig. 6(a) DW-node maxima are part of I-3 (D-04).
- Generality to other systems is a suggestion only (E-01).
- Ref. [34] combines the title of one work [C-005] with the venue of another [C-006]; Ref. [35] is volume 45, not 49 [C-007].

## 6. References

Refs. [28] [C-002], [9] [C-001], [31] [C-004] and [26] [C-003] support their use (read as preprints). Entry [34] supports its sentence only through its venue. Ref. [35] was checked against its bibliographic record only [C-007], which is why verification is marked partial. Background references were checked for record only.

## 7. Methods

The tight-binding calculations reproduce. The impedance method and circuit mapping are sound, and a lossy nodal simulation fits Fig. 6(c) well. Gaps: losses and parasitics not measured, no overlay or uncertainty, no control that separates topology from symmetry, drive and probe details missing, no data or code statement.

## 8. What would settle the open questions

1. A circuit (or calculation and circuit) with unequal domain lengths, and one with no DW, under the same C3 sweep (I-1, I-2).
2. Repeat the C3 = 33 nF DW-node sweep with measured component values; release raw sweeps (I-3).
3. Intermediate C3 values through positive eps_G, probing the DW and its neighbours (I-2).
4. Overlay a lossy circuit simulation; state t_C and eta with units.

No finding is Critical.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-06: selective coupling of topological and bulk states | established in part |
| A-10: gap states reach a band, new states appear beyond | established |
| A-11: sequence of localised states | established |
| B-01: conductance peaks follow the spectrum | established |
| D-05: resonances at coupling bulk energies | established |
| D-06: direct evidence of bulk-topological coupling | established in part |
| D-08: observed DW state confirms the evolution | established in part |
| D-09: resonances accurately reproduce the LDOS | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | three gap states | 1 | Supported | none | High |
| A-02 | alternating affected and unaffected states | 1 | Supported | none | High |
| A-03 | spectral barriers | 1 | Supported | none | High |
| A-04 | trace shift accumulates at the top state | 2 | Supported | none | High |
| A-05 | top state becomes DW-localised | 1 | Supported | none | High |
| A-06 | selective coupling of the topological state to bulk states | 2 | Partially Supported | Major | High |
| A-07 | new DW states attributed to topological coupling | 2 | Contradicted | Major | High |
| A-08 | which gap states are end states | 1 | Contradicted | Minor | High |
| A-09 | detached state robust to size | 1 | Supported | none | High |
| A-10 | gap states reach a band, new states appear beyond it | 2 | Supported | none | High |
| A-11 | sequence of localised states | 2 | Supported | none | Medium |
| B-01 | conductance peaks follow the spectrum | 1 | Supported | none | Medium |
| B-02 | long chain has no gap-state conductance | 1 | Supported | none | High |
| B-03 | transport reproduces the branches and separates the classes | 1 | Partially Supported | Minor | High |
| C-01 | schematic of the built circuit | 1 | Contradicted | Minor | High |
| C-02 | C3 sets the gate potential | 1 | Supported | none | High |
| C-03 | resistor term in the effective model | 1 | Contradicted | Minor | High |
| C-04 | 1 ohm resistors provide the broadening | 1 | Partially Supported | Minor | High |
| C-05 | LDOS broadening value | 1 | Contradicted | Minor | High |
| C-06 | graph rules give a practical route | 1 | Supported | none | High |
| D-01 | gap maxima at end and DW nodes only | 1 | Supported | none | High |
| D-02 | bulk-node maxima agree with LDOS | 1 | Supported | none | Medium |
| D-03 | separate end and DW gap maxima at C3=10 nF | 1 | Supported | none | High |
| D-04 | DW-node band maxima match the LDOS | 1 | Partially Supported | Minor | Medium |
| D-05 | resonances at the coupling energies | 2 | Supported | none | Medium |
| D-06 | direct evidence of bulk-topological coupling | 2 | Partially Supported | Major | High |
| D-07 | single DW-node maximum at C3 = 1 µF | 1 | Supported | none | High |
| D-08 | observed DW state confirms the spectral evolution | 2 | Partially Supported | Major | High |
| D-09 | resonances accurately reproduce the LDOS | 2 | Partially Supported | Major | Medium |
| E-01 | general mechanism in other systems | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Zurita et al., Quantum 7, 1043 (2023) | full_text (arXiv) | confirmed |
| C-002 | English et al., Physica B 734, 418616 (2026) | full_text (arXiv) | confirmed |
| C-003 | Lee et al., Commun. Phys. 1, 39 (2018) | full_text (arXiv) | confirmed |
| C-004 | Ramírez and Medina-Amayo, Ann. Phys. 378, 303 (2017) | full_text (arXiv) | confirmed |
| C-005 | Helbig et al., Nat. Phys. 16, 747 (2020) | full_text (arXiv) | confirmed |
| C-006 | Benalcazar and Cerjan, Phys. Rev. B 101, 161116 (2020) | full_text (arXiv) | confirmed |
| C-007 | Farchioni et al., Phys. Rev. B 45, 6383 (1992) | metadata | unverified |

## Appendix C: Limits of this review

- Raw data were not available; traces were digitised from the figures (about ±1 kHz below 120 kHz, ±5 kHz above).
- Simulations assume nominal component values and one loss resistance per inductor; the 1.06 frequency scale is fitted.
- Sources were read as arXiv versions; published versions were not opened. Books [2], [29], [32], [33] were not checked.
- Textbook statements on interlacing and impurity states are recalled; the findings rest on recalculation from the paper's equations.
- No citation id is given to the checklist cards' own benchmarks, which the review does not rely on.
