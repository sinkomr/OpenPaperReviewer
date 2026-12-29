# Review of "Graphene Flexure Drives Rotational Self-Alignment of Pb Nanoislands"

| | |
|---|---|
| Paper | arXiv:2612.00163, v1 |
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

The paper reports that Pb(111) nanoislands on graphene sit at zero twist, return to zero twist when pushed into a differently oriented domain, and, by molecular dynamics, do so because graphene bends out of plane. The experimental alignment result stands and is well supported, and the simulations support flexure as the main source of the angular selection. Two statements go further than the evidence: the restraint that is said to erase the selection leaves a fifth to a quarter of it, and the friction bound assumes an island at rest although realignment was seen only across a push. The closing generalisation also needs a qualifier. C-05, the conclusions' stronger wording of C-04, is contradicted by the paper's own restrained runs. The most consequential gap is the friction bound, an abstract-level claim that the measurement does not establish for static friction.

**In plain language.** Tiny lead crystals on graphene line up the same way every time, even after being pushed around. Computer models indicate that slight bending of the graphene sheet is largely what lines them up. The claim about how little friction they feel when rotating is not yet shown, because they were only seen turning while being pushed.

## 2. What the paper establishes

- Clean, isolated islands align with the local zigzag direction to about 1° (A-01, A-03), with no resolved size or thickness trend (A-04).
- Within a domain they translate without net rotation; across a boundary they take the new direction, and return to the old one (B-01 to B-06).
- In the simulations the energy minimum is at 0° for three sizes, grows with area, and splits into an interfacial gain and about half that in elastic cost (C-01, C-02); out-of-plane motion supplies most of it (C-03, C-06).
- Rotational dynamics are weakly damped oscillations whose frequency scaling indicates an area-proportional stiffness (D-01, D-02, D-05).
- The plate model is derived correctly and captures the angular shape (E-01).
- Well-done elements: a within-domain control for tip manipulation, three island sizes, and a public deposit that let the angle statistics, crossing fit and energy profiles be checked [C-002].

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Restrained runs keep a preference for zero twist (C-04, C-05)

With every carbon atom tethered at 100 N/m the total energy still differs between 0° and 30° by 0.14 eV (10 nm island) and 0.33 eV (20 nm), against 0.58 and 1.55 eV unrestrained (Fig. 3e, Fig. S10, deposit [C-002]). The text's bound of about 0.15 eV holds for the smaller island only, and the conclusions say selection is erased entirely. The authors can reply that a finite spring is not complete suppression, and the plate model does predict about 0.21 survival. But the runs' energy components do not follow the pattern that model implies: in the 20 nm island about 0.14 eV is Pb island energy, and in the 10 nm island the residual appears only after the kinetic-energy correction. The origin of the remainder is therefore open. Flexure as the main channel is supported; "entirely" is not. A run with carbon z frozen would settle it.

#### I-2: The friction bound assumes a resting island (D-03, D-04)

Eq. S13 balances the aligning torque against static rotational friction on an island at rest. The observation is only that the island is aligned after being pushed (SI S4). While an island slides and turns, Coulomb friction torque is much smaller than at rest [C-001]; with an assumed 100 nm push and a 59 nm radius, a 7° turn would see about 1/37 of the static torque (this review's estimate; it scales roughly as turn angle × radius / distance, and does not apply to friction proportional to velocity or if rotation happened at rest). The tip also applies torque. The 15–30 kPa figure further rests on a single 7° crossing of the largest island and on the simulated, not measured, aligning curvature. What stands: resistance during manipulation did not prevent alignment. Releasing an island at rest at a known misalignment, or measuring lateral force, would settle it.

## 4. Minor and cosmetic points

- "All islands lie within 1°" refers to the retained set; excluded readings reach 2° to 7° (A-02).
- 29 retained lattice directions come from the graphene–graphene moiré, unlike the stated procedure (A-07).
- The Novaco–McTague 21° uses the second Pb star, weakly coupled by the paper's own account; the first star gives about 13.5° (A-05).
- The 77 K statement is shown for one island (A-06).
- The plate expression matches the k dependence of Fig. 3f only in being monotonic, with scales more than tenfold apart (E-02); 31 N/m is a crossover, not a switch-off (E-03).
- The design rule for other systems is a prediction (E-04), and the closing "wherever a stiff crystal rests on a bendable lattice" needs the same "expected": it is shown for one interface and one force field, and edges or adsorbate compliance can also orient [C-006, C-007] (F-05).
- In-plane elasticity does give a weak misaligned preference (F-01); Ref. [15] needs substrate compliance as well as corrugation (F-02).

## 6. References

Refs [37], [38], [54], [55] and SI ref. 16 support the use made of them. Ref. [15] supports in part. Refs [25] and [29] were reached only as abstracts, which do not settle the use made of them. The Novaco–McTague paper was confirmed as a record only.

## 7. Methods

The angle measurement is adequate for separating 0° from 12° or 21°; exclusions are disclosed but their angles are not. Manipulation is a sound test of orientation and not, as done, a friction measurement. MD sampling and size checks are good; the restraint control is incomplete and the C–Pb potential is a single Lennard-Jones form. Data deposit is a strength; raw images were not seen in it.

## 8. What would settle the open questions

1. Rest-release or lateral-force measurement of rotational friction (resolves I-2).
2. MD with carbon z frozen for Systems 1 and 3 (resolves I-1).
3. A second C–Pb interaction or DFT check of the aligning energy.
4. A second interface, ideally with a predicted non-zero twist (F-05).
5. Excluded-angle histogram, moiré-route description, 77 K counts.

No finding is Critical. Items 1 and 2 address the main Major findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: islands lock to zero twist | established |
| B-02: realignment across a grain boundary | established |
| C-02: area growth, gain twice the cost | established |
| C-03: MD traces selection to flexure | established |
| C-04: suppressing flexure flattens the landscape | established in part |
| D-01: weakly damped oscillations (simulation) | established |
| D-03: friction bound | established in part |
| E-01: continuum scaling law | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Zero-twist locking | 2 | Supported | none | High |
| A-02 | All islands within 1° | 2 | Partially Supported | Minor | High |
| A-03 | Mean and repeatability | 1 | Supported | none | High |
| A-04 | No size or thickness dependence | 1 | Supported | none | Medium |
| A-05 | Novaco–McTague prediction | 2 | Partially Supported | Minor | Medium |
| A-06 | Persistence at 77 K | 2 | Partially Supported | Minor | Medium |
| A-07 | How the lattice direction was measured | 1 | Contradicted | Minor | High |
| B-01 | No rotation within a domain | 1 | Supported | none | High |
| B-02 | Realignment across a boundary | 2 | Supported | none | High |
| B-03 | Unit slope | 1 | Supported | none | High |
| B-04 | Set by the local interface | 2 | Supported | none | High |
| B-05 | Rotation by a tip strike | 2 | Supported | none | Medium |
| B-06 | Re-established without thermal help | 2 | Supported | none | Medium |
| C-01 | Minimum at zero twist | 2 | Supported | none | High |
| C-02 | Interface gain against elastic cost | 2 | Supported | none | High |
| C-03 | Selection traced to out-of-plane corrugation | 3 | Supported | none | Medium |
| C-04 | Flattening under restraint | 3 | Partially Supported | Major | Medium |
| C-05 | Flexure erases selection | 3 | Contradicted | Major | Medium |
| C-06 | Twisted substrates | 2 | Supported | none | Medium |
| D-01 | Damped oscillation | 2 | Supported | none | Medium |
| D-02 | Frequency scaling | 2 | Supported | none | High |
| D-03 | Friction bound | 3 | Partially Supported | Major | Medium |
| D-04 | Numerical bound | 3 | Partially Supported | Major | Medium |
| D-05 | Torque distribution | 1 | Supported | none | Medium |
| E-01 | Scaling law | 2 | Supported | none | Medium |
| E-02 | Suppression of corrugation with k | 2 | Partially Supported | Minor | Medium |
| E-03 | Switch-off stiffness | 2 | Partially Supported | Minor | High |
| E-04 | Predicted selected orientation | 3 | Partially Supported | Minor | Medium |
| F-01 | No in-plane selection for a rigid crystal | 2 | Partially Supported | Minor | Medium |
| F-02 | Out-of-plane relaxation erases misalignment | 1 | Partially Supported | Minor | Medium |
| F-03 | MoS2 comparison | 1 | Supported | none | Medium |
| F-04 | Open question of substrate-only flexure | 2 | Supported | none | Low |
| F-05 | Substrate as the active agent | 3 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Farkas et al. 2003 | full_text | confirmed |
| C-002 | Zenodo dataset | full_text | confirmed |
| C-003 | Dietzel et al. 2008 | full_text | confirmed |
| C-004 | Liao et al. 2023 | full_text | confirmed |
| C-005 | Guerra et al. 2017 | full_text | confirmed |
| C-006 | Shao et al. 2026 | full_text | confirmed |
| C-007 | Vijayan et al. 2026 | full_text | confirmed |
| C-008 | Cherkez et al. 2018 | abstract | confirmed |
| C-009 | Novaco and McTague 1977 | metadata | unverified |
| C-010 | Koch et al. 2025 | full_text | confirmed |
| C-011 | Dietzel et al. 2013 | abstract | confirmed |

## Appendix C: Limits of this review

- Refs [25] and [29] read as abstracts only; Novaco and McTague not opened (C-009, unverified); Refs [12], [17] and other background entries not opened, and most records not checked.
- Preprints read in place of published versions for Refs [15], [54], [55], SI 16 and Farkas et al.
- Movies S1–S6 not opened. Raw STM images not available. The authors' analysis scripts were not run and the STM spreadsheet was not opened (its CSV exports were); no MD was rerun.
- The restrained-run component breakdown comes from the deposit's time-averaged energies, summed in this review; the tether energy is not part of the deposited totals.
- The D-03 torque estimate assumes a push distance the paper does not give.
- The search for prior work was brief.
