# Review of "Programmable, Spontaneous Superlattice Memory in a Monolayer Topological Insulator"

| | |
|---|---|
| Paper | arXiv:2603.19404v1 |
| Notices on the paper | none found on the arXiv page, the publisher's article page or the Crossref record (2027-01-02) |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that monolayer TaIrTe4 can be set into one of two states by its gate history, read out through a second-harmonic Hall voltage at a hole density nh, and identifies the ON state as a few-nanometre superlattice. The history-dependent switching, its retention and the difference between Raman spectra at identical conditions are well supported. The identification as a superlattice with an area of about 62 nm² is not demonstrated by anything supplied: the STM data are in supplementary sections that could not be obtained, and refs. [7] and [66], which the paper cites, propose a 15×1 cell of about 7 nm² that the paper does not discuss. The Berry-curvature reading of the probe also has an unaddressed problem: refs. [55] and [66] give the monolayer as centrosymmetric, which forbids a Berry curvature dipole unless something in the device breaks inversion.

**In plain language.** A one-layer crystal appears to remember whether it was cooled with many or few electrons in it, for days. That memory is convincingly shown in the electrical and optical signals. What physically changes inside the crystal, and how large the new repeating pattern is, has not yet been shown directly.

## 2. What the paper establishes

- Two density-tuned resistance peaks and second-harmonic signals near them (A-01 observation, A-04).
- A sharp step in nonlinear and linear transport at nh near 76 K on warming, in Devices 1–3 (B-03, B-04, B-05).
- A memory: after cooling with density at or above about 6.5 ×10^12 cm^-2 the nh signal is present, otherwise absent, independent of perpendicular field, stable for about five days at 50 K (C-01, C-02, C-03, C-07, F-01).
- Gate-driven hysteretic switching near 60–72 K in two devices, with a write limit near 58 K (C-04, C-05, D-09).
- Different Raman spectra at identical temperature and density after the two histories (E-01, E-03, E-04).
- Gate-charge trapping, a static hBN moiré and a single on/off charge order are reasonably disfavoured (D-03, D-04, D-05).
- In Device 2, resistance peaks near nh and ne/2 in the ON state (F-03, F-04).

The OFF state is a well-designed control: it is compared with the ON state at the same temperature, density and field, and the linear resistance overlaps, which is strong evidence against a shifted gate calibration.

## 3. Main problems

### 3.1 Critical

None. No headline claim fails in every form.

### 3.2 Major

#### I-1: The superlattice and its size are not directly shown (D-01, D-02)

The superlattice is inferred from transport at nh = −ne, memory, one new Raman feature and Device 2 resistance peaks. No supplied measurement detects a new periodicity; STM is called preliminary and sits in SI Sections 10–11. The quoted 62 nm² equals 4/ne, so it assumes four carriers per cell without saying so. Refs. [7] and [66] propose a 15×1 cell (about 5.6 nm long, 15 × 0.47 ≈ 7 nm²), roughly nine times smaller, and the paper does not mention it. The unobtained STM sections may answer this. **Resolves it:** STM or diffraction on programmed ON and OFF states.

#### I-2: Berry-curvature interpretation versus inversion symmetry (A-02)

The paper argues that the mirror Ma permits a dipole along a. Ref. [55], which the paper cites, states that the monolayer is P21/m and that the nonlinear response is forbidden until a perpendicular field breaks inversion; ref. [66] lists inversion symmetry, and ref. [10] says the monolayer's centrosymmetry diminishes any intrinsic dipole. Ref. [11] gives the general rule. Ref. [7] suggests its correlated state might break inversion, which could matter near nh or ne in an ordered state but not at charge neutrality, where the signal is also large (ED Fig. 1b). The paper's signal does not depend on the perpendicular field and is present at zero field (Figs. 3c,f). This does not remove the measured switching, but the signal's origin, and the band-folding "hot spot" account of it, then need an unidentified source of inversion breaking (substrate, unequal dielectrics, strain, contacts, a polar superlattice) or a different mechanism. **Resolves it:** second-harmonic generation or polarized Raman on the measured flakes, or a stated inversion-breaking term.

#### I-3: The intrinsic origin is not established by the validations shown (B-01, B-02)

Methods say the scaling σ2ω ∝ σaa and quadratic I–V confirm a Berry-curvature origin in ED Fig. 1. At ne the data fall in magnitude from about 1040 to 50 nm·mA/V² while σaa rises from 203 to 286 µS; a line through them reaches about −3500 at σaa = 0. The relation is linear, as the caption says, but not the stated proportionality; if the gap or order changes along the sweep, it is not a test either way. ED Fig. 1 has no I–V panel, and none of its tests is at nh.

![Extended Data Fig. 1g](figures/ed1g.png)

*The nonlinear conductivity at ne approaches zero near σaa ≈ 290 µS, not at zero conductivity. From Extended Data Fig. 1g of Tang et al., arXiv:2603.19404v1; CC BY-NC-ND 4.0; panel cropped, shown unaltered for comment.*

**Resolves it:** say what varies σaa, fit σ2ω = ησ + ξσ³ where the gap is constant, and add I–V data at nh.

#### I-4: Two independent order parameters are a model, not a measurement (D-06)

Only one bistable quantity is observed. The electronic order is inferred from a resistance peak, its translational symmetry breaking is taken from a proposal [7], and a single density-dependent lattice order is not excluded. **Resolves it:** a probe of the electronic order at ne in both lattice states.

#### I-5: Correlated insulating states at fractional filling go beyond the data (F-05)

One resistance peak near ne/2 in one device changes little with temperature; no gap or activation is shown, and if the cell holds four carriers at ne, ne/2 is an even filling that band folding could gap without correlations. The paper calls these data preliminary, but the abstract still says they show new insulating states. **Resolves it:** activation analysis in several devices, and a measured cell to fix the filling.

## 4. Minor and cosmetic points

- A-01: QSH character of the two gaps is taken from ref. [7], not re-measured here.
- F-06: the Discussion's "emergence of spontaneous topological flat bands" has no band measurement, superlattice calculation or topological test behind it in the material supplied; elsewhere the paper calls this a prospect, and should here too.
- A-03: ref. [55] finds the hot-spot dipole only under a perpendicular field.
- B-06: Device 4 shows no identifiable 76 K step.
- C-06: at 50 K Rxx has a plateau at ne, not a peak (ED Figs. 5c,f).
- D-07 (cannot be evaluated): no model parameters are given.
- D-08: a bilinear φX coupling is forbidden for a spin density wave.
- E-02: Raman changes begin far above 76 K and the maps compare different dopings; ED Fig. 10a appears to repeat Fig. 5d without saying so.
- E-05: ref. [7] proposed, but did not observe, a monolayer CDW.
- F-02 (cannot be evaluated): no STM data are supplied.
- Not tied to a claim: the OFF baseline at nh has opposite sign in the two traces of ED Fig. 2a; the ON-state map of Fig. 6c steps at all densities near 77 K without comment; "nearly two orders of magnitude" is a ratio of about 130; SI section numbers for the free-energy model differ between main text and Methods; error bars in Fig. 3g are undefined.

## 6. References

Refs. [10] and [66] support what they are cited for. Refs. [7], [11] and [55] support it in part: [7] proposes rather than observes a CDW; [11] and [55] require inversion breaking that the paper does not establish. Kang et al. [13], read as a benchmark, supports the usual tests. All were read as full text, [7], [11], [13] and [55] as preprints.

## 7. Methods

Sound: matched ON/OFF comparisons, retention, two hysteretic devices, Raman at identical conditions, two Hall probe pairs. Gaps: no inversion-breaking mechanism or I–V data for the nonlinear probe; no structural probe; no sweep rates, device table, error definitions or processing description; free-energy parameters and DFT superlattice results only in the SI.

## 8. What would settle the open questions

1. STM or diffraction of ON and OFF states, with the cell measured (smallest set for I-1, with 2).
2. A test for broken inversion on the transport flakes, and I–V and reversal data at nh (I-2, I-3).
3. A probe of the electronic order at ne in both lattice states (I-4).
4. Activation analysis of the ne/2 peak in several devices (I-5).
5. A device table and matched-doping Raman maps.

No finding is Critical.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: nonvolatile history-dependent memory | established |
| B-03: new feature at nh below about 76 K | established |
| C-04: hysteretic switching by doping | established |
| D-01: spontaneous long-period superlattice | established in part |
| D-02: unit cells differ by about two orders | cannot be evaluated |
| D-06: two independent coupled instabilities | established in part |
| E-04: electronically driven bistability | established |
| F-01: wide doping range, days, above 70 K | established |
| F-05: new insulating states at fractional fillings | established in part |

D-02 is Cannot Evaluate: the evidence it needs was not obtainable.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Dual QSH behaviour reproduced | 1 | Partially Supported | Minor | High |
| A-02 | Lattice symmetry permits a Berry curvature dipole | 1 | Contradicted | Major | High |
| A-03 | Response expected to peak near the QSH gaps | 1 | Partially Supported | Minor | High |
| A-04 | Prominent second-harmonic signals near both gaps | 1 | Supported | none | High |
| B-01 | Intrinsic Berry-dipole origin confirmed | 2 | Unsupported | Major | Medium |
| B-02 | Methods criteria confirm Berry curvature origin | 2 | Unsupported | Major | High |
| B-03 | New feature at nh with onset near 76 K | 2 | Supported | none | High |
| B-04 | Hidden state is an ordered phase | 2 | Supported | none | Medium |
| B-05 | Nonlinear signal is the more sensitive detector | 1 | Supported | none | High |
| B-06 | Reproduced across several devices | 2 | Partially Supported | Minor | High |
| C-01 | History dependence: a memory effect | 3 | Supported | none | High |
| C-02 | Critical cooling density equals ne | 2 | Supported | none | High |
| C-03 | State fixed below 50 K for days | 2 | Supported | none | High |
| C-04 | Hysteretic doping switch at 70 K | 2 | Supported | none | High |
| C-05 | No writing below 58 K | 1 | Supported | none | Medium |
| C-06 | Electron-side insulator always on, with a peak at ne | 2 | Partially Supported | Minor | High |
| C-07 | State independent of perpendicular field | 1 | Supported | none | High |
| D-01 | Spontaneous superlattice emerges on cooling | 3 | Partially Supported | Major | Medium |
| D-02 | Supercell of about 62 nm² | 3 | Cannot Evaluate | Major | Medium |
| D-03 | hBN moiré excluded | 2 | Supported | none | Medium |
| D-04 | Charge trapping excluded | 2 | Supported | none | High |
| D-05 | Single charge order cannot explain it | 2 | Supported | none | Medium |
| D-06 | Two independent coupled order parameters | 3 | Partially Supported | Major | Medium |
| D-07 | Free-energy model reproduces the control diagram | 2 | Cannot Evaluate | Minor | High |
| D-08 | Electronic order may be CDW, SDW or other, coupled linearly | 2 | Partially Supported | Minor | High |
| D-09 | Electron-side features switch with the hole-side state | 2 | Supported | none | High |
| E-01 | OFF-state spectrum changes little on cooling | 1 | Supported | none | High |
| E-02 | ON-state cooling softens A and creates B′ | 2 | Partially Supported | Minor | High |
| E-03 | Raman shows two lattice states | 2 | Supported | none | Medium |
| E-04 | Electronically driven bistability | 3 | Supported | none | High |
| E-05 | CDW phases prevail across the family | 2 | Partially Supported | Minor | High |
| F-01 | Robust, persists days, survives above 70 K | 2 | Supported | none | High |
| F-02 | STM is among the enabling techniques | 1 | Cannot Evaluate | Minor | High |
| F-03 | Resistance peak at nh in Device 2 | 2 | Supported | none | Medium |
| F-04 | Peak near ne/2 only in the ON state | 2 | Supported | none | Medium |
| F-05 | New insulating states at fractional fillings | 3 | Partially Supported | Major | High |
| F-06 | Spontaneous topological flat bands | 3 | Unsupported | Minor | High |
| F-07 | Electronically switched states not previously reported | 2 | Supported | none | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Lai et al., PRB 110, 155122 (ref. [55]), read as arXiv:2406.16261v1 | full_text | confirmed |
| C-002 | Li et al., arXiv:2506.18412v1 (ref. [66]) | full_text | confirmed |
| C-003 | Tang et al., Nature 628, 515 (ref. [7]), read as arXiv:2403.15912v1 | full_text | confirmed |
| C-004 | Jiang et al., Nat. Commun. 16, 6351 (ref. [10]) | full_text | confirmed |
| C-005 | Sodemann and Fu, PRL 115, 216806 (ref. [11]), read as arXiv:1508.00571v1 | full_text | confirmed |
| C-006 | Kang et al., Nat. Mater. 18, 324 (ref. [13]), read as arXiv:1809.08744v2 | full_text | confirmed |
| C-007 | Ekahana et al., µARPES of monolayer TaIrTe4, arXiv:2601.11504v2 | full_text | confirmed |

## Appendix C: Limits of this review

- Supplementary Information (Sections 1–14, including all STM data) was not obtained: arXiv has no ancillary files, and the publisher's file host is blocked by this run's network policy.
- The source-data repository and the publisher's source-data files were not reachable.
- The published Nature version has a different title and was not reviewed; it may differ from v1.
- Several sources were read only as preprints. I-2 rests partly on them; ref. [10], read in published form, states the same point.
- Values read from plots carry the reading uncertainties given in the extraction.
- The checklist benchmarks for memory protocols and Raman practice are unverified judgement.
- The novelty search (F-07) was limited.
- Background references without identifiers were not record-checked.
- No human has checked this review.
