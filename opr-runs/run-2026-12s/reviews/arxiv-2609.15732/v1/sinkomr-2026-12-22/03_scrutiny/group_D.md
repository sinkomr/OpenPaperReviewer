# Phase 3: Group D, Multilevel conductance

### D-01: 16 well-separated states

**Claim (verbatim).** "In addition, the devices exhibit 16 well-separated conductance states" (Abstract; p. 11, Fig. 3)

**Internal evidence.** Fig. 3c: each state is spread over about 0.035 to 0.2-0.3 uS across 10 devices, so any one conductance belongs to many states. Fig. 3d: neighbouring states have overlapping interquartile boxes over 18 cycles of one device (the plotted |G-G0| is a change from each cycle's first state). Against this, Fig. 4a shows 16 levels (about 0.65 to 12.6 uA at 0.7 V) that stay separate for 160 s, apparently on one device; how they were set is not stated. Fig. 3a, b show 16 ordered curves, the lower ones separated by about 1e-9 A at 0.7 V. The Fig. 3 currents are some hundreds of times below the OFF currents of Fig. 2.

**Literature.** Separation is normally shown as non-overlapping distributions; a passive array shows 16 such states on 16 devices and 30 cycles [C-001].

**Alternatives.** Cumulative drift under repeated sub-threshold sweeps gives 16 ordered curves without 16 addressable states.

**Standard practice.** Target-programmed levels with non-overlapping distributions (P-10).

**Strongest reading.** One set of 16 levels on one device stays separated for 160 s (Fig. 4a), and one sweep sequence gives 16 ordered curves (Fig. 3a, b). Separation across devices or cycles is not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3c; paper: Fig. 3d; paper: Fig. 4a
- **Would settle it:** Program each of 16 targets in random order with verify, on several devices, and plot the distributions.
- **Summary:** 16 levels are separate on one device for 160 s (Fig. 4a); across ten devices and 18 cycles the states overlap heavily.

### D-02: 4-bit by pulse programming

**Claim (verbatim).** "enabling 4-bit multilevel operation via precise pulse-controlled programming for digit visualization in edge applications." (Abstract)

**Internal evidence.** The multilevel states of Fig. 3 come from I-V sweeps (p. 11). The pulse experiment (Fig. 5) uses one write and one erase amplitude, and its final current is high or low according to the last bit. No pulse-programmed set of 16 conductance levels appears.

**Literature.** Pulse or write-verify programming to target levels is the established route [C-001].

**Alternatives.** Input words mistaken for stored levels.

**Standard practice.** Level-programming data with error against target (P-10).

**Strongest reading.** Pulses toggle the device between a high and a low state; no pulse-programmed multilevel set is in the supplied material (Supplementary Figs. 19, 20 were not available).

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 3a; paper: Fig. 5a; paper: p. 11
- **Would settle it:** Sixteen levels set by pulses, with distributions.
- **Summary:** The 16 states were made by voltage sweeps; the pulse experiment shown uses one write and one erase pulse and yields two levels.

### D-03: Linear sub-threshold I-V

**Claim (verbatim).** "The nearly linear I-V response within ±700 mV and the well‑separated read currents at VREAD = 0.7 V (Inset of Fig. 3a, b) underscore the suitability of these devices for precise analog programming." (pp. 11-12)

**Internal evidence.** In Fig. 3a current is near zero below 0.4 V and rises steeply to 0.7 V; Fig. 3b likewise. Only the narrow insets look linear.

**Literature.** None.

**Alternatives.** A zoomed inset spanning 8 mV.

**Standard practice.** Quote a nonlinearity ratio.

**Strongest reading.** Curves are smooth and ordered.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 3a, 3b
- **Would settle it:** I(V) on a stated scale with I(V)/I(V/2).
- **Summary:** The plotted curves are strongly nonlinear within 0.7 V.

### D-04: Reproducibility of states

**Claim (verbatim).** "by repeatability tests over 18 cycles, where the conductance evolution |G-G0| remains confined within narrow envelopes during RESET (Fig. 3d)." (p. 11)

**Internal evidence.** Whiskers for state 16 run from about 0.003 to 0.098 uS; the median-range step between neighbouring states is below 0.01 uS. The text also calls the values "normalized to the initial conductance" (caption), but the axis is a difference in uS.

**Literature.** None.

**Alternatives.** Drift that accumulates differently each cycle.

**Standard practice.** Spread much smaller than level spacing (P-10).

**Strongest reading.** The mean change grows monotonically with state number.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3d
- **Would settle it:** Per-state conductance distributions.
- **Summary:** Envelopes widen to about 0.1 uS, comparable to or larger than the step between states.

### D-05: First array-scale analysis

**Claim (verbatim).** "a comparably systematic, array-scale analysis has been lacking for BiFeO₃ and other multiferroic systems" (p. 11)

**Internal evidence.** Fig. 3c uses 10 devices and Fig. 3d one, so "array-scale" is generous.

**Literature.** The abstracts of refs. 30 and 32 describe sol-gel BiFeO3 film devices and mention no crossbar [C-008, C-010]; a search found no other BFO crossbar study, which does not establish absence.

**Alternatives.** Uncited work.

**Standard practice.** A literature statement with scope.

**Strongest reading.** The cited BFO papers appear device-level.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-008; C-009; C-010
- **Would settle it:** A systematic survey.
- **Summary:** No exhaustive literature search was possible; the multilevel data here cover ten devices, not the array.

## Group D summary

- Verdicts: 0 Supported, 1 Partially Supported, 1 Unsupported, 2 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-01
- Registry changes made in this phase: none
