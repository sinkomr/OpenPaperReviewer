# Review of "Large superconducting diode effect indicates nonuniform triplet pairing in UTe2"

| | |
|---|---|
| Paper | arXiv:2610.36332, v2 |
| Notices on the paper | none found (arXiv abstract page) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports unequal critical currents for the two current directions in bulk UTe2 near 33.5 T and reads them as a sign of nonuniform (finite-momentum) triplet pairing. The nonreciprocity itself is well shown: it appears in raw V(J) curves, reverses with the field sign and recurs in a second crystal. The interpretation is not established. No measurement separates an intrinsic, spontaneous origin from an ordinary built-in asymmetry acting on vortices, and the paper's own observations (a vortex diode effect with a polarity that never reverses) fit the latter. The claimed coexistence with the polarized phase rests on taking the start of a gradual resistivity rise at 33.0 T as the metamagnetic transition, while the main step in the same trace is near 34.0 T, about where the paper's own §II puts the transition. The headline efficiency of 33% also depends on an unstated, near-noise voltage criterion.

**In plain language.** The crystal lets current flow without resistance a bit more easily one way than the other, in a narrow range of very strong magnetic field. That observation looks real. It does not by itself show that the electrons have formed an exotic new superconducting state, because imperfections in a crystal's shape or surfaces can produce the same one-way behaviour.

## 2. What the paper establishes

- Zero resistance persists to about 34 T at low temperature with H along b (B-01, B-03, B-05).
- At 0.45 K, V(J) is reciprocal at 33.0 T and nonreciprocal at 33.4–33.8 T (C-03); the asymmetry is odd in field (C-04), persists at 0.7 K (C-05) and gives a clean rectification signal (C-06). At 4 K the response is ohmic and reciprocal (C-07).
- A second crystal also shows strong nonreciprocity, at 34.1 T (C-10, with its caveats).
- To the extent searched, no diode effect has been reported at a higher field (C-02).
- The transport is a vortex diode effect in character (D-03), and the zero-field symmetry requirement stated for a γM|Δ|² coupling is correct (F-05).
- The App. D parity statement used in the symmetry analysis is correct (F-07).
- Methods done well: low-duty-cycle pulsed measurement, raw curves shown, both field signs, and a model specified fully enough to be re-computed.

## 3. Main problems

### 3.1 Critical

#### I-1: Coexistence with the polarized state is not shown (B-06, B-04)

The text takes the bend at 33.0 T in the 1.72 K resistivity as the metamagnetic transition and notes zero resistance to 33.8 T at 1.11 K. In Fig. 2(b) the 1.72 K trace rises gradually from about 14 to 21 µΩcm between 33.0 and 33.8 T flattens, and then steps to 33 µΩcm, centred near 34.0 T. The paper itself says elsewhere that the steep upturn is 'around 34 T' (§II). Published work puts Hm for H∥b at 34–35 T, nearly independent of temperature, and finds superconductivity ending there [C-001, C-002, C-003]; the paper does not discuss that difference. A broadened transition starting at 33.0 T is the best reply, but nothing measured shows polarized volume there. The claimed overlap window lies below the main step. This would be resolved by magnetization or torque measured together with V(J) on the same crystal.

![Redrawn data: efficiency against voltage threshold, and the two resistivity traces with the claimed overlap](figures/criterion_and_transition.png)

*(a) |η| at 33.6 T recomputed from Fig. 1(d) for different voltage thresholds. (b) The 1.11 K and 1.72 K traces of the Fig. 2(b) inset with the claimed overlap shaded; the large step at 1.72 K lies above it. Digitized and redrawn from Figs. 1(d) and 2(b) of Wu et al., arXiv:2610.36332v2; in (b) an in-plot label above the 1.72 K curve has been excluded; small gaps remain where the colour trace could not be picked up.*

#### I-2: The diode effect does not establish an intrinsic, nonuniform triplet state (D-02, E-01, E-02, E-03, E-04)

The argument is: the effect is absent elsewhere, so it is not merely extrinsic; so inversion symmetry is broken spontaneously; so pairs carry momentum; so triplet pairing is nonuniform. The first step fails. Field selectivity is expected of extrinsic diodes too, which also reverse with field [C-007, C-008]; a small fixed asymmetry can matter most where Jc is collapsing near Hm. The paper itself calls the effect a vortex diode effect, says extrinsic effects set its polarity, and reports that the polarity never reverses at fixed field. No geometry, contact or surface test and no direct probe of modulation is reported. The data do not exclude an intrinsic origin; they do not show one. A controlled change of geometry, demonstration of both polarities on repeated cooling, and a bulk probe of modulation would settle it.

### 3.2 Major

#### I-3: The 33% efficiency depends on an unstated voltage criterion (C-01)

No Jc criterion is given. The arrows in Fig. 1(b) sit near 0.3 µV, near the noise. Digitizing Fig. 1(d) reproduces 33% there and gives 31% at 0.5 µV, 15% at 1 µV, 7% at 2 µV and 4% at 3.8 µV (figure above, panel a). The nonreciprocity is real; the size quoted is one choice. By the paper's definition the sign is also negative, though plotted positive.

#### I-4: Confinement to the narrow window is only partly shown (D-01)

No V(J) is shown between 0 and 33 T. The curves still differ between polarities at 1.4 K, 33.5 T, where Jc = 0 (about 28 against 24 µV at 21.5 A cm⁻²), and at 34 T, 0° (about 36 against 28 µV), where Fig. 1(e) gives η = 0. Currents reaching Jc at several fields across SC1 and SC2 would test the claim.

#### I-5: The model builds in finite momentum and does not contain triplet or parity (F-01)

The functional does reproduce a finite-q window (re-computed here), but it appears because the chosen γ2 makes the q² coefficient negative (the paper says γ2 must be sufficiently negative); no finite q occurs for γ2 = −33 or weaker. Δ is a scalar, so "triplet" and "odd-parity" are not results of the calculation. As computed, the mixing term is odd under time reversal and gives no finite q for negative field, unlike the measurement; the multicomponent reading the paper mentions would be needed. The finite-q state has M no larger than about 20% of the polarized value.

## 4. Minor and cosmetic points

- A-02: no heating test is shown.
- C-08: the number of sweeps and cooldowns behind "polarity never reverses" is not given.
- C-09: V(J) shifts with tilt as expected, but neither Hm nor the efficiency peak is located at any tilted angle.
- C-10: S2 has no Hm, RRR or Tc; its 34.1 T lies above the first sample's window.
- D-04: film-specific geometry is absent in the crystal, but barrier asymmetry in general is not excluded.
- F-02: with the App. B parameters the normal-state magnetization jumps near 32.5 T, not 33 T.
- F-03: the computed η(H) is largest at the onset, unlike the data; the barrier escape that might reconcile them is not computed.
- F-04: the ground state and Fig. 4 end superconductivity near 34.65 T; the Fig. 7 caption's ~36 T holds only for a metastable branch (to about 35.6 T), which it does not say.
- F-06: excluding two pairing combinations holds only if the diode is intrinsic and from that coupling.

## 6. References

Refs. [97], [49], [35] and [85] support the statements checked. Ref. [55] supports the phase diagram but states that SC2 is truncated at the metamagnetic transition. Ref. [51] gives 0.6 µB, against 0.5 µB in the text. Ref. [54] reports no magnetization jump size, the thing it is co-cited for. Ref. [38] supports that extrinsic diodes must be excluded, not that they cannot act in bulk. Ref. [83] reports a diode effect in an organic superconductor, not in an FFLO setting. Knebel et al. [C-002], not cited, bears directly on the coexistence claim. Other references were checked as records only.

## 7. Methods

Pulsed V(J) with both field signs is sound; the Jc criterion is missing. The transition is located by the onset of a resistivity rise, with no thermodynamic probe. Controls against extrinsic diodes cover field sign and the normal state but not geometry or the rest of the superconducting region. Replication is one further crystal. The model is fully parameterized but untuned to data and unscanned. Data are promised, not yet deposited; no code statement.

## 8. What would settle the open questions

The first three are the smallest set that addresses the Critical findings.

1. Magnetization, torque or magnetostriction together with V(J) through 33–35 T on one crystal.
2. η(H) on a microstructured or reshaped crystal with controlled geometric asymmetry, and repeated thermal cycles to see whether the sign can change.
3. A bulk probe sensitive to spatial modulation at 33.6 T.
4. V(J) across SC1 and SC2 up to Jc.
5. Raw V(J) data, Jc criterion, η against criterion.
6. A two-component GL calculation with both field signs and a parameter scan.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: 33% diode efficiency at 33.6 T | established in part |
| C-02: highest-field SDE to date | established |
| B-06: superconductivity coexists with the polarized state | not established |
| D-01: strictly confined to a narrow regime | established in part |
| D-02: absence elsewhere argues against extrinsic pinning | not established |
| E-01: spontaneous inversion-symmetry breaking | not established |
| E-02: finite-momentum pairing | not established |
| E-03: nonuniform triplet pairing | not established |
| F-01: GL model stabilizes an odd-parity triplet FFLO state | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | RRR ~100 | 1 | Supported | none | Medium |
| A-02 | No Joule heating | 1 | Cannot Evaluate | Minor | Medium |
| B-01 | ρ = 0 to ~34 T below 1.1 K | 1 | Supported | none | High |
| B-02 | 0.5 µB magnetization jump | 1 | Supported | none | Medium |
| B-03 | No SC2 at 1.72 K | 1 | Supported | none | High |
| B-04 | Transition crossed at 33.0 T | 2 | Contradicted | Major | High |
| B-05 | ρ = 0 to 33.8 T at 1.11 K | 1 | Supported | none | High |
| B-06 | SC coexists with PPM | 3 | Unsupported | Critical | High |
| C-01 | 33% diode efficiency at 33.6 T | 2 | Partially Supported | Major | High |
| C-02 | Highest-field SDE | 2 | Supported | none | Medium |
| C-03 | Reciprocal at 33.0 T, not above | 2 | Supported | none | High |
| C-04 | Field antisymmetry | 2 | Supported | none | High |
| C-05 | |Jc−| > Jc+ until 1.4 K | 1 | Supported | none | High |
| C-06 | Rectification switching | 1 | Supported | none | High |
| C-07 | Reciprocal at 4 K | 1 | Supported | none | High |
| C-08 | Polarity never reverses | 2 | Cannot Evaluate | Minor | Medium |
| C-09 | Diode tracks Hm on tilting | 2 | Partially Supported | Minor | Medium |
| C-10 | Reproduced in sample S2 | 2 | Partially Supported | Minor | High |
| D-01 | Strictly confined to narrow regime | 2 | Partially Supported | Major | High |
| D-02 | Argues against extrinsic pinning | 3 | Unsupported | Critical | High |
| D-03 | It is a vortex diode effect | 1 | Supported | none | Medium |
| D-04 | Thin-film mechanisms not applicable | 2 | Partially Supported | Minor | Medium |
| E-01 | Spontaneous inversion breaking | 3 | Unsupported | Critical | High |
| E-02 | Finite-momentum pairing | 3 | Unsupported | Critical | High |
| E-03 | Nonuniform triplet pairing (title) | 3 | Unsupported | Critical | High |
| E-04 | Strongest evidence for bulk FF state | 3 | Unsupported | Major | High |
| F-01 | GL: odd-parity triplet FFLO stabilized | 2 | Partially Supported | Major | High |
| F-02 | Model transition at 33 T | 1 | Contradicted | Minor | High |
| F-03 | Model η matches expectation | 2 | Unsupported | Minor | Medium |
| F-04 | Model SC ends at ~36 T | 1 | Partially Supported | Minor | High |
| F-05 | TRS requirement at zero field | 1 | Supported | none | High |
| F-06 | Two pairings excluded | 2 | Partially Supported | Minor | Medium |
| F-07 | All four irreps ungerade | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Miyake et al. 2019 | full_text | confirmed |
| C-002 | Knebel et al. 2019 | full_text | confirmed |
| C-003 | Ran et al. 2019 | full_text | confirmed |
| C-004 | Wu et al., PNAS 2024 | full_text | confirmed |
| C-005 | Lewin et al. 2023 | full_text | confirmed |
| C-006 | Wu et al., arXiv:2503.11362 | full_text | confirmed |
| C-007 | Hou et al. 2023 | full_text | confirmed |
| C-008 | Gutfreund et al. 2023 | full_text | confirmed |
| C-009 | Sato et al. 2025 | full_text | confirmed |
| C-010 | Kaneyasu et al. 2010 | full_text | confirmed |

## Appendix C: Limits of this review

- Sources C-001 to C-010 were read as arXiv versions, not the published versions, and only in the passages relevant here.
- Refs. [34], [39], [70] and [84] and most background references were not read; statements on them are not verified.
- Values from figures are digitized or read by eye; raw data are not available.
- The priority claim (C-02) rests on two web searches.
- The GL re-computation used the parameters of App. B on a finite grid; the authors' code was not available, and the model efficiency curve was read from Fig. 4, not recomputed.
- The symmetry tables of Apps. C and D were only spot-checked.
