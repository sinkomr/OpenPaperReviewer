# Group D: Model

### D-01: Band tails extend the accessible range

**Claim (verbatim).** "disorder-induced band tail states extend the Fermi level range accessible through measurable current" (abstract; p. 8, Fig. 4b)

**Internal evidence.** Fig. 4b shows calculated I_d and E_F - E_C for the mobile DOS. In the model, tail states carry current with the same mobility as band states, so the result follows. It is a model statement, and the abstract words it as one. Note that in Fig. 5d the measured 7 K window (174 meV) is narrower than the 300 K window (232 meV).

**Literature.** Band tails in monolayer TMDs are reported [C-006, C-007].

**Alternatives.** If tail states are localized and conduct by hopping, the current-to-energy relation differs (see E-02).

**Standard practice.** Parameters of the calculation should be listed (P-2).

**Strongest reading.** As a model result, as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Within the stated model an exponential tail of mobile states lets current be measured with E_F further below E_C.

### D-02: Model behaviour of tails and uniform traps

**Check.** Fig. 4c: the tail alone saturates at 20 mV/dec; uniform defects multiply the thermal line (78 mV/dec at 300 K, ratio 1.31). Consistent with [C-002]. Supplementary Fig. S6 was not available but the main panel suffices.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 4c shows a tail floor of 20 mV/dec and thermal scaling with uniform defects, as established theory predicts.

### D-03: Cause of the measured saturation

**Claim (verbatim).** "Our self-consistent electrostatic-transport model attributes this saturation to disorder-induced band-tail states, which broaden the conduction-band edge" (conclusion p. 10)

**Internal evidence.** The model shows sufficiency. Its illustrative floor is 20 mV/dec (Fig. 4c) while the measured floors are about 42 and 66 mV/dec; the width that fits the data is not given. A floor that changes with EOT (66 versus 42) means a fixed tail width alone does not set it; electrostatic factors or different films are also needed.

**Literature.** Tail broadening explains SS saturation in Si [C-001, C-002]; monolayer MoS2 tail widths of order 100 meV have been inferred from transfer curves [C-009], far above the about 20 meV implied by a 45 mV/dec reference.

**Alternatives.** Contact tunnelling, hopping transport and source-drain tunnelling; L = 100 nm devices are not compared with long ones.

**Standard practice.** Independent tail width (optical, capacitance) or a length and contact series (P-6, P-14).

**Defence.** The conclusion is worded as what the model attributes, and Fig. 4f shows the model with tails following the measured SS at 8 and 300 K. The sentence stands with a caveat: the width must be stated and other mechanisms are not excluded.

**Strongest reading.** Band tails are a plausible and sufficient mechanism for a floor.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b, 4c; C-001; C-009
- **Would settle it:** Tail width fitted per device and compared with an independent measurement.
- **Summary:** A band tail can produce saturation, but the tail width is not measured independently or reported for the data, and other mechanisms are not tested.

### D-04: Thermal resolution

**Check.** FWHM of -df/dE = 3.53 k_B T: 91 meV at 300 K, 2.1 meV at 7 K. This is a gain in the thermal kernel. The resolution of the whole method also depends on static potential fluctuations and on the current-to-energy map (E-02).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The width of -df/dE scales as kT, about 91 meV at 300 K and 2.1 meV at 7 K (FWHM 3.53 kT).

### D-05: Model reproduces the data

**Check.** Fig. 4f shows circles and lines following each other at both temperatures, with two visible 8 K features. The defect distribution (Fig. 4e) was evidently chosen to fit, and tail width, mobility and V_FB are not listed, so this shows the model can reproduce the data, which is what is claimed; it is not a test of the model.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 4f shows the claimed qualitative agreement with one set of defect states at both temperatures.

## Group D summary

- Verdicts: 4 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-04
- Registry changes made in this phase: none
