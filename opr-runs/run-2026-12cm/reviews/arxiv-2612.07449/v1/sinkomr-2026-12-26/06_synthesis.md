# Review of "All-electrical quantum control of a silicon MOS qubit array via intrinsic spin-orbit coupling"

| | |
|---|---|
| Paper | arXiv:2612.07449, v1 |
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

The paper reports that the ordinary gates of a four-dot Si-MOS array can drive single spins through the weak interface spin-orbit coupling, without micromagnet or antenna, and that loading more electrons can speed up the drive. The central demonstration holds: gate-driven Rabi oscillations and benchmarked gates are shown, and the sevenfold Rabi speed-up from one to five electrons at one site is clear. Several quantitative statements built on it do not match the paper's own figures or cited sources. The one-electron RB fidelity quoted as 95.80 % is about 98.0 % on the data plotted, and 1.03 MHz is several to many times slower than the published drives it is said to approach. Gate- and antenna-driven fidelities are comparable over the array, though not within the stated 0.5 % at site P3. The extension to dense multiqubit devices has not been tested. The most important item to settle is the one-electron benchmarking, because it sets the size of the advertised fidelity gain.

**In plain language.** The researchers flip tiny electron spins in a silicon chip using only the wires already there to hold the electrons, and this works. Putting five electrons in one spot instead of one makes the flipping much faster there. Some of the numbers comparing how accurate and how fast this is do not agree with the paper's own graphs or with earlier work. Whether it works on a large chip has not been shown.

## 2. What the paper establishes

- Gate-driven coherent control without a micromagnet, at four sites of one device (B-01, B-02). A leakage route through the antenna line cannot account for the five-electron rate (estimate under B-01).
- At P1, gate-drive Rabi frequencies of 0.14, 0.26 and 1.03 MHz and antenna values of 0.54, 0.58 and 2.11 MHz, which recompute from the quoted π/2 times (B-03, B-04); the antenna drive itself has an electric component (B-06).
- The speed-up is site dependent, and the ratios follow from Fig. 3 (B-08); occupancy is a per-site setting (D-13, E-03).
- T1 and echo time fall with occupancy at P1, and T1 varies widely between sites (C-01, C-02, C-06).
- A best gate-driven GST fidelity of 99.53 ± 0.14 % (D-10), and gate-driven fidelities comparable with antenna-driven ones across the array (D-11).
- Device, field orientation and candidate mechanisms are described consistently with the sources opened (A-01, A-04, A-05, B-09, E-04, E-05).
- Done well: antenna and gate drive compared on the same qubits and charge states; the display rescaling of the RB curves is disclosed; limits on separating drift from dephasing are stated.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The one-electron benchmarking and the size of the fidelity gain (D-01, D-05)

The points and curves of Fig. 4a are vector data. A fit of Apᵐ + c gives Clifford fidelities of 98.05 ± 0.20, 98.60 ± 0.05 and 98.45 ± 0.10 % for one, three and five electrons; the text gives 95.80, 98.51 and 98.50 %. Only the first disagrees, by far more than the reading or fit error. On the plotted data the primitive fidelity goes from about 98.96 to 99.17 % between one and five electrons. The abstract's 96.09 → 99.50 % is the GST X-gate pair; no interval or fit quality is given for its one-electron member, and it implies about four times the error of the plotted RB run. The quoted 95.80 % may be the fitted decay parameter entered as a fidelity (p ≈ 0.961), which the material cannot settle. The gain may be real, but its size is not established. Raw RB data and repeated, interleaved RB and GST at both occupancies would settle it.

![One-electron randomized benchmarking data with the fitted decay and the decay implied by the quoted fidelity](figures/rb_1e_decay.png)

*The points follow p = 0.961. The black curve is the best curve with p fixed at 0.916, the value the quoted 95.80 % implies (amplitude and offset refitted). From Fig. 4a of N. D. Johnson et al., arXiv:2612.07449v1; redrawn from the figure's vector data, one-electron set only, offset removed and normalized, with the comparison curve added.*

#### I-2: Speed compared with other electrical drives (B-07)

The paper says 1.03 MHz approaches micromagnet EDSR in Si/SiGe [1, 30] and degeneracy-point EDSR in Si-MOS [43] (p. 4), and summarizes this as comparable to micromagnet-assisted EDSR (p. 2). The arXiv versions of those works report 16.6 MHz [C-001], 3.1–5.0 MHz [C-002] and, for the degeneracy-point device, 81 MHz near the degeneracy and 7 MHz away from it [C-003]. These were measured at different drive amplitudes. A comparison per unit drive, if that was meant, is not given in the main text and may be in the missing Supplementary Section S8. Stating the compared values and drive conditions, or removing the comparison, would settle it.

#### I-3: Extension to dense multiqubit devices (E-01)

One four-site device was operated one qubit at a time. No two-qubit gate, simultaneous drive or neighbour-error measurement is shown; each site needed its own choice of gate and occupancy; microwaves still reach the gate through a bias tee. What is shown is that micromagnet and antenna are not needed for single-qubit control here. Simultaneous and two-qubit operation with loaded neighbours would test the rest.

## 4. Minor and cosmetic points

- D-12: "within ∼0.5%" of the antenna gates at every site does not hold at P3, where Fig. 4b gives 99.78 → 99.11 % (X) and 99.59 → 98.59 % (Y), antenna → gate: gaps of 0.67 and 1.00 percentage points and 3.5–4 times the error. Say "within about 1 %". The wider statement that the two drives are comparable stands (D-11).
- D-14: "At other sites, the single-electron configuration remains optimal" (pp. 2, 7) is wrong for P3, which is best at three electrons.
- D-07: the plotted process matrices have shifts of about 0.1 that no physical channel with 99.5 % fidelity can have; one translation gauge explains them. Fidelities are unaffected by it, but the matrices should be re-gauged or fitted with a CPTP constraint.
- D-08: "less than 0.0049% of the total infidelity" conflicts with a rotation error of about 0.02 rad in the plotted matrices (about 1 % of the infidelity). Possibly a unit slip for 0.0049 percentage points.
- D-06, D-04: average gate fidelity is gauge-dependent [C-004, C-005]; name the metric and report model violation.
- B-12: the electrical Rabi frequencies are 0.14–1.03 MHz, not 0.5–2 MHz. With 2 MHz spacing, a neighbour seeing the same amplitude as P1 would be flipped with probability about 0.2 by a 1.03 MHz π/2 pulse; crosstalk was not measured.
- B-05: the equal-power comparison assumes linear response and equal line loss.
- C-03: "more than doubles" is the echo-time ratio; the T2* ratio rises about elevenfold.
- C-04: the P1 rise in T2* is about 2σ.
- C-05: charge noise is a reasonable but untested explanation of T2*.
- D-02: RB does not order three and five electrons as the quality factor does.
- D-03: Tπ/2/T2Hahn is not an estimate of gate error.
- E-02: on-chip microwave near fields do not extend over a wavelength.
- A-02: Fig. 1b does not show an empty-dot region clearly at every site.
- A-03, B-10, B-11, D-09: rest on supplementary material that is not in the preprint.
- Cosmetic: the text cites Fig. 3d and 3f where panels 3e and 3g are meant.

## 5. Concerns raised at intake

None (standard review; the question could not be asked).

## 6. References

Refs [28], [36], [37], [44], [47] and [16] support their uses as far as checked. Refs [1] and [43] do not support the speed comparison, and [30] only as to order of magnitude. All were read as arXiv versions. Most other references were not checked.

## 7. Methods

The Rabi, T1 and echo measurements are adequate for the trends they show. Gaps: no power-linearity or line-transmission data; T2* without repeats; RB without sequence number or uncertainties and with a one-electron value at odds with its plot; GST without goodness of fit, named metric or physicality check; data on request only and no supplement.

## 8. What would settle the open questions

Smallest set for the Major findings: items 1–3.

1. Raw RB data and fit output for all three occupancies, or a corrected number (I-1).
2. GST report with intervals and model violation at one and five electrons (I-1).
3. A corrected speed comparison and narrower wording on scaling (I-2, I-3).
4. Simultaneous and neighbour-loaded benchmarking.
5. The supplement, with line transmission and leakage data.
6. Rabi frequency against power and field angle.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: gates drive spins through intrinsic SOC | established |
| B-02: all four qubits driven electrically | established |
| B-03: 0.14 → 1.03 MHz at P1 | established |
| D-05: fidelity 96.09 → 99.50 % | established in part |
| D-10: up to 99.53 % | established |
| D-11: comparable to antenna gates | established |
| E-01: extends directly to dense devices | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | device | 1 | Supported | none | High |
| A-02 | occupancy assignment | 1 | Partially Supported | Minor | Medium |
| A-03 | line matching | 1 | Cannot Evaluate | Minor | Medium |
| A-04 | Dresselhaus-like interface SOC | 1 | Supported | none | Medium |
| A-05 | field along [110] | 1 | Supported | none | Medium |
| B-01 | all-electrical control through intrinsic SOC | 2 | Supported | none | Medium |
| B-02 | four qubits driven | 2 | Supported | none | High |
| B-03 | gate-drive Rabi frequencies at P1 | 2 | Supported | none | High |
| B-04 | antenna Rabi frequencies | 1 | Supported | none | High |
| B-05 | gate versus antenna efficiency | 2 | Partially Supported | Minor | Medium |
| B-06 | antenna drive has an electric part | 2 | Supported | none | High |
| B-07 | comparison of drive speed with published EDSR | 2 | Contradicted | Major | Medium |
| B-08 | site dependence of the enhancement | 2 | Supported | none | High |
| B-09 | candidate mechanisms | 1 | Supported | none | Medium |
| B-10 | independence of drive gate | 2 | Cannot Evaluate | Minor | Low |
| B-11 | no parasitic leakage | 2 | Cannot Evaluate | Minor | Medium |
| B-12 | spectral site selectivity | 2 | Partially Supported | Minor | Medium |
| C-01 | T1 and T2Hahn at P1 | 1 | Supported | none | High |
| C-02 | consistency with stronger SOC | 1 | Supported | none | Medium |
| C-03 | quality-factor increase | 1 | Partially Supported | Minor | High |
| C-04 | T2* rise read as noise suppression | 2 | Partially Supported | Minor | Medium |
| C-05 | charge noise limits T2* | 2 | Partially Supported | Minor | Medium |
| C-06 | T1 spread between sites | 1 | Supported | none | High |
| D-01 | RB Clifford fidelities | 2 | Contradicted | Major | High |
| D-02 | RB ordering follows quality factor | 1 | Partially Supported | Minor | High |
| D-03 | decoherence per gate estimate | 1 | Partially Supported | Minor | Medium |
| D-04 | GST fidelities at five electrons | 2 | Partially Supported | Minor | Medium |
| D-05 | fidelity rise from 96.09 to 99.50 % | 2 | Partially Supported | Major | Medium |
| D-06 | fidelities from gauge-invariant metrics | 1 | Partially Supported | Minor | High |
| D-07 | plotted process matrices | 2 | Partially Supported | Minor | High |
| D-08 | coherent errors below 0.0049 % of infidelity | 2 | Contradicted | Minor | Medium |
| D-09 | drive-induced drift | 1 | Cannot Evaluate | Minor | Medium |
| D-10 | fidelity up to 99.53 % | 2 | Supported | none | Medium |
| D-11 | comparable to antenna-driven gates | 2 | Supported | none | Medium |
| D-12 | within 0.5 % at every site | 2 | Contradicted | Minor | High |
| D-13 | best occupancy per site | 1 | Supported | none | High |
| D-14 | single electron optimal at other sites | 2 | Contradicted | Minor | High |
| E-01 | direct extension to dense devices | 2 | Partially Supported | Major | High |
| E-02 | field confinement | 1 | Partially Supported | Minor | Medium |
| E-03 | occupancy as a calibration knob | 2 | Supported | none | High |
| E-04 | simpler process flow | 1 | Supported | none | Medium |
| E-05 | path to large-scale processors | 2 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Yoneda et al., A quantum-dot spin qubit with coherence limited by charge noise and fidelity higher than 99.9%, Nature Nanotechnology 13, 102 (2018) | full_text | confirmed |
| C-002 | Kawakami et al., Electrical control of a long-lived spin qubit in a Si/SiGe quantum dot, Nature Nanotechnology 9, 666 (2014) | full_text | confirmed |
| C-003 | Gilbert et al., On-demand electrical control of spin qubits, Nature Nanotechnology 18, 131 (2023) | full_text | confirmed |
| C-004 | Proctor et al., What Randomized Benchmarking Actually Measures, Physical Review Letters 119, 130502 (2017) | full_text | confirmed |
| C-005 | Nielsen et al., Gate Set Tomography, Quantum 5, 557 (2021) | full_text | confirmed |
| C-006 | Blume-Kohout et al., A Taxonomy of Small Markovian Errors, PRX Quantum 3, 020335 (2022) | full_text | confirmed |
| C-007 | Jock et al., A silicon metal-oxide-semiconductor electron spin-orbit qubit, Nature Communications 9, 1768 (2018) | full_text | confirmed |
| C-008 | Tanttu et al., Controlling spin-orbit interactions in silicon quantum dots using magnetic field direction, Physical Review X 9, 021028 (2019) | full_text | confirmed |
| C-009 | Veldhorst et al., An addressable quantum dot qubit with fault-tolerant control-fidelity, Nature Nanotechnology 9, 981 (2014) | full_text | confirmed |
| C-010 | Leon et al., Coherent spin control of s-, p-, d- and f-electrons in a silicon quantum dot, Nature Communications 11, 797 (2020) | full_text | confirmed |
| C-011 | Leon et al., Bell-state tomography in a silicon many-electron artificial molecule, Nature Communications 12, 3228 (2021) | full_text | confirmed |
| C-012 | Steinacker et al., Industry-compatible silicon spin-qubit unit cells exceeding 99% fidelity, Nature 646, 81 (2025) | full_text | confirmed |

## Appendix C: Limits of this review

- The supplementary material (Figs S1, S3, S4; Tables S2, S3; Sections S2, S4, S6–S10) was not in the preprint or its ancillary files.
- Raw data and code were not available.
- Values from Figs 4a–d were taken from the PDF's vector graphics; they are as accurate as the graphics, not the underlying data.
- Sources were read as arXiv versions; published versions were not opened.
- Most background references were not checked.
- The physicality bound under D-07 and the estimates under B-01, B-12 and D-08 are this review's own calculations.
