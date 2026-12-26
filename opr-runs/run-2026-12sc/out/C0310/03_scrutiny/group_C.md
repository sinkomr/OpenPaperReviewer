# Phase 3: Group C, Breakdown voltage, yield and process control

### C-01: Yield and speed correlate with BDV

**Claim (verbatim).** "we demonstrate a strong correlation between yield, tuning speed, and junction breakdown voltage" (Abstract; Sec. IV, Fig. 3)

**Internal evidence.** Each point is a wafer. At 0.86 V the short-probability points run from about 1 × 10⁻³ at 1.06 V to 1–3 × 10⁻⁵ at 1.14–1.15 V, and the trend repeats at three other voltages. Tuning time rises about fivefold over the same range at 0.86 V, with about a factor of two scatter at fixed BDV.

**Literature.** None needed.

**Alternatives.** BDV co-varies with barrier oxidation, hence with RA product and thickness, which could be the underlying variable. The claim is of correlation, so this does not defeat it.

**Standard practice.** Correlation coefficients, the number of wafers and the BDV ramp protocol are not given (P-5, P-14). Optional for the correlation itself.

**Strongest reading.** As written; the correlation is strong for yield and moderate for speed.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3
- **Summary:** Short probability falls by about two orders per 100 mV; tuning time rises with BDV, with more scatter.

### C-02: BDV as a process control parameter

**Claim (verbatim).** "establishing the latter as a vital process control parameter for meeting production goals" (Abstract; Sec. IV; Appendix B)

**Internal evidence.** At fixed voltage the 0.86 V fit changes by more than two orders over 100 mV, so a few tens of mV of wafer drift changes the short rate severalfold. Fig. S2(b) shows 23 wafers within the 2 × 10⁻⁵ target with BDV-guided voltages.

**Literature.** None needed.

**Alternatives.** Another barrier metric (RA product) might serve as well; the paper does not compare predictors. The adaptive-voltage demonstration is judged separately in C-07.

**Standard practice.** A held-out test of predicted against observed short rate would strengthen it (P-6); the BDV measurement protocol is needed to transfer the numbers.

**Strongest reading.** BDV is a useful predictor for selecting the annealing voltage in this process.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(a); Fig. S2(b)
- **Summary:** The steep dependence of short rate on BDV makes monitoring it useful for choosing the voltage.

### C-03: Exponential fall of short probability

**Check.** The data span more than two decades at 0.86 V and follow straight lines on a log axis; the quoted 100 mV for two orders reads correctly from the fit (ratio about 150). Fit parameters are not tabulated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3(a)
- **Summary:** Log-linear trends over two to three decades at four voltages.

### C-04: Exponential growth of tuning time

**Claim (verbatim).** "the 15% tuning time (wafer-median) exhibits exponential growth as a function of increasing BDV at a constant annealing voltage" (Sec. IV, Fig. 3(b))

**Internal evidence.** Over about 0.1 V the 0.86 V fit goes from about 15 to 75 min, with about a factor of two scatter at fixed BDV (for example about 23–60 min near 1.097 V at 0.86 V, and 45–80 min near 1.14 V). Some voltages have few points.

**Literature.** None.

**Alternatives.** A linear or power-law dependence over this narrow range would fit comparably.

**Standard practice.** Goodness of fit is normally reported when a functional form is claimed (P-9).

**Strongest reading.** Median tuning time increases with BDV at fixed voltage, consistent with an exponential.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3(b)
- **Would settle it:** Fit residuals or R² for exponential against linear or power-law forms, or data over a wider BDV range.
- **Summary:** Tuning time rises with BDV, but the data do not single out an exponential form.

### C-05: Oxidation-parameter trends

**Claim (verbatim).** "In controlled junction tests, raising the oxidation pressure, raising the oxidation temperature, or lowering the oxygen flow rate used to reach the set static oxidation pressure each increased the wafer median BDV and the wafer median RA product" (Sec. IV)

**Internal evidence.** No figure, table, values or number of wafers is given.

**Literature.** Ref. [36] [C-004] images barrier thickness for varied oxidation pressure and time; it does not test temperature or flow and, in the parts read, reports no BDV.

**Alternatives.** Not assessable without data.

**Standard practice.** The data would normally be shown (P-1, P-10).

**Strongest reading.** The trends are plausible, and are reported without evidence.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. IV
- **Would settle it:** A table or plot of median BDV and RA against each oxidation parameter.
- **Summary:** The controlled tests are described in one sentence with no data.

### C-06: BDV–RA correlation as established

**Claim (verbatim).** "The positive correlation between the JJ BDV and the RA product is well-established [36, 37]" (Sec. IV)

**Internal evidence.** The paper's own data for the correlation are not shown.

**Literature.** The arXiv versions of [36] [C-004] and [37] [C-005] are electron-microscopy studies of barrier thickness and chemistry; a text search finds no mention of breakdown in either. The retrieved part of the published [36] does not mention it either. The published [37] could not be opened, so the citation verdict for both is Could not access for the published form.

**Alternatives.** The correlation itself may well be true and reported elsewhere.

**Standard practice.** A source that measured the correlation is needed.

**Strongest reading.** The two references support that oxidation conditions affect barrier structure.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-004; C-005; paper: Sec. IV
- **Would settle it:** Cite a source that measures breakdown voltage against RA product, or show the correlation from the authors' own test data.
- **Summary:** Neither cited work, in the versions read, reports a breakdown-voltage measurement.

### C-07: Adaptive voltage control demonstration

**Claim (verbatim).** "It demonstrates effective process control by adaptively selecting annealing voltages based on the measured BDV of incoming JJ devices, achieving the ABAA yield performance target of ≤ 2 × 10−5 /pulse while maintaining predictable process throughput" (Appendix B, Fig. S2(b))

**Internal evidence.** All 23 measured points lie at or below about 1.8 × 10⁻⁵. The adaptive voltage (0.81–0.84 V) is below the fixed comparison (0.86 V) on every wafer, and the comparison is extrapolated, not measured. Reading the 0.82 V fit of Fig. 3(a) at the lowest wafer BDV (about 1.093 V) gives about 1.5 × 10⁻⁵ (uncertain by about ×1.3), so a fixed 0.82 V would probably also meet the target (reviewer's estimate). Measured tuning time ranges from about 1.3 to 2.9 h.

**Literature.** None.

**Alternatives.** The yield gain may come mainly from lowering the voltage, not from adapting it.

**Standard practice.** A control that separates the two is needed for the word adaptively (P-6).

**Strongest reading.** BDV-guided voltages between 0.81 and 0.84 V kept 23 wafers within the short-rate target.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S2(b); Fig. 3(a)
- **Would settle it:** Compare against a fixed 0.82 V (projected from Fig. 3(a)) as well as 0.86 V, in both short rate and tuning time.
- **Summary:** The target is met, but no fixed lower voltage is compared and tuning time varies about twofold.

## Group C summary

- Verdicts: 3 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
