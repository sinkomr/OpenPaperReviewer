# Review of "Identification and electrothermal modeling of persistent current switch operating regimes in a Siemens MRI magnet using external electrical measurements"

| | |
|---|---|
| Paper | arXiv:2608.15911v2 |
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

The paper identifies the persistent current switch of one Siemens Avanto 1.5 T magnet from the supply's external current and voltage channels. The central observations hold: the switch stays resistive after the heater is reported off, its resistance then follows roughly V^1.5, it is about 2 Ω at low voltage with the heater on, and a model that takes heater state as input follows the supply current far better than one that does not. The quantitative tests of the self-sustain boundary are weaker than the abstract suggests: the laws from the paper's two other sessions put the threshold at 0.072-0.073 V, above a level where the resistive state was seen to persist, and the correct 24-segment classification would follow for any threshold from about 0.045 to 0.094 V. The abstract also says 17 sessions confirm a voltage dependence that the body shows in 11.

**In plain language.** An MRI magnet has a superconducting switch that is warmed to open it. The paper shows, from outside measurements, that the switch still carries some current while open and can stay open by heating itself after the heater is turned off. Those findings are well shown. The exact voltage at which it closes again is less precisely known than stated.

## 2. What the paper establishes

- The switch remains a live, resistive branch, and can stay so after heater-off through its own dissipation (B-01).
- With the heater on the low-voltage resistance is about 2 Ω (B-02, B-04); with it off the resistance follows a power law with exponent 1.44-1.51 in three sessions (B-03).
- The load-line tangency formula for the self-sustain boundary is correct for that power law (C-01), including the external-path drop (C-04); the 500 A conversion is correctly labelled a scenario (C-05).
- On a previously examined 464 s window the fixed two-regime model gives 0.154 A RMSE against 1.449 A, and no voltage-only law could make the observed current steps (D-02, D-03).
- Inductance from two zero-voltage windows repeats to 0.4% without any switch model (A-01), and three current-separation methods cancel the unknown initial current (A-03). Signed voltage reconstruction with the full supply current is done correctly (A-04).
- In field logs, current steps 5-46 times faster than the slow coil inductance allows, persisting at constant voltage, show a parallel path (E-07). The hold time scales as L/R (E-03, E-04). Event selection rules and excluded examples are disclosed.

## 3. Main problems

### 3.1 Critical

No finding is Critical: each affected headline claim survives in a narrower form.

### 3.2 Major

#### I-1: The boundary value is not tested as sharply as stated (C-02)

The quoted 0.062 V uses the law (k = 0.640, n = 1.44), fitted over 0.33-2.4 V. The same formula with R_path = 4.802 mΩ gives:

| Law | Fitted range, V | V_p,crit, V |
|---|---|---|
| (0.640, 1.44), used | 0.33-2.4 | 0.0619 |
| (0.648, 1.50), session showing the transition (stated in §5.4) | 0.025-0.322 | 0.0718 |
| (0.655, 1.51) | 0.067-0.822 | 0.0731 |
| Unified relation of §5.5 (heater off) | 18 paired points | 0.0718 |

Calculated by this review from the printed coefficients. The resistive state was observed to persist at the 0.07 V setpoint (V_p,eff = V_node + R_path I_sw = 0.067 V), so the laws of two of the three sessions, and the relation fitted to one of them, place the boundary too high, by about 7-9% (2.6-4% above the 0.07 V setpoint itself). §5.4 prints the 0.0718 V value and prefers 0.0619 V as the cross-session estimate, but the 0.655 law is cross-session too and gives 0.073 V; the abstract and §9 quote only 0.0619 V.

The retrospective check is correct as stated (C-03) but does not discriminate either:

![Fig. 9b crop: retained and returned segments against effective setpoint](figures/fig9b_crop.png)

*What to look at: the gap between the crosses (about 0.04 V) and the lowest circle (about 0.095 V), which is wider than the spread of predicted thresholds. From Fig. 9b of Pupkov, arXiv:2608.15911v2; cropped.*

The established statement is that the load-line model locates the boundary at about 0.06-0.07 V, to roughly 10%. A fine-step descent with the prediction and its uncertainty fixed beforehand would settle it.

#### I-2: The unified relation is not shown beyond the data it was fitted to (D-01)

Three constants reproduce what a two-constant power law and one constant level already describe, on the 18 points used to fit them. Solved at the paper's own points outside the window (§7.1), it gives 7.2 Ω against 3.64 Ω (2.974 V, heater on), 3.25 against 2.47 Ω (2.926 V, off) and 9.7 against about 11 Ω (3.95 V). §5.5, §7.1 and §8 say that the relation is checked only on its fitting data and is not interpolated between 0.5 and 3.9 V, and §7.1 gives the predicted on/off ratio near 3 V as about two rather than 1.5. The abstract and §9 carry none of this, and §9 says a single form described the measured steady resistances. The 690-fold span rests at its low end on a single segment. With the heater on, the relation is tested only below about 0.35 V; with it off, it restates the power law.

#### I-3: "17 sessions confirmed the voltage dependence" (E-01)

§6.2 reports that 17 of 21 sessions gave a low-voltage resistance, and that the comparison of higher- and low-voltage portions was possible in 11. The abstract should say 11. The pairs and their voltages are not tabulated, and time since overcurrent removal changes together with voltage (E-02).

## 4. Minor and cosmetic points

- A-05 (Cosmetic): 0.07 V is not the lower end of the characteristic; at 0.025 V the lead-resistance distortion is about 90%, not 21%.
- B-05 (Minor): the short thermal settling time is assumed, not measured.
- B-06 (Minor): the 3 V heater on/off pair is given without a trace.
- E-02 (Minor): self-heating as the cause of the fall in resistance along the hold is not separated from time effects.
- E-05 (Minor): calling the 10.7 ppm residual a conservative upper bound goes further than the analysis. §3.5 puts the lead-resistance drift at about ±0.5 mA against a 5 mA median, but offsets and the uncertainty of R_low are not propagated (§8).
- E-06 (Minor): a 10% difference in lead-resistance medians is covered by "order of magnitude".
- E-10 (Cosmetic): magnet M04 is listed as Avanto with L = 36.34 H against 25.9-26.3 H for the others.
- F-01 (Minor): heated-switch resistance during ramping is a known design quantity [C-009], including in the paper's reference [9].
- F-02 (Cosmetic): what [7] is cited for could not be confirmed from its abstract.
- F-03 (Cosmetic): what [8] is cited for could not be confirmed; its abstract describes an AC-field-controlled switch.
- F-06 (Minor): "sufficient to describe an installed PCS" holds for one switch at up to 42 A and also uses the CAN heater state.
- Without a verdict of its own: Fig. 8b shows 15 segments where §5.4 counts 17 for that law (one of the two extra is the return to superconducting); §5.2 says nine levels and §5.5 ten points.

## 6. References

All nine records of [1]-[9] match. [2], [3], [4], [5], [6] and [9] support their use. [1] supports the bistability; its load-line wording could not be checked from the abstract. [7] and [8] could not be judged from their abstracts. [10] was not reached. A relevant uncited topic is the change of a superconducting magnet's apparent inductance by coupled currents in fast transients [C-011].

## 7. Methods

Sound: signed node-voltage reconstruction; three initial-current-free separation methods; model-free inductance; repetition of the power law over three protocols; disclosed field selection rules with excluded examples; frank limitations. Gaps: no complete uncertainty budget or channel calibration; unstated procedure for the small-current heater-on points; boundary tested only coarsely; no out-of-sample test of the unified relation; no deposited data or code.

## 8. What would settle the open questions

1. (Resolves I-1.) Repeated fine-step descents near 0.06-0.075 V with the law and its uncertainty fixed first.
2. (Resolves I-2.) Steady points at 0.5-4 V, heater on and off, compared with the relation at fixed C, a, P_h.
3. A table of the 11 two-portion holds with voltages and times (I-3).
4. A per-session error budget for V_node and R_low, and a same-session comparison of the two R_lead estimates (E-05, E-06).
5. The method for I_sw at 0.05 V with error bars.
6. Residual current after a field step followed over minutes, to exclude slow coupled currents.
7. Deposit of the bench time series.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: switch stays resistive after heater-off | established |
| B-02: nearly constant heater-on resistance | established |
| B-03: heater-off power law | established |
| C-01: load line defines boundary | established |
| C-02: predicted 0.062 V lies between outcomes | established in part |
| C-03: 24 of 24 classified | established; does not sharpen the threshold (I-1) |
| D-01: single relation over 690-fold range | established in part |
| D-02: RMSE 1.449 to 0.154 A | established |
| D-03: heater state required | established |
| E-01: 17 sessions confirm voltage dependence | established in part |
| E-04: median margin 3.6 τ | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Across five cycles, method (b) gives L = 26.33/26.39/26.40/26.44/26.33… | 1 | Supported | — | High |
| A-02 | Rpath = 4.802 mΩ … is consistent with the… | 1 | Supported | — | Medium |
| A-03 | Three methods that do not depend on the unknown… | 1 | Supported | — | High |
| A-04 | Using Icoil in the resistive correction distorts the characteristic:… | 1 | Supported | — | High |
| A-05 | For the characteristic studied here, the relative distortion is… | 1 | Partially Supported | Cosmetic | High |
| B-01 | Field measurements … on a Siemens MAGNETOM Avanto show… | 1 | Supported | — | High |
| B-02 | With the heater on, the low-voltage resistance is nearly… | 2 | Supported | — | Medium |
| B-03 | after heater turn-off, self-heating produces a power-law voltage dependence.… | 2 | Supported | — | Medium |
| B-04 | Over 109–819 s, the resistance is 2.08–2.15 Ω with… | 1 | Supported | — | High |
| B-05 | the PCS thermal state settles on a much shorter… | 1 | Partially Supported | Minor | Medium |
| B-06 | At nearly unchanged node voltage, branch resistance was 3.64… | 2 | Cannot Evaluate | Minor | Low |
| C-01 | The intersection of the PCS characteristic with the external-circuit… | 1 | Supported | — | High |
| C-02 | For Avanto, the predicted 0.062 V threshold lay between… | 2 | Partially Supported | Major | Medium |
| C-03 | and retrospectively classified all 24 archived segments correctly.… | 2 | Supported | — | Medium |
| C-04 | The effective setpoint includes the drop Rpath Icoil ;… | 1 | Supported | — | High |
| C-05 | the same boundary would correspond to an external terminal… | 2 | Supported | — | High |
| D-01 | Both are described by a single effective electrothermal relation,… | 2 | Partially Supported | Major | Medium |
| D-02 | RMSE decreased from 1.449 to 0.154 A, a factor… | 2 | Supported | — | High |
| D-03 | This improvement required explicit representation of heater state.… | 1 | Supported | — | High |
| D-04 | a = 3.00 gives n = 1.50, whereas direct… | 1 | Supported | — | High |
| E-01 | Final-hold data from 17 Siemens magnet sessions confirmed the… | 2 | Partially Supported | Major | High |
| E-02 | The effective resistance of the heater-on branch increases with… | 2 | Partially Supported | Minor | Medium |
| E-03 | Since branch-current relaxation follows τ = L/Rsw , the… | 1 | Supported | — | High |
| E-04 | the median margin after source settling was 3.6 τ… | 1 | Supported | — | Medium |
| E-05 | the Isw calculated at the command time is a… | 2 | Partially Supported | Minor | Medium |
| E-06 | Agreement in order of magnitude supports use of the… | 1 | Partially Supported | Minor | Medium |
| E-07 | 18 selected field events on 12 magnets contained a… | 2 | Supported | — | Medium |
| E-08 | Under the adopted topology, the only path parallel to… | 1 | Supported | — | Medium |
| E-09 | No evidence of PCS return to the superconducting state… | 1 | Supported | — | Medium |
| E-10 | Inductances were determined in advance from ramps in each… | 1 | Partially Supported | Cosmetic | Medium |
| F-01 | During ramping it is commonly treated as a binary… | 1 | Partially Supported | Minor | Medium |
| F-02 | Published studies report the resistance of thin-film PCS devices… | 1 | Cannot Evaluate | Cosmetic | Medium |
| F-03 | heater requirements for REBCO switches [8]… | 1 | Cannot Evaluate | Cosmetic | Medium |
| F-04 | two 90-Ω thermofoil heaters placed between layers of a… | 1 | Supported | — | Medium |
| F-05 | No quantitative analysis of current separation, final relaxation, and… | 2 | Supported | — | Low |
| F-06 | external current and voltage measurements are sufficient to describe… | 2 | Partially Supported | Minor | Medium |


## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | A. Vl. Gurevich and R. G. Mints, Self-heating in normal metals and superconductors, Reviews of Modern Physics 59, 941 (1987) | abstract | confirmed |
| C-002 | W. J. Skocpol, M. R. Beasley, M. Tinkham, Self-heating hotspots in superconducting thin-film microbridges, Journal of Applied Physics 45, 4054 (1974) | abstract | confirmed |
| C-003 | P. Li et al., Retrapping current, self-heating, and hysteretic current-voltage characteristics in ultranarrow superconducting aluminum nanowires, Physical Review B 84, 184508 (2011) | full_text | confirmed |
| C-004 | H. Nguyen, A. Simon, R. Foster, K. K. Berggren, Modeling electrothermal feedback of superconducting nanowire single photon detectors in SPICE (2025) | full_text | confirmed |
| C-005 | A. Dane et al., Self-heating hotspots in superconducting nanowires cooled by phonon black-body radiation, Nature Communications 13, 5429 (2022) | full_text | confirmed |
| C-006 | L. Bottura, Cable stability, CERN-2014-005, pp. 401-451 (2014) | full_text | confirmed |
| C-007 | P. Balchandani, R. H. Torii, R. Shile, Thin-film persistent current switch, IEEE Trans. Appl. Supercond. 15, 3821 (2005) | abstract | confirmed |
| C-008 | C. Li et al., Persistent current switch for HTS superconducting magnets: design, control strategy, and test results, IEEE Trans. Appl. Supercond. 29 (2019) | abstract | confirmed |
| C-009 | A. Nandawadekar et al., Thermal and electrical behaviour of the persistent current switch for a whole-body superconducting MRI magnet, IEEE Trans. Appl. Supercond. 31 (2021) | abstract | confirmed |
| C-010 | B. Avasthi et al., Persistent current switch for a 1.5 T whole-body MRI magnet, NSCS-28 (2022), INIS RN 55001960 | none | unverified |
| C-011 | V. Marinozzi et al., Effect of coupling currents on the dynamic inductance during fast transient in superconducting magnets, Phys. Rev. ST Accel. Beams 18, 032401 (2015) | abstract | confirmed |


## Appendix C: Limits of this review

- No raw data or code, so no fit or hold estimate was recomputed from data; thresholds and model values were computed from printed coefficients.
- Appendix B atlas sheets and several figures were not examined at high resolution.
- Read only as abstracts: [1], [2], [7], [8], [9], C-011. [10] not reached. Read as preprints: [3], [5].
- Blocked hosts prevented opening a repository copy of [8] and the INIS record.
- The novelty statement was checked with three web searches only.
