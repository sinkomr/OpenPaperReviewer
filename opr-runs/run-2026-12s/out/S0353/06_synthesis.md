# Review of "Micromagnet engineering for enhanced addressability of donor-cluster arrays in silicon"

| | |
|---|---|
| Paper | arXiv:2610.04584v1 |
| Notices on the paper | none found on the arXiv listing or the Crossref record; the publisher page was not readable |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper proposes cobalt micromagnet pairs above arrays of phosphorus donor clusters, estimates the field gradient with magnetostatic calculations, and compares a fabricated pair with scanning-NV maps. The idealized calculation holds: a recalculation reproduces a range of about 222 nm with a gradient of at least 0.45 mT/nm, which would spread electron spin frequencies over gigahertz. The experimental validation does not hold. The measured fields in Fig. 4 are about 30 to 40 times smaller than the simulated ones and the Bz panels have opposite signs, so the paper's own data do not support "general agreement". The count of over 120 qubits is a count of atoms that fit in the region, not an analysis showing they can be addressed separately. Fig. 3 also disagrees with the text by nearly a factor of two.

**In plain language.** The authors design tiny magnets meant to give each quantum bit its own radio frequency. Their computer calculation of an ideal magnet checks out. The magnet they built, as measured, is far weaker than the calculation, although the paper says the two agree. Whether 120 quantum bits could really be told apart has not been worked out.

## 2. What the paper establishes

- For ideal, uniformly magnetized cobalt blocks of the stated size, a corner gradient region about 222 nm wide at 40 nm depth (C-01, C-06), with negligible variation of By along y (C-02, confirmed here without the missing supplement), and a range that grows with thickness (C-08).
- Such a magnet would add gigahertz of spread in electron spin frequencies, far more than the 300 MHz hyperfine window (E-01, B-06).
- The basic relations and inputs used: Eq. (1), the crosstalk estimate, the 1P values, the simulated 3P probability of up to 0.73, and the 0.45 mT/nm arithmetic (A-01, A-02, A-03, A-06, B-05).
- Cobalt magnet pairs close to the design dimensions were fabricated with clean lift-off, and were magnetized in a field well above saturation (D-01, D-02).

## 3. Main problems

### 3.1 Critical

#### I-1: The measurement does not agree with the simulation (D-05, E-04, D-06, D-07, D-08)

The colour bars of Fig. 4 give, in mT: Bx −19 to +19 simulated against −0.63 to +0.46 measured; By −22 to +27 against −0.5 to +1.2; Bz −49 to +49 against −1.0 to +1.4. Measured Bz also has the opposite sign to the simulated panel. A recalculation reproduces the simulated extrema at 350 nm, and shows that the simulated Bz panel has the sign of a plane below the magnets while the NV sits above; this probably explains the sign, but not the size. The text says only that the field is "smaller" and attributes this to causes that were not tested (D-07); a 23 % loss of magnetization, as reported for unprotected cobalt [C-005], is far too small. If the maps are right and the magnetization is merely scaled down, the gradient at the qubit plane would be roughly 1/30 of the model, about 0.04 mT/nm, below the design threshold everywhere, not "at certain positions" (D-06, D-08). If instead the maps or the 350 nm height are wrong, the measurement does not test the design. Either way the validation claim in the abstract fails. Resolving it needs raw B_NV line cuts against the simulated projection, a calibrated NV height and axis, a fitted magnetization, and an M-H loop or MFM.

### 3.2 Major

#### I-2: Independent addressability of 120 qubits is not shown (E-02, E-03, A-05)

120 is 4 units × 10 clusters × 3 atoms inside 222 nm. No list of transition frequencies is given. The field varies mainly along x, so clusters in the same column get nearly the same shift. Neighbouring units are offset by at least one midrange total hyperfine (654 MHz, the design floor) while cluster values run up to 1050 MHz, so their lines can overlap. The hyperfine-only baseline of 30 qubits counts three slots per 3P cluster although Eq. (1) gives eight ESR lines, and is called an upper bound although the smaller detuning the paper invokes to reach it would also raise it (A-05). One antenna for the resulting multi-GHz band is plausible but not analysed (E-03). A Monte Carlo collision count over ESR and NMR lines with sampled hyperfine values would settle what number is usable.

#### I-3: Fig. 3 does not match the stated model (C-04)

All four panels give about 0.43 µm at the default geometry, where the text gives 222 nm, the conclusion 231 nm, the Fig. 2c contour spans about 0.23 µm and a recalculation gives 225 nm. Fig. 3d peaks near 0.32 µm, not 0.2 µm. No sampling depth and threshold tried reproduces the panels. The quoted 222 nm survives; the figure that is presented as the optimization does not support it. The script and a corrected figure would settle it.

## 4. Minor and cosmetic points

- A-04: the 3P range behind ΔA = 300 MHz could not be checked in [17].
- A-07: the Stark range 1 to 11.2 MHz/(MV/m) is for engineered 2P molecules.
- B-02: electron-mediated gates still feel the gradient; no dephasing estimate.
- B-03: ref. [27] is a study of atomic-ensemble quantum memory and contains nothing on dynamical decoupling.
- B-04: 654 MHz is the midpoint of 258 to 1050 MHz, not a median.
- B-07: nuclear data-qubit frequencies move only about 0.10 MHz per column; this may suffice at kHz NMR drive rates [C-007] but no NMR budget is given.
- C-03: the range saturates with L and W and does not keep growing.
- C-05: the 0.2 µm optimum is reproduced but Fig. 3d shows otherwise, and [31] does not give it.
- C-07: 231 nm in the conclusion against 222 nm in the body.
- C-09: the calculations are magnetostatic, not micromagnetic; B0 is never given.
- D-03: the NV height is not calibrated; the simulated fields there exceed the stated sensor range.
- D-04: raw data, NV axis and bias field are not given.
- E-05, E-06: untestable or unanalysed outlook statements.

## 6. References

[9], [11] and [22] support their use. [31] supports the material and a magnetization near 1.4 MA/m but not the 0.2 µm optimum. [21] supports a narrower statement (engineered 2P molecules). [27] does not support its use. [29] and the relevant part of [17] could not be read. [36], cited for saturation, is a Co/Si multilayer study judged from its abstract only. A donor-array study not cited by the paper estimates that about 0.08 mT/nm may suffice in its scheme and lists limits of micromagnet addressing [C-010]; it is a useful comparison for the 0.45 mT/nm criterion. The later architecture preprint [13] quotes the 120-donor figure by citing this paper, so it is not independent support [C-018].

## 7. Methods

The magnetostatic calculation is analytic and reproducible from the stated parameters for Fig. 2 and the Fig. 4 simulation. It lacks a B0 value, a check of the uniform-magnetization approximation and sensitivity to depth: by recalculation the range is 225 nm at 40 nm depth, 191 nm at 60 nm, 137 nm at 80 nm and zero at 100 nm (threshold 0.45 mT/nm, G = 0.3 µm). The NV comparison lacks calibration, raw data and a reference measurement. Frequency allocation is not analysed. Data are on request; the supplementary information cited in the text is not available.

## 8. What would settle the open questions

Smallest set for the Critical issue: (1) raw B_NV maps and line cuts against the simulated projection at a calibrated height and axis; (2) a fit of magnetization and height, with an M-H loop of a witness film or MFM of the device.

Then: (3) a corrected Fig. 3 with its script; (4) an ESR and NMR collision simulation for the 120-atom layout; (5) micromagnetic runs at the intended B0 with depth, alignment and dephasing-gradient sensitivity.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| E-01: broader frequency range than hyperfine alone | established |
| C-06: 222 nm effective range | established |
| E-02: over 120 addressable qubits | established in part |
| E-03: single-antenna multiplexing | established in part |
| D-05: measurements agree with simulations | contradicted |
| E-04: design validated by measurement | contradicted |

The first two hold for the idealized model only.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | ESR frequency set by nuclear state | 1 | Supported | — | High |
| A-02 | 1P hyperfine values | 1 | Supported | — | Medium |
| A-03 | 10 MHz detuning for <1 % error | 1 | Supported | — | High |
| A-04 | ΔA = 300 MHz from tight binding | 1 | Cannot Evaluate | Minor | Low |
| A-05 | 30 qubits is the hyperfine-only bound | 2 | Unsupported | Major | Medium |
| A-06 | 3P probability above 70 % | 1 | Supported | — | High |
| A-07 | 30 qubits readily achievable | 2 | Partially Supported | Minor | Medium |
| B-01 | Magnets do not overlap other structures | 1 | Supported | — | Low |
| B-02 | Electron dephasing matters little | 2 | Partially Supported | Minor | Medium |
| B-03 | Decoupling mitigates gradient noise | 1 | Partially Supported | Minor | Medium |
| B-04 | 654 MHz median = 23.4 mT | 1 | Partially Supported | Minor | High |
| B-05 | 0.45 mT/nm required | 1 | Supported | — | High |
| B-06 | 163.5 MHz between columns | 1 | Supported | — | High |
| B-07 | Gradient shifts electrons and nuclei by position | 2 | Partially Supported | Minor | Medium |
| C-01 | Gradients concentrate at corners | 1 | Supported | — | High |
| C-02 | y gradient negligible | 1 | Supported | — | High |
| C-03 | Range grows with L, W, T | 1 | Partially Supported | Minor | High |
| C-04 | Ranges plotted in Fig. 3 | 2 | Contradicted | Major | High |
| C-05 | Gap optimum 0.2 µm | 1 | Partially Supported | Minor | High |
| C-06 | 222 nm effective range | 2 | Supported | — | High |
| C-07 | 231 nm in conclusion | 1 | Contradicted | Minor | High |
| C-08 | Thicker magnets add qubits | 1 | Supported | — | High |
| C-09 | Micromagnetic simulations | 2 | Partially Supported | Minor | High |
| D-01 | Device dimensions | 1 | Supported | — | Medium |
| D-02 | Saturation at 8 T | 1 | Supported | — | High |
| D-03 | NV stand-off 350 nm | 1 | Partially Supported | Minor | Medium |
| D-04 | Vector components from BNV | 1 | Cannot Evaluate | Minor | Medium |
| D-05 | Measurement agrees with simulation | 2 | Contradicted | Critical | High |
| D-06 | Qubit-plane field consistent | 2 | Contradicted | Major | High |
| D-07 | Causes of weaker field | 2 | Unsupported | Major | Medium |
| D-08 | Addressability affected to some extent | 2 | Partially Supported | Major | High |
| E-01 | Broader frequency range than HF alone | 2 | Supported | — | High |
| E-02 | Over 120 addressable qubits | 2 | Partially Supported | Major | High |
| E-03 | Single-antenna multiplexing | 2 | Partially Supported | Major | Medium |
| E-04 | Design validated by measurement | 2 | Contradicted | Critical | High |
| E-05 | Critical foundation | 2 | Unsupported | Minor | High |
| E-06 | Millions of qubits | 3 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Hile et al., Sci. Adv. 4, eaaq1459 (2018) | full_text | confirmed |
| C-002 | Campbell et al., J. Phys. Chem. C 127, 6071 (2023) | full_text | confirmed |
| C-003 | Büch et al., Nat. Commun. 4, 2017 (2013) | full_text | confirmed |
| C-004 | Kranz et al., Phys. Rev. Appl. 19, 024068 (2023) | abstract | unverified |
| C-005 | Aldeghi et al., Simulation and measurement of stray fields for the manipulation of spin qubits, Nano Lett. 25, 1838 (2025) | full_text | confirmed |
| C-006 | Ding et al., Quantum storage of orbital angular momentum entanglement in an atomic ensemble, Phys. Rev. Lett. 114, 050502 (2015) | full_text | confirmed |
| C-007 | Edlbauer et al., An 11-qubit atom processor in silicon, Nature 648, 569 (2025) | full_text | confirmed |
| C-008 | Jones et al., ACS Nano 17, 22601 (2023) | abstract | confirmed |
| C-009 | Ortner and Bandeira, Magpylib: a free Python package for magnetic field computation, SoftwareX 11, 100466 (2020) | abstract | confirmed |
| C-010 | Zhang, He and Huang, An addressable and tunable module for donor-based scalable silicon quantum computing, arXiv:2412.20055 (2024) | full_text | confirmed |
| C-011 | Dumoulin Stuyck et al., Low dephasing and robust micromagnet designs for silicon spin qubits, Appl. Phys. Lett. 119, 094001 (2021) | full_text | confirmed |
| C-012 | Dovzhenko et al., Magnetostatic twists in room-temperature skyrmions explored by nitrogen-vacancy center spin texture reconstruction, Nat. Commun. 9, 2712 (2018) | abstract | confirmed |
| C-014 | Kawakami et al., Gate fidelity and coherence of an electron spin in an Si/SiGe quantum dot with micromagnet, PNAS 113, 11738 (2016) | abstract | confirmed |
| C-016 | Jaiswal et al., J. Phys.: Condens. Matter 19, 016001 (2007) | abstract | confirmed |
| C-017 | Lachance-Quirion et al., Magnetometry of micro-magnets with electrostatically defined Hall bars, Appl. Phys. Lett. 107, 223103 (2015) | abstract | confirmed |
| C-018 | Zhang et al., Scalable spin qubit architecture with donor-cluster arrays in silicon, arXiv:2509.24749 (2025) | full_text | confirmed |
| C-019 | Cheng et al., Phys. Rev. B 105, 064433 (2022) | abstract | confirmed |
| C-020 | Dijkema et al., Nat. Phys. 21, 168 (2025) | abstract | confirmed |
| C-021 | Lin et al., arXiv:2507.15554 (2025) | abstract | confirmed |
| C-022 | De Smet et al., Nat. Nanotechnol. 20, 866 (2025) | abstract | confirmed |

## Appendix C: Limits of this review

- The supplementary information was not available. The publisher version was not read; the review is of arXiv v1.
- [29] (full text), the supplement of [17], the full text of [38] and most background references were not read.
- Field values from Fig. 4 and ranges from Figs. 2 and 3 were read from the figures; raw data were not available.
- The recalculations use Magpylib with uniform magnetization and the paper's stated parameters; they test internal consistency, not the real device.
- No check of the STM, donor-incorporation or gate physics beyond the cited sources.
