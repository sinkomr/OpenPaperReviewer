# Phase 5: Methods deep-dive

## Topic 1: Availability and description of methods

**What the paper does.** Refers to "Methods" (p. 4, p. 7 equation text, p. 10, Fig. 5 caption) and to Supplementary Figs. S1-S6 and Note 1. The manuscript has no Methods section; no supplement or data statement is present.

**What standard practice requires.** A description from which the analysis can be repeated.

**Assessment.** Gap. Fabrication, instruments, sweep rate, integration time, EOT determination, derivative and smoothing, model parameters and calibration are missing.

**Claims affected.** A-03, C-06, E-02, E-03.

**What would close it.** Methods section, Supplementary Information, and the I_d-V_g data with model parameters.

## Topic 2: Temperature-dependent transfer measurements

**What the paper does.** SS statistics over more than five devices per stack (Fig. 3b); 20 repeated sweeps at 7 and 300 K on one 1.2 nm device (Fig. 5).

**What standard practice requires.** Device statistics and repeatability; hysteresis and sweep-direction data for trap studies.

**Assessment.** Sound for SS saturation and for repeatability of the 7 K structure. Gap: no forward/reverse sweeps or sweep-rate dependence, although the text claims sensitivity to slow defect dynamics (Fig. 5 caption).

**Claims affected.** C-02, C-05 (sound); C-07.

**What would close it.** Hysteresis, rate and V_ds dependence on the Fig. 5 device.

## Topic 3: TLM and mobility

**What the paper does.** TLM at 300 and 8 K, mobility vs n_s and T for both stacks (Fig. 2).

**What standard practice requires.** Fit uncertainties, number of sets, stated fit ranges.

**Assessment.** The linear fits look sound by eye and contact resistance is separated, which many two-terminal studies do not do. Gap: one set per stack as far as stated, no uncertainties, fit range of γ absent, γ values disagree between Fig. 2f and 2g.

**Claims affected.** B-02, B-03, B-04.

**What would close it.** Replicate sets, error bars, fit range.

## Topic 4: Consistency of the extraction (charge balance, thermal limit, calibration)

**What the paper does.** D_T^eff = (C_ox/q + n_s')(SS_exp/SS_ref - 1), with SS_ref and E_F(I_d) from a model (p. 10).

**What standard practice requires.** The calibration parameters; a check that the integrated result agrees with the measured gate-voltage swing; an energy axis consistent with Fermi statistics.

**Assessment.** Gap. The formula is algebraically right (E-01). Applied to Fig. 5 with EOT 1.2 nm it does not close: between matched peaks at 7 K it gives 9.2e12 cm-2 against 5.9e12 (up to 1.07e13 over the whole window, against 6e12). At 300 K the balance (6-9e12 against 3.6e12) points the same way, and the energy span (232 meV) is short of the 298 meV needed if the spectrum covers all five decades of current. An effective C_ox/q near 1.0e13 (EOT about 2 nm) would roughly reconcile them; so might a different SS_ref/energy-map pair. The paper does not let a reader decide.

**Claims affected.** A-03, E-02, E-03, F-02.

**What would close it.** Publish C_ox, E_F(I_d), SS_ref(I_d), tail width and V_FB; recompute; show ∫D dE = (C_ox/q)(ΔV_G - Δψ).

## Topic 5: Alternatives and controls for the cryogenic features

**What the paper does.** Attributes structure to localized states; shows a model with Gaussian states reproducing it (Fig. 4e,f).

**What standard practice requires.** A measurement separating charge trapping from channel resonances and contacts, or an independent D(E), as DLTS [C-003] or C-V [C-013] provide.

**Assessment.** Gap.

**Claims affected.** C-07, F-02.

**What would close it.** V_ds, length, four-probe and magnetic-field dependence; an intentionally damaged control; C-V or DLTS on the same stack.

## Topic 6: Band-tail assumption

**What the paper does.** An exponential tail of mobile states, presumably the same at all temperatures (Fig. 4).

**What standard practice requires.** An independently constrained width; monolayer MoS2 estimates are of order 100 meV [C-009], and calculations give temperature-dependent widths [C-007].

**Assessment.** Gap: the width used is not stated. The 7 K energy map implies about 11 meV.

**Claims affected.** D-03, E-02.

**What would close it.** State and justify the width; show the spectrum's sensitivity to it.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data, code, supplement | departs | Topic 1 |
| P-2 | Analysis repeatable | departs | Topic 1 |
| P-3 | Uncertainties on headline values | departs | E-03, Topic 4 |
| P-4 | Calibrations described | departs | Topic 4 |
| P-5 | Null control for features | departs | Topic 5 |
| P-6 | Alternatives tested | departs | C-07, B-03 |
| P-7 | Processing robustness | not enough detail to tell | C-05 |
| P-8 | Independent line of evidence | departs | C-07, F-02 |
| P-9 | Internal consistency | departs | B-04, E-03, C-03 |
| P-10 | Established limits | not enough detail to tell | E-02 |
| P-11 | Device numbers and selection | not enough detail to tell | Topic 2, 3 |
| P-12 | Tail contribution to SS-based traps | complies | C-04 |
| P-13 | Independent D(E) comparison | departs | F-02 |
| P-14 | Tail width plausibility | not enough detail to tell | Topic 6 |

## Effect on verdicts

No verdict changed.
