# Group C: Transition sensitivity and mechanism

### C-01: α larger than expected

**Claim (verbatim).** "Measurements of α indicate values substantially larger than expected (abstract)"

**Internal evidence.** §4 gives the method and Eq. 9 and then states the result. There is no figure, number, design value, sample count or uncertainty.

**Literature.** The cited poster [8] was not retrievable. The companion preprint with the same title [C-004] reports a median α of 541 (13 unreleased control devices of the current stack) against a design target of about 100.

**Alternatives.** Fitting method and unreleased-device differences could shift α; a factor of five is large compared with the 17% sweep-direction difference reported there.

**Standard practice.** α against R/Rn for named detectors with uncertainties and the design value (P-2, P-7, P-10).

**Strongest reading.** Unreleased control test devices with the current BA stack have median α about five times the design target. α of deployed BA2-150 and BA3-220/270 detectors across the transition is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: §4, p. 7; C-004
- **Would settle it:** The α(R/Rn) data for the deployed detector types, in the paper.
- **Summary:** Result absent from the paper; companion preprint backs it on test devices.

### C-02: Sharper transitions from the inverted process

**Claim (verbatim).** "consistent with the sharper superconducting transitions introduced by the inverted TES fabrication process (abstract)"

**Internal evidence.** No comparison with the earlier process.

**Literature.** Ref. [5] not accessible [C-007]. The companion preprint [C-004] also tests non-inverse (Al-first) devices, all modified to soften α, so none is an unmodified control; its two step-only flavours (α10, α11; medians 502 and 658) are about as steep as the inverted control (541).

**Alternatives.** Film recipe, Tc spread or geometry changes could set α independently of inversion.

**Standard practice.** α for old and inverted devices measured the same way (P-3).

**Strongest reading.** Cannot be judged.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: abstract, §4; C-007 not accessible
- **Would settle it:** α of earlier-process and inverted-process devices measured identically.
- **Summary:** Evidence for the attribution is not available.

### C-03: Correlation of excess noise with α

**Claim (verbatim).** "the excess high-frequency noise is correlated with anomalously large logarithmic TES transition slopes, α (abstract)"

**Internal evidence.** No detector or group has both α and noise reported. Fig. 3 has no α. Fig. 2 has no α.

**Literature.** Neither ref. [8] nor the companion preprint [C-004] contains noise data.

**Alternatives.** Both a large α and large noise could be common to the whole wafer lot without one causing the other; internal coupling γ could drive the noise.

**Standard practice.** A scatter of excess noise against α on the same detectors, or across process variants (P-3, P-10).

**Strongest reading.** Excess noise is seen in detectors, and large α is reported for test devices of the same stack. No correlation is shown.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: abstract, §3-4, Figs. 2-3 (no α with noise)
- **Would settle it:** Aliased noise against measured α for the same set of detectors.
- **Summary:** No correlation is shown anywhere.

### C-04: Elevated loop gain near the stability boundary

**Claim (verbatim).** "resulting in elevated electrothermal loop gain and operation near the detector stability boundary (abstract)"

**Internal evidence.** No L, γ, G, Pe or stability data. Fig. 2a shows a peaked spectrum at 0.26 Rn, which is what an underdamped loop looks like; the 0.36-0.84 Rn traces, including the 0.58 Rn bias of Fig. 2b, show no peak.

**Literature.** Criterion L < γ+1 [C-002]. Order-of-magnitude estimate by this review: L = α Pe/(G Tc), with Pe/(G Tc) = 0.07-0.19 (Tb 0.3 K, Tc 0.51 K, conductance exponent 3-3.5 [C-005], optical load 30-70% of bath power, assumed) gives L of about 40-100 for α = 540, against 7-19 for α = 100. Published γ values are about 60-170 [C-002, C-003].

**Alternatives.** Weak internal coupling (small γ) would also bring detectors to the boundary at unchanged L [C-002]; not examined.

**Standard practice.** Measure L and γ by complex impedance and compare (P-10).

**Strongest reading.** If α is five times design, loop gain is correspondingly high; closeness to the boundary is plausible and seen as peaking at one bias of one detector, not measured.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a; C-002; C-004
- **Would settle it:** Complex-impedance fits of L and γ at the operating biases.
- **Summary:** High L plausible; proximity to instability not measured.

### C-05: Strong experimental support

**Claim (verbatim).** "Together with the observed dependence of the aliased noise on detector operating point, these measurements provide strong experimental support for the interpretation (§6, p. 8)"

**Internal evidence.** One leg (α) is not shown; the other (bias dependence) is expected from several noise mechanisms.

**Literature.** The companion preprint calls high loop gain "the leading theory" [C-004].

**Alternatives.** Excess Johnson noise and internal thermal noise also depend on bias.

**Standard practice.** Support is strong when the data discriminate between mechanisms (P-5).

**Strongest reading.** The two observations are consistent with the interpretation.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: §4, §6; C-004
- **Would settle it:** A test whose outcome differs between loop-gain instability and the alternatives.
- **Summary:** Consistent with, not strong support for, the mechanism.

### C-06: Loop gain as primary origin

**Claim (verbatim).** "These results establish elevated loop gain as the primary physical origin of the excess aliased noise (§6, p. 8)"

**Internal evidence.** No measurement isolates loop gain: α is not shown, γ is not measured, and the temperature test changes several quantities at once.

**Literature.** Sonka et al. [C-002] found instability in similar detectors set by internal coupling; the companion preprint [C-004] words the mechanism as the leading theory.

**Alternatives.** Excess Johnson-like noise [C-005]; internal thermal fluctuation noise or small γ [C-002, C-003]; a temperature-dependent optical or selection effect in Fig. 4. None is excluded.

**Standard practice.** A causal attribution needs the alternatives separated by measurement (P-3, P-10, P-11).

**Strongest reading.** The data are consistent with elevated loop gain contributing to the excess; that it is the primary origin is not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: §6; C-002; C-004
- **Would settle it:** Devices differing only in α, with noise and impedance measured (the softened-α wafers would do this).
- **Summary:** Leading hypothesis, not established primary origin.

## Group C summary

- Verdicts: 0 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-01
- Registry changes made in this phase: none
