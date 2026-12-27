# Scrutiny, group F: Two-photon interference

### F-01: Raw visibility 51% and 41%

**Claim (verbatim).** "photons emitted sequentially from the unprocessed planar structure reveal a raw two-photon interference visibility of 51% of the photon wave packet within the 2 ns time window and 41% over a 4 ns integration window" (Abstract)

**Internal evidence.** Fig. 4d shows the parallel central peak far below the orthogonal one while the side peaks of the two records agree, which argues for equal normalization. The window plot in Fig. 4c gives 51% at 2 ns, 41% at 4 ns and about 40% out to 10 ns. A rough digitization of Fig. 4d gives values no lower.

**Literature.** Comparable experiments use the same estimator, 1 − A∥/A⊥ [C-001].

**Alternatives.** Unequal acquisition is argued against by the side peaks. Counting noise is several percent (F-02), which does not remove the effect. Uncorrected background and g² would lower V.

**Standard practice.** Counts, acquisition times and setup visibility (P-26). The dashed window drawn in Fig. 4d is about 3 ns wide against the stated 2 ns.

**Strongest reading.** As written, to a few percent, for one emitter. The fit of the same data disagrees (F-03).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c, 4d, p. 8
- **Summary:** The raw histograms support visibilities of about this size.

### F-02: Visibility uncertainties of ±1%

**Claim (verbatim).** "𝑉 =51(1)% 2ns 𝑉 =41(1)% 4ns" (Table 1)

**Internal evidence.** No derivation is given. Fig. 4c shows the parallel data quantized in count steps with about 11 counts per bin at the peak, so A∥ is a few hundred counts. Poisson propagation of V = 1 − A∥/A⊥ then gives about ±4-5% (A∥≈170, A⊥≈350 in 2 ns; A∥≈400, A⊥≈680 full), and about ±3% if there are twice as many counts.

**Literature.** Errors from counts or side-peak scatter are usual [C-001, C-003].

**Alternatives.** Many more counts than plotted would be needed for ±1% (about ten times).

**Standard practice.** State how the error was obtained (P-3).

**Strongest reading.** 51% and 41% with uncertainties of several percent.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c, Table 1
- **Would settle it:** Integrated counts and error method.
- **Summary:** Plotted counts imply errors of a few percent.

### F-03: HOM fit against the integrated visibility

**Claim (verbatim).** "yielding T1 = 1.3±0.2 ns, the HOM decay parameter, THOM = 0.6±0.2 ns, and zero-delay visibility V0 = 0.94±0.08 (Figure 4(c))." (p. 8, Fig. 4c)

**Internal evidence.** The model is C(τ) = A(exp(−|τ|/T1) − V0·exp(−2|τ|/T_HOM)). Integrated over all delays it gives V = V0·T_HOM/(2·T1) = 0.94×0.6/2.6 = 0.22±0.08. For a ±1 ns window it gives 0.39; for ±2 ns, 0.28. The measured values are 0.51 (2 ns) and 0.41 (4 ns, and about 0.40 to 10 ns). Whichever way the window is read, the long-window values disagree by more than twice the propagated error.

**Literature.** The same model is used in [C-003], where its coherence time over twice the lifetime (381/515 = 0.74) agrees with the measured 71.9%. The two analyses of one data set should agree in the same way.

**Alternatives.** The orthogonal data may not follow the model's envelope exp(−|τ|/T1) with the same amplitude (the decay is biexponential, τ2 = 3.6 ns); then the single-exponential model is inadequate. Timing response is not included. The dip that fixes V0 is a few bins wide with a few counts each.

**Standard practice.** One simultaneous model of both polarizations, convolved with the response (P-25).

**Strongest reading.** The parallel data have a narrow dip at zero delay. The fitted parameters do not reproduce the measured integrated visibility, so V0 = 94% and T_HOM should not be quoted as characterizing the source. No conclusion of the paper uses them: p. 8 says the analysis of record is the raw visibility integrated over the wave packet, and the Abstract and Summary quote only that, hence Minor.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 8, Fig. 4c, 4d; C-003
- **Would settle it:** A joint fit of parallel and orthogonal histograms, response-convolved, that reproduces V against window.
- **Summary:** Fit implies 22% integrated visibility; data give about 41%.

### F-04: Fit T1 against TRPL

**Check.** 1.3±0.2 ns agrees with the fast TRPL component of 1.2 ns. The slow 3.6 ns component is not in the HOM model.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 7-8
- **Summary:** 1.3±0.2 ns agrees with 1.2 ns.

### F-05: No Purcell enhancement

**Claim (verbatim).** "all without Purcell enhancement typical for cavity-embedded emitters." (Abstract)

**Internal evidence.** The sample is planar and unprocessed; the measured decay is 1.2 ns.

**Literature.** Dots in InP without cavities have decay times of 1.2-2 ns [C-001, C-002].

**Alternatives.** A weak planar-cavity effect is possible and expected to be near unity (B-05).

**Standard practice.** Adequate.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 3, 7; C-002
- **Summary:** Planar device with a lifetime typical of no enhancement.

### F-06: Coherence of the platform

**Claim (verbatim).** "the approximately 51% visibility obtained here within 2 ns indicates that the unprocessed planar InAs/InP–InGaAsP/InP platform already supports competitive photon coherence without intentional Purcell enhancement." (p. 9)

**Internal evidence.** All correlation data come from one selected dot; how it was selected and how many were tried is not stated.

**Literature.** The value exceeds 29-35% for an InAs/InP mesa device without cavity [C-001] and is below cavity devices [C-003, C-004].

**Alternatives.** A favourable dot chosen from many would give the same data without the platform being typical.

**Standard practice.** Visibility for several dots, or the number screened (P-20, P-22).

**Strongest reading.** At least one dot on this wafer shows raw visibility of about 40-50%.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 6-9; C-001
- **Would settle it:** HOM visibility for several dots, with the selection rule.
- **Summary:** Shown for one emitter only.

## Group F summary

- Verdicts: 3 Supported, 1 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-01
- Registry changes made in this phase: none
