# Phase 3: Group D, Switching-layer thickness

### D-01: Initial gradual hysteresis in thick devices

**Check.** Fig. 4a shows it. 'Unipolar' is used to mean 'on one polarity only', which differs from unipolar resistive switching (SET and RESET at the same polarity).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4a
- **Summary:** Two cycles show hysteresis at positive bias only.

### D-02: Peak means pathway forming

**Claim (verbatim).** "a peak begins to emerge near 0 V (Figure 4b), indicating the gradual formation of a conductive pathway" (2.2, p.10, Fig. 4b)

**Internal evidence.** Fig. 4b: a bump of about 3e-5 to 6e-5 A near -0.1 V grows from cycles 3 to 5. Its growth is shown; its cause is not tested.

**Literature.** Redox memory cells develop a nanobattery emf that makes I-V loops miss the origin [C-006].

**Alternatives.** Nanobattery emf, capacitive or slow ionic polarization discharge, sweep-rate effects. None tested.

**Standard practice.** Vary sweep rate and measure open-circuit voltage after positive bias (P-17).

**Severity note.** The evolution to abrupt bipolar switching is shown by Fig. 4d (p.10-11) whatever causes the bump; the breadth of the evolution claim is rated under D-04.

**Strongest reading.** A near-zero current feature grows with cycling.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b; C-006
- **Would settle it:** Sweep-rate dependence and open-circuit voltage after poling.
- **Summary:** A small current bump near -0.1 V on return is also the signature of a stored electromotive force or slow charge release.

### D-03: Developed bipolar switching

**Check.** Fig. 4d shows RESET steps between about -1.25 and -1.55 V and SET steps at low positive voltage; the SET transition in the plot is broader than the RESET. One device.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d
- **Summary:** Twenty cycles show abrupt SET and RESET in the stated ranges.

### D-04: Controllable evolution through metastable states

**Claim (verbatim).** "thicker switching layers promote the evolution of stable conductive pathways through intermediate metastable states, revealing a controllable filament evolution process" (Abstract; 2.2 p.11)

**Internal evidence.** Fig. 4a-d shows one progression in which the voltage window is raised from +/-1.2 to +/-2 to +/-3 V while cycling continues, so window and cycle number are confounded. 'Metastable' is not tested: no retention of intermediate states. No filament is observed. No reverse or repeated protocol.

**Literature.** Not needed.

**Alternatives.** Ordinary electroforming of a thicker film, which needs higher voltage.

**Standard practice.** Several devices, window-only and cycle-only series, retention of intermediate states (P-7, P-11).

**Strongest reading.** A 235 nm device changed from gradual positive-side hysteresis to abrupt bipolar switching as cycling continued and the voltage range grew.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4
- **Would settle it:** Repeat on several devices with separated voltage-window and cycle-number series.
- **Summary:** One sequence on an unstated number of devices mixes cycle count and voltage window; no control of the state is shown.

### D-05: Distributed defect cluster pre-forming

**Claim (verbatim).** "This programmable evolution can be attributed to a pre-forming process governed by distributed defect clusters" (2.2, p.11)

**Internal evidence.** No probe of clusters.

**Literature.** None cited.

**Alternatives.** Standard electroforming.

**Standard practice.** Local or structural evidence (P-5).

**Strongest reading.** A conditioning process occurs.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: 2.2 p.11
- **Would settle it:** Local conductance mapping at intermediate stages.
- **Summary:** No measurement detects defect clusters.

### D-06: Thin-film behaviour

**Check.** Fig. S6 was not supplied, and no main-text figure shows the 71 nm devices.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: 2.2 (Fig. S6 not supplied)
- **Would settle it:** Fig. S6.
- **Summary:** The 71 nm data are only in Fig. S6.

## Group D summary

- Verdicts: 2 Supported, 1 Partially Supported, 2 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-04
- Registry changes made in this phase: none
