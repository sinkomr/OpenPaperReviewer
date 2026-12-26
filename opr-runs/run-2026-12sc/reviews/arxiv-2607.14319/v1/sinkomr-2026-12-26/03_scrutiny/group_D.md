# Phase 3: group D, comparisons, coupling and outlook

### D-01: Mayor TFLN loss

**Claim (verbatim).** "Mayor et al. reported a propagation loss of 0.7 ± 0.2 dB/mm near 3.5 GHz at 4 K [28]" (Sec. I)

**Internal evidence.** Cited number.

**Literature.** Mayor et al. [C-008], read as arXiv:2007.04961v1; the published article carries a correction not read.

**Alternatives.** No competing explanation bears on the verdict.

**Standard practice.** Nothing beyond a clear statement is needed.

**Strongest reading.** Matches.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-008
- **Summary:** The preprint reports the same value.

### D-02: Lin suspended TFLN loss

**Claim (verbatim).** "More recently, Lin et al. reported a loss of approximately 2 dB/mm in suspended TFLN at 4 K [29]" (Sec. I)

**Internal evidence.** Cited number; the source's mode is a Lamb mode near 1.8 GHz, not the same frequency band.

**Literature.** Lin et al. [C-009], arXiv:2602.02797v2.

**Alternatives.** No competing explanation bears on the verdict.

**Standard practice.** Nothing beyond a clear statement is needed.

**Strongest reading.** Matches as a low-temperature residual.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-009
- **Summary:** The preprint gives a 1.97 dB/mm temperature-independent term for suspended film.

### D-03: Demonstrated coupling of 4.3 %

**Claim (verbatim).** "the previously demonstrated electromechanical coupling coefficient of approximately 4.3 %" (Abstract)

**Internal evidence.** Sec. III cites the film papers [31, 35].

**Literature.** Deng et al. [C-005], arXiv v1: simulated 4.27 %, measured 6.08 ± 1.2 %. Du et al. [C-007], arXiv v1: Sezawa up to 4.6 % at 4.3 GHz (5.5 % at 4.7 GHz).

**Alternatives.** No competing explanation bears on the verdict.

**Standard practice.** Nothing beyond a clear statement is needed.

**Strongest reading.** K^2 of a few percent has been measured on this stack; 4.3 % matches the simulation.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-005; C-007
- **Would settle it:** Cite the measured value or say simulated.
- **Summary:** 4.27 % is the simulated value in ref. 32; its measured value is 6.08 ± 1.2 %.

### D-04: Upper bound of 8 %

**Claim (verbatim).** "a theoretical upper bound of 8% in this frequency range" (Abstract; Sec. IV)

**Internal evidence.** Stated in abstract and outlook only; no derivation or citation.

**Literature.** No outside source bears on it beyond those the paper cites; none was needed.

**Alternatives.** No competing explanation bears on the verdict.

**Standard practice.** Checklist P-9.

**Strongest reading.** Higher K^2 than 4.3 % may be possible.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Abstract; Sec. IV
- **Would settle it:** Give the simulation and its assumptions.
- **Summary:** No calculation or source for the bound is given.

### D-05: Parity with suspended LiNbO3

**Claim (verbatim).** "which is on par with suspended LiNbO3 quantum acoustic cavities demonstrated previously[47]" (Sec. IV)

**Internal evidence.** Only the citation supports it.

**Literature.** Chiappina et al. [C-004]: 'we propose a new device design'; finite-element results.

**Alternatives.** No competing explanation bears on the verdict.

**Standard practice.** Nothing beyond a clear statement is needed.

**Strongest reading.** No comparison is established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-004
- **Would settle it:** Cite a measured device with its K^2.
- **Summary:** Ref. 47 is a simulation-based design on suspended silicon with LiNbO3; it demonstrates no cavity and states no such K^2.

### D-06: 10 MHz coupling rates

**Claim (verbatim).** "which means this platform should in principle enable coherent coupling rates of order 10 MHz, several orders of magnitude higher than the threshold rate." (Sec. IV)

**Internal evidence.** g depends on transducer capacitance, its participation in the qubit, mode volume and K^2; none of these is calculated. 10 MHz over 100 kHz is two orders. Both K^2 supports (D-04, D-05) are unsupported.

**Literature.** No outside source bears on it beyond those the paper cites; none was needed.

**Alternatives.** Added transducer loss could reduce qubit coherence; not estimated.

**Standard practice.** Checklist P-9.

**Strongest reading.** MHz-scale coupling is plausible for a designed cavity (judgement), not shown here.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV
- **Would settle it:** A circuit or finite-element estimate of g for a stated qubit and cavity.
- **Summary:** No coupling-rate calculation is given.

### D-07: Strong-coupling threshold

**Claim (verbatim).** "A superconducting microwave lifetime of approximately 3 µs and a piezoelectric phonon lifetime of approximately 8 µs only require coupling rates of order 100 kHz to achieve strong coupling." (Sec. IV)

**Internal evidence.** 1/(2π × 3 us) = 53 kHz and 1/(2π × 8 us) = 20 kHz, so g of order 100 kHz exceeds both. The claim is conditional on these lifetimes and speaks of a 'superconducting microwave lifetime', which is what was measured; a qubit with a transducer would set its own linewidth.

**Literature.** No outside source bears on it beyond those the paper cites; none was needed.

**Alternatives.** No competing explanation bears on the verdict.

**Standard practice.** Checklist P-11.

**Strongest reading.** For these two lifetimes, coupling of order 100 kHz suffices.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. IV
- **Summary:** The arithmetic holds; a real qubit's linewidth would have to be checked.

## Group D summary

- Verdicts: 3 Supported, 1 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
