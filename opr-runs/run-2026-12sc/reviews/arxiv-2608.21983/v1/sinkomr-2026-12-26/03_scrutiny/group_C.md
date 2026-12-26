# Phase 3: Group C, Defect counts

### C-01: Mean counts per qubit

**Claim (verbatim).** "For 1d-drf, the mean defect count shifts from 38.7 ± 17.7 (Untrimmed) to 37.9 ± 11.3 (trimmed). Similarly, 2d-cv yields a mean count of 40.8 ± 17.2 (untrimmed) versus 40.1 ± 16.2 (trimmed)" (Sec. IV B, p. 6; Fig. 3)

**Internal evidence.** Values agree between text and figure. With n = 28 and 24, two-sample t from these numbers gives p of about 0.84 (1D) and 0.88 (2D), consistent with 'p > 0.8'. The text cites Table I for the p values, but Table I lists hyperparameters; the figure prints 'paired t-test p = 0.511/0.414', a different comparison (1D vs 2D) from the caption's.

**Literature.** None.

**Alternatives.** Not applicable.

**Standard practice.** Counts are not normalised by the frequency span of each qubit, which is not stated.

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3
- **Summary:** Means and p values are reproducible; a table reference and a figure annotation are confusing.

### C-02: Defect density unchanged by ABAA

**Claim (verbatim).** "the total detectable TLS defect density remains statistically unchanged" (Abstract, p. 1; Secs. IV B, VI)

**Internal evidence.** The tests find no significant difference. That is not evidence of equality: the 95% interval on the difference of means is about +/-8 (1D) and +/-9 (2D) candidates per qubit, roughly +/-22% of the mean (from the stated s.d. and n). The quantity is a count of threshold crossings, not a density per GHz, and both thresholds are set relative to each qubit's own data (15th percentile plus MAD; 85th percentile of D), which tends to hold the count steady whatever the defect population does (A-04, A-05).

**Literature.** [C-002] reports for nine tunable ABAA-treated devices no avoided crossings above about 500 kHz, against about 0.7 TLS/GHz untreated, and calls this not conclusive. That is a different, strongly coupled population, but it is not discussed. [C-001] finds density depends on junction area.

**Alternatives.** A real change in the number of defects could be hidden by self-normalising thresholds, by noise-dominated counts, or by the area difference between groups.

**Standard practice.** Equivalence test or interval, a physical threshold in g, and density per bandwidth (P-18, P-27). Groups are different devices (P-28).

**Strongest reading.** The mean number of candidates returned per qubit by these pipelines shows no significant difference; changes of up to about 20% are not excluded.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3; Eqs. 5-12; C-002
- **Would settle it:** Count defects above a fixed coupling threshold per GHz, on the same devices before and after treatment, with an equivalence margin.
- **Summary:** Non-significance with a 20% wide interval on a threshold-set count.

### C-03: Heterogeneity dominates count variance

**Claim (verbatim).** "This demonstrates that non-ergodic, device-to-device spatial heterogeneity dominates the total defect count variance" (Sec. IV B, p. 6)

**Internal evidence.** Counts range from about 11 to 84 (Fig. 3). No repeated measurement of a qubit is shown, so variance from measurement noise, spectral diffusion in time, span differences and thresholding cannot be separated from device-to-device differences. 'Non-ergodic' is not tested.

**Literature.** [C-001] and [C-012] report that TLS configurations change with thermal cycle and time.

**Alternatives.** Time variation, noise-driven detections and differing spans.

**Standard practice.** Repeated scans are needed.

**Strongest reading.** Counts differ widely between qubits.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. IV B; Fig. 3
- **Would settle it:** Repeat scans of the same qubits and partition the variance.
- **Summary:** No decomposition of variance is made.

### C-04: Corroboration of constant tunneling-state density

**Claim (verbatim).** "corroborates the established understanding that the macroscopic density of tunneling states is an inherent feature of amorphous disorder [4–6, 12, 21]" (Sec. V, p. 8)

**Internal evidence.** The paper compares two different sets of devices; an unchanged mean candidate count (C-02) is a weak test.

**Literature.** [C-010] reviews the tunneling-state density of amorphous solids; [C-001] finds the number of strongly coupled modes roughly constant under thermal cycling. [C-002] reports reduced TLS signatures after ABAA, which cuts against a simple reading. [5], [6] were not opened. [21] is listed as Appl. Phys. Lett. 117, 190501, but the work of that first author and year with a matching subject is in Rev. Sci. Instrum. [C-009].

**Alternatives.** Not applicable.

**Standard practice.** Cite the contrary report.

**Strongest reading.** Unchanged candidate counts are compatible with, but do not test, that understanding.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-009; C-002
- **Would settle it:** Discuss [22]'s spectroscopy and correct [21].
- **Summary:** Compatible at best; contrary evidence is not discussed and one citation record is wrong.

### C-05: Density strictly conserved under thermal cycling

**Claim (verbatim).** "large-scale lateral studies across multi-qubit processors show that the global defect density remains strictly conserved [12]" (Sec. I, p. 2)

**Internal evidence.** Background.

**Literature.** [C-001] says the total number of strongly coupled modes on a processor 'tends to remain constant' and stayed approximately unchanged for 17 qubits over thermal cycles, for g/2pi >= 0.5 MHz. 'Strictly conserved' and 'global defect density' go further.

**Alternatives.** Not applicable.

**Standard practice.** Not applicable.

**Strongest reading.** The number of strongly coupled modes stayed roughly constant over thermal cycles in one study.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001
- **Would settle it:** Use the source's wording and regime.
- **Summary:** The source supports an approximate, regime-limited statement.

## Group C summary

- Verdicts: 1 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02
- Registry changes made in this phase: none
