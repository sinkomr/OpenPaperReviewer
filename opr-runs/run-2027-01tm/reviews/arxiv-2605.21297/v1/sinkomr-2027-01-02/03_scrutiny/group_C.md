# Group C: Charging and chemical-potential asymmetry

### C-01: Charging originates from STO

**Claim (verbatim).** "The charging effect, induced by the DC pulse, originates from the SrTiO3(111) substrate (Fig. S1)" (p.6; Fig. S1, S3)

**Internal evidence.** Fig. S1: rho_yx(0) falls from 22.9 to 1.8 kOhm at fixed Vg = +5 V. Fig. S3: the InP (343) device keeps 20.8 against 21.2 kOhm.

**Literature.** Yuan et al. also report that pulsing at Vg0 usually tunes the sample away from the QAH regime [C-001].

**Alternatives.** InP device differs also in having a top gate and was pulsed to 100 uA, not 150-200 uA; irreversible change is excluded for STO by the recovery on gate cycling (Fig. S2b, partial). Neither removes the contrast.

**Standard practice.** One device each; a matched pulse amplitude would be better (P-8).

**Strongest reading.** Pulse-induced shift of the electrostatic state tied to the STO substrate.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: SI Fig. S1; paper: SI Fig. S3
- **Summary:** At fixed Vg the STO device changes strongly after pulsing and the InP control barely does.

### C-02: Same effect causes gate hysteresis

**Check.** Chang et al. attribute a gate-sweep hysteresis to the charging effect of the high-dielectric SrTiO3 substrate [C-003]. It does not concern pulses.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The cited work attributes gate-sweep hysteresis to STO charging.

### C-03: All stacks charge toward holes and stay

**Claim (verbatim).** "We note that all four heterostructures consistently charge towards the hole-doped side after the first DC pulse and remain stable thereafter, even when initially tuned to the charge-neutral point or electron-doped regime." (p.9)

**Internal evidence.** Fig. S1 and S2 show only the (343) device started at Vg = +5 V. Its post-pulse Vg sweep finds the QAH extremum near +25 V (Fig. S2b), which places the state on the hole side. No direct before/after data for (043), (342), (340), none for an electron-doped start, none for stability over time.

**Authors' best reply.** Fig. 2's post-pulse values can be set against equilibrium values at the same gate, Vg - Vg0 = -20 V (SI Figs. S4-S7, read approximately): 0.27 against 0.4 kOhm (043), 0.9 against 2 (343), 2.6 against 4 (342), but 0.22 against 0.07 (340). This indirectly suggests a shift in three stacks, not in (340); it does not fix the carrier sign and ignores gate history.

**Alternatives.** A drop in rho_yx(0) alone does not give the carrier sign, since rho_yx(0) falls on both sides of Vg0 (Fig. 1h-k). The Vg sweep of Fig. S2b is itself hysteretic.

**Standard practice.** Before/after gate traces for each sample and starting point (P-11).

**Strongest reading.** A (343) device pulsed at neutrality ends hole-side shifted.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: SI Fig. S1; paper: SI Fig. S2; paper: Fig. 2; paper: SI Figs. S4-S7
- **Would settle it:** rho_yx(0) vs Vg before and after pulsing for all four devices, from neutral and electron-doped starts.
- **Summary:** Charging toward holes is shown directly for one (343) device started at Vg0, not for all four or for electron-doped starts.

### C-04: No charging on InP

**Claim (verbatim).** "This current pulse-induced charging effect is absent in our heterostructures grown on InP(111)A substrates" (p.9; Fig. S3)

**Internal evidence.** Fig. S3: rho_yx(0) 21.2 kOhm before and 20.8 kOhm after pulsing to +/-100 uA. The text says "heterostructures"; the SI describes one (343) control.

**Strongest reading.** Charging is negligible in one InP-grown (343) device up to 100 uA.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI Fig. S3
- **Would settle it:** A second InP device, pulsed to the same current as the STO devices.
- **Summary:** Shown for one (343) heterostructure on InP, not for heterostructures in general.

### C-05: Bottom layer charges more strongly

**Claim (verbatim).** "Because the bottom Cr-doped (Bi,Sb)2Te3 layer is in direct contact with the SrTiO3(111) substrate, it experiences the strongest charging effect, which shifts its chemical potential EF further downward towards the bulk valence band (Fig. 4a)." (p.8)

**Internal evidence.** Fig. 4a is a schematic. The paper says the charging "is difficult to characterize directly" (p.9). No capacitance, quantum oscillation, dual-gate or electrostatic model is given for the two surfaces of a 10 nm stack.

**Literature.** Yuan et al. proposed a post-pulse asymmetric potential between the surfaces, without measuring it layer by layer [C-001]. References 27-29 and 35, cited on p.3 for the STO effect, were not opened beyond 35, which reports back-gate tuning of Bi2Se3 on STO [C-006], not a pulse-induced top-bottom asymmetry.

**Alternatives.** A substrate below the film does screen more strongly at the near surface, so the direction is physically plausible; its size relative to the built-in asymmetry is unknown.

**Standard practice.** A dual-gate measurement or electrostatic estimate (P-9).

**Strongest reading.** A back-side charge would be expected to shift the lower surface somewhat more than the upper one.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p.9; paper: Fig. 4a
- **Would settle it:** Dual-gate control of the two surfaces with pulsed switching, or an electrostatic estimate of the potential drop across the stack.
- **Summary:** No layer-resolved measurement or electrostatic estimate shows which surface shifts more.

### C-06: Gate control of ferromagnetism

**Claim (verbatim).** "For (Vg -Vg0) = -100 V, i.e., the p-doped regime, the ferromagnetism is enhanced, whereas for (Vg -Vg0) = +100 V, i.e., the n-doped regime, the ferromagnetism is weakened" (p.9; Fig. 4b, c)

**Internal evidence.** Fig. 4d, e: coercive field is larger at -100 V than at +100 V. Fig. 4b, c: the Hall amplitude at -100 V is the smallest of the three. The Kou et al. abstract reports Fermi-level control of surface-mediated ferromagnetism, with enhancement or suppression depending on the heterostructure [C-005].

**Strongest reading.** Coercivity increases under hole gating and decreases under electron gating.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b-e; C-005
- **Would settle it:** Curie temperature or magnetization against gate voltage.
- **Summary:** Coercivity rises on hole gating, but the Hall amplitude falls; "ferromagnetism enhanced" holds for coercivity only.

### C-07: Coercive field saturation values

**Claim (verbatim).** "Although both the (043) and (340) heterostructures exhibit similar trends, 0Hc saturates at ~0.086 T for the (043) heterostructure, but only ~0.055 T for the (340) heterostructure." (p.9; Fig. 4d, e)

**Internal evidence.** (043) is flat near 0.087 T below -20 V. (340) reads 0.046, 0.040, 0.047 and 0.055 T at -5, -30, -50, -100 V.

**Strongest reading.** At -100 V the values are about 0.086 and 0.055 T.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4e
- **Would settle it:** Restate as values at -100 V.
- **Summary:** The (340) coercive field does not saturate: it is non-monotonic and still rising at -100 V.

### C-08: Loops nearly identical, so not growth

**Claim (verbatim).** "Because the Hall hysteresis loops at (Vg -Vg0) = 0 V are nearly identical, the observed asymmetry cannot be attributed to MBE growth-induced variations reported in a prior study of (Bi,Sb)2Te3 films on InP(111) substrates" (p.9; Fig. 4b, c)

**Internal evidence.** At Vg0, Fig. 4b, c give saturation of about 3.1 kOhm for (043) and 4.0 kOhm for (340) (Fig. 1: 2.972 and 3.639 kOhm); Fig. 4d, e give coercive fields of about 0.027 and 0.036 T; the (340) loop has a kink that (043) lacks.

**Literature.** Yoshimi et al. report that inverted bilayers grown on InP differ because interface disorder depends on growth order [C-004], which is the alternative the sentence sets aside.

**Authors' best reply.** The zero-gate differences (about 30 %) are smaller than the coercive-field difference at -100 V (0.086 against 0.055 T), and their order is reversed. That makes a fixed offset an unlikely whole explanation, but the loops are still not nearly identical, and a gate-dependent growth effect is not excluded.

**Alternatives.** Growth-order disorder, different interfaces with STO and Al2O3, and different doping. Similar zero-gate loops would not exclude these at -100 V in any case.

**Standard practice.** Replicate devices and a substrate- or order-swapped control (P-9).

**Strongest reading.** Both bilayers show hysteretic loops of similar order of magnitude.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b-e; paper: Fig. 1d, g; C-004
- **Would settle it:** Several (043) and (340) devices, with the spread of loop parameters, against the difference between the two stacks.
- **Summary:** The two loops differ in amplitude, coercive field and shape, so they are not nearly identical.

### C-09: Bottom layer more charged, larger ratio

**Claim (verbatim).** "These results indicate that the bottom Cr-doped (Bi,Sb)2Te3 layer is more strongly charged than the top Cr-doped (Bi,Sb)2Te3 layer, resulting in larger spin accumulation and an enhanced SOT switching ratio." (p.9)

**Internal evidence.** Fig. 4b-e compare coercive fields of two separate bilayers under static gate voltage. They show that gating from the back affects the film with the magnetic layer at the bottom more. No pulse, charge density or spin accumulation is measured, and the step excluding growth differences fails (C-08).

**Alternatives.** Different proximity to the gate interface (which does favour the stated direction), growth-order disorder, and different coercivity mechanisms.

**Standard practice.** A measurement on the charged state itself (P-5).

**Strongest reading.** A static back gate changes the coercivity of the bottom-doped bilayer more than that of the top-doped one.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b-e
- **Would settle it:** Layer-resolved carrier density after pulsing, or dual-gated switching.
- **Summary:** Equilibrium back-gate sweeps of two different films do not measure pulse-induced charge on the two surfaces of one film.

### C-10: Inverted bilayers switch unequally

**Check.** Fig. 2c and f differ far beyond reading error. With one device per stack, device-to-device spread is unknown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** 70 % against 29 % for the two devices measured.

### C-11: Hall value as a doping proxy

**Claim (verbatim).** "A smaller yx(0) value corresponds to stronger hole doping, indicating a lower EF." (p.9)

**Internal evidence.** Fig. 1h-k show rho_yx(0) falling on both sides of Vg0. The rule therefore needs the sign established independently, which is done only for (343) (Fig. S2b).

**Strongest reading.** On the hole side, smaller rho_yx(0) means lower Fermi level.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1h-k; paper: SI Fig. S2b
- **Would settle it:** State the sign evidence for each point of Fig. 4f-i, for example the ordinary Hall slope.
- **Summary:** Holds on the hole side of neutrality only; rho_yx(0) also falls with electron doping.

### C-12: Ratio trends with doping

**Claim (verbatim).** "With increasing hole doping, the switching ratio increases from ~60.7% to ~72.7% for the (043) heterostructure and ~60.6% to ~66.0% for the (343) heterostructure (Fig. 4f,g). In contrast, the (342) and (340) heterostructures … show reduced SOT switching ratios, from 15.3% to 5.4% for the (342) heterostructure and from 24.9% to 20.6% for the (340) heterostructure (Fig. 4h, i)." (p.10; Fig. 4f-i)

**Internal evidence.** Read from Fig. 4f-i, the four points per sample reproduce the stated end values. Changes are 12, 5, 10 and 4 points. For (340), Fig. 2 gives 28.9 % at 215.7 Ohm but Fig. 4i about 25 % at about 210 Ohm: a 4-point difference at nearly the same state, equal to the whole (340) trend. (343) is flat between about 690 and 850 Ohm. No repeats, error bars or gate values are given.

**Alternatives.** Drift between runs, dependence on pulse history, or the shrinking denominator rho_yx(0).

**Standard practice.** Repeated loops with spread at each point, gate voltage stated (P-12, P-13).

**Strongest reading.** In single runs the ratio of (043), (343) and (342) changes with post-pulse Hall value; the (043) and (342) changes are the clearest.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4f-i; paper: p.7
- **Would settle it:** Repeat loops at each state with uncertainties, and report Delta rho_yx in ohms with the gate voltage.
- **Summary:** The plotted points give the stated ranges, but small trends lack spread, and (340) data differ from Fig. 2 by as much as the trend.

### C-13: Current shunting in (340)

**Claim (verbatim).** "For the (340) heterostructure, the more substantial hole accumulation at the bottom Cr-doped (Bi,Sb)2Te3 layer directs more current through the bottom gapless surface states, thereby diminishing the SOT switching efficiency of the top Cr-doped (Bi,Sb)2Te3 layer (Fig. 1c)." (p.10)

**Internal evidence.** The explanation is offered for a 4-point change. No layer conductivities or current distribution are measured or modelled.

**Alternatives.** Gate- or charge-dependent torque efficiency, anisotropy or coercivity.

**Standard practice.** Parallel-channel estimate (P-9).

**Strongest reading.** A possible reading of a small change.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.10
- **Would settle it:** Layer-resolved conductance estimate, or torque efficiency against Fermi level.
- **Summary:** No measurement or estimate of how current divides between the surfaces.

## Group C summary

- Verdicts: 3 Supported, 6 Partially Supported, 3 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-03, C-05, C-09, C-12
- Registry changes made in this phase: none
