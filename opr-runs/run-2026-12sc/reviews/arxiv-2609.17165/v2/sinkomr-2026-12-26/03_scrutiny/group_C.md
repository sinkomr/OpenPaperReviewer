# Group C scrutiny: Phase sensitivity and transfer of the phase reference

### C-01: Ideal degenerate-amplifier response

**Claim (verbatim).** "the degenerate response (orange curves) spans ±17 dB and closely matches the expected profile of a perfect degenerate parametric amplifier" (p. 4; Fig. 3(b,c))

**Internal evidence.** Fig. 3(b,c) data follow the r = 2 curves (e^r = 17.4 dB). From the embedded image of Fig. 3(a), the phase-averaged power gain in the locked window is about 13.7 dB, giving r ≈ 1.9, consistent. The trace outside the window is flat.

**Literature.** Standard degenerate parametric amplifier relations.

**Alternatives.** Interference with a fixed leaked tone at the signal frequency would not give the output-phase steps of Fig. 3(c) together with π periodicity.

**Standard practice.** r is chosen, not fitted with an uncertainty; destructive points near the noise floor are few. Neither affects the claim.

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3(a–c); S4 A
- **Summary:** Gain magnitude and output phase follow Eqs. S16–S17 with r = 2, with an off-lock control.

### C-02: Off-lock gain value

**Claim (verbatim).** "while the non-degenerate gain remains constant at ∼ 7 dB for all input phases" (p. 4; Fig. 3 caption)

**Internal evidence.** The red trace of Fig. 3(b) reads about 4 ± 1 dB on the −20 to 20 dB axis, and the image of Fig. 3(a) near fdc = 11.85 GHz gives a similar level. The phase independence holds.

**Literature.** None.

**Alternatives.** The text value may refer to another run or bias point.

**Standard practice.** One value per quantity (P-10).

**Strongest reading.** Off-lock gain is phase-independent at about 4 dB.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3(b)
- **Would settle it:** The numerical mean of the Fig. 3(b) red trace.
- **Summary:** The plotted red trace sits near 4 dB, not 7 dB.

### C-03: First phase-sensitive gain

**Claim (verbatim).** "Critically, the phase reference enables the first observation of phase-sensitive gain and sqeezing in a dc-biased amplifier." (Abstract)

**Internal evidence.** Fig. 3 shows π-periodic gain and deamplification on locking, absent off lock. This claim is judged for the gain; the squeezing half of the sentence is D-02.

**Literature.** The same circuit family without a voltage standard shows no degenerate gain experimentally, and attributes a failed fit at the degenerate point at high signal power to injection locking [C-001]; that is not a phase-resolved demonstration. A dc-biased junction source showed two-mode squeezing correlations without a phase reference [C-003]. Two web searches found theory proposals for injection locking but no earlier experiment of this kind.

**Alternatives.** An unreported or uncovered earlier result cannot be excluded by a short search.

**Standard practice.** The priority claim would be firmer with the earlier high-power locking observation [C-001] discussed.

**Strongest reading.** Phase-sensitive gain in a dc-biased amplifier, with no earlier report found.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3; C-001; C-003
- **Summary:** Phase-sensitive gain is clearly shown; a limited search found no earlier demonstration in a dc-biased amplifier. Squeezing is judged in D-02.

### C-04: Transfer via the order parameter

**Claim (verbatim).** "demonstrate that this reference is coherently transferred to an inelastic Cooper-pair tunneling amplifier (ICTA) via the superconducting order parameter." (Abstract; conclusion)

**Internal evidence.** Phase-sensitive gain appears only in the locked window. Within it, the squeezing angle rotates continuously with fdc (Figs. 3(a), 5(c–e)) while the frequency stays fixed. A leaked tone from the generator has a phase set by the generator, not by the dc bias, so it cannot be the main pump. A phase that tracks the dc current is what a dc-connected junction phase predicts (size of the slope: see C-06).

**Literature.** The second Josephson relation links phase across the shared dc line.

**Alternatives.** (1) RF leakage as pump: disfavoured by the bias-dependent angle; isolation about 46 dB (A-04). (2) Parasitic electromagnetic coupling of the junction's own 12 GHz emission to the SQUID: the same isolation measurement bounds it only indirectly.

**Standard practice.** A control that breaks the dc path while keeping the RF path would be decisive; it is not done, and would need a second chip. Optional given the bias dependence.

**Strongest reading.** As written, at low drive power.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(a); Fig. 5(c–e); S4 B
- **Summary:** The squeezing angle follows the dc bias inside the locked window, which a fixed-phase leaked tone would not do.

### C-05: Angle tunable through dc current

**Claim (verbatim).** "with the squeezing angle being precisely tunable via the bias-induced dc current." (Conclusion)

**Internal evidence.** From Fig. 5(c–e) the major-axis angle is 19.5°, 41.3° and 67.2° at 12.00, 11.98 and 11.96 GHz; Fig. 3(a) shows a continuous rotation. The rate is not the one predicted (C-06).

**Literature.** None needed.

**Alternatives.** Thermal or flux drift during a bias sweep: would not repeat between Figs. 3 and 5.

**Standard practice.** "Precisely" would need a measured angle uncertainty or stability (P-3). This is a caveat and does not change what the data show.

**Strongest reading.** The angle is tunable with the external bias.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(a); Fig. 5(b–e)
- **Summary:** The angle moves smoothly and monotonically with fdc in the locked window; no precision figure is given.

### C-06: 500 MHz per turn matches data

**Claim (verbatim).** "Using the designed series inductance L = 10 nH of the low-pass filter, we obtain a slope of ∆fdc = 500 MHz per full phase turn, closely matching the experimental data." (p. 4)

**Internal evidence.** The formula gives 500 MHz per 2π of ϕdc (recomputed: R/L = 5 Ω/10 nH = 5e8 s⁻¹). By Eq. S15, ϕdc turns once when the gain pattern moves by π in input phase. From Fig. 3(a) (−65 dBm), the second harmonic of the gain advances 360° per about 200 MHz across 11.95–12.05 GHz, nearly linearly. In Fig. 5(c–e) the ellipse rotates 48° over 40 MHz; the pump phase is twice that, 95°, or one turn per about 150 MHz. The formula would give 14° of ellipse rotation, not 48°. Fig. 4 is mixed: (c), at −55 dBm, gives about 420–460 MHz per turn, close to the formula; (d), at −43 dBm, about 250 MHz on average.

**Literature.** Inside a Shapiro step the junction's own phase relative to the drive changes with the current it carries, I = I_step sin Δψ; injection locking in such circuits is described by an Adler-like equation [C-004].

**Alternatives.** (a) The authors might count a "full phase turn" as 2π on the input-phase axis, as the Fig. 4 caption appears to do with "squeezing angle". Then Fig. 3(a) takes about 400 MHz and Fig. 4(d) 500 MHz, much closer to the text. That counting is not what Eqs. S15 and the ϕ formula give: one turn of ϕdc is π of input phase, and Fig. 5 would still take only about 300 MHz per 360° of ellipse rotation. (b) Table S2 lists 10, 5 and 10 nH; their sum, 25 nH, would give 200 MHz per turn, as in Fig. 3(a). In the circuit of Fig. S2(b), however, only one 10 nH coil lies between the JVS and the node shared with the ICTA, and the coil to the ICTA carries no dc current, so the sum is not the relevant value unless the drawing differs from the chip. (c) (hypothesis) Adding Δψ = arcsin(Δf/W) to the inductive term, with half-width W ≈ 55–65 MHz, gives roughly 200–230 MHz per turn at the centre. It predicts curvature toward the step edges, which the nearly linear Fig. 3(a) data neither clearly show nor exclude, and a return to 500 MHz for wide steps, which Fig. 4(c) is near and Fig. 4(d) is not.

**Standard practice.** Overlay the predicted stripe on Fig. 3(a) (P-17).

**Strongest reading.** The angle depends on fdc through the dc current; at low drive power the 10 nH formula accounts for only part of the slope.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(a); Fig. 5(c–e); Eq. S15
- **Would settle it:** An overlay of the model on Fig. 3(a), and the slope measured against RF power with the step width.
- **Summary:** By Eq. S15, the pump phase turns once per about 200 MHz (Fig. 3a) and 150–165 MHz (Fig. 5), 2.5–3 times faster than the 10 nH formula predicts.

### C-07: 500 MHz period and 2π drop

**Claim (verbatim).** "The observed frequency periodicity ∆fdc = 0.5 GHz is consistent with a current-induced inductive phase drop of 2π across the series inductance of the JVS." (Fig. 4 caption)

**Internal evidence.** Fig. 4(b) repeats every 500 MHz. In Fig. 4(d) the destructive-gain input phase advances by about 2π per period (second-harmonic extraction: about 720° per 500 MHz), as the caption's last sentence also says. By Eq. S15 input phase moves by half the pump phase, so the pump phase advances about 4π per period, twice the single inductive turn invoked.

**Literature.** None.

**Alternatives.** Leakage interference reshaping the stripe (the paper's account of the amplitude modulation); whether it can add a winding is not shown, since Fig. S5 does not sweep fdc.

**Standard practice.** A simulation against fdc (P-17).

**Strongest reading.** The gain modulation has the 500 MHz period of one inductive turn; the phase evolution within it is not explained.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(b,d); Eq. S15
- **Would settle it:** A simulated Fig. 4(d) as a function of fdc including inductance, step current and leakage.
- **Summary:** The gain period is 500 MHz, but the gain-minimum input phase moves by about 2π per period, which by Eq. S15 is 4π of pump phase.

### C-08: Leakage explains the modulation

**Claim (verbatim).** "This interpretation is corroborated by semi-classical numerical simulations which reproduce the observed gain modulations" (p. 4; S4 B)

**Internal evidence.** Fig. S5 sweeps signal phase against leaked-tone phase at fixed fJVS = fdc = 12 GHz. Fig. 4 sweeps fdc. No simulated map against fdc or comparison of amplitudes is shown. S4 B cites "Fig. 3(b,d)", and Fig. 3 has no panel (d). Whether PJVS and Pleak are referred to the same plane is not stated.

**Literature.** The simulator is that of [C-001].

**Alternatives.** Heating, or pumping at high drive changing the step width.

**Standard practice.** Simulation on the measured axes (P-12).

**Strongest reading.** Leakage at plausible levels can produce a modulation of this kind.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S5; S4 B
- **Would settle it:** A simulation on the axes of Fig. 4 with the measured leak power.
- **Summary:** The simulation shows that leakage of −95 dBm can modulate the gain with leak phase; it does not reproduce the fdc dependence of Fig. 4.

### C-09: Order parameter dominates at low power

**Claim (verbatim).** "At lower JVS RF power, and therefore lower leaked RF power, we thus conclude that the phase reference is dominantly transferred by the superconducting order parameter." (p. 4)

**Internal evidence.** Estimate (calculation): −65 dBm − 46 dB ≈ −111 dBm, if PJVS is the on-chip power. Fig. S5(b) at −110 dBm shows only a weak ripple on the stripe, so the order parameter would still dominate. The −120 dBm case the text matches to Fig. 3 assumes about 55 dB. The bias-dependent angle (C-04) is independent evidence.

**Literature.** None needed.

**Alternatives.** A higher power at the chip than assumed would raise the leak; PJVS's reference plane is not stated.

**Standard practice.** State the plane of PJVS and the estimated leak (P-10).

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S5(a,b); Fig. 3(a)
- **Summary:** With about 46 dB isolation the estimated leak at −65 dBm is near the simulated weak-modulation level, and the bias dependence of the angle supports the conclusion.

## Group C summary

- Verdicts: 5 Supported, 2 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-04, C-06
- Registry changes made in this phase: none
