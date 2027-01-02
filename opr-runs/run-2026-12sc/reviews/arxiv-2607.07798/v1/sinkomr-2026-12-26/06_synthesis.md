# Review of "Observation of coherent flux-charge interaction in a gate-tunable fluxonium"

| | |
|---|---|
| Paper | arXiv:2607.07798, v1 |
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

The paper drives a gate-tunable InAs-nanowire fluxonium through its gate and shows that this excites the 0-2 transition at exactly half a flux quantum, where parity forbids a capacitive drive. That central observation holds, with good null controls, as do the Rabi fringes under gate drive and a point where the 0-2 frequency is stationary in gate voltage while the gate still couples. The one substantial conclusion that needs narrowing is that operating there reduces the device's noise susceptibility: the frequency is stationary there, but no coherence comparison is made, and the only Ramsey time at that point is 144 ns. Quantitatively the paper is thinner than it is qualitatively: it reports no coupling rate, its fitted relative drive strengths differ from its own device numbers by factors of about 2 and 5 (the latter assuming equal line transmission), and its one-parameter model misses the measured gate tuning by 60 MHz to about 0.2 GHz. Of 34 claims, 26 are Supported and 8 Partially Supported.

**In plain language.** The authors use a voltage on a small gate to shake the strength of a superconducting junction, and this moves the circuit between two states that an ordinary microwave signal cannot connect. The experiment showing this is convincing. The suggestion that their chosen operating voltage also protects the circuit from noise has not been tested.

## 2. What the paper establishes

- A gate-line drive produces a transition that a capacitive drive cannot, at half flux, in spectroscopy and in pulsed measurements (A-05, A-06, B-01 to B-04, B-06, C-08, D-02). Changing only the excitation line, on the same device at the same flux, is a well-chosen control. The missing single column at 0.500 flux in the control panels is visible on enlargement.
- The transition can be driven coherently (D-01).
- The 0-2 frequency has a minimum in gate voltage where the zero-flux frequency is still changing quickly, so the minimum is not from a flat EJ(VG) (C-05, C-06, D-05), as the model of Fig. 3a predicts in form (C-01 to C-03).
- Fringe positions in the data and in the simulation are related by a single amplitude scale, about 8 GHz/V, to within about 3%, which supports a drive linear in amplitude (D-04).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The noise-protection benefit is not measured (E-01)

The conclusions say the gate-insensitive point allows the critical-current noise susceptibility of hybrid devices to be reduced. Fig. 3e shows that the frequency is stationary there, which establishes that its first-order slope against gate voltage, and by the chain rule against EJ, vanishes; this is the authors' best answer and it holds for that narrower statement. It does not show that the device dephases less. The only dephasing data are one Ramsey trace at that point, T2R = 144 ns with T1 about 6.6 us (Fig. 7), so pure dephasing dominates at the protected point. No coherence time is given anywhere else in gate voltage. A study of gatemons found no appreciable difference in relaxation and dephasing times between a gate sweet spot and a sloped point (arXiv:2412.11611v1, C-004), so the benefit cannot be assumed from the spectrum. Ramsey and echo times versus gate voltage across the stationary point would settle it.

## 4. Minor and cosmetic points

- Model misfit (C-09): with the paper's EC and EL no EJ gives f02 below 3.555 GHz, but 3.615 GHz is measured; near the EJ maximum the gap is about 0.2 GHz (pairing two sweeps, so drift could contribute there). The paper's own fit (Fig. 6, right) misses both f01 and f02 by about 0.15 GHz at the upper end of its range. The caption calls this slight.
- Drive calibration (D-03): eps/r_n = 0.067 against 0.14 from (dEJ/dVG)/(2e|beta_G|/h); r_n = 1.3 against |beta_G/beta_D| = 0.26 (assuming equal line transmission). No coupling rate is quoted.
- dEJ/dVG near zero at the flat point of Fig. 2 is inferred, not measured (B-05).
- The second stationary point (a maximum of f02) is not seen; the line vanishes there (C-07).
- "Comparable to standard values": true of T1; T2R is short against gatemon values (D-07).
- The closing abstract sentence reads more broadly than what is shown, a classical parametric drive; the conclusions state this limit (E-02).
- Two of the three near-term applications are prospects only (E-03).
- Notes, not findings: 76 GHz/V is reproducible from Fig. 3b but has no stated method or uncertainty (C-04); T2R is only three times the pulse length, enough for the fringe comparison (D-06).
- No data or code availability statement; one device; no error bars.
- Uncited related analysis of ac gate modulation of EJ: arXiv:2304.08469 (C-005).

## 6. References

[24] supports the Hamiltonian term and the order of magnitude of the quoted rate. [15] gives the framework for the premise but does not state it (supports in part). [29] and [30] report voltage-tunable devices as cited. All four were read as arXiv versions.

## 7. Methods

The selection-rule controls are sound. Gaps are in quantitative calibration of the two drive lines, in testing the single-harmonic junction model, in coherence characterization, and in uncertainties and data availability.

## 8. What would settle the open questions

1. T2 Ramsey and echo versus gate voltage across VG* (resolves I-1; there are no Critical findings).
2. Rabi rate against calibrated voltage at half flux, compared with (dEJ/dVG) <2|cos phi|0>.
3. A joint fit of f01 and f02 versus gate voltage with a transmission-dependent current-phase relation.
4. f01 at zero flux over the Fig. 2 gate window.
5. Release of the raw sweeps and simulation code.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-06: Demonstration of a flux-charge coupling | established |
| B-02: Gate drive signal survives at half flux | established |
| B-03: Signal is due to flux-charge coupling alone | established |
| B-04: Parity selection isolates the coupling | established |
| C-05: f02 minimum where f01 is gate sensitive | established |
| C-06: Minimum is due to insensitivity to EJ | established |
| D-01: Coherent control through the coupling | established |
| D-04: Coupling linear in drive amplitude | established |
| D-05: Frequency first-order insensitive to gate voltage | established |
| E-01: Protected point reduces critical-current noise | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | No direct two-terminal flux-charge element | 1 | Supported | — | High |
| A-02 | Gate modulation gives a flux-charge term | 1 | Supported | — | High |
| A-03 | Coupling constant set by gate sensitivity of EJ | 1 | Supported | — | High |
| A-04 | Unavailable in conventional circuits | 1 | Supported | — | Medium |
| A-05 | Parity forbids capacitive 0-2 drive at half flux | 1 | Supported | — | High |
| A-06 | Demonstration of a flux-charge coupling | 2 | Supported | — | High |
| B-01 | Capacitive drive signal vanishes at frustration | 1 | Supported | — | High |
| B-02 | Gate drive signal survives at half flux | 2 | Supported | — | High |
| B-03 | Signal is due to flux-charge coupling alone | 2 | Supported | — | High |
| B-04 | Parity selection isolates the coupling | 2 | Supported | — | High |
| B-05 | Flat working point suppresses the coupling | 1 | Partially Supported | Minor | Medium |
| B-06 | Power dependence differs only at frustration | 1 | Supported | — | High |
| C-01 | Minimum of f02 versus EJ exists | 2 | Supported | — | High |
| C-02 | First-order dephasing protection at that point | 1 | Supported | — | High |
| C-03 | Possible in fluxonium, not in gatemon | 1 | Supported | — | High |
| C-04 | Gate sensitivity of 76 GHz/V | 1 | Supported | — | Medium |
| C-05 | f02 minimum where f01 is gate sensitive | 2 | Supported | — | High |
| C-06 | Minimum is due to insensitivity to EJ | 2 | Supported | — | Medium |
| C-07 | Second charge-insensitive maximum of f02 | 1 | Partially Supported | Minor | High |
| C-08 | Gate-only signal at half flux at the ChIVE point | 2 | Supported | — | High |
| C-09 | Model deviation is slight | 1 | Partially Supported | Minor | High |
| C-10 | Fitted coupling agrees with finite-element model | 1 | Supported | — | Medium |
| D-01 | Coherent control through the coupling | 2 | Supported | — | High |
| D-02 | Rabi oscillations at half flux only via gate | 2 | Supported | — | High |
| D-03 | Simulation matches the Rabi data | 1 | Partially Supported | Minor | Medium |
| D-04 | Coupling linear in drive amplitude | 2 | Supported | — | Medium |
| D-05 | Frequency first-order insensitive to gate voltage | 2 | Supported | — | High |
| D-06 | Decay negligible during the pulse | 1 | Supported | — | Medium |
| D-07 | Coherence times are standard | 1 | Partially Supported | Minor | Medium |
| E-01 | Protected point reduces critical-current noise | 2 | Partially Supported | Major | Medium |
| E-02 | Missing component for coupling conjugate variables | 2 | Partially Supported | Minor | Medium |
| E-03 | Three near-term applications | 2 | Partially Supported | Minor | Medium |
| E-04 | Quantum version rate 100 kHz to 1 MHz | 1 | Supported | — | Medium |
| E-05 | Primitive for non-reciprocity and protected modes | 1 | Supported | — | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Leroux et al., arXiv:2209.06194 | full_text | confirmed |
| C-002 | Vool and Devoret (2017) | full_text | confirmed |
| C-003 | Strickland et al. (2025) | full_text | confirmed |
| C-004 | Feldstein-Bofill et al. | full_text | confirmed |
| C-005 | Chen et al., arXiv:2304.08469 | full_text | confirmed |
| C-008 | Vool et al. (2018) | full_text | confirmed |

## Appendix C: Limits of this review

- Values read from plots carry the pixel resolution of the figures; no raw data were available.
- C-002, C-003, C-004 and C-008 were read as arXiv versions; published versions were not opened. Sources were read at the passages that bear on their use, not cover to cover.
- The model calculations are this review's own diagonalization of Eq. (2); the driven time evolution was not re-simulated.
- Background references [1]-[14] and [16]-[23] were not checked.
- The search for prior experiments on gate-driven selection rules was brief; no novelty verdict rests on it.
