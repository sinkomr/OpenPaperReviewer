# Phase 3: Group B, Helical edge transport


### B-01: Hall-bar plateau at 3/2

**Claim (verbatim).** "The resistance is quantized to 3/2 × h/e2 , as expected for the Hall bar device in 1f [35]" (p. 3; Fig. 2a-c)

**Internal evidence.** Fig. 2c shows both temperatures on the 38.7 kΩ dashed line between about 0.3 and 1.5 T (reading about ±1.5 kΩ on a log axis). Eq. (1) with three sections per edge gives 3/2. The log axis limits the precision to a few per cent, and no uncertainty is quoted.

**Literature.** The floating-contact counting is the standard one [C-008, C-004].

**Alternatives.** Accidental bulk conduction is unlikely to give the same value at 0.075 and 4.2 K over a factor of five in field.

**Standard practice.** A linear-scale plot with uncertainty would show how flat the plateau is (P-3).

**Strongest reading.** As claimed, to the few-per-cent precision of the plot.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2b,c
- **Summary:** BK82 end-to-end resistance sits on 3/2 h/e² from about 0.3 to 1.5 T at two temperatures.


### B-02: Other contact configurations

**Claim (verbatim).** "varying the contact configuration changes the number of helical segments between the source and the drain, yielding distinct resistance plateaus in excellent agreement with the expected quantized values (dashed black lines)." (p. 3; Fig. 2b)

**Internal evidence.** Read from Fig. 2b at 600 dpi: the 3/2, 4/3 and two h/e² curves lie within a few per cent of the dashed lines between 0.6 and 1.4 T. The 5/6 curve (21.5 kΩ expected) is about 29 kΩ at 0.4 T and 21-24 kΩ from 0.6 to 1.4 T (±1 kΩ).

**Literature.** Same counting as [C-008].

**Alternatives.** Contact-dependent transmission would give exactly such configuration-dependent scatter.

**Standard practice.** Quote each plateau value with its field window (P-3).

**Strongest reading.** The resistances order and roughly match the helical counting in this device, to about 10% over 0.6-1.4 T.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2b
- **Would settle it:** Plateau values with uncertainties and the averaging window.
- **Summary:** Four curves follow their values closely; the 5/6 curve varies from about 21 to 29 kΩ across the plateau range.


### B-03: Temperature-independent, gapless edges

**Check.** Figs. 2c and S2b show coincident plateaus at 0.075 and 4.2 K; the claim says 'consistent with', which this supports. The stronger p. 3 wording that it 'rules out' a small gap holds only for gaps well above the thermal scale at 0.075 K (about 6 µeV).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2c; Fig. S2b
- **Summary:** The 0.075 K and 4.2 K traces coincide on the plateau in two devices.


### B-04: Second Hall bar reproduces 3/2

**Check.** Fig. S2b shows both temperatures on the dashed line over about 0.5-1.8 T.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S2b
- **Summary:** BK47 end-to-end resistance is on 3/2 h/e² from about 0.5 to 1.8 T at both temperatures.


### B-05: Two-terminal device near 1/2

**Check.** 1 kΩ of 12.9 kΩ is 8%, consistent with Fig. S3b. No series resistance is quoted to account for the offset.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S3b
- **Summary:** The claim states its own 8% offset; the Fig. S3b caption's 'robust quantization' should carry it.


### B-06: Robust and reproducible quantization

**Claim (verbatim).** "This quantization is reproducible across devices of different sizes and from different samples (see SI)." (p. 3; Abstract)

**Internal evidence.** Established: 3/2 h/e² end to end in BK82 and BK47. Deviations: BK47 side-contact curves in Fig. S2c lie at about 28-31 kΩ against 21.5 kΩ (+30 to +45%) and 15.5-18 kΩ against 12.9 kΩ (+20 to +40%) at 1-2 T; BK82 two-terminal is 8% off; BK41 misses both values (Fig. 4c); BK67 is insulating (moiré, Fig. S4). The SI says a significant fraction of samples were moiré-gapped, and no yield or device count is given.

**Literature.** Quantization across many configurations, lengths and non-local geometry was shown for SrTiO3-screened devices [C-001].

**Alternatives.** Contact transmission, residual bulk conduction or backscattering can each move individual configurations off the counting value.

**Standard practice.** A table of every device and configuration with measured and expected values and uncertainties (P-3, P-11).

**Strongest reading.** In two Hall bars the end-to-end two-terminal resistance is quantized at 3/2 h/e² at low field; quantization across contact configurations is device- and contact-dependent.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 2b, S2c, S3b, 4c
- **Would settle it:** All configurations of all measured devices tabulated with uncertainties, including failures.
- **Summary:** End-to-end plateaus reproduce in two Hall bars; other configurations and devices deviate by 8% to about 45%.


### B-07: Deviations explained by a contact model with fluctuations

**Claim (verbatim).** "A more realistic model that takes into account the fluctuations of the hole transmission of each individual contact does explain the observed resistance values." (SI B; Fig. S2c)

**Internal evidence.** No calculation is shown. In Eqs. (9)-(13) (electrons fully transmitted) all potentials lie between those of source and drain, so the current through an adjacent pair is the electron current, V/R_Q, plus a non-negative hole current: R ≤ h/e² = 25.8 kΩ for any set of t_i. The orange curve (adjacent pair, 5/6 expected) lies at about 28-31 kΩ at 1-2 T. The quoted range for the cyan four-terminal curve, [3R_Q/4, R_Q], is also not what the model gives: uniform t gives t R_Q/2 and non-uniform t gives at most about 0.75 R_Q (numerical search). The cyan data (about 0.60-0.70 R_Q) fall within that range; the orange data do not.

**Literature.** None cited for the model's extension.

**Alternatives.** Electron transmission below one, inter-edge backscattering or series resistance could raise the resistance; each is outside the model as stated. Parallel bulk conduction could only lower it. The flat 12.9 kΩ plateaus in BK41 (Fig. 4d) bound series resistance in that device, not in BK47.

**Standard practice.** Show the fit: the t_i of each contact and the predicted value of every configuration (P-7).

**Strongest reading.** Non-uniform contacts can move some resistances within bounds; they cannot, with t_e = 1, produce an adjacent-segment value above h/e².

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. S2c; Methods, Eqs. (9)-(13)
- **Would settle it:** The fitted per-contact transmissions (electron and hole) reproducing all four curves of Fig. S2c.
- **Summary:** Within the paper's own model no set of hole transmissions gives the measured 28-31 kΩ on an adjacent-contact segment.


## Group B summary

- Verdicts: 4 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-04, B-06
- Registry changes made in this phase: none
