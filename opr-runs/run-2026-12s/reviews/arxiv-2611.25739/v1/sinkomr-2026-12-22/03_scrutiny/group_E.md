# Phase 3: Group E

### E-01: Five states set by turn-around temperature

**Check.** Fig. 5b shows five levels, ordered with the minimum temperature of each loop, in one device (thickness not stated).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Shown directly in Fig. 5b.

### E-02: Controllable multi-level switching with write/erase

**Claim (verbatim).** "we demonstrate controllable, non-volatile multi-level resistive switching, including write/erase operations, via thermal cycling." (Abstract 6; p.6)

**Internal evidence.** Fig. 5b-d show levels set by cooling depth and returned on warming within one device. 'Non-volatile' is judged separately (E-05).

**Literature.** Temperature-assisted multilevel memory, written by gate field, is reported in monolayer MoS2 (ref. 65, abstract) [C-013].

**Alternatives.** Thermal lag is unlikely given the loop widths.

**Standard practice.** P-15: device identity and cycle count not stated.

**Strongest reading.** One device can be moved among several resistance levels by thermal cycling.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5b-d
- **Summary:** Demonstrated in Fig. 5 for one device, once per level pair.

### E-03: At least six plateaus

**Check.** Fig. 5d shows levels 0-5 after linear background subtraction; adjacent spacings are about 0.011-0.025 in R/R300K, well above the trace width.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Six separated levels are visible.

### E-04: Reproducibility

**Claim (verbatim).** "highlighting the reproducibility of the thermal-driven processes." (p.6)

**Internal evidence.** Each minor loop (5-9) is traced once and links a different pair of levels; no level is re-created in an independent cycle. Fig. 3a shows step temperatures changing run to run.

**Literature.** None needed.

**Alternatives.** Path-dependent, stochastic states.

**Standard practice.** P-15.

**Strongest reading.** Adjacent minor loops meet at shared levels once.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5c,d
- **Would settle it:** Many repeats of the same protocol with the spread of each level.
- **Summary:** No repeated writes of the same level are shown.

### E-05: Retention and current robustness

**Claim (verbatim).** "the established resistance state is robust against substantial DC bias currents (up to 2 mA) and persist over a long duration (105 s), confirming their non-volatile nature." (p.6)

**Internal evidence.** The 2 mA and 1e5 s results are only in Supplementary Fig. 5 ('105 s' in the text is taken as 10^5 s). The states persist only while temperature stays below the write/erase window.

**Literature.** None needed.

**Alternatives.** Retention at one temperature does not show retention through temperature excursions.

**Standard practice.** P-2.

**Strongest reading.** Levels persist over the temperature range in Fig. 5d during a sweep.

- **Headline:** yes
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Supplementary Fig. 5 (not supplied)
- **Would settle it:** Supplementary Fig. 5, with temperature and level spacing.
- **Summary:** Evidence is only in missing supplementary material.

### E-06: State multiplicity surpasses others

**Claim (verbatim).** "This remarkable state multiplicity far surpasses many traditional van der Waals materials" (p.6; Fig. 5a)

**Internal evidence.** Fig. 5a plots about 23-50 'physically distinct' states for this work, but at most six are demonstrated as settable (Fig. 5b,d). The counting rule is in Supplementary Table 1. Step temperatures vary between runs (Fig. 3a), so counting steps does not count addressable states.

**Literature.** Ref. 41, in the cited set [41]-[59], reports 3,024 states at room temperature in a graphene/hBN sliding ferroelectric [C-010]; no such point is in Fig. 5a. 256 levels are reported for 2D floating-gate memory (ref. 62) [C-011].

**Alternatives.** Counting every step as a state inflates the number. The authors could reply that the claim says "many", not all, and that 3,024 counts gate doping levels; even 36 states at one doping [C-010] exceed the six demonstrated here.

**Standard practice.** P-9, P-15.

**Strongest reading.** One flake device shows six thermally settable levels.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5a,b,d; C-010
- **Would settle it:** A stated definition of a state applied equally to all works, with repeated-write demonstrations.
- **Summary:** Plotted counts exceed what is demonstrated and a far larger cited result is absent.

### E-07: Energy-efficient write/erase

**Claim (verbatim).** "thermal manipulation could serve as an energy-efficient “write/erase” operation" (p.6)

**Internal evidence.** No energy, power or speed is measured. At 2 K/min a 60 K excursion takes about 30 min.

**Literature.** None needed.

**Alternatives.** Electrical switching needs no thermal cycle of the sample stage.

**Standard practice.** P-8.

**Strongest reading.** Thermal cycling can set and reset levels.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.6
- **Would settle it:** Measured energy and time per write in a locally heated device.
- **Summary:** No energy or timing data.

## Group E summary

- Verdicts: 3 Supported, 0 Partially Supported, 3 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
