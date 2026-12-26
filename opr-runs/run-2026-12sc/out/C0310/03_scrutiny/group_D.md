# Phase 3: Group D, Frequency targeting on the processor

### D-01: Measured targeting error on the processor

**Claim (verbatim).** "the measured qubit-frequency targeting error is 132 ± 30 MHz relative to the design" (Abstract; Sec. V, Table III, Fig. S1)

**Internal evidence.** The 36 values of Fig. S1(b) give 132.4 ± 30.2 MHz, per-die means 113.6, 111.2, 138.8 and 166.1 MHz and a within-die spread of 20.0 MHz, all as in Table S1.

**Literature.** None.

**Alternatives.** The ± is the qubit-to-qubit standard deviation, not an uncertainty of 132; the measurement procedure and its uncertainty are not described. Ref. [28] [C-001] quotes about 4 MHz for f01max in a similar measurement, small against these values.

**Standard practice.** State how f01max was measured (P-5). Optional for this claim.

**Strongest reading.** As written: mean error 132 MHz with 30 MHz standard deviation.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S1, Table S1
- **Summary:** Recomputed from the 36 printed values: mean 132.4 MHz, standard deviation 30.2 MHz.

### D-02: Tuned predicted error of 9 MHz

**Claim (verbatim).** "to an ABAA-tuned distribution of 𝜇 ± 𝜎 = 9 ± 12 MHz" (Sec. V, Table III, Fig. S1(a))

**Internal evidence.** Eq. (S2) gives f ∝ R^−½, so δf/f ≈ −δR/2R. With δR/R = +0.39% and f ≈ 4.68 GHz, δf ≈ −9 MHz; the paper states +9. The as-fabricated rows (qubits −11.32% → +290 MHz against 294; couplers −5.47% → about +130 against 131) and the spread (0.49% → 11.5 MHz) agree. Marker positions in Fig. 4(b) reproduce 0.39 ± 0.49% (reviewer's reading). Per qubit, the tuned prediction (Fig. S1(a)) rises with resistance excess (r ≈ +0.35) instead of falling; qubits 5 and 11 sit about 1.2% above target with predictions of +19 and +23 MHz.

**Literature.** None needed: arithmetic on the paper's equations.

**Alternatives.** An unstated correction, other input resistances, or a tuning target set apart from the design-frequency resistance could shift the mean. A common shift would not make the prediction rise with resistance, and a sign flip alone leaves about 13 MHz rms per qubit unexplained.

**Standard practice.** Recomputable inputs are needed (P-2).

**Strongest reading.** The 12 MHz spread matches the resistances; the +9 MHz mean and the per-qubit values do not follow from them without an unstated step. The measured 132 MHz is unaffected, and an offset of 123 or about 141 MHz leads to the same conclusion.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table III; Eqs. (S1)–(S2); Fig. 4(b,c)
- **Would settle it:** Publish the per-qubit tuned and target resistances and the resistances or corrections fed to Eq. (S2).
- **Summary:** Resistances 0.39% above target imply about −9 MHz under the stated model, not +9 MHz, and per-qubit predictions do not fall with resistance.

### D-03: Ninefold reduction in predicted spread

**Check.** 106 / 11.6 = 9.1 and 106 / 12 = 8.8. This is the predicted spread; the measured one is 30 MHz, about 3.5 times below the as-fabricated prediction.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table III
- **Summary:** 106 / 12 = 8.8.

### D-04: Within-chiplet spread matches chip-scale ABAA

**Check.** Recomputed 20.0 MHz from Fig. S1. Ref. [28] [C-001] reports 18.4 MHz from three tuned 9-qubit processors after subtracting each chip's offset, the same basis.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table S1; C-001
- **Summary:** Recomputed 20.0 MHz; Ref. [28] gives 18.4 MHz after removing chip offsets.

### D-05: No per-qubit predicted–measured correlation

**Check.** Recomputed r = 0.131, bootstrap 95% interval −0.16 to 0.45; within chiplets r ≈ 0.00. The variance ratios 0.15 and 0.11 also reproduce.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S1
- **Summary:** Reproduced r = 0.13 and, by bootstrap, the interval.

### D-06: Cause of the systematic offset

**Claim (verbatim).** "is therefore dominated by a systematic offset common to all four chiplets, which we attribute to the charging energy of the assembled flip-chip device and to the calibration of the Ambegaokar–Baratoff coefficient" (Sec. V; Appendix A)

**Internal evidence.** The offset is clear: measured − predicted is +102 to +160 MHz on the four chiplets. Attribution rests on exclusion (aging too small) and on the 4.5% wafer-to-wafer spread of α_AB from unpublished data. α_AB used for this device is not given. Coupler offsets of opposite sign for TCs and IMCs (App. D) support a capacitance-model error for couplers.

**Literature.** No outside source tested.

**Alternatives.** The wafer(s) of origin of the four chiplets are not stated, so wafer-dependent α_AB cannot be separated from assembly effects. A transmon's anharmonicity gives E_C directly and is normally available from gate calibration, but is not reported.

**Standard practice.** A direct check of one of the two inputs would be expected for an attribution (P-8).

**Strongest reading.** There is a common offset of about 120 MHz that resistance targeting does not explain; E_C and α_AB are candidate causes.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Appendix A; Table S1
- **Would settle it:** Compare measured anharmonicities with the simulated E_C, and measure α_AB on co-fabricated test junctions from the same wafers cooled with the device.
- **Summary:** The offset is shown; its two proposed causes are argued but not measured.

### D-07: Detunings insensitive to the common offset

**Check.** The rms detuning error recomputed from Fig. S1 over the 60 edges is about 32 MHz, as stated. The 32 MHz spread, not the mean, is what matters for gates; chiplet-to-chiplet differences do not cancel on inter-module edges.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table III, Fig. 4(e); Fig. S1
- **Summary:** Mean detuning error 1 MHz with 32 MHz spread against a 132 MHz common frequency offset.

### D-08: No TC–IMC difference in detuning error

**Claim (verbatim).** "because all 9Q chiplets share the same level of global offset in 𝑓01max , we observe no significant difference in detuning targeting errors between the TC edges" (Sec. V)

**Internal evidence.** Table S1 gives chiplet means 113.5, 111.0, 138.9 and 166.0 MHz (standard deviation 25.7 MHz), so the offsets are not at the same level. From Fig. S1, mean |detuning error| is 34 MHz on 12 IMC edges and 21 MHz on 48 TC edges (rms 44 against 28 MHz). A permutation test on these gives p ≈ 0.05 (mean), 0.08 (rms); Mann–Whitney p ≈ 0.23 (reviewer's calculation; edges sharing qubits are not independent).

**Literature.** None.

**Alternatives.** The difference could be chance with 12 edges; that leaves no significant difference possible but weak.

**Standard practice.** A named test and effect sizes are expected (P-15).

**Strongest reading.** No clearly significant difference is detectable with 12 inter-module edges; the errors there are numerically larger and the stated reason does not hold.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table S1; Fig. S1
- **Would settle it:** Report both distributions with a stated test; a second processor would give more than 12 inter-module edges.
- **Summary:** Chiplet offsets differ by up to 55 MHz, and inter-module edges have about 1.6 times larger errors; no test is reported.

### D-09: Couplers preserved through qubit ABAA

**Check.** The paired change is −0.13 ± 0.63% and predicted frequency errors move from 131 to 133 MHz. This also serves as an untreated reference for drift.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Appendix D, Fig. S4
- **Summary:** Coupler resistances change by −0.13 ± 0.63% across the process.

### D-10: Coupler error within design tolerance

**Claim (verbatim).** "their as-fabricated targeting error already meets the coupler frequency tolerance of our design [13]" (Appendix D)

**Internal evidence.** Measured errors are large: TC 253 ± 81 MHz and IMC −79 ± 120 MHz. No tolerance is stated to compare them with.

**Literature.** The full text of [13] (arXiv:2604.05048v2) [C-006] treats CZ gate design with a floating tunable coupler; a search of its text finds no coupler frequency tolerance.

**Alternatives.** The tolerance may be wide, since tunable couplers are flux-biased to their operating point; the processor works.

**Standard practice.** The requirement should be quoted with a number (P-10).

**Strongest reading.** The couplers were evidently usable (59 of 60 edges have CZ data); the margin against a specification is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-006; paper: Appendix D
- **Would settle it:** State the coupler frequency tolerance and how it was derived.
- **Summary:** No tolerance value is given in the paper, and the cited preprint states none.

## Group D summary

- Verdicts: 6 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01
- Registry changes made in this phase: none
