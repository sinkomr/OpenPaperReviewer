# Phase 3: Group B, The two resistive regimes

### B-01: Current jumps at heater switching and hundreds of seconds of

**Claim (verbatim).** "Field measurements … on a Siemens MAGNETOM Avanto show that the PCS remains electrically active and that its resistive state can persist after heater turn-off through Joule self-heating." (Abstract; §5.1; Figs 5, 7, 8, 12)

**Internal evidence.** Fig. 8 shows the heater off from about 160 s while V_node stays finite to about 870 s and the supply current differs from the coil integral by amperes. Fig. 12 shows about 2 A jumps at each heater transition at nearly constant voltage.

**Literature.** Joule-sustained normal states and the resulting hysteresis are established [C-001] [C-002].

**Alternatives.** The heater could stay powered although CAN reports off. The h = 0 resistance is 12 times lower at 0.4 V and follows a voltage power law (Fig. 7b), which a still-powered heater would not give. A second parallel path would not switch with the heater.

**Standard practice.** A heater-current reading would be a further check; it is not needed for this claim.

**Strongest reading.** The switch stays resistive after the reported heater-off for hundreds of seconds at sufficient voltage.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs 7, 8, 12; C-001; C-002
- **Summary:** Current jumps at heater switching and hundreds of seconds of finite, voltage-dependent resistance with the heater reported off are visible in the figures.

### B-02: Pulse

**Claim (verbatim).** "With the heater on, the low-voltage resistance is nearly constant" (Abstract; §5.2, p.15; Fig. 7b)

**Internal evidence.** Pulses at 0.5 V give 2.08-2.15 Ω, nine levels 0.05-0.35 V give 1.86-1.99 Ω, and a decay from 0.39 to 0.013 V gives 2.19 Ω. Fig. 7b shows ten flat points; §5.2 speaks of nine levels and §5.5 of ten points.

**Literature.** No outside value for this switch exists.

**Alternatives.** Flatness could be built in if I_sw were inferred with an assumed resistance. The pulse and decay methods do not assume one and give the same 2 Ω scale.

**Standard practice.** At 0.05 V I_sw is about 0.026 A; a spread of ±3% needs current differences good to about 1 mA (P-22). The paper does not say which method gives these points, and §7.5 calls I_psu - I_coil poorly conditioned in this regime.

**Strongest reading.** The heater-on resistance is about 2 Ω below 0.5 V; how flat it is at the lowest levels depends on the unstated procedure.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: §5.2; Figs 3, 6, 7b
- **Summary:** Pulse, constant-level and decay estimates give 1.86-2.19 Ω, though the procedure for the constant-level points is not stated.

### B-03: Three sessions with different protocols give exponents 1.44-

**Claim (verbatim).** "after heater turn-off, self-heating produces a power-law voltage dependence." (Abstract; §5.3, p.16; Figs 7b, 8b)

**Internal evidence.** Three sessions give (k, n) = (0.655, 1.51), (0.648, 1.50), (0.640, 1.44). Fig. 8b's fifteen points follow the law closely. The attribution to self-heating is supported by the elimination of ΔT in §5.5.

**Literature.** A normal hotspot held by Joule heating is the established picture [C-002].

**Alternatives.** An error in the initial coil current would bend the log-log curve at low current; the branch current here is amperes, and three initialisations agree. No temperature is measured, so the thermal mechanism is inferred from the electrical law.

**Standard practice.** Parameter uncertainties and a bound on the I_coil integration error (1.3% over 900 s in one case, §4.4) would be expected (P-3, P-4).

**Strongest reading.** Over 0.025-2.4 V on this switch the heater-off resistance follows roughly V^1.5.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: §5.3 table; Figs 7b, 8b; C-002
- **Summary:** Three sessions with different protocols give exponents 1.44-1.51 with 2-6% log scatter.

### B-04: Six accepted pulses span the stated time and resistance rang

**Check.** Fig. 6 and §5.2 agree: six pulses, 2.08-2.15 Ω. The paper correctly says this does not fix a settling time shorter than 109 s.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 6
- **Summary:** Six accepted pulses span the stated time and resistance ranges.

### B-05: Transitions in Fig. 12 last seconds

**Claim (verbatim).** "the PCS thermal state settles on a much shorter time scale, and on that scale Icoil is treated as an approximately fixed parameter." (§5.4, p.18)

**Internal evidence.** §5.2 says the data do not determine a settling time below 109 s. The current jumps in Fig. 12 complete within roughly 10 s, short against the hundreds of seconds of coil evolution.

**Literature.** No source is cited.

**Alternatives.** Slow thermal drift near the boundary would shift the observed retrapping level.

**Standard practice.** A step response with a fitted time constant would normally be given.

**Strongest reading.** The fast response in Fig. 12 makes quasi-steady treatment plausible; it is not quantified near the boundary.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §5.2, §8, Fig. 12
- **Would settle it:** Fit the transient after a voltage step near the boundary and quote the time constant.
- **Summary:** Transitions in Fig. 12 last seconds, but no thermal time is measured and §8 says settling times below 109 s are not determined.

### B-06: One pair of values is quoted with no trace

**Claim (verbatim).** "At nearly unchanged node voltage, branch resistance was 3.64 Ω with the heater on (2.974 V) and 2.47 Ω after it was switched off (2.926 V)." (§7.1, p.30)

**Internal evidence.** The record of this plateau is not shown, and the current-separation method is not named.

**Literature.** None.

**Alternatives.** The h = 0 value could still be relaxing when read.

**Standard practice.** A trace of the plateau would be needed.

**Strongest reading.** The paper reports a single observation that cannot be inspected.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: §7.1
- **Would settle it:** Show the 3 V plateau with I_psu, V_node, h and the derived R(t).
- **Summary:** One pair of values is quoted with no trace, time or method shown.

## Group B summary

- Verdicts: 4 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-01, B-02, B-03
- Registry changes made in this phase: none
