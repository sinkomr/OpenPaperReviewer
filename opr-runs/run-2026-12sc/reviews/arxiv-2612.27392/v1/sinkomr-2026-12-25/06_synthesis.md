# Review of "Strong Andreev spin-photon coupling in planar germanium"

| | |
|---|---|
| Paper | arXiv:2612.27392, v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-25 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.4 |
| Model | Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports microwave spectroscopy of a quantum-dot Josephson junction in an ultra-shallow Ge quantum well, coupled to a granular-aluminium resonator: a spin-split Andreev doublet, its dependence on flux and field, and strong coupling of the spin transition to a photon. The headline claims are supported by the data shown (B-03, C-02, D-03, D-05, E-06). The one substantial conclusion that is not established is that the large spin-orbit energy is due to the shallow quantum well (E-08): one device, no comparison and no calculation isolate that cause. Smaller points include a loop area that disagrees with the flux period in Fig. 4, a sentence about merged branches that Fig. 3h does not show, and model inputs that sit in a Supplementary Information that was not available.

**In plain language.** The experiment shows that a single trapped particle's spin in a germanium device can be sensed with microwaves and can exchange energy with a single microwave photon faster than either is lost. That part holds up. The paper's explanation of why the effect is so large in this material stack has not been tested.

## 2. What the paper establishes

- A spin-split odd-parity doublet at zero field, with a neighbouring singlet showing one branch (B-03); the weak-coupling π junction (B-02).
- A spin transition whose flux dependence changes with field direction as the spin model predicts (C-01, C-02, C-03, C-05). Transition frequencies recomputed from Eq. 5 match the two-tone data.
- A vacuum Rabi splitting of about 76 MHz (D-03), larger than the resonator width of 4.2 MHz and the spin width of about 19 MHz (D-05, D-06). A refit of the points plotted in Fig. 4c gives 78 MHz.
- Effective spin-orbit energies in the range reported for InAs devices (E-06), and no earlier report of this effect in planar Ge was found (E-01).
- The methods show good practice in using two-tone data to check the single-tone model and in showing the linecuts behind g, κ and γs.

## 3. Main problems

### 3.1 Critical

None found.

### 3.2 Major

#### I-1: The quantum-well depth is not shown to cause the large spin-orbit energy (E-08)

The Discussion attributes ESO to the ultra-shallow well and its vertical field. Only one heterostructure and device are reported. The paper's introduction itself says that the splitting of an Andreev level depends on spin-flip tunnelling, orbital spectrum, charging energy, gap and couplings, and can vanish in the same device. The cited magnetotransport experiment concerns a normal-state hole gas, not Andreev levels [C-011]. A comparison of wells of different depth with the same design, or a calculation for this stack, would settle it. Without that, the statement is a hypothesis.

## 4. Minor and cosmetic points

- A-02: the Bx period in Fig. 4 (6.3 mT in a, 7.0 mT in b) gives an effective area of 0.30-0.33 µm², not 0.5 µm², for which the period would be 4.1 mT.
- C-04: branches in Fig. 3h are not "nearly merged"; Eq. 7 gives about 70 % of the zero-field splitting there, more than in Fig. 3f.
- D-02, D-04, D-08: model inputs for Fig. 4 are not listed. Eq. 8 with the quoted numbers gives at most about 34 MHz against the predicted 39 MHz, so the comparison depends on second-harmonic terms that are not given.
- D-07: the inner 29 MHz pair is assigned to the Jaynes-Cummings ladder by numerical closeness; a continuous central line has other possible explanations.
- B-05, A-03: thermal population and reduced flux noise are not measured; temperature and probe power are not given.
- E-07: ESO up to 600 MHz is shown only in the missing supplement.
- E-03, E-04, E-05: reference 21 gives weak spin-orbit coupling, not strain, as the reason; III-V coherence limits are stated more firmly than references 5 and 6 state them; reference 23 could not be checked.
- The data statement gives no identifier. The funding statement contains what looks like template text ("e.g.").

## 6. References

References 3, 6, 11, 16-20, 25, 34 and 38 support the use made of them. References 5, 21 and 22 support it in part. Reference 23 was read only as an abstract, so what the paper cites it for is unverified. All 41 records matched and no notice was reported.

## 7. Methods

- Single-tone spectroscopy and circuit model: internally consistent; fit uncertainties and flux period missing.
- Two-tone spectroscopy with field angle: sound.
- Coupling and linewidths: sound measurement; model inputs, power and temperature missing.
- Processing: ordinary background subtraction; frequency shifts of predicted curves not quantified.
- Sample: one device; number examined and choice of configurations not stated.
- Availability: no data identifier, no code, supplement not posted.

## 8. What would settle the open questions

1. Spin-orbit energies from devices on wells of different depth, or a calculation for this stack (resolves I-1).
2. The Supplementary Information with a table of model inputs for Fig. 4 and their zero-field fits.
3. The measured Bx flux period and the loop area.
4. Linecuts at resonance versus probe power and temperature.
5. Linecuts of Fig. 3f and 3h.
6. Data and code with a DOI.

There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-03: spin-orbit-split doublet at zero field | established |
| C-02: field-direction dependence of the spin transition | established |
| D-03: 2g/2π = 76 MHz | established |
| D-05: strong, tunable spin-photon coupling | established |
| E-01: not previously observed in planar Ge | established |
| E-06: effective SOI comparable to III-V devices | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Field-resilient hard gap | 1 | Supported | none | Medium |
| A-02 | Effective loop area | 1 | Contradicted | Minor | Medium |
| A-03 | Gradiometric cancellation | 1 | Partially Supported | Minor | Medium |
| A-04 | λ/4 resonator and impedance | 1 | Supported | none | High |
| B-01 | Gate tuning of tunnel coupling | 1 | Supported | none | High |
| B-02 | π shift in weak coupling | 2 | Supported | none | High |
| B-03 | Zero-field spin-split doublet | 2 | Supported | none | High |
| B-04 | Fit values at zero field | 2 | Supported | none | High |
| B-05 | Thermal population of both spin states | 1 | Partially Supported | Minor | Medium |
| B-06 | Multi-orbital contribution | 2 | Supported | none | Medium |
| C-01 | Full-amplitude modulation | 2 | Supported | none | High |
| C-02 | Angle dependence of the spin transition | 2 | Supported | none | High |
| C-03 | Perpendicular field, halved period | 1 | Supported | none | High |
| C-04 | Branches said to be nearly merged at perpendicular field | 1 | Contradicted | Minor | High |
| C-05 | Mixing brings branches together | 2 | Supported | none | Medium |
| D-01 | Small avoided crossings at γ = 15° | 2 | Supported | none | Medium |
| D-02 | Predicted couplings 7 and 9 MHz | 2 | Cannot Evaluate | Minor | Medium |
| D-03 | Measured vacuum Rabi splitting | 2 | Supported | none | High |
| D-04 | Agreement with a parameter-independent prediction | 2 | Cannot Evaluate | Minor | Medium |
| D-05 | Strong, tunable coupling | 2 | Supported | none | High |
| D-06 | Spin linewidth | 1 | Supported | none | High |
| D-07 | Inner doublet as Jaynes-Cummings ladder transitions | 2 | Cannot Evaluate | Minor | Medium |
| D-08 | Second harmonic explains unequal couplings | 2 | Cannot Evaluate | Minor | Medium |
| E-01 | First observation in planar Ge | 2 | Supported | none | Medium |
| E-02 | Strain said to suppress the effect | 1 | Supported | none | High |
| E-03 | Attribution to strain across three references | 1 | Partially Supported | Cosmetic | High |
| E-04 | III-V coherence limited by hyperfine interaction | 1 | Partially Supported | Minor | High |
| E-05 | Rashba SOI and spin-dependent velocity | 2 | Partially Supported | Minor | Low |
| E-06 | SOI comparable to III-V devices | 2 | Supported | none | High |
| E-07 | ESO up to 600 MHz | 2 | Cannot Evaluate | Minor | High |
| E-08 | Large ESO attributed to the shallow well | 2 | Unsupported | Major | Medium |
| E-09 | Circuit design needed to see the splitting | 1 | Supported | none | Medium |
| E-10 | Outlook for qubits and distant coupling | 2 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Padurariu and Nazarov, doi:10.1103/PhysRevB.81.144519 | full_text | confirmed |
| C-002 | Bargerbos et al., doi:10.1103/PhysRevLett.131.097001 | full_text | confirmed |
| C-003 | Pita-Vidal et al., doi:10.1038/s41567-023-02071-x | full_text | confirmed |
| C-004 | Lu et al., doi:10.1103/v3lq-t5z8 | full_text | confirmed |
| C-005 | Hinderling et al., doi:10.1103/PRXQuantum.5.030357 | full_text | confirmed |
| C-006 | ten Kate et al., doi:10.1103/hb1h-8jn9 | full_text | confirmed |
| C-007 | Ruggiero et al., arXiv:2606.28762 | full_text | confirmed |
| C-008 | Coppini et al., doi:10.1103/7rp1-r52t | full_text | confirmed |
| C-009 | Del Vecchio et al., arXiv:2604.21732 | full_text | confirmed |
| C-010 | Vivrekar et al., arXiv:2611.18888 | full_text | confirmed |
| C-011 | Mizokuchi et al., doi:10.1063/1.4997411 | full_text | confirmed |
| C-012 | Winkler et al., doi:10.1103/PhysRevB.53.10858 | abstract | unverified |
| C-013 | Hays et al., doi:10.1126/science.abf0345 | full_text | confirmed |
| C-014 | Fabris et al., arXiv:2602.21364 | full_text | confirmed |
| C-015 | Yu et al., doi:10.1038/s41565-023-01332-3 | full_text | confirmed |
| C-016 | Tosi et al., doi:10.1103/PhysRevX.9.011010 | abstract | confirmed |
| C-017 | Borisov et al., doi:10.1063/5.0018012 | abstract | confirmed |
| C-018 | Fink et al., doi:10.1038/nature07112 | abstract | confirmed |
| C-019 | Pino et al., arXiv:2612.29201 (later than the paper) | full_text | confirmed |

Full-text readings were of the arXiv versions, searched for the passages used.

## Appendix C: Limits of this review

- The Supplementary Information was not available (not in the PDF, no ancillary files, no published version).
- Raw data are not available. Values from figures were read from rendered or vector graphics; the refits of Fig. 4c,e use plotted points only.
- Reference 23 was read as an abstract only. Reference 15 was read as an abstract only. The benchmark sources of the core checklist cards were not opened in Phases 0-6.
- The novelty check used a few web and arXiv searches and is not exhaustive.
