# Review of "Gate-driven Switching Dynamics in a Fully Suspended Superconducting Nanowire"

| | |
|---|---|
| Paper | arXiv:2610.09806v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures the switching rate of one suspended amorphous MoGe nanowire beside a side gate 70 nm away across vacuum. The measurements are a useful result: a large gate-induced rise in rate, roughly exponential in gate voltage over five to nearly seven decades, with curve shapes unlike the zero-gate curve, current-independent plateaus at 15 and 17 V, and a rate that differs between gate polarities. The interpretation goes further than the data. The geometry removes direct conduction through solid across the gap, but not emission across vacuum, and the three arguments against emission do not close it: the gate-current bound is far too coarse, the curve shape is also described by a Fowler-Nordheim law with a free voltage scale, and the estimate of the current assumes the field enhancement. The most important point: a field-driven mechanism is a candidate, but these data do not rank it above emission-triggered switching.

**In plain language.** A voltage on a nearby electrode makes a tiny superconducting wire lose superconductivity more often. The wire and electrode were separated by empty space to stop current leaking between them. Electrons can still jump across empty space, and the paper has not shown that they do not. So the cause is still open.

## 2. What the paper establishes

- The wire has two resistive transitions, and rates are measured directly from waiting times (A-04, A-05).
- A large gate-induced enhancement, visible down to about 0.19 of the zero-gate switching current (B-01), not a rescaling of the zero-gate curve (B-02).
- An approximately exponential dependence on gate voltage at 0.1 K (B-03), with a similar range of enhancement at 0.1, 0.5 and 1 K (B-05).
- Gated curves that are convex (5-12 V) or near-linear (13 V) in log rate, unlike standard single-barrier forms (D-03, D-05).
- A rate that depends on gate polarity (E-02); ohmic heating alone would be even (E-04).
- Simple strain and heating voltage laws fit worse (C-01); simulated displacements are sub-nanometre (C-06).
- The Fowler-Nordheim current estimate is arithmetically right for its assumed inputs (C-03).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Vacuum emission and other leakage paths are not excluded (A-01, A-02, A-08, A-09, C-02, C-04, F-02)

The abstract says all leakage-driven channels are eliminated; the paper itself then argues against field emission, a leakage channel, by estimate. (a) The measured gate current, 15-30 pA and mostly wiring, cannot show emission at the level that would matter: one electron per second is about 1.6e-19 A. Comparable studies see gate-induced switching at femtoampere to sub-picoampere currents [C-001, C-003]. That plateau rates grow much faster than the wiring current says nothing about a separate emission current, and would not exclude even the measured one if the chance of switching per electron rises with its energy. (b) The shape argument fails on the paper's own points: a V² exp(-V0/V) law fits the four Fig. 2b curves with a summed χ² of 41 against 80 for the single exponential (stand-in weights; V0 = 102-148 V). With one V0 for all currents, as the paper's premise of a fixed trigger probability implies, it is worse than a common-slope exponential (120 against 89), but only at two of the four currents. That counts somewhat against pure emission; it is not the clear deviation the paper reports. (c) The estimate of 1e-48 to 1e-26 A rests on β ≈ 5, which is not measured for the milled, Ga-exposed walls. The membrane also remains continuous between gate and wire, so phonon and surface paths are not removed by geometry; App. B itself allows for current through the chip and relies on other arguments against it.

![Refit of Fig. 2b with an exponential and a Fowler-Nordheim form](figures/fig2b_refit.png)

*The red Fowler-Nordheim curve follows the points at least as closely as the black exponential at each current. From Fig. 2b of Rog et al., arXiv:2610.09806v1; points extracted from the vector graphics and replotted with fits and residuals added; three markers clipped at the top of the original axis are left out.*

Resolution: a guarded gate-to-wire current measurement or single-event detection; a measured or simulated emission characteristic for this geometry; a control electrode on the same membrane.

#### I-2: The polarity argument against emission omits emitter geometry (E-05)

The paper compares only the energy delivered per electron. The rate also scales with the number of electrons, and emission from the wire edge and from the gate edge can differ by orders of magnitude for unequal shapes or work functions; the suspended-device study the paper cites found just that in simulation [C-002]. The sign of the asymmetry therefore does not count against emission.

#### I-3: The exponent sequence and the correlated-phase-slip inference are not established (D-04, D-07)

The sequence 5/4 → 1/4 → 3/4 joins a zero-gate fit to a gated fit that imposes one A and one B. In refits of extracted points, a shared B of 55 instead of the best 45 fits nearly as well (χ² 84 against 75) and roughly halves every gated b, with Ic rising to 17.8 µA; and the zero-gate curve cannot be fitted with the gated A and B. b still rises with voltage, but its values are not fixed. That the 5-12 V curves are convex does survive (D-03). The inference of non-independent phase slips, which the paper words tentatively, rests on the sequence and does not test additive channels.

#### I-4: Excluding barrier and Ic changes covers only a single channel (D-06)

A sum of the intrinsic rate and a second, rarer process can be convex in log rate even if each part is not, and the plateaus show a current-independent part directly. A published two-term model of this kind describes gate-induced switching in another device [C-001]. The claim as worded ("simple" lowering) holds for a static change; App. B goes further and uses it to exclude heating.

#### I-5: The field-driven attribution and the claimed resolution are stronger than the evidence (F-01, F-05)

Both rest on elimination, and I-1 and I-2 leave emission open. No observation specific to a direct field effect is predicted and tested, and there is one device. What stands: the geometry removes direct substrate conduction across the gap, and field-driven action remains a candidate.

## 4. Minor and cosmetic points

- A-03: the film's structure after capping and milling is not characterized.
- A-06: Poissonian waiting times are asserted, not shown.
- A-07: points up to about 4 kHz appear and are fitted despite a stated 1 kHz limit; dropping those above 1 kHz changes b modestly.
- B-04: all four Fig. 2b curves curve downward slightly, so there is a systematic deviation from a pure exponential.
- B-06: no Γ against VG at 1 K.
- C-05: evenness in VG assumes no contact-potential or charge offset.
- C-07 (cosmetic): caption says at most 150 pm; Fig. 6b gives about 170 pm at 17 V, and the text quotes 0.6 nm displacement.
- D-01: the zero-gate exponent is weakly constrained.
- D-02: [26] gives 3/2 for thermal activation in its model, and [15] finds 3/2 for amorphous MoGe [C-004, C-005].
- D-08: σ is chosen to give 1/4; the paper calls the scenario phenomenological.
- E-01: individual current-reversal pairs differ by up to about 2.5.
- E-03: [31] itself reports a polarity asymmetry [C-003].
- F-03: the statement about band-structure mechanisms depends on the unsettled attribution.
- The work on field-emission quasiparticle injection across vacuum by Alegria et al. is not cited [C-008].

## 5. Concerns raised at intake

None: standard review.

## 6. References

- Support their use: [6] for concave curves [C-001]; [23] for a = 5/8 [C-006].
- Support in part: [8] (also shows polarity-asymmetric emission, unused) [C-002]; [31] (reports its own asymmetry) [C-003]; [14] [C-007].
- Do not support the sentence as written: [15] for 5/4 in amorphous MoGe [C-004]; [26] for 5/4 thermal [C-005].
- Could not be read: [22], [25]. 39 of 39 DOI records matched; [36] carries a correction that does not affect the constants used.

## 7. Methods

The fixed-bias waiting-time method is well suited to low-probability tails, and current reversal is a good internal control. Gaps: timing parameters and waiting-time distributions; leakage resolution; emission for the real geometry; reporting of fitted A, B and Ic with residuals; polarity ordering and repeats; a single device; no data or code statement.

## 8. What would settle the open questions

Smallest set for the Major issues: items 1 and 2.

1. Resolve gate-to-wire current or single emission events while measuring Γ, including on the plateaus.
2. Measure or simulate emission in both polarities for this gap.
3. A control electrode on the same membrane, and a second device with a different gap or edge shape.
4. Interleaved polarity runs, with Γ(VG) sampled finely for both signs to find any offset.
5. A global fit of single-channel and two-channel models to raw switching times.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: all leakage channels eliminated | established in part |
| B-01: large gate-induced enhancement | established |
| B-03: exponential in VG over six decades | established |
| D-05: deviation from simple phase-slip models | established |
| E-02: polarity non-invariance | established |
| F-01: field-driven scenario leading | established in part |
| F-02: field emission extremely unlikely | established in part |
| F-05: design resolves the disentangling problem | established in part |
| F-06: clear gate-rate connection | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Vacuum gap removes all leakage channels | 2 | Partially Supported | Major | High |
| A-02 | Substrate-mediated channels ruled out | 2 | Partially Supported | Major | Medium |
| A-03 | MoGe excludes intergrain coupling | 1 | Partially Supported | Minor | Low |
| A-04 | Two transitions | 1 | Supported | none | High |
| A-05 | Direct rate measurement | 1 | Supported | none | High |
| A-06 | Poissonian statistics | 1 | Unsupported | Minor | High |
| A-07 | Rate resolution limit | 1 | Partially Supported | Minor | High |
| A-08 | Gate current excludes emission | 2 | Unsupported | Major | High |
| A-09 | Discrete leakage events excluded | 2 | Unsupported | Major | High |
| B-01 | Large gate-induced enhancement | 2 | Supported | none | High |
| B-02 | Not a rescaled zero-gate curve | 2 | Supported | none | High |
| B-03 | Exponential in gate voltage | 2 | Supported | none | High |
| B-04 | No systematic deviation | 2 | Partially Supported | Minor | Medium |
| B-05 | Present at all temperatures | 1 | Supported | none | High |
| B-06 | Exponential at all temperatures | 2 | Partially Supported | Minor | High |
| C-01 | Strain and heating forms excluded | 1 | Supported | none | Medium |
| C-02 | Field-emission form excluded by shape | 2 | Unsupported | Major | Medium |
| C-03 | Estimated emission current | 1 | Supported | none | High |
| C-04 | Sharp emitters excluded | 2 | Unsupported | Major | Medium |
| C-05 | Electromechanics alone excluded | 2 | Partially Supported | Minor | Medium |
| C-06 | Small simulated displacement | 1 | Supported | none | Medium |
| C-07 | 150 pm caption value | 1 | Partially Supported | Cosmetic | High |
| D-01 | Zero-gate exponent | 2 | Partially Supported | Minor | Medium |
| D-02 | Literature exponent 5/4 | 1 | Partially Supported | Minor | High |
| D-03 | Convex gated curves | 2 | Supported | none | Medium |
| D-04 | Exponent evolution with gate | 3 | Unsupported | Major | High |
| D-05 | Theory predicts concave curves | 3 | Supported | none | Medium |
| D-06 | Barrier or Ic change cannot explain | 2 | Partially Supported | Major | Medium |
| D-07 | Events are not independent | 3 | Unsupported | Major | Medium |
| D-08 | Correlated phase-slip model | 2 | Partially Supported | Minor | Medium |
| D-09 | Polarization mode gives linear VG | 2 | Supported | none | Medium |
| E-01 | Current-direction symmetry | 1 | Partially Supported | Minor | High |
| E-02 | Gate-polarity asymmetry | 2 | Supported | none | Medium |
| E-03 | Literature is symmetric | 1 | Partially Supported | Minor | High |
| E-04 | Ohmic heating is even | 1 | Supported | none | High |
| E-05 | Emission predicts opposite asymmetry | 2 | Unsupported | Major | High |
| F-01 | Field-driven scenario leads | 3 | Partially Supported | Major | Medium |
| F-02 | Field emission extremely unlikely | 2 | Partially Supported | Major | Medium |
| F-03 | Amorphous result disfavours band mechanisms | 2 | Partially Supported | Minor | Medium |
| F-04 | Earlier rate studies on substrates | 1 | Supported | none | Medium |
| F-05 | Disentanglement resolved | 3 | Partially Supported | Major | High |
| F-06 | Clear gate-rate connection | 2 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Basset et al. 2021 | full_text | confirmed |
| C-002 | Rocci et al. 2020 | full_text | confirmed |
| C-003 | Ritter et al. 2022 | full_text | confirmed |
| C-004 | Aref et al. 2012 | full_text | confirmed |
| C-005 | Khlebnikov 2016 | full_text | confirmed |
| C-006 | Murphy et al. 2013 | full_text | confirmed |
| C-007 | Sahu et al. 2009 | full_text | confirmed |
| C-008 | Alegria et al. 2020 | full_text | confirmed |
| C-009 | De Simoni et al. 2018 | full_text | confirmed |
| C-010 | Puglia et al. 2020 | full_text | confirmed |
| C-011 | Golokolenov et al. 2021 | full_text | confirmed |
| C-012 | Chirolli et al. 2021 | full_text | confirmed |
| C-013 | Arutyunov et al. 2008 | full_text | unverified |
| C-014 | Garg 1995 | metadata | unverified |
| C-015 | Forbes et al. 2003 | metadata | unverified |
| C-016 | Forbes and Deane 2007 | metadata | unverified |
| C-017 | Forbes and Deane 2008 (correction to [36]) | metadata | unverified |

## Appendix C: Limits of this review

- Sources were read as arXiv preprints, in targeted passages; published versions were not compared.
- [22] and [25] had no open copy, and [36] and its correction were not opened (C-014 to C-017). Other background references were checked by record only.
- The core checklist cards name their own benchmark sources. The review does not cite them, so they are not in the sources table and were not opened.
- Refits use marker positions extracted from the figures (markers clipped by an axis in Fig. 2b were dropped), without the error bars or raw switching times, and with stand-in weights. They test whether forms can be distinguished, not their exact goodness of fit.
- The contact-potential estimate in C-05 is judgement, not verified against a source.
- No data or code were available.
