# Group C: Local gating, Device S2

Passages re-read: p. 2 (non-local gating in STO), p. 5; Fig. 2 (viewed at 100 dpi and from the embedded image).

### C-01: lever-arm ratios −1.4 and −4.2

**Check.** The fitted-line labels in Fig. 2b read −1.441 ± 0.025 and −1.399 ± 0.030, and in Fig. 2c −4.264 ± 0.036 and −4.241 ± 0.026, matching the rounded values in the text. How the uncertainties were obtained is not stated (P-14, P-20), and only two lines per panel are fitted.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-02: sketched side gates act locally

**Claim (verbatim).** "which shows the capability of this platform for local gating … The sketched in-plane gates act as local gates." (p. 5; Abstract "sketched side gates act locally on the dot")

**Internal evidence.** In S2, SG5 (~1.2 µm) couples ~1.4 times more strongly than SG1 (~1.6 µm), and SG5 ~4.2 times more strongly than the global back gate (Fig. 2). The distance ratio of the two side gates is 1.6/1.2 ≈ 1.33, so the coupling ratio ≈ 1.4 is what simple electrostatics would give, but the test spans only a 1.33× change in distance. By comparison, in sketched STO [27] gates at 8.5–11.5 times the distance gave lever arms only 6–21 times smaller [C-001]; a two-gate comparison at 1.2 vs 1.6 µm cannot tell local from STO-like coupling. Stronger evidence for locality is elsewhere in the paper: in D1 the left dot couples ~3.3 times more strongly to SG2 than to SG6 while the right dot couples about equally (D-01), and in D2 the ratio of side-gate to back-gate coupling differs by a factor of ~15 between the two line families (0.50–0.65 V/mV vs 0.036 V/mV, E-01). These show a side gate acting differently on charge islands a few hundred nanometres apart, if the line families are the two intended dots (D-02, E-02).

**Literature.** Side gates in KTO constrictions written by a different method were "individually tunable via the coplanar side gates" with a Coulomb-blockade feature coupling about equally to two gates [C-011], consistent with local electrostatic gating in KTO. The STO comparison is accurately described [C-001].

**Alternatives.** A long-range, non-electrostatic coupling as in STO would also give a coupling ratio near 1.4 for gates at 1.2 and 1.6 µm. No distant gate (tens of µm) or gate on the far side of the device was used as a null (P-6).

**Standard practice.** Locality is usually shown by a cross-capacitance matrix: each gate's lever arm on each dot, including a distant gate expected to couple weakly (P-6). Here, part of that matrix is available (D1, D2) but not as a deliberate test.

**Strongest reading.** Sketched side gates in KTO couple more strongly to nearer charge islands (S2), and couple with clearly different ratios to two islands a few hundred nanometres apart (D1, D2). That they lack the long-range coupling seen in sketched STO is not tested.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b, c; p. 5; p. 7; C-001; C-011
- **Would settle it:** lever arms of the same dot to gates at several distances up to tens of micrometres, compared with the ~1/d expectation and with the STO data of [27].

### C-03: coupling decreases with distance (Fig. 2)

**Check.** SG5 at ~1.2 µm has a larger lever arm than SG1 at ~1.6 µm (ratio ~1.4, Fig. 2b). With two gates this is one comparison, but it is what the sentence says.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-04: the trend holds across cooldowns

**Claim (verbatim).** "and this trend holds across different cooldowns." (p. 5)

**Internal evidence.** No figure, table or number is given for other cooldowns. The SI statement lists a Fig. S3 that is not in the PDF; the text does not say the cooldown data are there.

**Literature.** Not applicable.

**Alternatives.** Not applicable.

**Standard practice.** Report the lever-arm ratios per cooldown (P-12).

**Strongest reading.** Asserted only.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5; Supplementary information statement p. 9
- **Would settle it:** the lever-arm ratios of S2 from each cooldown.

## Group C summary

- Verdicts: 2 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02 (A-04, F-02), C-04 (A-04)
- Registry changes made in this phase: C-03 split into C-03 and C-04
