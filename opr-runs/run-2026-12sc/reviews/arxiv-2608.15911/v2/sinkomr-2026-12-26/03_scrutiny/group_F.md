# Phase 3: Group F, Framing, literature and significance

### F-01: The simple picture exists

**Claim (verbatim).** "During ramping it is commonly treated as a binary element: with the heater on, the PCS branch is assumed effectively open; after heater turn-off, it is assumed superconducting." (Abstract; §1)

**Internal evidence.** No source is given for 'commonly treated'.

**Literature.** Reference [9] reports a switch of 12.5 Ω normal resistance and a loss of 0.24% of ramp energy into it at 6 V [C-009], so design work treats it as a finite resistance.

**Alternatives.** Service procedures may use the binary picture; that is not documented.

**Standard practice.** A source for the practice would be expected.

**Strongest reading.** Simplified descriptions treat the heated switch as open; switch design does not.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-009
- **Would settle it:** Cite where the binary assumption is made, and cite the known finite-resistance treatment.
- **Summary:** The simple picture exists, but the paper's own reference [9] already computes the energy lost in the heated switch during ramping.

### F-02: The abstract of [7] reports a minimum heater power

**Claim (verbatim).** "Published studies report the resistance of thin-film PCS devices as a function of heater power [7]" (§2, p.4)

**Internal evidence.** Background statement.

**Literature.** [C-007] abstract: niobium film switch, minimum heater power and response time.

**Alternatives.** The full paper may contain the curve.

**Standard practice.** Not applicable.

**Strongest reading.** Cannot be judged from the abstract.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Basis:** C-007
- **Would settle it:** Read the full text of [7].
- **Summary:** The abstract of [7] reports a minimum heater power, not resistance against power; the full text was not reached.

### F-03: The abstract of [8] describes a switch controlled by an AC m

**Claim (verbatim).** "heater requirements for REBCO switches [8]" (§2, p.4)

**Internal evidence.** Background statement.

**Literature.** [C-008]: 'how to build a fast persistent current switch controlled by ac magnetic field'. The abstract also compares the switch with 'conventional PCS'. Only the abstract was read; the repository copy was not reachable.

**Alternatives.** The full text may compare with heated switches.

**Standard practice.** Not applicable.

**Strongest reading.** [8] concerns a field-controlled HTS switch; whether its text also gives heater requirements cannot be judged from the abstract.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Basis:** C-008
- **Would settle it:** Read the full text of [8].
- **Summary:** The abstract of [8] describes an AC-field-controlled switch, not heater requirements; the full text was not reached.

### F-04: The abstract of [9] states both values.

**Check.** [C-009] abstract: two thermofoil heaters of 90 Ω each; 12.5 Ω at 15 K. [10] was not opened.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-009
- **Summary:** The abstract of [9] states both values.

### F-05: This review's limited searches found no such analysis either

**Check.** Three web searches found switch design, patent and component studies, but no analysis of an installed switch from service logs. This is not an exhaustive search.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Basis:** paper: §2; C-009
- **Summary:** This review's limited searches found no such analysis either.

### F-06: Shown for one switch at up to 42 A

**Claim (verbatim).** "external current and voltage measurements are sufficient to describe an installed PCS not as a binary switch, but as a hysteretic branch of a dynamic magnet model." (§9, p.33)

**Internal evidence.** §8 states one switch, at most 42 A, no validated state machine.

**Literature.** None.

**Alternatives.** Not applicable.

**Standard practice.** The preceding sentence of §9 gives the scope.

**Strongest reading.** For this Avanto switch at low current, external channels plus the CAN heater state support a two-regime hysteretic description.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §8, §9
- **Would settle it:** Identification on a second switch and a test of an arbitrary ramp.
- **Summary:** Shown for one switch at up to 42 A, using also the reported heater state; no complete state machine is validated.

## Group F summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
