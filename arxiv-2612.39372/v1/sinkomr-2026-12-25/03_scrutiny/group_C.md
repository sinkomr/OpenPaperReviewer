# Phase 3: Group C, Thermal-cycling measurements

### C-01: Field and flux number

**Check.** 10⁻⁶ T × 2.8×10⁻³ m × 3.1×10⁻³ m / 2.07×10⁻¹⁵ Wb = 4198; 90 792/4200 = 22. The monitored 3 276 cells cover only about 150 flux quanta. The field is given as approximate, with no uncertainty.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. IV.C
- **Summary:** 1 µT × 8.68 mm² / Φ0 = 4198.

### C-02: 174 of 180 cooldowns

**Claim (verbatim).** "These bits were fully operational in the same range of clock amplitudes in 174 out of 180 cooldowns (97%); the circuit was not operational in the other six cooldowns." (Abstract; Sec. IV.C; Figs. 7, 8)

**Internal evidence.** Decoded Figs. 7 and 8: at both taps the same 174 cycles operate at all nine steps 2.0–4.0 mA, and cycles 21, 25, 26, 27, 29 and 47 at none. 174/180 = 96.7%.

**Literature.** The protocol resembles earlier cycling tests [C-002].

**Alternatives.** Not applicable to the count.

**Standard practice.** Field, cooling rate and number of cycles are stated (P-14); the test pattern and pass criterion are not (P-6). The range tested starts at 2.0 mA, above the 1.9 mA lower margin, which the paper states. One chip (P-11).

**Strongest reading.** As written, for one chip, "the same range" meaning 2.0–4.0 mA.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 7 and 8
- **Summary:** Marker-by-marker decoding gives 174 working cycles at every step from 2.0 to 4.0 mA.

### C-03: Operation near and above the upper margin

**Check.** Decoding gives 169; the counts at 4.5, 4.75 and 5.0 mA (35, 50, 49 and 27, 36, 35) also match the text.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 7 and 8
- **Summary:** The figures contain exactly 169 such cycles.

### C-04: Size of the upper-margin variation

**Claim (verbatim).** "the upper margin varied between cooldowns by about ±0.25 mA." (Sec. IV.C; Sec. V)

**Internal evidence.** Decoded per cycle at cell 936, over the 174 working cooldowns: in 5, operation stops at 4.0 mA; in 119, at 4.25 mA; in 34, the register works at every step up to 5.0 mA, the top of the sweep; in 15 it fails at 4.5 mA but works again at 4.75 and 5.0 mA; in 1 it works to 4.75 mA. Cell 3276: 5, 133, 26, 9 and 1. So the upper end spans at least 1 mA (±0.5 mA or more), and in 15 cooldowns it is not a single threshold. The text's own count of 49 working cooldowns at 5.0 mA shows this. Fig. 6 puts the upper end at 4.4 and 4.2 mA for these taps.

**Literature.** None needed.

**Alternatives.** If "upper margin" meant the first failing step, the 34 cycles with no failure up to 5.0 mA still lie 0.75 mA or more above the typical value. A weak pass criterion could let faulty operation count as correct at high amplitude; the criterion is not stated.

**Standard practice.** A distribution of the upper threshold, with the sweep extended until failure (P-10).

**Strongest reading.** The range 2.0–4.0 mA was reproducible in working cooldowns; above 4.25 mA behaviour differed greatly and non-monotonically between cooldowns.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 7 and 8; paper: Sec. IV.C counts at 4.5–5.0 mA
- **Would settle it:** Per-cooldown pass/fail with the error type, swept above 5 mA in finer steps.
- **Summary:** The same data show the highest working amplitude ranging from 4.0 mA to at least 5.0 mA.

### C-05: Failures are clustered

**Check.** Placing 6 of 180 cycles at random 2×10⁶ times, five fall within nine consecutive ones with probability 5.5×10⁻⁵.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. IV.C
- **Summary:** Simulation gives 5.5×10⁻⁵.

### C-06: Common external cause

**Claim (verbatim).** "points to a common external cause." (Sec. IV.C)

**Internal evidence.** The clustering is real (C-05). Cycle 47 lies outside the cluster.

**Literature.** None.

**Alternatives.** A change of residual field or magnetisation of nearby parts, an electrical contact, the electronics, or incomplete warm-up would each cluster; no log of field, temperature or wiring is reported.

**Standard practice.** Diagnostics for failed runs (P-5).

**Strongest reading.** At least five failures are not independent; their cause, inside or outside the chip, is not identified.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV.C
- **Would settle it:** Temperature, field and contact records for cycles 21–29 and 47.
- **Summary:** Clustering shows dependence between cooldowns, not where the cause lies.

### C-07: Bound on flux-trapping failures

**Claim (verbatim).** "Excluding these six cycles, no flux-trapping-induced failures were detected in 174 cooldowns, which corresponds to an upper bound of 1.7% per cooldown at a 95% confidence level for the 3276 monitored cells." (Sec. IV.C)

**Internal evidence.** 1−0.05^(1/174) = 1.7% (one-sided). Five of the 174 cooldowns fail at 4.25 mA, and the paper elsewhere attributes upper-margin changes probably to flux trapping, so "no flux-trapping-induced failures" applies to 2.0–4.0 mA only. The exclusion was made after seeing the data.

**Literature.** None.

**Alternatives.** The six excluded cycles may involve trapping; the paper gives that case too (C-08).

**Standard practice.** State exclusion criteria (P-12).

**Strongest reading.** No failure in the 2.0–4.0 mA range in the 174 retained cooldowns.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV.C; paper: Figs. 7 and 8
- **Would settle it:** An independent criterion for excluding the six cycles.
- **Summary:** The bound holds for total failure within 2.0–4.0 mA after a post-hoc exclusion.

### C-08: Rate if failures are counted

**Check.** 6/180 = 3.3%; Clopper–Pearson 95% interval 1.2–7.1%. It treats cooldowns as independent, which C-05 questions.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. IV.C
- **Summary:** Exact binomial interval: 1.23% to 7.11%.

## Group C summary

- Verdicts: 5 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-04, C-05
- Registry changes made in this phase: none (the abstract's ratio sentence is split as A-03 and A-04 in the registry)
