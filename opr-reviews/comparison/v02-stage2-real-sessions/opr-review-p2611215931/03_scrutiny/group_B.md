# Group B: interferometer phase response and its magnetic history

### B-01: sinusoidal fit of the switching-current boundary gives the relative phase
**Claim (verbatim).** "We extract the relative phase offset by fitting the oscillations to ISW (H⊥ ) = A sin(2π H⊥ /δH⊥ + φ0 ) + I0" (p. 2)

**Internal evidence.** Fig. 2a,b overlay the fit (white dashed) on the switching-current boundary, which it follows over about three periods. The loop area implied by δH⊥ = 460 μT is Φ0/δH⊥ = 2.07×10⁻¹⁵ Wb / 4.6×10⁻⁴ T ≈ 4.5 μm², consistent with Fig. 1a. Not shown: residuals; the switching-current definition (the Fig. 3 caption says the detection threshold enters the error bars); the polarity fitted (Fig. 2a,b show positive bias only); how the H⊥ correction is determined ("approximately 1° out-of-plane misalignment", SM p. 1, two sentences; no uncertainty, no uncorrected data). The correction is large: sin 1° = 0.0175, so +40 mT gives 0.70 mT ≈ 1.5 periods, and the 80 mT between −40 and +40 mT gives 1.40 mT ≈ 3.0 periods ≈ 19 rad ≈ 6.1π, about three times the reported δφ0 ≈ 2π; an angle error of 0.07° changes δφ0 by about ±0.4π (the bound the plateaus give, B-03). [41], the authors' earlier interferometer experiment, also found an H∥-dependent drift of the current-phase relation that it attributed to chip tilt [C-003].

**Literature.** [21] takes φ0 from the zero-supercurrent crossing against a pinched-off baseline, shows controls the paper lacks (field parallel to the current gives no shift; angle dependence) and stresses microtesla control of the perpendicular field [C-002]. [46] and [47] say nothing about extracting a phase from a nonsinusoidal pattern, but [47] shows that I_SW⁺(Φ) and I_SW⁻(Φ) are not simply sinusoidal and can differ [C-006, C-007].

**Alternatives.** If the current-phase relation is nonsinusoidal, as the paper's 21% diode efficiency implies (D-04), a sinusoidal fit returns the first-harmonic phase of the pattern, which equals φ0 only if the whole relation shifts rigidly; the phases from I⁺ and from |I⁻| can also differ.

**Standard practice.** A nonmagnetic-target control over the same H∥ range, a documented cross-talk calibration with its uncertainty, and the polarity and threshold used (P-8, P-23, P-24, P-25).

**Strongest reading.** The fit extracts the fundamental-harmonic phase of the positive-bias switching-current pattern on an H⊥ axis corrected by an undocumented angle; the uncorrected pattern shifts by about 6π over the plotted range.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 2; p. 3; Fig. 2a,b; SM p. 1; C-002; C-003
- **Would settle it:** the same protocol with the reference junction as the probed junction (target depleted), plus the cross-talk angle and its uncertainty.
- **Summary:** The method is standard, but the cross-talk correction, threshold and polarity are undocumented while the correction is about three times the signal.

### B-02: interference pattern shifts along H⊥ as H∥ changes

**Check.** Fig. 2a (+40 mT) and Fig. 2b (−25 mT) show patterns displaced along H⊥ relative to each other by a fraction of the 460 μT period. The raw displacement between those two fields would be 65 mT × 0.0175 = 1.1 mT ≈ 2.5 periods from tilt alone, so the displacement visible within the plotted ±0.75 mT range is the part left after the correction (B-01), and whether it is intrinsic is B-03 and B-05. As a statement that the pattern is displaced by H∥, it is plainly shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The displacement is shown in the corrected maps; its intrinsic part is judged in B-03 and B-05.

### B-03: the phase offset evolves continuously between saturated values

**Claim (verbatim).** "the phase offset evolves continuously between opposite saturated values" (p. 2, Fig. 2c)

**Internal evidence.** Fig. 2c shows about 27 points per sweep branch, spaced 5 mT apart (read from the plotted markers against the ±2π frame and the −40, 0, 40 mT ticks), running smoothly from about +1.35π (negative saturation) to about −1.3π (red branch) or −1.5π (blue branch, which creeps back to about −1.4π by 65 mT), with flat plateaus beyond about ±50 mT and neighbouring points differing by up to about 0.25π per step (so the phase is unambiguously tracked, with no wrapping). Device 2 shows the same hysteretic pattern over a smaller range (about ±0.75π) and with a less symmetric shape (Fig. S2a): its blue branch flattens near −0.5π and the two branches cross near +40 mT. Flat plateaus are an internal check on the correction: a residual angle error δθ leaves a residual slope of 2π × δθ(rad) / 0.46 mT per mT, so a plateau flat to about 0.1π over 20 mT (the red branch is flat to 0.03π; the blue branch's right-hand plateau changes by about 0.1π over 25 mT) bounds δθ at about 1.1×10⁻³ rad ≈ 0.07°, which in turn bounds the error on δφ0 at about ±0.4π. The 5 mT sampling and the single sweep per branch mean that jumps narrower than that would be missed, and Fig. 1b,c do show abrupt features near ±25 mT in the subgap resistance; the phase curve shows no visible step there. No error bars are given in Fig. 2c, and no repeat is shown.

**Literature.** [41] reports an abrupt π-to-0 switch within a window of about 10 mT near the coercive field [C-003]; the present curve is smooth over about 60 mT in a junction that stays superconducting over ±110 mT, so the contrast is real (see B-06).

**Alternatives.** A smooth curve is what a ramp (cross-talk) plus a step would look like if the correction were wrong. The flat plateaus argue against that. Averaging over domain flips cannot occur within a single sweep at one H∥, so the continuity is a property of the data as taken.

**Standard practice.** Error bars per point and a repeat sweep (P-3, P-12).

**Strongest reading.** On device 1 (and device 2) the pattern phase relative to the reference junction changes smoothly with H∥ over about 60 mT at 5 mT resolution, with flat plateaus at both ends.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c; Fig. S2a; Fig. 1b,c
- **Summary:** A smooth, saturating phase curve at 5 mT resolution; the plateau flatness is an internal check on the cross-talk correction.

### B-04: hysteresis and a remanent phase bias at zero applied field

**Claim (verbatim).** "The evolution is hysteretic, with distinct phase branches persisting at zero applied field, revealing a remanent phase bias." (p. 2)

**Internal evidence.** In Fig. 2c the two sweep branches cross zero phase at about +8 mT and −8 mT and are separated at H∥ = 0 by about 0.77π (the markers sit at about +0.39π and −0.39π; ±0.05π). That is about twice the saturating value of about 0.4π in Fig. 5b (End Matter, excursions up to 60 mT), a difference the paper does not mention; both are zero-field read-outs, so the H∥-proportional cross-talk correction does not enter either, and the protocols differ (sweeps from ±65 mT in Fig. 2c, excursions without re-saturation in Fig. 5). Device 2 shows branches separated at zero by about 0.8π (markers at about ±0.4π, Fig. S2a). The field scale of the hysteresis matches the abrupt subgap features near ±25 mT in Fig. 1b,c and the coercive field of about 30 mT that [35] measured for EuS wires [C-008].

**Alternatives.** Hysteretic perpendicular-field offsets can arise from magnet remanence or flux trapped in the Al leads after a ±200 mT axial cycle, which has a perpendicular component of 3.5 mT at 1° tilt. The observed remanent separation is 0.2 periods (Fig. 5b) to 0.4 periods (Fig. 2c), about 90–180 μT of equivalent H⊥, which is 0.05–0.09% of the 200 mT polarising field; whether magnet leakage or trapped vortices can reach that is not stated (speculation; unquantified, depends on the magnet and on the vortex pinning). Stray flux from the EuS through the loop is small: [35] gives stray fields as negligible for the wire, and its flux numbers give a few ×10⁻² Φ0 for a loop like this one [C-008] (my estimate from its numbers: zero for a symmetric loop, about 0.01–0.02 Φ0 for an unbalanced one, and an absolute ceiling of 0.06–0.08 Φ0 per pole, doubling on reversal), below the 0.2–0.4 Φ0 observed; the ceiling is not far below the Fig. 5b separation, so this alternative is weak on these numbers but is not excluded by a measurement. A hysteresis that tracks the EuS coercivity, repeats in a second device and (see C-01) changes with gate voltage is not what a gate-independent magnet or vortex artefact would do.

**Strongest reading.** Distinct, field-history-dependent pattern phases persist at zero field in both devices, with a separation of about 0.8π in Figs. 2c and S2a and about 0.4π in Fig. 5b.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c; Fig. 5b; Fig. S2a; Fig. 1b,c; C-008
- **Summary:** Distinct zero-field branches in two devices (0.8π in Figs. 2c, S2a; 0.4π in Fig. 5b), on the EuS coercive scale; gate-independent artefacts are disfavoured, not excluded by a control.

### B-05: a continuous, hysteretic anomalous phase shift

**Claim (verbatim).** "Using a superconducting interferometer, we observe a continuous, hysteretic anomalous phase shift under axial magnetic-field sweeps." (Abstract)

**Internal evidence.** The measured quantity is the phase of the interference pattern between the target and the reference arms, with an arbitrary common offset removed. A change of this phase with H∥ is a magnetically induced relative phase, which is what the paper calls anomalous. Attribution to the target junction is supported by four things: the reference junction is nonmagnetic, the hysteresis tracks EuS coercivity, device 2 repeats it, and, most strongly, the size of the excursion depends on gate voltage by a factor of four (C-01), which no gate-independent flux or magnet artefact can do. What is missing is the standard control, a nonmagnetic target in the same loop and field range (P-23), and the check that the pattern phase is the junction's φ0 (B-01).

First-principles checks. Symmetry: [14] finds a finite φ0 only for a field component along the spin–orbit axis, which is transverse to the wire, and for a field along the wire axis only the 0 and π states in a single channel [C-001]; an axial magnetisation therefore gives φ0 only if the exchange field has a transverse component, which the End Matter model requires explicitly (E-06) and which [43, 44] do not show (E-07). The effect is odd under reversal of the magnetisation, as the saturated ±1.3π plateaus are. Size: with the paper's numbers (h_ex ≈ 0.1 meV, μN = 2 meV, m* = 0.023 m0, L = 100 nm), the ballistic Zeeman phase 2h_ex L / (ħ v_F) with v_F = sqrt(2μN/m*) ≈ 1.8×10⁵ m/s (ħ v_F ≈ 115 meV nm) is about 0.17 rad ≈ 0.05π, against a measured excursion of about π per saturated state; [14] finds φ0 of 0.1–0.3π away from 0 or π [C-001]. A single-channel ballistic estimate understates what slow electrons near a subband edge or several channels can give (calculation with stated assumptions; not a test). The size therefore needs a larger effective exchange or a different regime than the simulation provides; this does not bear on whether the shift exists.

**Literature.** [12–16] establish the φ0 effect in the presence of spin–orbit coupling and a Zeeman field. [21] observes a gate-controlled φ0 of about 0.2–0.25π at 100 mT in a 2DEG, with controls [C-002]; the shift here is several times larger.

**Alternatives.** Cross-talk, flux trapping, stray flux and the fit-phase caveat (B-01, B-04); the gate dependence excludes the gate-independent ones.

**Strongest reading.** A continuous, hysteretic, gate-dependent phase shift of the target junction relative to the reference is observed. Calling it an anomalous phase of the junction is reasonable; the size of the excursion rests on an undocumented calibration and its mechanism is not shown.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c; Fig. 3a; Fig. S2a; C-001; C-002
- **Summary:** Hysteresis, EuS coercivity and a gate-dependent size support a junction origin; the missing control and fit-phase caveat keep confidence at Medium.

### B-06: continuous evolution contrasts with abrupt 0–π transitions of earlier work

**Check.** [41] was read in full: it is an interferometer experiment with a nonmagnetic reference junction, which shows a π-to-0 switch within a window of about 10 mT near the coercive field and attributes it to discrete EuS domain flips; it reports no continuous evolution [C-003]. The paper's description of [41] is accurate. The present junction is a different device whose superconducting window is about ±110 mT, so the two results are compared across devices, and the contrast is in the data (Fig. 2c is smooth over about 60 mT).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The comparison with [41] is accurately described and visible in Fig. 2c; it compares different devices.

### B-07: remanent phase difference evolves continuously with the excursion field

**Check.** Fig. 5b (about 8 points, error bars about ±0.02π) rises from about 0 at H_D ≈ 5 mT (0.06π at 1 mT) to about 0.2π at 10 mT, 0.31π at 20 mT and 0.38–0.42π from 30 mT, then flattens, with one lower point near 50 mT (about one error bar below its neighbours). Most of the change takes place between 5 and 20 mT, which is a steep rise on the 5–10 mT sampling; "continuous" holds at that resolution.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A rise and plateau of about 0.4π; sampling is coarse where the rise is steepest.

### B-08: consistent with gradual reconfiguration of the EuS magnetisation

**Check.** The statement is hedged ("consistent with") and no magnetometry of these devices is shown. The field scale of the rise (5–30 mT) matches the coercive field of about 30 mT measured on EuS wires with axial easy axis by [35] [C-008] and the abrupt features near ±25 mT in Fig. 1b,c, so it is consistent with magnetisation reversal; it does not distinguish a gradual reconfiguration from a few discrete domain flips seen at coarse sampling.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Summary:** Field scales agree with EuS reversal; the claim is hedged and no magnetisation data are shown.

### B-09: programmable Josephson phase battery

**Claim (verbatim).** "The magnetic-field excursion thus acts as a write operation, setting a remanent phase bias that persists after removal of the external field. In this sense, the junction operates as a programmable Josephson phase battery." (End Matter, Appendix A)

**Internal evidence.** Fig. 5 shows that the zero-field pattern phase after an excursion depends on the excursion field, up to a difference of about 0.4π between the two polarities (the two sweep branches of Fig. 2c differ by about 0.8π at zero field, so the programmable range reached in Fig. 5 is about half of it). Not shown: retention in time at zero field, repeated write–read cycles at one setting, whether the programmed phase is stable between thermal cycles, and that a defined phase bias is delivered to a circuit (the phase is measured relative to the reference junction inside the loop).

**Literature.** The term comes from [20], which was opened in Phase 7 (abstract and a text search only): it defines a phase battery as "a quantum equipment which provides a persistent phase bias" and reports continuous tuning of φ0 in a different system [C-015].

**Strongest reading.** Magnetic-field excursions of 10–60 mT set a zero-field pattern phase that differs by up to about 0.4π between the two polarities, on one device.

**Headline.** I changed the flag to "no" in the registry. The abstract and title do not use the battery term; the abstract's remanent-bias statement is carried by B-04 and B-07, and the battery label appears in the conclusions with the qualifier "in this sense".

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: End Matter Appendix A; Fig. 5; p. 4
- **Would settle it:** the zero-field phase measured repeatedly for the same write over hours and several write–read cycles.
- **Summary:** Writing a remanent phase is shown once; retention, repeatability and delivery to a circuit are not.

### B-10: the difference removes the arbitrary offset

**Check.** True for a constant offset. A correction error that is linear in H∥ is not removed: it enters δφ0 doubled (2π × (80 mT / 0.46 mT) × δθ, see B-03). The paper's text addresses the correction separately, so the statement is accurate as written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Correct for a constant offset; calibration errors in the cross-talk term remain in δφ0.

### B-11: stray-field orbital effects may contribute

**Check.** Both citations were read in full. [35] measured the stray field of EuS wires and reports it as negligible for the wire, with a coercive field of about 30 mT and single-domain behaviour after field-cooling [C-008]. [48] gives an orbital route to a diode effect and anomalous current through Meissner screening of an applied in-plane field, and nothing on stray fields [C-010]. The sentence is hedged ("may also contribute"); neither source supports it as stated, and my estimate from [35]'s numbers for a loop of this size is at most a few ×10⁻² Φ0, small against the observed excursion. The paper does not estimate it, and nothing downstream rests on it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-008; C-010
- **Would settle it:** an estimate of the EuS stray flux through the loop from the measured magnetisation.
- **Summary:** Hedged statement; the cited sources show the stray field is small and give an orbital route only for applied fields.

## Group B summary

- Verdicts: 8 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03, B-04, B-05 (C, F), B-01 (C)
- Registry changes made in this phase: B-09 headline flag changed from yes to no (reason in its block)
