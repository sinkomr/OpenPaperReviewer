# Phase 3: Group C

### C-01: Single-qubit efficiencies 30–40%

**Claim (verbatim).** "We measure individual qubit detection efficiencies of about 30-40%" (Abstract; Sec. V)

**Internal evidence.** Fig. 3 fits give ε1 = 0.33±0.03 and ε2 = 0.34±0.05; analysis variations give 31 (+5/−6)% and 39 (+8/−11)%. The points at day 0 and day 6.8 are consistent with these amplitudes against A0 = 0.40 s⁻¹. The fits are poor (C-02) and the constant term is large, so the errors are probably optimistic. It is not said whether the selection efficiency is divided out, or how statistical errors enter the quoted intervals (P-2).

**Literature.** Higher than the 8–10% of [C-001].

**Alternatives.** A decaying noise component (for example source-induced heating or P(g) drift) would raise ε; trace cuts fix P(g) and P(e), which limits this.

**Standard practice.** Event-by-event NTD coincidence would give ε directly (P-13); only rates are compared.

**Strongest reading.** About 30–40% of source interactions produce a selected event in each qubit.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, Sec. V
- **Summary:** The decaying rate component is 30–40% of the NTD-derived source rate for both qubits.

### C-02: Fit quality

**Check.** The Fig. 3 legend gives χ²/ndf = 3.13 (Q1) and 2.58 (Q2). With 7 degrees of freedom (9 plotted points, two fitted parameters) these correspond to p of about 0.003 and 0.01. The one-source-plus-constant model does not describe the scatter within the Poisson errors (P-12). The combined fit (1.02) is acceptable.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3 legend
- **Would settle it:** Give ndf, explain the excess scatter and inflate the efficiency errors accordingly.
- **Summary:** Reduced chi-square values of 3.1 and 2.6 do not indicate a good description of the single-qubit data.

### C-03: Two-qubit efficiency about 50%

**Claim (verbatim).** "increasing to approximately 50% when combining the response of two qubits" (Abstract; Sec. V; Supp. G)

**Internal evidence.** Supp. G: Q2 triggers; a Q1 trigger within ±15 samples is required; other events are rejected; then P_S is applied to the sum. Every combined event is therefore a Q2 trigger. With the stated Q2 selection survival of 92%, Q2 triggers from source events are at most 0.34/0.92 ≈ 0.37 (reference fit) or 0.39/0.92 ≈ 0.42 of A0, yet the combined result is 0.51. In Fig. 3 combined/Q2 is about 1.5 at day 0.3 (0.26 vs 0.18 s⁻¹) but below 1 at day 0.8 and 6.8. Quoted errors: ±0.06 in the legend, +11/−10 in the text.

**Literature.** None bears on this.

**Alternatives.** The strongest reply is in Supp. G: summing is meant to recover weak signals lost in noise. That works only if Q2's own P_S cut discards many real triggers, that is if its survival is far below the stated 92%, which was itself estimated from a fitted Gaussian signal model. Or the combined analysis uses different traces (both qubits must pass the population cuts), live time or triggers than described. The paper says neither.

**What stands.** Two qubits should detect at least what one does (about 35–40%), and the fit to the combined analysis gives 0.51±0.06. That 0.51 is the combined efficiency is not established.

**Standard practice.** State live time, trigger counts and selection survival for all three analyses (P-9, P-11).

**Strongest reading.** The fitted amplitude of the combined-signal analysis is larger than that of the Q2 analysis.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. V, Supp. F–G, Fig. 3, Fig. S8
- **Would settle it:** Counts for one run: Q2 triggers, Q2 P_S-selected, coincident, coincident P_S-selected, with identical live time.
- **Summary:** A coincidence-required sample is a subset of Q2 triggers, so 51% conflicts with 34–39% and 92% selection survival unless something is unstated.

### C-04: First direct efficiency measurement

**Claim (verbatim).** "enabling the first direct measurement of the detection efficiency of superconducting qubits exposed to environmental radiation" (Abstract)

**Internal evidence.** Asserted in the abstract; the introduction contrasts only with [13], which used simulated rates.

**Literature.** Harrington et al. [24], cited here only for muon tagging, monitored scintillators and ten qubits synchronously and concluded that the qubits responded to essentially all cosmic-ray impacts, by comparing the coincidence-derived rate (1/592 s) with the rate expected from the measured muon flux (1/574 s) [C-002]. That is a detector-referenced efficiency for environmental radiation. Also, the present efficiencies are for an implanted ²²⁴Ra source and a Th source, not environmental radiation.

**Alternatives.** Not applicable.

**Standard practice.** Compare with earlier detector-referenced results (P-13).

**Strongest reading.** Possibly the first such measurement with a calorimeter on the qubit substrate and a radioactive source; no exhaustive search was made.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-002; paper: abstract, Sec. V
- **Would settle it:** Restate the priority claim and discuss the near-unity cosmic-ray efficiency of [24].
- **Summary:** A cited earlier work already measured qubit response efficiency against independent detectors for cosmic rays; the present data are source-driven.

## Group C summary

- Verdicts: 1 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-03
- Registry changes made in this phase: none
