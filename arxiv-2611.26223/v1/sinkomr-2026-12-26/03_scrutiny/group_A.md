# Group A: Cavity model, motivation and prior work

### A-01: Range of the LFD constant

**Check.** No source is given for the range. The one value found in an opened source, -1 Hz/(MV)², a simulation parameter in [5] (preprint) [C-004], lies inside it, but one value does not establish a range.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Would settle it:** A citation or a measured table of k for EuXFEL cavities.
- **Summary:** Range stated without a source; one opened value lies within it.

### A-02: Resonant filling envelope

**Check.** Eq. (2) is the solution of the first-order envelope equation dv/dt = -w v + 2 w u for a step u = a, with w = 2 pi f1/2, which is the resonant case of the cavity model in [5] [C-004]: v = 2a(1 - exp(-w t)).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Standard first-order response, re-derived.

### A-03: Closed-form resonant drive phase

**Claim (verbatim).** "Assuming the detuning Δ 𝑓 is the sum of an initial detuning Δ 𝑓0 and Δ 𝑓LFD from (1), (3) becomes" (Eq. 4, p.1)

**Internal evidence.** Re-derived. With w = 2 pi f1/2, integral from 0 to t of (1 - exp(-w s))² ds = t + 2 exp(-w t)/w - exp(-2 w t)/(2 w) - 3/(2 w). Multiplying by k(2a)² gives (2a)² k / f1/2 × [f1/2 t + exp(-w t)/pi - exp(-2 w t)/(4 pi) - 3/(4 pi)]. Eq. (4) matches; the last constant is absorbed into Φ0.

**Literature.** Phase modulation as the time integral of the detuning is Eq. (1) of [1] [C-001].

**Alternatives.** Not applicable.

**Standard practice.** Quasi-static LFD and no mechanical dynamics are assumed; the paper says so in the Phase ILC section (P-6).

**Strongest reading.** Eq. (4) is correct for quasi-static LFD and a constant drive amplitude.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Integration re-derived and correct up to the constant in Φ0.

### A-04: Phase trajectory plotted in Fig. 1

**Claim (verbatim).** "the corresponding Lorentz force detuning Δ 𝑓 with 𝑘 = −0.8 Hz/MV2 , and the resulting phase trajectory Φref ." (Fig. 1 caption)

**Internal evidence.** By Eq. (3) the slope of Φref must be 360° × Δf. It is not. Digitised from a 450 dpi crop, the slope exceeds 360 × Δf by the same amount, about 60 Hz, everywhere from 0 to 10 ms: near 0.5 ms the slope is 84 °/ms (234 Hz) while Δf is 177 Hz; just before 10 ms it is 23 °/ms (63 Hz) while Δf is 4 Hz. Unwrapped, Φref changes by about 533°, while the plotted Δf integrates to 317°. Adding a constant 60 Hz to Δf reproduces the trace to 0.2° rms (figures/fig1_phase_check.png). The value has a simple reading: V = 15 MV at 10 ms with f1/2 = 32 Hz means 2a = 17.32 MV; Δf0 = -k(2a)² = 240 Hz gives the Φref trace, whereas the Δf trace starts at 180 Hz = -k(15 MV)². The visible kink of Φref at 10 ms, which the caption puts down to the amplitude step, follows from this: the integral of a continuous Δf has a continuous slope.

**Literature.** Eq. (1) of [1] states the same phase-detuning relation [C-001].

**Alternatives.** A different sign or units of Δf would not give a constant offset. A digitisation error cannot: the residual to the 60 Hz model is 0.2° rms. A separate constant in Φ0 shifts the curve but not its slope.

**Standard practice.** An illustrative calculation should use one Δf0 for all traces (P-6).

**Strongest reading.** V and Δf are consistent with Eqs. (1)-(2); Φref corresponds to a pre-detuning 60 Hz higher than the plotted Δf.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1; Eqs. (1)-(3)
- **Would settle it:** The script and the Δf0 used for Fig. 1, and a check that the detuning-ILC setpoint generator uses the stated Δf0 = +90 Hz.
- **Summary:** Plotted phase slope exceeds the plotted detuning by a constant 60 Hz.

### A-05: Transients persist and need active control

**Check.** [2] reports that outside disturbances and non-optimal filling in the presence of LFD excited mechanical resonances strong enough to block operation, and that piezo integral control, noise cancellation and custom feed-forward tables were then used against the detuning [C-002]. [1] is a fixed phase modulation during filling [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The cited long-pulse study reports the excitation and the piezo remedy.

### A-06: Manually tuned exponential drive phase in [1]

**Check.** [1] modulates the feed-forward and set-point phase as an exponential with a phase offset and time constant chosen to optimise filling (its Eq. 3) [C-001]; it was tested at FLASH.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Source opened; matches.

### A-07: ILC approach introduced and simulated in [4]

**Claim (verbatim).** "An iterative learning control (ILC) [3] based approach for piezo feed forward optimization in the context of the EuXFEL high duty cycle upgrade is introduced and simulated in [4]." (Introduction)

**Internal evidence.** Citation only.

**Literature.** The abstract of [4] reports "initial results on the simulation of feedforward resonance control" for the high duty cycle upgrade [C-003]; it does not mention ILC. The full text could not be opened (publisher and repository refused by the network). [3] was not opened.

**Alternatives.** Not applicable.

**Standard practice.** Not applicable.

**Strongest reading.** [4] simulates piezo feed-forward resonance control for this upgrade.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-003
- **Would settle it:** The full text of [4].
- **Summary:** Abstract confirms a simulation study; the ILC part could not be checked.

### A-08: Bandwidth ten times narrower than short pulse

**Check.** [5] gives an external half bandwidth of 141 Hz as the EuXFEL specification [C-004]; 10 to 50 Hz is 3 to 14 times narrower, so "a factor of 10" holds as an order of magnitude. The abstract of [4] speaks of QL rising by more than an order of magnitude [C-003].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Consistent with the short-pulse half bandwidth in [5].

### A-09: Fill time exceeds mechanical periods

**Check.** At f1/2 = 40 Hz the field time constant is 1/(2 pi × 40) = 4.0 ms and the fill in Fig. 3 lasts 10 ms; a mode at a few hundred Hz has a period of 2 to 5 ms. The arithmetic agrees; the amplifier power limit itself is not given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fill times shown exceed the quoted mode periods.

## Group A summary

- Verdicts: 6 Supported, 0 Partially Supported, 0 Unsupported, 1 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: A-03
- Registry changes made in this phase: none
