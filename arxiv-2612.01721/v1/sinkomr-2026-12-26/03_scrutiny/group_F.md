# Phase 3: Group F, Benchmarking and conclusions

### F-01: TW advantage is an artifact

**Claim (verbatim).** "Although the TW device appears to exhibit higher endurance, this apparent improvement is probably attributed to its longer charge detrapping time compared with the bulk device." (Sec. 2.4, p.17, Fig. 10)

**Internal evidence.** Fig. 10 shows one bulk and one TW run at one condition. Half window: bulk about 7-8x10^3, TW about 2x10^8. No detrapping time is measured, the bulk device has no tD sweep, and neither has a unipolar read. The hedge 'probably' is stated, but the figure labels TW 'Artificial endu.' and Sec. 2.4 then speaks of a demonstrated contrast in detrapping.

**Literature.** Ref. [18] (C-001) studies grounded against floating body contact as a factor in switching; this paper does not state the TW body connection.

**Alternatives.** Genuinely lower damage in TW; a different body bias or floating p-well changing the voltage across the stack; device variation.

**Standard practice.** Detrapping transients on both, BW-UR on both, body connection stated (P-15, P-17).

**Strongest reading.** The two structures give very different bipolar-read endurance at one condition; the cause is open.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 10; C-001
- **Would settle it:** Recovery transients and a tD sweep on both structures with body terminals stated.
- **Summary:** No detrapping time, unipolar read or delay sweep compares the two structures.

### F-02: Unipolar read as artifact diagnostic

**Claim (verbatim).** "the BW-UR scheme serves as an effective diagnostic benchmark, where rapid MW closure driven by simultaneous LVT elevation and HVT reduction indicates measurement artifacts from incompatible cycling parameters rather than device degradation." (Sec. 2.4, p.19)

**Internal evidence.** Figs. 5 and S3 show the unipolar read reacting early. Fig. 4c shows the same LVT-up, HVT-down convergence under unipolar cycling, where no polarization reversal occurs during cycling. The claim says "rapid" closure, and Fig. 4c is much slower (half window near 10^5, read by eye, against 10^2-10^3 in Figs. 5a and S3a), which answers this in part; no rate that counts as rapid is given. No case shows the diagnostic passing.

**Alternatives.** Charge accumulation or imprint can give the same convergence.

**Standard practice.** Validate the diagnostic with a positive and a negative control and a recovery test.

**Strongest reading.** A BW-UR/BW-BR disagreement is a useful warning that extracted endurance depends on the read.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 4c, 5a, S3a
- **Would settle it:** Show recovery after flagged closure, and one condition that passes.
- **Summary:** It flags read-scheme sensitivity; the signature does not by itself identify an artifact.

### F-03: Full curves improve assessment

**Claim (verbatim).** "tracking the evolution of the full transfer characteristics, rather than relying on a single readout metric, enables a more reliable assessment of endurance by resolving both threshold-voltage shifts and subthreshold-swing degradation." (Abstract, p.1)

**Internal evidence.** Fig. 3b,c and Fig. 4d,e show slope changes and Fig. 7b shows how a single current sample misleads. SS is mostly judged by eye, which limits how much it discriminates (A-03).

**Standard practice.** Tabulated SS would strengthen it (P-18).

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 3, 7
- **Summary:** Full curves show shifts, slope changes and clipping that a single metric hides.

### F-04: Framework and benchmarks

**Claim (verbatim).** "this work provides an experimental framework for separating measurement artifacts from endurance degradation and for establishing reliable benchmarks for HfOₓ-based FeFETs." (Abstract, p.1)

**Internal evidence.** Table 1 and Sec. 2.4 give concrete checks: compare read schemes, sweep tD and amplitude, track SS. The framework gives no quantitative acceptance criterion, is not carried through to an endurance value declared valid, and shows no replicates.

**Literature.** Ref. [18] (C-001) had already called for re-evaluating standard endurance practice.

**Alternatives.** Not applicable to a significance statement.

**Standard practice.** One worked example ending in a validated endurance number with spread.

**Strongest reading.** A set of sensitivity checks that reveal when an endurance number depends on the protocol.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table 1; paper: Figs. 5, 8, 10
- **Would settle it:** Apply the framework end to end on replicated devices.
- **Summary:** Useful checks are offered; no validated optimized condition or replicate statistics support benchmarking.

## Group F summary

- Verdicts: 1 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
