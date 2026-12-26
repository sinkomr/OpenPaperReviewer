# Review of "Interplay of proximity-induced superconductivity and heating in multi-terminal topological insulator-superconductor hybrids"

| | |
|---|---|
| Paper | arXiv:2612.27094v1 |
| Notices on the paper | none found in the PDF; listing page not separately checked |
| Review | standard; 2026-12-25 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.4 |
| Model | Sonnet 5.6 (claude-sonnet-5-6), Phases 0-6 at effort medium; Phase 7 by a separate agent, recorded in run.json |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures the full conductance matrix of one 10 µm topological-insulator ribbon with an Al contact and two normal leads, and models it with a three-terminal BTK circuit with heating. The maps are clear. A bias-dependent resistance to ground plus Joule-heating suppression of superconductivity accounts qualitatively for their main structure, and the negative nonlocal signal is seen and follows temperature. What is weaker is the more specific reading: nothing identifies the negative signal with crossed Andreev reflection competing with co-tunnelling across 10 µm, and proximity coupling is shown near the two ends, not "throughout the device". No finding is Critical.

**In plain language.** The authors built a tiny wire of an unusual material touching a superconductor and measured how current at one end responds to voltage at the other. Most of what they see can be explained by the two ends sharing one imperfect connection to ground, plus the device warming up. A smaller, odd signal is real in the data but its cause is not established.

## 2. What the paper establishes

- All-in-situ fabrication of a three-terminal device, with an interface recipe that a cited study reports gives sharp interfaces (A-01, A-02, A-03).
- A complete conductance matrix with sloped gap lines, ellipses and an anti-symmetric ridge (B-01), and large nonlocal signals between the two ends (B-02).
- A bias-dependent resistance common to both junctions (D-01). A check made for this review supports it: the high-bias values in Fig. 2i give a common resistance near 2.5 kΩ and a gap-line slope near 2, matching Fig. 1d. The large nonlocal signal is therefore a circuit effect, not transport over 10 µm.
- Negative nonlocal conductance in g_RL at gap-scale bias that fades and moves inward on warming (B-03, B-05, B-06).
- Independent gap features at the two ends at low bias (B-07, D-03).
- A qualitative model that assigns the sloped lines to voltage division and the ellipses to heating with cross-terms (C-02, C-03, C-04, C-05, C-08).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The origin of the negative nonlocal conductance is open (E-01)

The data show negative nonlocal conductance, but no length, field or gate dependence ties it to crossed Andreev reflection competing with elastic co-tunnelling. In Fig. S4 the element g_RL has negative bands near V_a ≈ +0.11 and -0.09 mV, down to about -0.12 (2e²/h), while g_LR is never negative in the same sweep, and the paper does not discuss the difference. The distance is many times that over which an earlier TI experiment already called the effect surprisingly long (1.5 µm [C-001]). A negative differential resistance in the ground path, or a measurement-chain effect, is not excluded. The paper words this cautiously in the text ("could") and notes that self-gating complicates the reading; the abstract carries neither caveat. Exchanging electronics, measuring the ground-path I-V and a length series would resolve it.

![Temperature sweeps of all four matrix elements](figures/s4_nonlocal.png)

*What to look at: panel b (g_LR) has no blue bands, panel c (g_RL) does. Fig. S4 of Frohn et al., arXiv:2612.27094v1; cropped from the page without its caption.*

#### I-2: Device-wide coupling and a general platform go beyond what is shown (F-01, F-02)

Gap features are seen at the two ends, with a shallow suppression, and the nonlocal signal is mostly set by the shared superconductor potential, so it does not probe the ribbon between them. One transport device is shown, and its ground lead appears to contain an unintended junction, also seen as a break in a sister device. The data support proximity coupling near both electrodes and a process that can yield a measurable device.

## 4. Minor and cosmetic points

- A-04: the plotted nonlocal sign is opposite to Eq. (1) applied to the circuit of Fig. 2a; state the current convention. This also affects how the CAR/ECT expression maps onto the plots (E-02).
- B-04: the symmetric-bias negative patches are weak and have no noise estimate.
- C-11: the ellipses persist to about 1.05 K, while the induced-gap dip is nearly gone at 0.61 K, so they likely mark a gap other than the induced one.
- C-01: Eqs. (10)-(11) should read sqrt(T_c/T - 1); parameter values, the energy reference in A(E), B(E) and the link between Eq. (9) and Eq. (3) should be given. The simulations are in arbitrary units, and the cross-heating ratio of about 2.5 is chosen by eye.
- C-06, C-07: γ = 3.75 has no uncertainty.
- C-09: the features close near 0.3 T, far below the Chandrasekhar-Clogston scale of Eq. (14).
- C-10: the disorder and multi-channel explanation is untested.
- D-02: the parasitic junction is plausible but imaged only on another device.
- E-03: the cited Andreev-band theory is for a different system.
- E-04: 1.6 µm is the bulk Al coherence length [C-010]; a 30 nm film has a much shorter one [C-011].
- E-05: the interplay of Andreev processes and self-gating is a reasonable reading, not a tested one.

## 6. References

All 35 reference records of the paper match. The deep-dives found: [31] and [30] support their use; [16], [28], [29], [32] and [33] support it in part (shorter lengths, different device or material); [25] supports the fabrication description. [28] was read as an abstract only. The BTK paper [34] was confirmed as a record only.

## 7. Methods

Sound: all four matrix elements measured; temperature and field series; a self-consistent circuit model applied alike to data and simulation for the exponent. Gaps: sign convention, AC amplitude and base temperature unstated; one device; no parameter table; no uncertainties; no control for the one-sided signal. Data and code are said to be on Zenodo; the contents were not opened.

## 8. What would settle the open questions

No finding is Critical. In order of weight:

1. Repeat the low-bias matrix with left and right electronics and lock-in frequencies exchanged.
2. Measure the I-V of the Al ground path and put it into the model.
3. A length series with continuous Al leads.
4. Measure the film T_c and plot ellipse dips against I·V.
5. Publish model parameters and overlays in physical units.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: pristine interfaces via UHV lithography | established |
| B-02: pronounced nonlocal features over micrometre lengths | established |
| B-03: negative nonlocal conductance under anti-symmetric bias | established (in one of the two elements) |
| C-02: model captures the features | established, qualitatively |
| C-03: electronic and thermal contributions disentangled | established, qualitatively |
| C-04: ellipses associated with Joule heating | established; which gap closes is open (C-11) |
| C-05: role of cross-heating identified | established within the model |
| E-01: signatures of competing CAR and ECT | established in part |
| F-01: robust coupling throughout the device | established in part |
| F-02: platform for multiterminal TI hybrids | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | In-situ fabrication | 1 | Supported | none | Medium |
| A-02 | Pristine interfaces | 2 | Supported | none | Medium |
| A-03 | Ribbon and stack | 1 | Supported | none | High |
| A-04 | Conductance matrix definition | 1 | Contradicted | Minor | High |
| B-01 | Three features in the matrix | 1 | Supported | none | High |
| B-02 | Nonlocal features over 10 µm | 2 | Supported | none | High |
| B-03 | Negative nonlocal conductance, anti-symmetric | 2 | Supported | none | High |
| B-04 | Symmetric-bias patches | 2 | Partially Supported | Minor | Medium |
| B-05 | Link to superconductivity | 2 | Supported | none | Medium |
| B-06 | Onset moves with temperature | 1 | Supported | none | High |
| B-07 | No voltage division at low bias | 1 | Supported | none | High |
| C-01 | Transport model as written | 1 | Partially Supported | Minor | Medium |
| C-02 | Model captures features comprehensively | 2 | Supported | none | Medium |
| C-03 | Electronic and thermal disentangled | 2 | Supported | none | Medium |
| C-04 | Ellipses are Joule heating | 2 | Supported | none | Medium |
| C-05 | Role of cross-heating | 2 | Supported | none | Medium |
| C-06 | Exponent γ | 2 | Partially Supported | Minor | Medium |
| C-07 | Heat-transport mechanism | 2 | Partially Supported | Minor | Medium |
| C-08 | Ellipse geometry | 1 | Supported | none | High |
| C-09 | Field dependence | 2 | Partially Supported | Minor | Medium |
| C-10 | Remaining deviations | 2 | Unsupported | Minor | High |
| C-11 | Heating suppresses the local gap | 2 | Partially Supported | Minor | Medium |
| D-01 | Common resistance to ground | 2 | Supported | none | High |
| D-02 | Parasitic Josephson junction | 2 | Partially Supported | Minor | Medium |
| D-03 | Local gap at low bias | 1 | Supported | none | High |
| E-01 | Competing CAR and ECT | 3 | Partially Supported | Major | Medium |
| E-02 | Sign formula | 2 | Partially Supported | Minor | High |
| E-03 | Andreev states extend the range | 3 | Partially Supported | Minor | Medium |
| E-04 | Length exceeds coherence length | 1 | Partially Supported | Minor | High |
| E-05 | Interplay governs low bias | 3 | Partially Supported | Minor | Medium |
| F-01 | Coupling throughout the device | 2 | Partially Supported | Major | High |
| F-02 | Platform | 2 | Partially Supported | Major | Medium |
| F-03 | Background: route and limits | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Feng et al., Long-range crossed Andreev reflection in topological insulator nanowires proximitized by a superconductor, Nature Physics 21, 708 (2025); read as arXiv:2407.02383 | full_text | confirmed |
| C-002 | Tikhonov and Khrapai, Conductance measurements cannot distinguish crossed Andreev reflection from elastic co-tunneling in normal-superconductor-normal junctions, arXiv:2505.23490 | full_text | confirmed |
| C-003 | Feng et al., Reply to the Comment by Tikhonov and Khrapai, arXiv:2509.05153 | full_text | confirmed |
| C-004 | Maiani, Geier and Flensberg, Conductance matrix symmetries of multiterminal semiconductor-superconductor devices, Phys. Rev. B 106, 104516 (2022); arXiv:2205.11193 | full_text | confirmed |
| C-005 | Ibabe et al., Joule spectroscopy of hybrid superconductor-semiconductor nanodevices, Nat. Commun. 14, 2873 (2023); arXiv:2210.00569 | full_text | confirmed |
| C-006 | Hess et al., Trivial Andreev band mimicking topological bulk gap reopening, Phys. Rev. Lett. 130, 207001 (2023); arXiv:2210.03507 | full_text | confirmed |
| C-007 | Frohn et al., Proximitized Topological Insulator Charge Island Fabricated via In Situ Multi-Angle Stencil Lithography, Nano Letters 26, 13753 (2026); arXiv:2604.18736 | full_text | confirmed |
| C-008 | Blonder, Tinkham and Klapwijk, Phys. Rev. B 25, 4515 (1982); doi:10.1103/PhysRevB.25.4515 | metadata | unverified |
| C-009 | Jalil et al., Engineering Epitaxial Interfaces for Topological Insulator - Superconductor Hybrid Devices with Al Electrodes, Adv. Quantum Technol. 8, 2400343 (2025); doi:10.1002/qute.202400343 | abstract | confirmed |
| C-010 | López-Núñez et al., Superconducting penetration depth of Aluminum thin films, arXiv:2311.14119 | full_text | confirmed |
| C-011 | van Woerkom, Geresdi and Kouwenhoven, 1 minute parity lifetime of a NbTiN Cooper-pair transistor, arXiv:1501.03855 | full_text | confirmed |

Supporting quotations for sources without a deep-dive file:

- C-010, https://arxiv.org/abs/2311.14119: "Since the Al bulk coherence length is ξ0 = 1.6 µm ≫ λL ," (Sec. II).
- C-011, https://arxiv.org/abs/1501.03855: "leading to a coherence length of ξAl = 96 nm" (supplement, Al leads of 30-35 nm thickness).

## Appendix C: Limits of this review

- The Zenodo deposit and the publisher page of [28] could not be opened from the review environment; only the abstract of [28] was read, and only the record of [34].
- Preprint versions were read for [16], [25], [29], [30] and [33]; published versions may differ.
- Values read from figures carry the stated reading uncertainty; minima of g_LR and g_RL come from inverting the colour maps of the embedded images.
- The arXiv listing page of the paper was not separately checked for notices or ancillary files.
- The reciprocity remark on cross-heating and the circuit recomputation are this review's own reasoning.
