# Review of "An All-van-der-Waals Qubit"

| | |
|---|---|
| Paper | arXiv:2609.14230v2 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports a transmon whose Josephson junction and shunt capacitor are a NbSe2–hBN–NbSe2 stack, wired to an Al circuit, with coherent control, coherence-time statistics, and an offset-charge study. The working qubit and the link between short Ramsey time and charge parity are established. The main reservation is that the headline times (T1 55 µs, T2E 21 µs, T2R 1.9 µs) are averages over one 10-hour window, while other cooldowns of the same device gave T1 down to about 10 µs and T2E down to about 1 µs (Fig. 3G); the abstract and conclusion do not say so. The comparison with Al qubits needs narrowing; the reduced footprint is visible but not quantified, and the stray-coupling statement is not shown. One quoted number, the 1.46 MHz Rabi frequency, disagrees with Fig. 2B (about 9.2 MHz). No claim is rated Critical. The supplementary material was not available.

**In plain language.** The researchers built a quantum bit from atom-thin crystals and showed it works and keeps its energy for tens of millionths of a second in its good runs. It did much worse in some other cool-downs of the same chip. The reason one of its timing measures is short is well explained and can be designed away. The device is visibly smaller than a conventional one, though by how much is not stated; reduced interference with neighbours is expected but not shown.

## 2. What the paper establishes

- A working all-vdW merged-element-style transmon with spectroscopy and coherent control (A-01, A-06, B-01). Fabrication is described (A-04).
- A single Cooper-pair-box parameter set (EJ/h ≈ 4.3 GHz, EC/h ≈ 0.134 GHz) reproduces the four measured transitions, and the calculated charge dispersions recompute (A-07, C-03).
- In the best or near-best cooldown the averages are as quoted; the pure dephasing times follow from them (B-04, B-08), and the echo/Ramsey contrast shows slow noise with a further channel remaining (C-01, C-02).
- The offset-charge study is done well: f03 spectroscopy interleaved with Ramsey and echo shows T2R short where parity splitting is largest and several times longer near ng ≈ 0.25 (C-04, C-05, C-06, C-09). This supports attributing the short average Ramsey time to charge sensitivity (C-07), and raising EJ/EC would remove that channel (C-08). A 160 kHz splitting predicts a decay of about 2 µs, the size observed.
- Photon shot noise is unlikely to set the echo time under any convention tried (C-11).
- The pictured qubit is smaller than the Al transmon on the same chip, by a factor of a few (D-06).
- Earlier vdW qubits reported microseconds, so tens of microseconds is a clear advance, and the platform is viable (D-04, D-08). The oxide-loss comparison holds (D-02). Cooldown variability is shown and has precedent (B-10).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Headline times are from one cooldown (B-07)

Fig. 3G gives (T1, T2R, T2E) in µs of about (52, 1.0, 35), (37, 0.17, 1.2), (10, 1.2, 2.5), (31, 1.7, 13) and (52, 1.9, 21) for cooldowns 1–5. The abstract's set matches the fifth. The text notes fluctuation between cooldowns but does not say which one Fig. 3D–F show, and the abstract and conclusion carry no condition. The statement that survives: in one 10-hour window of one cooldown the averages were 55, 21 and 1.9 µs; across cooldowns T1 ran from about 10 to 52 µs and T2E from about 1 to 35 µs. Stating the cooldown and the range would resolve it.

![Relaxation and coherence times for five cooldowns](figures/fig3g_cooldowns.png)

*Compare the fifth cooldown with the second and third. From Fig. 3G of Park et al., arXiv:2609.14230v2; cropped and enlarged.*

#### I-2: Comparison with Al qubits needs its qualifiers (D-05)

T1 of 55 µs and T2E of 21 µs lie within the range of ordinary Al devices: Al merged-element transmons with mean T1 of 10–90 µs, mean echo times of about 20–43 µs and mean Q of 0.33–2.2×10⁶ [C-011]. A benchmarking transmon had T1 49 µs, T2* 95 µs and Q = 1.29×10⁶ [C-010], about twice the Q ≈ 6.9×10⁵ here (2π × 2.0 GHz × 55 µs) and 50 times the Ramsey time. Current best devices have Q above 1.5×10⁷ [C-009]. Because the qubit is at 2 GHz, T1 alone flatters it relative to 4–6 GHz devices. The abstract does state that the Ramsey time is short and calls this not fundamental. The narrower statement: T1 and echo time, not Ramsey time, comparable to typical Al devices in favourable cooldowns. Data from the Al transmon already on the chip would settle it.

## 4. Minor and cosmetic points

- **Footprint size not stated (note on D-06, supported).** The opening is about 115 × 160 µm in Fig. 1C (about 0.2 mm square as drawn in Fig. 1D), against an Al cross about 0.42 mm across and the paper's (300 µm)² reference: about 2 to 10 times smaller in area. The factor above 100 quoted from ref. 10 is for the capacitor plate. Stated dimensions would help.
- **Stray coupling not shown (D-07).** No crosstalk measurement or capacitance simulation is in the main text. It is a reasonable expectation for a parallel-plate junction, and no other result rests on it, but the long leads in Fig. 1C carry field that was not quantified.
- **Rabi frequency (B-02, contradicted).** Fig. 2B at 0.3 V shows about 9.2 MHz (maxima every 0.11 µs; Fourier transform of rows at 2.001–2.005 GHz), not 1.46 MHz. The ratio is about 2π. No conclusion rests on it.

![Rabi chevron at 0.3 V](figures/fig2b_rabi.png)

*Count the fringes over 1 µs: a 1.46 MHz oscillation would give about 1.5 periods. From Fig. 2B of Park et al., arXiv:2609.14230v2; cropped and enlarged.*

- Histograms hold 53 (T1), 50 (T2R) and 44 (T2E) entries for 50 stated repetitions (B-05, B-06).
- Table 1's EC = 0.13 GHz gives f01 = 1.97 GHz; about 0.134 GHz is needed, and no uncertainties are given (A-05).
- The barrier is "2–3" layers in two places and "three" in another (A-03).
- The 78 µs trace is called representative but is in the top tenth (B-03).
- The first and fifth cooldown T1 points are equal within the plot (B-09).
- The chip label above the highlighted qubit's resonator reads 4.4580 GHz; the measured resonator is 6.27 GHz (A-09).
- Ref. 11 gives an upper bound of 2.8×10⁻⁵, not below 10⁻⁵ (D-01); participation in ref. 10 is 77–91 %, not above 90 % (D-03).
- The hBN shunt share (A-02), the SQUID device (A-08) and the 636 mK figure (C-10) cannot be checked; my photon-temperature estimates give 0.25–0.9 K depending on convention.
- Thermal photons on the control lines are dismissed by similarity of setups without data (C-12).

## 6. References

All 41 records exist as cited; corrections are on record for refs. 15, 16 and 35; no retraction was found. Read for use: 2, 8, 10, 11, 12, 13, 14, 23, 25, 30, 31, 35, 36, 37, 40, 41 (preprint copies). Refs. 2, 8, 12, 13, 14, 23, 25, 30, 31, 35, 37 and 40 support their use. Ref. 10 supports the loss bound and size reduction but not "participation above 90 %" as a general figure. Ref. 11 does not support 10⁻⁵. Refs. 36 and 41 support in part. The other references are background and were checked for their records only.

## 7. Methods

Sound: time-resolved coherence distributions, all five cooldowns plotted, in situ offset-charge monitoring, a one-parameter-set description of the spectrum, documented fabrication. Gaps: cooldown attribution and trace counts; no fit uncertainties; no junction area, thickness measurement or capacitance budget; on-chip Al reference not reported; supplement unavailable; data on request only.

## 8. What would settle the open questions

1. Name the cooldown behind Fig. 3D–F and tabulate all five with trace counts and setup changes (I-1).
2. Report the on-chip Al transmon in the same cooldowns (I-2, C-12).
3. State qubit dimensions and a simulated capacitance matrix, with junction area and hBN thickness (A-02, D-06, D-07).
4. Correct the Rabi frequency, EC precision, histogram counts and layer number.
5. Post the supplementary material.

No finding is Critical. Items 1 and 2 would resolve the two Major ones.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: all-vdW qubit realized | established |
| A-02: hBN gives coupling and shunting | cannot be evaluated from the material available |
| B-07: T1 55 µs, T2E 21 µs, T2R 1.9 µs | established in part |
| C-07: low Ramsey time due to charge noise | established |
| C-08: not a fundamental limitation | established |
| D-05: coherence comparable to Al qubits | established in part |
| D-06: reduced footprint | established (size not stated) |

Verdicts over 39 claims: 22 Supported, 11 Partially Supported, 1 Unsupported, 1 Contradicted, 4 Cannot Evaluate.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | all-vdW transmon realized | 2 | Supported | none | High |
| A-02 | hBN gives both coupling and shunting | 2 | Cannot Evaluate | Minor | Medium |
| A-03 | barrier thickness | 1 | Partially Supported | Minor | High |
| A-04 | fabrication by dry transfer in argon | 1 | Supported | none | High |
| A-05 | extracted EJ and EC | 1 | Partially Supported | Minor | High |
| A-06 | transitions identified | 1 | Supported | none | High |
| A-07 | 01 charge dispersion | 1 | Supported | none | High |
| A-08 | tunable SQUID device | 1 | Cannot Evaluate | Minor | High |
| A-09 | main-text data are from the pictured device | 1 | Cannot Evaluate | Minor | Low |
| B-01 | coherent Rabi control | 1 | Supported | none | High |
| B-02 | value of the Rabi frequency | 1 | Contradicted | Minor | High |
| B-03 | representative T1 | 2 | Partially Supported | Minor | High |
| B-04 | best Ramsey and echo traces | 1 | Supported | none | High |
| B-05 | T1 statistics over 10 h | 2 | Partially Supported | Minor | High |
| B-06 | Ramsey and echo statistics | 2 | Partially Supported | Minor | High |
| B-07 | headline coherence averages | 2 | Partially Supported | Major | High |
| B-08 | pure dephasing times | 1 | Supported | none | High |
| B-09 | longest T1 in fifth cooldown | 1 | Partially Supported | Minor | High |
| B-10 | cooldown variability as in conventional qubits | 2 | Supported | none | Medium |
| C-01 | low-frequency noise dominates | 1 | Supported | none | High |
| C-02 | non-refocusable channels remain | 1 | Supported | none | High |
| C-03 | calculated 0–3 dispersion | 1 | Supported | none | High |
| C-04 | measured fluctuations match dispersion | 2 | Supported | none | High |
| C-05 | T2R follows offset charge | 2 | Supported | none | High |
| C-06 | Ramsey limited by quasiparticle tunneling | 2 | Supported | none | Medium |
| C-07 | low Ramsey time due to charge noise | 2 | Supported | none | Medium |
| C-08 | not a fundamental limitation | 1 | Supported | none | High |
| C-09 | echo time insensitive to offset charge | 1 | Supported | none | Medium |
| C-10 | photon temperature needed | 1 | Cannot Evaluate | Minor | Medium |
| C-11 | photon shot noise unlikely | 1 | Supported | none | Medium |
| C-12 | control-line thermal photons unlikely | 1 | Partially Supported | Minor | Medium |
| D-01 | hBN loss tangent | 1 | Partially Supported | Minor | High |
| D-02 | hBN loss versus oxides | 1 | Supported | none | High |
| D-03 | hBN capacitors shrink footprint | 1 | Partially Supported | Minor | High |
| D-04 | all-vdW coherence was an open challenge | 2 | Supported | none | High |
| D-05 | coherence comparable to Al qubits | 2 | Partially Supported | Major | Medium |
| D-06 | reduced device footprint | 2 | Supported | none | Medium |
| D-07 | suppressed stray coupling | 2 | Unsupported | Minor | Medium |
| D-08 | vdW as a viable qubit platform | 2 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | J. Balgley et al. (arXiv:2512.08059) | full_text | confirmed |
| C-002 | J. I.-J. Wang et al. (doi:10.1038/s41563-021-01187-w) | full_text | confirmed |
| C-003 | A. Antony et al. (doi:10.1021/acs.nanolett.1c04160) | full_text | confirmed |
| C-004 | C. Deng et al. (doi:10.1063/1.4863686) | full_text | confirmed |
| C-005 | X. Y. Jin et al. (doi:10.1103/PhysRevLett.114.240501) | full_text | confirmed |
| C-006 | J. Koch et al. (doi:10.1103/PhysRevA.76.042319) | full_text | confirmed |
| C-007 | K. Serniak et al. (doi:10.1103/PhysRevApplied.12.014052) | full_text | confirmed |
| C-008 | D. Ristè et al. (doi:10.1038/ncomms2936) | full_text | confirmed |
| C-009 | M. P. Bland et al. (doi:10.1038/s41586-025-09687-4) | full_text | confirmed |
| C-010 | J. J. Burnett et al. (doi:10.1038/s41534-019-0168-5) | full_text | confirmed |
| C-011 | H. J. Mamin et al. (doi:10.1103/PhysRevApplied.16.024023) | full_text | confirmed |
| C-012 | J. Balgley et al. (doi:10.1103/3ssz-jjt6) | full_text | confirmed |
| C-013 | P. V. Klimov et al. (doi:10.1103/PhysRevLett.121.090502) | full_text | confirmed |
| C-014 | S. Schlör et al. (doi:10.1103/PhysRevLett.123.190502) | full_text | confirmed |
| C-015 | A. D'Elia et al. (arXiv:2509.17160) | full_text | confirmed |
| C-016 | P. Krantz et al. (doi:10.1063/1.5089550) | full_text | confirmed |

## Appendix C: Limits of this review

- Supplementary Figs. S1–S8, Table S2 and Sec. 6 were not available (not in arXiv v2, its ancillary files or v1).
- Published versions of the journal references were not opened; arXiv preprints were read, mostly at the passages found by text search.
- Every source the review relies on was opened (Appendix B). The paper's other references were checked for their records only.
- The correction to ref. 35 was not opened.
- Values from plots carry reading uncertainty of roughly 5 % on log axes; no raw data were available.
- The capacitance and photon-temperature estimates rest on assumed hBN permittivity, layer thickness and dispersive-shift convention.
- No person has checked this draft.
