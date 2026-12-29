# Group B: Two-pulse response (Fig. 2)

### B-01: depletion at f⊥

**Check.** From the figure's vector paths the two-pulse trace falls from 2.5 at 5.19 µs to a minimum of 0.07, while the reference stays above 0.21 up to 5.45 µs. "Condensate" here means the band signal (E-02).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The two-pulse trace falls far below the reference during pulse 2.

### B-02: second maximum at f⊥

**Check.** Visible in Fig. 2a. Pulse 2 alone gives a larger maximum (2.8) at the same time, so this maximum needs no surviving condensate; the paper does not say it does.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Second maximum of about 1.9 at 5.54 µs.

### B-03: slower decay at fmin

**Check.** Refits of the plotted traces over 5.5–6.0 µs give 0.21 µs with both pulses and 0.15 µs for the reference in Fig. 2b.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The two-pulse trace decays more slowly than the reference.

### B-04: nothing from pulse 2 alone at fmin

**Check.** Median of the plotted trace is 0.0015–0.0025 in every time bin from 4.75 to 6.7 µs, against about 1 for the two-pulse signal. This holds although fp2/2 = 4.932 GHz lies inside the 4.88–5.33 GHz window.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The pulse-2-only trace stays at the noise floor.

### B-05: mechanism at fmin

**Claim (verbatim).** "the second pumping tone modifies the relaxation dynamics and feeding of the pre-existing low-energy magnon population, thereby extending the condensate lifetime." (Text, p. 3)

**Internal evidence.** The decay of the band signal slows (B-03) and pulse 2 alone gives nothing (B-04), which excludes a simple sum of two populations.

**Literature.** Parametric pumping amplifies an existing wave as well as a thermal one; [C-003] describes the threshold dynamics. No cited work tests this case.

**Alternatives.** fp2/2 = fmin is resonant with the condensed states, so pulse 2 can amplify or sustain the population already there by direct parametric pumping; the small shoulder during pulse 2 in Fig. 2b fits this. The paper mentions "direct parametric excitation" on p. 5 as a possible channel. A change of damping (heating or cooling) is not addressed.

**Standard practice.** A frequency-resolved spectrum during and after pulse 2 would show where the added magnons sit (P-9).

**Strongest reading.** Pulse 2 at fmin slows the decay of the band signal only when a population is already present.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b; Fig. 3a
- **Would settle it:** Frequency- and wavevector-resolved BLS during and after pulse 2.
- **Summary:** A change of decay is shown; feeding versus direct amplification of the existing population is not separated.

### B-06: nothing from pulse 2 alone at 8 GHz

**Check.** The plotted pulse-2-only trace has a median of 0.0041 and a maximum of 0.0075 at 5.7–6.0 µs, against medians of 0.0015–0.0031 elsewhere. A weak real signal there cannot be told from noise on one trace; either way it is below 0.3 % of the two-pulse maximum (2.6).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** At most a noise-level rise, below 0.3 % of the two-pulse maximum.

### B-07: delayed growth with condensate present

**Claim (verbatim).** "in the presence of the pre-existing condensate it induces a pronounced delayed growth of the low-energy magnon population." (Text, p. 3; abstract; conclusion)

**Internal evidence.** Fig. 2c: a second maximum of 2.6 at 5.46 µs with both pulses, noise level with pulse 2 alone (B-06). Fig. 3b repeats the growth at 40, 43 and 46 dBm, increasing with P2. At 46 dBm the ratio of second to first maximum is about 0.68 in Fig. 2c and 0.67 in Fig. 3b.

**Literature.** Kinetic instability is allowed for fp/2 above the bottom of the transverse branch [C-002].

**Alternatives.** Superposition of two independent populations is excluded by the pulse-2-only trace. Drift or pulse leakage would not produce a P2-dependent maximum after the pulse.

**Standard practice.** Both single-pulse controls are shown (P-3).

**Strongest reading.** As written, for the 4.88–5.33 GHz band signal.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2c; Fig. 3b
- **Summary:** Pulse 2 gives a second maximum only after pulse 1.

### B-08: what enhances the transfer

**Claim (verbatim).** "the transfer toward the spectral bottom is substantially enhanced by the pre-existing lowenergy population rather than being determined solely by the availability of a kinetic-instability channel." (Text, p. 3; abstract)

**Internal evidence.** The only comparison is pulse 2 with and without pulse 1 (Fig. 2c). Pulse 1 (5 µs, 46 dBm) leaves behind the low-energy population, a hot gas at all frequencies and possibly other excitations. The condensate density and the pulse delay are not varied.

**Literature.** In the kinetic-instability theory of [C-004] the bottom population grows as exp(νt) from whatever is there, with a threshold set by the parametric population. A larger starting population gives a proportionally larger signal at a given time.

**Alternatives.** Seeding by the low-energy population (a condensate-sized seed lifted to a visible maximum where a thermal seed stays at the noise floor) would be a form of the enhancement the paper claims, and fits the data. Not excluded: (1) the gas left by pulse 1, away from the bottom, lowers the threshold or adds to the total magnon number; no control removes the low-energy population while keeping the gas. (2) Pulse 1 shifts the pumping condition, for example through the magnetization reduction or heating. Neither is tested.

**Standard practice.** A scan of delay or pulse-1 power, showing the response against the measured low-energy population, is what would tie the effect to that population (P-3, P-4).

**Strongest reading.** For a 200 ns pulse at 16 GHz, a bottom-band response appears only if pulse 1 came first.

**Authors' best reply.** The pulse-2-only control (Fig. 2c) shows that the drive by itself is not enough. That establishes dependence on what pulse 1 leaves behind, not which part of it.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c; C-004
- **Would settle it:** Vary the delay and pulse-1 power and plot the pulse-2-induced signal against the low-energy population at the start of pulse 2; a response that follows that population would establish the claim, one that does not would point to another residue of pulse 1.
- **Summary:** Output depends on the state left by pulse 1; the low-energy population is not isolated from the other things pulse 1 changes.

### B-09: consistency with theory

**Claim (verbatim).** "Such behavior points to a stimulated, state-dependent transfer process, consistent with nonlinear kinetic-instability theory" (Text, p. 3)

**Internal evidence.** No calculation for the present pulse sequence.

**Literature.** [C-004] gives a linear stage in which the absolute growth rate is proportional to the bottom population, so the citation holds in that sense; its exponent is set by the parametric population. [C-005] reports a correlation-enhanced four-wave process between a condensate and phase-correlated parametric pairs that yields off-resonant (virtual) magnons; it does not report enhanced feeding of the condensate.

**Alternatives.** See B-08.

**Standard practice.** A rate-equation estimate with the measured pulse parameters would make "consistent with" testable.

**Strongest reading.** The observation is compatible with seeded kinetic instability.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-004; C-005
- **Would settle it:** A model calculation of the two-pulse sequence compared with Fig. 3b.
- **Summary:** Qualitatively compatible with seeded growth; [47] reports a different process.

## Group B summary

- Verdicts: 6 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-07
- Registry changes made in this phase: none
