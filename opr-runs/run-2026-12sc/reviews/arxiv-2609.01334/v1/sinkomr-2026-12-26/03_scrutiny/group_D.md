### D-01: Superposition preparation in 10 ns

**Check.** Fig. 3C shows Ramsey fringes of large contrast (about 0.07 to 0.9 at short delay), so a coherent superposition is prepared and measured. The preparation phase, the state fidelity and the 10 ns total are not quantified, and the sequence again has several legs (P-2).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3A, Fig. 3C
- **Would settle it:** Tomography or contrast extrapolated to zero delay with the full sequence time.
- **Summary:** Coherent superposition is shown; fidelity and total duration are not.

### D-02: Ramsey decay time

**Check.** The text gives 24.0(6) µs and the legend of the same Ramsey panel 23.7(6) µs. The difference is within the quoted uncertainty but one of them is wrong or from a different fit. The text also calls this panel 3B; it is 3C.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4, Fig. 3C
- **Would settle it:** One value with its fit model.
- **Summary:** Text and figure disagree on the value and the panel letter.

### D-03: Ramsey frequency matches f01

**Check.** The fringe period is about 7 µs (about 0.14 MHz) against f01 ≈ 6.766 GHz, so the signal is an alias set by the delay step. The paper gives neither the step nor the unfolding, and no numbers for the comparison (P-6).

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3C, p. 4-5
- **Would settle it:** The exact delay step, the alias order and both frequencies.
- **Summary:** The aliasing calculation needed to check the match is not given.

### D-04: Microwave-free spectroscopy

**Check.** Fig. 3B shows a clear frequency-versus-flux arch from FFTs of Ramsey data. Because the fringes are aliased, the absolute GHz axis needs a prior value of the frequency or a second delay step; the paper used microwave spectroscopy to compare (P-6).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3B, p. 4-5
- **Would settle it:** Recovery of the absolute frequency from Ramsey data alone.
- **Summary:** Frequency changes are tracked without microwaves; the absolute frequency is not shown to be obtained that way.

### D-05: Frequency varies with idle flux as expected

**Check.** Fig. 3B shows a smooth arch with its maximum at zero bias. No model curve is drawn, the text cites it as Fig. 3C, and the axis is labelled 'Flux Bias' without saying it is the α flux.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3B
- **Would settle it:** The model curve on the data.
- **Summary:** The trend is shown; agreement with an expectation is not.

### D-06: Coherence maintained

**Claim (verbatim).** "while maintaining qubit coherence" (Abstract)

**Internal evidence.** One Ramsey trace gives T2* ≈ 24 µs (Fig. 3C) and one device T1 = 50 µs (Fig. S2). The paper does not say they are the same device. No control without the flux qubit, no flux qubit off/on comparison, and no coherence numbers for the 282 devices.

**Literature.** The authors' earlier work tests lifetime preservation with a QFP isolator [C-004]; it does not test this CQ-FQ circuit.

**Alternatives.** T1 = 50 µs could itself be partly limited by the FQ (see A-05: Purcell estimate of about 110-420 µs) or by TLS; the data cannot tell.

**Standard practice.** A preservation claim needs a comparison (P-4, P-7). The authors could answer that tens of µs shows the qubit stays coherent; that is the narrower form. Page 2 says the system reads out 'while maintaining the coherence time of the computational state', which is a comparison.

**Strongest reading.** A CQ strongly coupled to the readout FQ can have T1 ≈ 50 µs and T2* ≈ 24 µs.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3C, Fig. S2; C-004
- **Would settle it:** T1 and T2 statistics for CQs with and without the FQ on the same process.
- **Summary:** Coherence times are shown for single examples, with nothing to show they are unchanged by the readout circuit.

### D-07: T1 = 50 µs

**Check.** Fig. S2B shows the |1⟩ population decaying over 230 µs with a Lindblad fit consistent with about 50 µs. No uncertainty is given (P-2).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S2B
- **Summary:** The decay data support the value for this device.

## Group D summary

- Verdicts: 1 Supported, 5 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-01, D-02
- Registry changes made in this phase: splits or merges, or none: none
