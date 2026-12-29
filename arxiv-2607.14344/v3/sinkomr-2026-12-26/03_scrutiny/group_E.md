# Phase 3: Group E: Appendix results: readout performance, pulses, transitions

### E-01: 98.9% fidelity in 332 ns

**Check.** Fig. 16 gives the optimum; the error terms 0.1, 0.72 and 0.26% sum to 1.08%, consistent with 98.9%. No uncertainty is quoted.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Error budget adds up.

### E-02: significant measurement-induced relaxation

**Claim (verbatim).** "This points towards a significant measurement-induced relaxation" (App. E 1)

**Internal evidence.** The transition error is matched by a thermalisation estimate only if the driven T1 is assumed to be 40% of the undriven one. That value is fitted to the single error number; driven T1 is not measured.

**Literature.** The paper cites refs. 68 to 70 here; this review did not open them and relies on nothing in them.

**Alternatives.** Excitation or leakage-related transitions during the pulse, or preparation error, could give the same error.

**Standard practice.** A T1 measurement under drive is the direct test (P-8).

**Strongest reading.** The error budget is compatible with shortened T1 under drive.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: App. E 1
- **Would settle it:** T1 measured with the resonator driven at n = 5e3.
- **Summary:** Inferred from an assumed value, not measured.

### E-03: pulse shape minimises leakage

**Claim (verbatim).** "to minimize leakage to non-computational states by diabatically traversing activated multi-excitation resonances" (App. E 1)

**Internal evidence.** Fig. 16 compares fidelity and measurement rate between pulse shapes; no leakage comparison between rectangular and three-segment pulses is reported at matched photon number. Fig. 12 estimates diabatic passage.

**Literature.** Not opened.

**Alternatives.** The gain may come from faster ring-up and signal-to-noise alone.

**Standard practice.** A leakage-versus-shape measurement (P-6, P-30).

**Strongest reading.** The pulse improves readout speed; a leakage reduction is a design intent.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: App. E 1, Fig. 16
- **Would settle it:** Leakage for both shapes at equal n.
- **Summary:** No leakage comparison is shown.

### E-04: phase rotation does not affect analysis

**Check.** The rotation acts on both preparations alike and is removed by referencing to |0⟩ (Fig. 14). Its attribution to room-temperature electronics is a stated suspicion.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Common rotation cancels in the relative signal.

### E-05: most transitions are extrinsic

**Claim (verbatim).** "the majority of the drive-induced state transitions observed in our system are of extrinsic origin." (App. G)

**Internal evidence.** Of eight labelled dips before the collapse, only transitions 4 and 7 are candidates for intrinsic resonances. Three (1, 2, 5) are not further identified. The much larger losses near and beyond the collapse are not among the eight.

**Literature.** Follows the categories of [C-003].

**Alternatives.** See D-06.

**Standard practice.** Drive-frequency dependence (P-30).

**Strongest reading.** Most of the small dips labelled before the collapse are unlikely to be intrinsic.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 19, App. G; C-003
- **Summary:** Holds for the labelled dips the statement refers to.

### E-06: parity lifetime about 100 ns from ref. 32

**Claim (verbatim).** "Indeed, in ref. [32] they show theoretically that the parity lifetime can become on the order of 100 ns after crossing the collapse point in a flux-driven transmon." (App. G)

**Internal evidence.** Used to explain successive Landau-Zener transitions.

**Literature.** Ref. 32 states parity lifetimes of order 0.1 µs at the collapse amplitude, says generation rates remain high above it, and plots lifetimes of order 0.01 µs for the inverted-well states there (its Fig. 4d) [C-001]. The circuit is a flux-driven symmetric SQUID designed as a Floquet 0-π qubit, with E_J/h = 81.6 GHz, E_C/h = 10 MHz and a 10 GHz drive.

**Alternatives.** The published version may differ from the arXiv copy read.

**Standard practice.** Imported numbers need their conditions (P-8); the paper does not say that the parameters differ widely from its own.

**Strongest reading.** As a statement of what ref. 32 shows, it holds to the order of magnitude. It is not a calculation for this device, and the paper offers it only as a possible explanation.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: App. G; C-001
- **Summary:** Ref. 32 gives this order of magnitude, for a circuit with very different parameters.

### E-07: sub-MHz gaps crossed diabatically

**Check.** Recomputed: gap 2π × 1 MHz, sweep 2π × 0.01 GHz/ns gives exp(−πΔ²/2v) = 0.999.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Landau-Zener estimate checks.

## Group E summary

- Verdicts: 5 Supported, 0 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
