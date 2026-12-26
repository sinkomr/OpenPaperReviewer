# Review of "Tip-Tuned Renormalization-Group Spectroscopy Unmasks a False-positive Topological Superconducting Vortex"

| | |
|---|---|
| Paper | arXiv:2607.25510v1 (published as Phys. Rev. Lett. 137, 256602; published text not read) |
| Notices on the paper | none found on the arXiv page or in the Crossref record (publisher page not reachable) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper lowers an STM tip over one vortex in a SrSn3 film and watches a zero-bias peak turn into a zero-bias dip, attributes this to dynamical Coulomb blockade acting on a resonant level, and concludes that the peak is a Majorana false positive. The peak-to-dip evolution is directly visible and is the solid result. The interpretation is narrower than stated. The main reason: the flow is explained by a level that is coupled more strongly to the tip than to the sample at every setpoint, yet the setpoint current grows in proportion to tip coupling over a 500-fold range, which such a level cannot carry (I-1). The fits also multiply the density of states by the environment response where weak-tunneling theory requires a convolution at finite bias, which matters most for the gap spectra, and the gap fit misses parts of the data. No headline claim is rejected outright; most stand only in narrower form.

**In plain language.** A microscope tip was brought closer to a magnetic vortex in a superconductor, and a signal that could be taken for an exotic "Majorana" particle disappeared. That is a useful hint that it is not one. The paper's explanation of why, and the numbers extracted from it, are much less secure than its wording suggests, and other causes linked to the close tip have not been ruled out.

## 2. What the paper establishes

- For one vortex, the zero-bias maximum seen at large tip height (C-01) becomes a minimum as the setpoint rises from 0.1 to 50 nA; G(0)/G(5 mV) falls from about 1.13 to 0.36 (C-02).
- In the gap spectra, coherence peaks near ±1.1 mV fade and peaks near ±1.7 mV appear with increasing setpoint (D-01).
- A single-channel fit follows the low-bias part of the vortex series (C-03), and the two-channel fit follows its zero-bias values closely (C-04).
- The cited theory of the Majorana filter is stated correctly (B-01), as is the algebra of the backscattering amplitude (B-03), and the material and field background (E-05, E-06).

Done well: every setpoint's data points are plotted; the fit weights and global parameters are disclosed; the paper says the single-channel fit is not meant to reproduce finite-bias structure.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The channel assignment conflicts with the current–height behaviour (B-04, D-04, D-05)

The paper takes Γt ∝ t0² and Iset ∝ |t0|² (Sec. IV), reports the expected exponential height dependence (App. A), and places the dominant level at Γt > Γe over the whole range. *Calculation:* the current through a level between two reservoirs, over a wide bias window, is proportional to ΓtΓe/(Γt+Γe). Starting from Γt ≥ Γe, a 500-fold rise in Γt raises it by at most a factor of 2 (and lowers a narrow-window conductance). The assumption is that the setpoint current passes through that level. If instead it goes through other channels, such as the paper's undercoupled second channel, the overcoupled level's share collapses as the tip approaches and it cannot stay dominant. The coupling regimes of both channels are also imposed in the fit, as the paper says, so they are not results (D-05). The two-gap "resolution" by channel selection (D-04) therefore lacks support for its mechanism; the change of gap scale with setpoint is observed, but DCB acting on one broadened gap, or tip-induced changes, were not tested. The mapping used is derived near Γt = Γe [C-003].

*Would resolve it:* one junction model reproducing I(z) and the spectra, with fitted λ1,i, λ2,i shown and unconstrained.

#### I-2: The product form is not justified at finite bias (B-05)

All four fits use G = ρ(eV)·G_env(V). The paper's error estimate (0.7%) is for the zero-bias curvature, where it holds in order of magnitude (about 1–2% with the fitted Teff, ω0 and background), and the paper says corrections can be larger near coherence peaks. In P(E) theory [C-004] the finite-bias current is a convolution with a broad power-law kernel. *Calculation* (T = 0, weak tunneling, constant matrix elements, Table I parameters): convolution and product differ by up to about 6% for the vortex ansatz, but the Δ2 = 1.44 meV Dynes peak at 1.7 mV drops from 1.49 to 0.96. The fitted gap parameters, and possibly r, could shift; by how much is not known without refitting.

*Would resolve it:* refit by convolution in the weak-tunneling limit and derive or bound the product form elsewhere.

#### I-3: The fits do not support a cross-checked, "calibrated" spectroscopy (C-06, D-02, D-03, E-04)

In the gap fit, G(0) at 50 nA is about 0.19 against 0.04 in the data, and the model's G(0) rises again at high setpoint where the data fall. The four r values (0.181–0.222) carry no uncertainty, and each fit has its own effective temperature: 0.51, 0.93, 1.89 and 0.83 K against a 0.4 K bath. Each spectrum has free λ values, weights are concentrated on chosen features, and the vortex ansatz assumes a trivial state with monotonically increasing λ, so it cannot independently support the trivial flow. No boundary scale is reported or checked against junction conductance.

![Gap spectra data (a) and two-gap fit (b)](figures/fig3_data_vs_fit.png)

*What to look at: the zero-bias values and the inner structure near ±1 mV in (a) against (b). From Fig. 3 of Zhu et al., arXiv:2607.25510v1; cropped and downscaled, otherwise unchanged.*

*Would resolve it:* residuals and intervals for every fit, a joint fit with one r and a calibrated temperature, and λi, TB,i against setpoint.

#### I-4: "a Majorana false positive produced by a conventional vortex-core state" is stronger than the evidence (A-01, C-05, E-01, E-02, E-03)

The data do not show the growth with coupling predicted for a dominant, strongly coupled, isolated MZM [C-001, C-002], and that much stands. Only normalized conductance is shown, and the fitted zero-bias density of states is mostly a flat background (3.75 against a peak of 1), so a weak MZM contribution is not excluded. A vortex displaced by the close tip and returning afterwards would pass the before/after maps the paper describes (and does not show); the 20–50 nA vortex spectra change character, becoming narrow dips with shoulders. The "conventional" nature of the state is assumed by the fit. The test has been applied once, with no reference of known character.

*Would resolve it:* reversible height series with absolute conductance on several vortices, maps at high setpoint, and stated pass/fail conditions.

#### I-5: The Ohmic environment is weakly established (A-03, A-04, A-05)

The 1 T anomaly is 1–5% deep, deepens mainly on the negative-bias side, is one series over 1–8 nA, and the model curves of Fig. 6 do not follow the data's setpoint dependence. No power law, temperature or field series is shown. Surface superconductivity reported in bulk SrSn3 [C-005, abstract only] is an untested alternative source of a weak dip at 1 T.

*Would resolve it:* temperature and field series showing one power law, with the background treated independently.

## 4. Minor and cosmetic points

- Complete suppression of superconductivity at 1 T is not shown (A-02).
- The MZM/ordinary-resonance dichotomy does not hold for every coupling, as the paper's own second channel implies (B-02).
- The near-surface/bulk assignment of the two gaps is a suggestion without evidence (D-06); the shoulder's assignment to residual superconductivity is not identified (D-07).
- ω0 is 0.42 meV in App. D and 0.34 or 0.51 meV in Table I; App. F says "three fittings" where Table I says four; the intro's rv ≃ 0.18 is the two-channel value.
- Fig. 2(b) has no tick labels; "37.6-nm island" is not explained; Vset, modulation and energy resolution are not stated.

## 6. References

[39], [41] and [31] support their use. [37] supports it in part: its mapping is derived near the symmetric point. [49] supports two-gap behaviour in bulk crystals and [48] a surface superconducting state and topology; both were read as abstracts only. All 53 records matched; no notices were found. Other references were checked for their records only.

## 7. Methods

A fixed-position, setpoint-resolved series is a good design for this question. Gaps: junction stability data are not shown; the transport model is applied outside its derivation; fitting lacks residuals and uncertainties and uses imposed directions; one vortex and no known-answer control; no absolute conductance; no data or code statement.

## 8. What would settle the open questions

Most decisive first. Items 1 and 2 are the smallest set that addresses the main interpretive questions (there are no Critical findings).

1. Absolute G(V) and I(z) for reversible up-and-down series, with vortex maps at high setpoint.
2. Refit with convolution and a junction model consistent with I(z), reporting λ, TB, residuals and intervals.
3. Repeat on several vortices and positions, and on a state of known character.
4. Temperature and field series of the normal-state anomaly.
5. Deposit data and fit code.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-04: normal-state spectra establish an Ohmic environment | established in part |
| C-02: lowering the tip turns the vortex peak into a dip | established |
| C-04: flow quantitatively captured by the two-gap analysis | established |
| C-05: flow opposite to that of an isolated MZM | established in part |
| D-03: consistent r below 1/2 | established in part |
| D-04: flow resolves two-gap superconductivity | established in part |
| E-01: Majorana false positive from a conventional state | established in part |
| E-02: DCB as a falsification test | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Instability, contact and vortex motion excluded | 2 | Unsupported | Major | Medium |
| A-02 | Superconductivity suppressed at 1 T | 1 | Partially Supported | Minor | Medium |
| A-03 | Valley deepens as the tip is lowered | 2 | Partially Supported | Major | Medium |
| A-04 | Normal-state spectra establish an Ohmic environment | 2 | Partially Supported | Major | Medium |
| A-05 | High-field fitted r | 2 | Partially Supported | Major | Medium |
| B-01 | Isolated MZM in the r < 1/2 regime | 1 | Supported |  | High |
| B-02 | Ordinary resonance is only suppressed | 2 | Partially Supported | Minor | High |
| B-03 | Sign change of the backscattering amplitude | 1 | Supported |  | High |
| B-04 | Dominant channel is overcoupled | 2 | Contradicted | Major | Medium |
| B-05 | Correction to the product approximation | 2 | Partially Supported | Major | Medium |
| C-01 | Clean non-split ZBP at large tip height | 2 | Supported |  | Medium |
| C-02 | ZBP turns into a dip as setpoint rises | 2 | Supported |  | Medium |
| C-03 | Single-channel fit captures the crossover | 1 | Supported |  | Medium |
| C-04 | Quantitatively captured by the two-gap analysis | 2 | Supported |  | Medium |
| C-05 | Opposite to the flow of an isolated MZM | 3 | Partially Supported | Major | Medium |
| C-06 | Fit places junction in filter regime and supports trivial flow | 2 | Partially Supported | Major | High |
| D-01 | Small-gap peaks suppressed on lowering the tip | 2 | Supported |  | Medium |
| D-02 | Fitted r, Δ1, Δ2 | 2 | Partially Supported | Major | Medium |
| D-03 | Consistent dissipation strengths | 2 | Partially Supported | Major | Medium |
| D-04 | The flow resolves two-gap superconductivity | 2 | Partially Supported | Major | Medium |
| D-05 | First channel overcoupled, second undercoupled | 2 | Unsupported | Major | High |
| D-06 | Near-surface and bulk channels | 2 | Unsupported | Minor | Medium |
| D-07 | Shoulder is residual superconducting weight | 2 | Partially Supported | Minor | Medium |
| E-01 | Peak is a Majorana false positive from a conventional state | 3 | Partially Supported | Major | Medium |
| E-02 | Dissipative STM as a falsification test | 3 | Partially Supported | Major | Medium |
| E-03 | Ordinary core state can mimic a Majorana | 2 | Partially Supported | Major | Medium |
| E-04 | Calibrated boundary-RG spectroscopy | 3 | Unsupported | Major | High |
| E-05 | Material background | 1 | Supported |  | Medium |
| E-06 | Static ZBPs are ambiguous | 1 | Supported |  | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | D. E. Liu, PRL 111, 207003 (arXiv v1) | full_text | confirmed |
| C-002 | Zhang et al., PRB 107, 195413 (arXiv v3) | full_text | confirmed |
| C-003 | Zhang, Novais, Baranger, PRB 104, 165423 (arXiv v2) | full_text | confirmed |
| C-004 | Ingold and Nazarov (arXiv cond-mat/0508728) | full_text | confirmed |
| C-005 | Song et al., PRB 112, 094508 | abstract | confirmed |
| C-006 | Yang et al., PRB 111, 184517 | abstract | confirmed |

## Appendix C: Limits of this review

- The published PRL text was not read; it may differ from arXiv v1.
- [48] and [49] were read as abstracts only; no open copy was found. Arguments resting on [48] are offered as an untested alternative only.
- Preprint versions were read for [31], [37], [39], [41].
- The convolution comparison in I-2 is a zero-temperature, weak-tunneling calculation, not a refit.
- The TBA implementation was not reproduced; values read from figures carry about ±0.01 (±0.003 for Fig. 1(b)).
- Raw data, I(z) curves, maps and code were not available.
- The ad hoc junction-stability item (P-13) and statements on fitting practice are unverified judgement.
- Every outside source the review relies on was opened; for C-005 and C-006 only the abstract.
