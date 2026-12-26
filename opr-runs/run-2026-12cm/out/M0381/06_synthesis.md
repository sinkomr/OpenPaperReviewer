# Review of "Ultrahigh-Q resonances from stabilized exceptional points"

| | |
|---|---|
| Paper | arXiv:2611.38155v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all (four sources as abstracts only) |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper couples two 16-node topological LC chains, one with gain and one with loss, and reports that exceptional points in this network narrow a resonance to Q = 3.2 × 10^5 (E-05, D-01), against 88 for a passive node, and that the band gap keeps that line stable against gain noise (B-04, E-04). The circuit model and its eigenvalue algebra hold up and were reproduced. A sharp driven feature was measured. What is not shown is that the band gap produced it: the paper's own model predicts about a twofold advantage over the two-node control, about eighteenfold is reported, and the gapless lattice that would test this was only simulated (E-01). Linewidth stability, a central claim, was not measured (E-04).

**In plain language.** The authors built an electronic circuit that rings very cleanly when driven. They explain this with a special property of its network layout. The measurements do not yet separate that explanation from careful fine-tuning of the amplifiers, and do not show how steady the ringing is over time.

## 2. What the paper establishes

- The model: Q set by the real part of the dominant eigenvalue (A-01), three exceptional points at the stated couplings (A-02), a dimer broadening coefficient of 1/2 (A-03), about 0.24 to 0.28 for a gain fluctuation at the coupling node of the lattice (A-04), a gain-insensitive point (A-05), and the strong response going into frequency for real perturbations (A-06). Couplings, exceptional points and coefficients were recomputed from the stated component values.
- In the model, a gapless lattice broadens more than a single resonator (B-03).
- A passive node has Q = 88 (D-02) and a single node with gain about 780 (D-03); these lines are well sampled.
- The supplement derives the model in enough detail to reconstruct it, states the neighbour-node and reactive terms, and documents node trimming and component preselection.

## 3. Main problems

### 3.1 Critical

#### I-1: The enhancement is not attributed to the mechanism (E-01, E-05)

At equal gain noise, Eqs. (4) and (5) give Q ∝ 1/|η|: about 2.1 times over the dimer (1.4 with the paper's simulated disorder profile) and 4 times over one node. Reported: about 18 and 410. The paper's own simulated medians differ by about 3 (Fig. 4b). The three circuits were tuned separately (drive 88 mV against 1.15 V), the gapless lattice was not built, and the operating coupling of 4.18 nF lies below all the model's exceptional points. "Orders of magnitude" comes from gain compensation and tuning; the share due to band structure is not measured. **Resolves it:** a built c1 = c2 lattice, all circuits tuned and sampled by one protocol, with injected gain noise.

#### I-2: Linewidth stability was not measured (E-04)

The stability evidence is Allan deviation of voltage amplitudes at one frequency (Ext. Data Fig. 1) and smooth reconstructed spectra (Fig. S4). No width or peak frequency of the narrow line is followed over time or repeats, and no earlier stability figure is compared with. In the model the frequency responds much more strongly than the width, so the line may wander. **Resolves it:** at least 50 successive sweeps or ring-downs of lattice and dimer, with width and centre distributions.

### 3.2 Major

#### I-3: The value of Q and the record claim rest on one undersampled sweep (D-01, F-01)

Q = 3.2 × 10^5 is a 0.62 Hz width, read from a sweep with 0.5 Hz steps and one point above the half-power level. It is the half-power width of a Lorentzian fitted to |Z|, as Methods states. A single-pole |Z| line fits the digitised points better and allows any narrower width, so the sweep bounds the width (under about 1 Hz, if the high point is real) but does not measure it. No uncertainty, repeat or operating condition is given; the other sweeps give 1.24 × 10^5. An order of 10^5 is the supported statement. **Resolves it:** 0.05 Hz steps, complex fit, repeats, or ring-down.

![Lattice impedance sweep with one point near the peak](figures/fig5c.png)

*What to look at: a single point above half power. From Fig. 5c of Sahin et al., arXiv:2611.38155v1; cropped.*

#### I-4: Protection against disorder holds only for a restricted kind of noise (B-01, B-02, B-04)

Node 32, also a gain node, carries real weight +0.80 against -0.28 on node 17. The lattice beats the dimer for the chosen profile exp(-10 d/8) (spread ratio 0.72, reproduced) but not for α = 5 (1.03) or for independent, equal gain noise on all gain nodes (1.71); a common change of all gains moves both equally. The profile is said to match measurement. Fig. S6a, which omits node 32, peaks at node 17; Fig. S6b shows the largest voltage fluctuation on node 32, which the paper ascribes to the drive holding node 17. At the simulation operating points, reactive noise enters the lattice linewidth about twice as strongly as the dimer's. The supplement states these terms; the abstract does not carry them. **Resolves it:** measured per-converter noise, and noise injection at nodes 17, 32 and the varactors.

#### I-5: Gain-loss balance and the exceptional point in the circuit are not established (C-02, E-02)

With the stated loads and 2 mS series term, loss is 5.70 mS and gain 3.56 mS, a net loss, not a slight excess of gain; the measured pseudo-spectra instead show gain well above loss, which the paper calls an intentional imbalance. The spectra are uncalibrated and the transition is marked by guide lines. **Resolves it:** measured effective admittance of gain and loss nodes, and calibrated eigenvalues against κ.

#### I-6: Why the dimer is limited is not shown (D-05)

The explanation by strong eigenvalue fluctuation cites a 750 Hz range in reconstructed spectra while the measured dimer line is 11 Hz wide. No time record exists. **Resolves it:** repeated dimer sweeps at matched drive.

#### I-7: Scope claims go beyond the evidence (F-04, F-05)

Other platforms and GHz operation are not modelled with their noise, though the Outlook says the GHz step remains to be demonstrated. "Design rather than material perfection or environmental control" stands for material loss only: the sharp line needed trimming, preselected parts and a setting lost with about 10 mV of drive change, and the band-structure attribution is I-1. **Resolves it:** a platform-specific analysis and a test without retuning over time and temperature.

## 4. Minor and cosmetic points

- C-01: No before-and-after node frequencies are shown.
- C-03: Shown for a few nodes at 0.2 and 1 V; the κ and operating point are not given.
- C-04: Cable, input and stray capacitance in parallel with the 1 MΩ shunt is not accounted for, so absolute |Z| is likely overstated.
- D-04: An 11 Hz width from points about 10 Hz apart, selected as the best of three amplitudes, without uncertainty.
- D-06: The peak is clear; its Q rests on about three points and has no uncertainty.
- D-07: Both sweeps pass through (4.18 nF, 88 mV); nothing shows the shared spectrum was acquired twice.
- E-03: The ratio's Allan deviation is lowest at κc among five couplings; drive frequency is unstated and the correlation explanation untested.
- F-02: Cannot be judged: the one source, from 1996, was readable only as an abstract (a prototype at Q = 100; performance bounds not given there).
- F-03: [101] is about heating in shaken optical lattices; the abstracts of [99] and [100] do not say this.

## 6. References

[101] does not support the statement that active elements are the main source of time-dependent disorder. [99] and [100] were read as abstracts only and do not state it; the full texts may. [40] was read as an abstract only, which mentions performance bounds and reports one 1996 prototype at Q = 100. [32], [71] support their use; [72] supports it in part. Friedt and Carry [31] (abstract) describes gain-type Q increase. The other references were not checked.

## 7. Methods

Sound: the circuit and eigenvalue model, the detailed supplement, component preselection and node trimming, two-channel acquisition, and the single-node linewidth. Gaps: undersampled peak fits without uncertainty; a 1 MΩ shunt read without accounting for stray capacitance, so absolute |Z| is doubtful (C-04); no matched or gapless control; a disorder profile the results depend on; nominal rather than measured gain and loss; amplitude rather than linewidth stability; data promised on publication only.

## 8. What would settle the open questions

1. Build the gapless lattice and tune it, the dimer and the topological lattice by one protocol (smallest set with item 2, resolves the Critical findings).
2. Repeated finely stepped sweeps or ring-downs giving width and centre with uncertainties over time.
3. Calibrated noise injection into single converters and varactors.
4. Measured effective admittance of gain and loss nodes; calibrated impedance chain.
5. Deposit raw sweeps and fit code.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-04: Band gap suppresses gain broadening | established in part |
| D-01: Lattice Q of 3.2e5 | established in part |
| D-02: Passive resonator Q | established |
| E-01: Band gap is the origin | not established |
| E-04: Linewidth stability | not established |
| E-05: Orders of magnitude despite noise | not established |
| F-01: Highest Q for a discrete network | established in part |
| F-04: Universality and GHz route | established in part |
| F-05: Design rather than material or environment | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Q and the real part of the eigenvalue | 1 | Supported | none | High |
| A-02 | Three exceptional points | 2 | Supported | none | High |
| A-03 | Dimer broadening coefficient | 2 | Supported | none | High |
| A-04 | Lattice broadening coefficient at EPc | 2 | Supported | none | High |
| A-05 | Gain-insensitive point | 2 | Supported | none | High |
| A-06 | Strong EP response goes into frequency at EPc | 2 | Supported | none | High |
| B-01 | Simulated disorder ranking | 2 | Partially Supported | Major | High |
| B-02 | Disorder profile matches measurement | 2 | Unsupported | Major | Medium |
| B-03 | Gapless lattice broadens more | 2 | Supported | none | Medium |
| B-04 | Band gap suppresses gain broadening | 2 | Partially Supported | Major | High |
| C-01 | Node frequency tuning | 1 | Unsupported | Minor | Medium |
| C-02 | Gain-loss balance | 2 | Contradicted | Major | Medium |
| C-03 | No self-oscillation | 1 | Partially Supported | Minor | Medium |
| C-04 | Impedance from the 1 MΩ shunt | 1 | Unsupported | Minor | Medium |
| D-01 | Lattice Q of 3.2e5 | 3 | Partially Supported | Major | High |
| D-02 | Passive resonator Q | 1 | Supported | none | High |
| D-03 | Single node with gain | 1 | Supported | none | High |
| D-04 | Dimer Q | 2 | Partially Supported | Minor | Medium |
| D-05 | Cause of the dimer limit | 2 | Unsupported | Major | Medium |
| D-06 | Sharp optimum in κ and drive | 2 | Partially Supported | Minor | Medium |
| D-07 | Two sweeps reproduce Qmax | 2 | Unsupported | Minor | Medium |
| E-01 | Band gap is the origin | 3 | Unsupported | Critical | High |
| E-02 | EPc seen in measured spectra | 2 | Partially Supported | Major | Medium |
| E-03 | Least noisy at the most sensitive coupling | 2 | Partially Supported | Minor | Medium |
| E-04 | Linewidth stability | 3 | Unsupported | Critical | High |
| E-05 | Orders of magnitude despite noise | 3 | Unsupported | Critical | Medium |
| F-01 | Highest Q for a discrete network | 3 | Partially Supported | Major | Low |
| F-02 | Prior limit of Q-enhanced filters | 2 | Cannot Evaluate | Minor | Low |
| F-03 | Source of the dominant disorder | 1 | Unsupported | Minor | Medium |
| F-04 | Universality and GHz route | 2 | Partially Supported | Major | Medium |
| F-05 | Design rather than material or environment | 3 | Partially Supported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Kuhn et al. 1996 | abstract | confirmed |
| C-002 | Sun and Eckardt 2020 (arXiv) | full_text | confirmed |
| C-003 | Li et al., PRL 2023 | abstract | confirmed |
| C-004 | Li et al., Sci. Adv. 2023 | abstract | confirmed |
| C-005 | Wang et al. 2020 (arXiv) | full_text | confirmed |
| C-006 | Lau and Clerk 2018 (arXiv) | full_text | confirmed |
| C-007 | Goryachev et al. 2012 (arXiv) | full_text | confirmed |
| C-008 | Friedt and Carry 2007 | abstract | confirmed |
| C-009 | Zhao et al. 2025 (arXiv) | full_text | confirmed |
| C-010 | Petersan and Anlage 1998 (arXiv) | full_text | confirmed |

## Appendix C: Limits of this review

- No raw data or code; Fig. 5c and Fig. S6 values were read from the rendered figures, so digitised numbers are approximate.
- The model was reconstructed from the stated circuit; measurement-chain capacitance in the actual floating configuration is unknown.
- References [40], [99], [100], [31] read as abstracts only; arXiv copies were read for others, not the published versions. Most of the reference list was not checked.
- No systematic survey of prior discrete-network Q values (F-01).
- [86] was opened (arXiv) without a deep-dive: it treats dissipation engineering and bears only loosely on the gain-loss lattice list it belongs to.
- No human has checked this review.
