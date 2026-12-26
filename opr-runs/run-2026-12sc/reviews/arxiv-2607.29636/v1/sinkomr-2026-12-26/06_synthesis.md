# Review of "Continuous Tuning of the Charge-Phase Uncertainty in a Josephson Junction"

| | |
|---|---|
| Paper | arXiv:2607.29636v1 |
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

The paper sweeps the conductance of a V-V STM Josephson junction from 0.007 to 28.5 G0 and finds that the switching current changes smoothly from a G_N^2 to a roughly linear law, with matching limits from P(E) theory and the Ambegaokar-Baratoff scale. That observation holds, in two junctions. The interpretation as a controlled quantum-to-classical, charge-to-phase transition does not yet follow: in the paper's own model the position of the change is set by the 4.4 uV voltage broadening and is essentially independent of the charging energy E_C (the paper says resolution shifts it, but then places it by E_J/E_C), and the "phase rotation per Cooper pair" at low conductance is the inverse slope of the broadened curve.

**In plain language.** The authors turned one knob, the gap between a sharp tip and a surface, and watched a superconducting current change its behaviour. The change is real and well recorded. Where it happens depends on how much electrical noise blurs the measurement, so it cannot yet be read as the point where the junction goes from "quantum" to "classical".

## 2. What the paper establishes

- A single STM junction's conductance, and so its Josephson energy, is tuned over a factor of about 4000 (A-02, A-03).
- I_S changes smoothly from quadratic to linear in G_N (B-01), and a second junction behaves the same way (B-03).
- The critical current computed from the channel fits rises about 40 % above the Ambegaokar-Baratoff line, with a skewed current-phase relation, as expected for transparent channels (C-03, C-04).
- The quantum phase-diffusion formula with the listed parameters follows the data at both ends (D-01); this review reproduced that curve independently.
- The relation dphi/dn = 4 pi G0/G_ZB is algebraically right (E-01).
- The data trace a continuous change from a finite zero-bias slope to a step that is vertical within resolution (B-05), and no earlier work read here spans both regimes in one device (A-06).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The crossover position follows the voltage broadening, not E_J/E_C (D-03, E-08)

The paper notes that E_J/E_C is about 1 near the bend (p. 4) and reads the change as quantum-to-classical. It also says (p. 2) that temperature and energy resolution shift the crossover, but Fig. 4(b) and SM VI then present E_J/E_C = 1 as its location. In Eq. S43, E_C enters only through a logarithm multiplied by rho = 0.0104. Recomputing with the paper's parameters, C_J from 0.1 to 10 fF (E_J/E_C = 1 moving from 18 to 0.18 G0) leaves the crossover at 0.70-0.74 G0; widths of 1.1, 4.4 and 17.6 uV move it to 0.19, 0.72 and 2.9 G0; the classical Ivanchenko-Zil'berman form with no E_C gives 0.66 G0 and differs by 9-18 % in I_S. The junction's own peak half width at 10 mK is about 0.028 uV, against a measured peak at 2-3 uV. This is a calculation by this review with stated assumptions (Gaussian broadening, 4.4 uV as full width; see Methods, Topic 1). It matches the paper's Fig. 2 and 4(c) model curves. It does not show the data are wrong: the two limiting forms are seen. It shows that their meeting point is a property of junction plus measurement. Resolution: the sweep at a second noise level, and the model curves for several widths and C_J.

![Recomputed switching current for different broadenings and charging energies](figures/fig_crossover.png)

*What to look at. Left: the bend moves with the broadening. Right: it does not move when E_C changes a hundredfold. Computed by this review from Eq. S43 of arXiv:2607.29636v1; not a figure from the paper.*

#### I-2: No charge-phase uncertainty is measured, and the proxy is set by the broadening (E-02, E-09)

The title and p. 4 present a tuned charge-phase uncertainty; p. 4 also says the uncertainty product is not accessible and uses dphi/dn = 4 pi G0/G_ZB instead. At 0.007 G0 the model gives about 48 cycles per pair with broadening (as plotted) and about 0.0075 without. At high G_N the data stop at the sensitivity line near 1 G0: zero within resolution (E-03, minor). Resolution: unbroadened or noise-independent slopes, or a noise measurement; otherwise word the title around E_J/E_C.

#### I-3: Charge as the well-defined variable at low conductance (E-06)

The environment is 67 Ohm, about 1 % of R_Q. The description that applies to such low impedance is phase dynamics, with quasicharge needing R well above R_Q [C-004]. Incoherent pair tunnelling (P(E) theory) is a fair description of the low-G_N data, but nothing shows that the charge is the sharp variable. Resolution: a high-impedance environment or a charge-sensitive measurement.

#### I-4: Influence of the environment is not tested (E-07)

The environment is the same throughout. Its resonances fade from the spectra at high G_N, which is consistent with the statement but does not "confirm" that the current stops depending on the environment. Resolution: the sweep with a different impedance, or word it as fading resonances.

## 4. Minor and cosmetic points

- A-05: "fixed at fabrication" holds for conventional single junctions, not for flux-tunable ones [C-004], [C-005].
- A-06 (supported): cite as precursors the SQUID junction tuned across E_J = E_C [C-004] and the STM sweep to 1.35 G0 [C-006].
- D-02: C_J and the resistance match [27] (269.29 Ohm there is four times 67.32 Ohm, a convention factor by this review's reading), but [27] lists a 3.0 ueV broadening, not 4.4 uV [C-003].
- E-03: no upper limits or basis for the sensitivity line are given.
- A-04: constancy of the environment is shown only at low G_N; C_J is assumed.
- B-02: I_S is two orders below I_C only at the lowest setpoints; 0.67 is relative to the fitted I_C (0.94 of AB).
- B-04: R_L uncertainty and the bound on G_ZB are not given.
- C-01: uniqueness of up to 42 channels is not shown; the method was shown to six [C-013].
- C-02: Fig. 3(b) places channel 1 at half the total below 0.1 G0; the SM says one channel.
- D-04: beta_C does not cross unity (about 1e-3 at G0).
- D-05: the cited derivation requires rho beta E_J << 1 [C-001]; the condition with beta_C rests on [C-002].
- D-06: the paper's parameters give a limit near 8 G0, not 15.
- E-04: a departure at 0.1 G0 is inside the scatter.
- E-05: the rotation goes as G_N^-2, not G_N^2.
- Cosmetic: the Fig. 4(c) unit "2pi/e-" appears to be per Cooper pair; the 0.96 value cites a source that does not give it.

## 6. References

Deep-dived: [18] supports the formula, in part the validity statement; [43] supports the overdamped condition; [27] supports the parameter statement in part: not the broadening (preprint v1); [21] in part; [12] in part; [28], [30], [36] support; [31] in part; [33] in part (abstract only); [35] in part. [14] has a publisher correction whose text was not obtained; no finding rests on it.

## 7. Methods

Sound: two junctions, dense conductance sampling, explicit channel fits, a complete supplement and a parameter-fixed model. Gaps: the broadening's origin and effect (Topic 1); validity statements and parameter provenance (Topic 2); R_L and sensitivity limit (Topic 3); channel-fit uncertainties (Topic 4); no error bars or deposited data (Topic 5).

## 8. What would settle the open questions

1. (Smallest set for I-1 and I-2.) Measure or bound the voltage broadening independently, and repeat the sweep at a second value (added noise or temperature). If the bend moves with it, the crossover is a resolution crossover.
2. Show model I_S(G_N) and dphi/dn for several widths and C_J.
3. State the broadening's origin and width convention, and reconcile it with [27] (D-02).
4. Change the environmental impedance (I-3, I-4).
5. Give R_L with uncertainty, upper limits in Fig. 4(c), and channel-fit residuals.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-03: E_J/E_C tuned continuously over orders of magnitude | established |
| A-06: bridging both regimes remained elusive | established, among the sources read |
| B-01: smooth quadratic-to-linear I_S | established |
| B-05: dissipative-to-dissipationless transition | established, within the stated resolution |
| E-08: reveals the quantum-to-classical transition | established in part |
| E-09: charge-phase uncertainty tuned | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | instrument | 1 | Supported | none | Medium |
| A-02 | conductance range | 1 | Supported | none | High |
| A-03 | continuous E_J/E_C tuning | 2 | Supported | none | High |
| A-04 | E_C and environment unchanged | 1 | Partially Supported | Minor | Medium |
| A-05 | energies fixed at fabrication | 1 | Partially Supported | Minor | High |
| A-06 | bridging was elusive | 2 | Supported | none | Medium |
| B-01 | quadratic to linear | 2 | Supported | none | High |
| B-02 | I_S/I_C values | 2 | Partially Supported | Minor | High |
| B-03 | second dataset | 1 | Supported | none | High |
| B-04 | G_ZB diverges | 2 | Partially Supported | Minor | Medium |
| B-05 | dissipative to dissipationless | 2 | Supported | none | Medium |
| C-01 | channel fits reliable | 2 | Partially Supported | Minor | Medium |
| C-02 | one channel at low G | 1 | Contradicted | Minor | High |
| C-03 | I_C 40 % above AB | 2 | Supported | none | High |
| C-04 | current-phase skew | 1 | Supported | none | High |
| D-01 | model agrees at ends | 2 | Supported | none | High |
| D-02 | parameters from [27] | 2 | Partially Supported | Minor | Medium |
| D-03 | E_J/E_C ~ 1 at crossover | 3 | Partially Supported | Major | Medium |
| D-04 | both cross unity | 1 | Contradicted | Minor | High |
| D-05 | Matsubara condition | 2 | Partially Supported | Minor | Medium |
| D-06 | 15 G0 limit | 1 | Contradicted | Minor | Medium |
| E-01 | rotation formula | 1 | Supported | none | High |
| E-02 | charge/phase indicator | 3 | Unsupported | Major | Medium |
| E-03 | rotation becomes constant | 2 | Partially Supported | Minor | Medium |
| E-04 | slowing at 0.1 G0 | 2 | Unsupported | Minor | High |
| E-05 | quadratic rotation | 1 | Contradicted | Minor | High |
| E-06 | charge well defined | 3 | Unsupported | Major | Medium |
| E-07 | environment fades | 2 | Partially Supported | Major | Medium |
| E-08 | quantum-to-classical | 3 | Partially Supported | Major | Medium |
| E-09 | charge-phase uncertainty tuned | 3 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Grabert, Ingold, Paul 1998 | full_text | confirmed |
| C-002 | Ankerhold 2004 | full_text | confirmed |
| C-003 | Zeng et al. 2026 | full_text | confirmed |
| C-004 | Corlevi et al. 2006 | full_text | confirmed |
| C-005 | Koch et al. 2007 | full_text | confirmed |
| C-006 | Jäck et al. 2016 | full_text | confirmed |
| C-007 | Jäck et al. 2017 | full_text | confirmed |
| C-008 | Senkpiel et al. 2020 (PRL) | full_text | confirmed |
| C-009 | Della Rocca et al. 2007 | full_text | confirmed |
| C-010 | Joyez 2013 | full_text | confirmed |
| C-011 | Willsch et al. 2024 | full_text | confirmed |
| C-012 | Senkpiel et al. 2020 (Commun. Phys.) | full_text | confirmed |
| C-013 | Scheer et al. 1997 | abstract | confirmed |
| C-014 | Steinbach et al. 2001 | abstract | confirmed |

## Appendix C: Limits of this review

- [33] and [28] were read as abstracts only; sources on arXiv were read as preprints, and published versions were not compared. D-02 rests on arXiv v1 of [27], and reading its resistance as the same value is this review's inference.
- The recalculation assumes a Gaussian broadening with 4.4 uV full width; the paper gives neither shape nor convention. The model, not raw data, was recomputed.
- Values read from figures carry about +-15 % on log axes.
- The correction to [14] was not read.
- No raw data or code was available.
