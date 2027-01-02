# Phase 3: Group C: Devices B and C: 1 e2/h steps

### C-01: 1e2/h plateaus in Device B

**Claim (verbatim).** "At B = 9 T (Fig. 3(c)), conductance plateaus appeared in the n–n regime at integer multiples of 1e2/h rather than 2e2/h" (Results, p. 11; Fig. 3(c,d))

**Internal evidence.** Fig. 3(d), V_L = 13.5 V: a flat step at ≈ 1.98-2.0 e2/h and a sloping shoulder at ≈ 1.05-1.15 e2/h; the curve crosses 1.0 while rising steeply. Only steps 1 and 2 are claimed. The caption itself says "Weak conductance plateaus". One gate cut at one field.

**Literature.** Ref [38], cited for this device, shows a four-terminal set-up on a nanowire of the same appearance; its data differ.

**Alternatives.** Quantum Hall edge channels (ν = 1, 2) in a 100 nm wire at 9 T give the same values; resonances can make isolated shoulders. The 0.5 e2/h background near the minimum shows a parallel or evanescent contribution that would add to channel values.

**Standard practice.** P-4, P-7, P-8.

**Strongest reading.** A clear flat region near 2e2/h and a weak shoulder slightly above 1e2/h at 9 T.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3(d)
- **Would settle it:** Several cuts and fields with transconductance, showing a flat 1e2/h step.
- **Summary:** The 2e2/h step is clear; the 1e2/h step is a sloping shoulder near 1.1.

### C-02: Device C plateau corrects to 1e2/h

**Claim (verbatim).** "After accounting for this series resistance, the plateau height closely approaches the theoretical quantized value (1e2/h), signifying ballistic transport through a single spin-resolved 1D subband." (Results, p. 13; Fig. 4(a))

**Internal evidence.** The raw plateau is 0.94 e2/h (flat, ≈ 10.8-13.5 V). Reaching 1 needs a series resistance h/(0.94 e2) − h/e2 = 27.46 − 25.81 = 1.65 kΩ. No corrected trace or measured series resistance for Device C is given. The paper quotes "a few kΩ", and for Device A 2-5 kΩ per contact with an identical recipe; two such contacts (4-10 kΩ) would correct 0.94 to 1.10-1.48 e2/h.

**Literature.** Ref [38] preprint quotes a typical contact resistance of 3-10 kΩ for nanowires and says it is much lower for ribbons [C-001].

**Alternatives.** The 0.94 value may reflect a transmission below one, or a quantum Hall channel with small series resistance.

**Standard practice.** P-2, P-7: measured R_series and its uncertainty.

**Strongest reading.** A flat plateau at 0.94 e2/h, consistent with one channel if the total series resistance is near 1.65 kΩ.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: pp. 5, 13, Fig. 4(a)
- **Would settle it:** Measured contact resistance of Device C.
- **Summary:** The correction to 1 e2/h is not shown and needs far less resistance than Device A contacts have.

### C-03: Device C dimensions and role

**Claim (verbatim).** "We further confirm quantized conductance in a narrower and thinner Cd3As2 nanoribbon (Device C)" (Results, p. 13; Fig. 4(a) caption)

**Internal evidence.** Dimensions come from the text and caption. The SEM inset (2 µm databar) gives a width of about 0.2 µm (±0.04), consistent with the stated width; thickness cannot be checked.

**Literature.** Fig. 4(a,b) of ref [38] (preprint) show the same traces and SEM image, for a ribbon given as 60 nm thick and 300 nm wide, measured at 3.5 K [C-001]; the present paper gives 50 nm, 200 nm and "All measurements were conducted at T ≈ 2 K". The paper does not say these data were shown before, and presents them as further confirmation.

**Alternatives.** One of the two sets of dimensions is a slip; the SEM favours the width given here.

**Standard practice.** P-1, P-12.

**Strongest reading.** The Device C data exist and show the plateau; they are not new relative to ref [38], and their thickness and temperature are stated inconsistently between the two accounts.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: pp. 5, 13, Fig. 4(a,b); C-001
- **Would settle it:** A statement that Fig. 4(a,b) reproduce ref [38], with the correct dimensions and temperature.
- **Summary:** Same data as ref [38], with different stated thickness, width and temperature, not identified as reused.

### C-04: Plateau develops with field in Device C

**Check.** Fig. 4(b) shows the traces developing a common level near 1 e2/h as B rises from 0 to 8 T. The field step is not stated. The attribution to "spin-resolved" is judged in C-05. The same panel is in ref [38] [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Field evolution is visible in Fig. 4(b).

### C-05: Spin-resolved subbands

**Claim (verbatim).** "narrower nanoribbons and nanowires exhibit conductance steps of 1e2/h, demonstrating spin-resolved subbands likely due to enhanced confinement effects" (Abstract, sentence 5)

**Internal evidence.** A plateau near 1e2/h, if quantized, means one non-degenerate channel. The evidence is the flat 0.94 plateau (Device C, after an unmeasured correction) and a weak shoulder in Device B. No spin-sensitive measurement, no field-angle dependence and no evolution from a 2e2/h step into two 1e2/h steps is shown. Device A (largest) and C differ in probe configuration, width and data origin.

**Literature.** Spin-resolved plateaus in InSb and InAs wires (refs [4-11]) are a different system. Ref [38] read the same Device C plateau as a possible quantum Hall state and called its origin unclear [C-001].

**Alternatives.** Quantum Hall ν = 1 edge channel, which is non-degenerate because of the Landau-level structure rather than geometric confinement. The paper's own scaling argument for confinement fails for Device B (E-03).

**Standard practice.** P-7, P-8, P-9.

**Strongest reading.** At high field, features near 1e2/h appear, suggesting transport through a single non-degenerate channel; that geometric confinement is the reason is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3(d), 4; C-001
- **Would settle it:** A fan diagram and angle dependence separating Zeeman-split subbands from Landau levels.
- **Summary:** Step height suggests a non-degenerate channel; "demonstrating" spin-resolved, confinement-induced subbands overstates it.

## Group C summary

- Verdicts: 1 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-02, C-03
- Registry changes made in this phase: splits or merges, or none (none)
