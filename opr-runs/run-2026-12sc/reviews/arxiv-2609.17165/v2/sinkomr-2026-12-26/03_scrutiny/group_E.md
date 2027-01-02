# Group E scrutiny: Context and outlook

### E-01: Injection locking limits

**Claim (verbatim).** "robust injection locking requires Josephson junctions with high Josephson energies and has so far prevented experimental implementation of multi-photon parametric interactions in JP [18, 22, 24, 25]." (p. 1)

**Literature.** Danner et al. 2021 develop locking theory and note that locking experiments were performed in Josephson photonics [C-004]. Aissaoui et al. propose injection locking for cat-qubit stabilisation [C-006]. Neither text located reports an experiment prevented by junction energy. [24] and [25] were not opened.

**Alternatives.** The statement may be the authors' own assessment.

**Strongest reading.** Locking is fragile for small-EJ, high-impedance circuits, and multi-photon experiments with it have not been reported in the sources read.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-004; C-006
- **Would settle it:** A source reporting the experimental limitation.
- **Summary:** The cited works read are theory and proposals; they motivate locking but do not report that its weakness prevented experiments.

### E-02: No phase-coherent use so far

**Check.** [C-003] states that no stationary phase reference was available; [C-006] is a proposal; [C-008] (read in a later version, v2) demonstrates two-photon dissipation without a locked bias and names locking as future work. [21] was not opened.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-003; C-006; C-008
- **Summary:** The sources read state the absence of a phase reference or use dc bias without it.

### E-03: Stability across the chip

**Claim (verbatim).** "it remains remarkably stable across several millimeters of on-chip circuitry" (Conclusion)

**Internal evidence.** Phase-sensitive maps survive acquisition, but no durations, Allan deviation, drift rate or linewidth with the JVS on are given.

**Literature.** None.

**Alternatives.** Slow drift within the unstated acquisition time.

**Strongest reading.** The phase stayed coherent long enough to record the maps.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 3, 5
- **Would settle it:** Squeezing angle against time over hours, or a measured linewidth.
- **Summary:** Transfer across the chip is shown; stability over time is not quantified.

### E-04: Platform for high-purity processes

**Claim (verbatim).** "By reconciling clean, Kerr-free nonlinearities with phase-coherent drive, our architecture establishes a robust platform for high-purity parametric processes in superconducting circuits." (Abstract)

**Internal evidence.** No Kerr shift, spurious-process or state-purity measurement is made. Fig. S6 shows distortion at 31 dB. Fig. 5(f,g) numbers would imply output noise well above a pure squeezed state (hypothesis: −8 dB squeezed against about +14 dB antisqueezed, from 2.8 % and ×1.91 with N = 15; the squeezed value is very uncertain).

**Literature.** Dc-biased drives are argued to average out parasitic terms [C-006, C-008].

**Alternatives.** Outlook statement.

**Strongest reading.** A dc-biased device can be operated phase-coherently.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5; Fig. S6
- **Would settle it:** Kerr-shift and state-purity measurements.
- **Summary:** Phase-coherent operation is shown; Kerr-freeness, purity and robustness are not measured.

## Group E summary

- Verdicts: 1 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
