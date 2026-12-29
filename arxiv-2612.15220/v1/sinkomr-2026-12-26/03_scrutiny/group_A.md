# Group A

### A-01: Peak amplitude fails for long pulses

**Claim (verbatim).** "for optical pulses longer than a pixel’s electrical response, conventional peak-amplitude readout cannot reliably resolve photon number." (Abstract)

**Internal evidence.** The (LP,th) POVM in Fig. 4(c) is broad at n ≥ 4 and T_eff diagonals fall to about 0.1 at c = 6 (Fig. 5(d)). h(t) is about 1.5 ns wide against a roughly 9 ns intensity profile (Fig. 2(a)).

**Literature.** Stasi et al. (2025) state that amplitude discrimination works only for pulses within the signal rise time, about 300 ps, and fails for longer ones [C-001].

**Alternatives.** Poorly chosen thresholds would also lower the (LP,th) result; this affects how bad the loss is, not its existence.

**Standard practice.** A measured comparison on the same data is present (P-4).

**Strongest reading.** The claim as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none (when Supported)
- **Confidence:** High
- **Basis:** paper: Figs. 4(c), 5(d); C-001
- **Summary:** Measured (LP,th) data and prior work agree.

### A-02: Pulses longer than 1 ns in squeezing experiments

**Check.** Ref. [29] uses 3 ns pump pulses [C-006]. Ref. [28] describes a squeezing source characterised at a 5 MHz sideband frequency and its abstract mentions no optical pulses [C-005]. Ref. [30] reports picosecond squeezing [C-007], which is shorter than the stated range. The physical statement holds; two of three citations do not show it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-005, C-006, C-007
- **Would settle it:** Cite experiments that use nanosecond squeezed pulses.
- **Summary:** Only [29] of [28]-[30] shows nanosecond-scale pulsed squeezing.

### A-03: PNR discrimination matters for protocols

**Check.** Established; Provazník et al. [C-004] address the benchmarking. Ref. [13] concerns inferring a Bell-state analyzer response with weak coherent pulses and does not address photon-number-resolving detectors [C-003]; this is a citation error that leaves the statement standing.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none (when Supported)
- **Confidence:** Medium
- **Summary:** Statement is established; ref. [13] does not support it.

### A-04: P-SNSPD efficiencies near limits for short pulses

**Check.** Both cited works report parallel-SNSPD photon-number performance close to their multiplexing models for short pulses [C-001, C-002].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none (when Supported)
- **Confidence:** High
- **Summary:** Cited works report it.

### A-05: Pixel dead time

**Check.** The cited work reports 96 % efficiency recovery within 5 ns and full recovery in less than 15 ns [C-001]. "Dead time of approximately 15 ns" is the full-recovery time; a pixel can fire again much earlier, which matters for a pulse of order 10 ns.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001
- **Would settle it:** Measured efficiency versus delay for this unit.
- **Summary:** 15 ns is full recovery, not a blind interval.

## Group A summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
