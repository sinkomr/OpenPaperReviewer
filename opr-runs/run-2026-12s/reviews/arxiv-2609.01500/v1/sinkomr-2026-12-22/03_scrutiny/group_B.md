# Group B: Storage structure and benchmark

### B-01: SQLite speed

**Check.** Stated values at 1e7 points (0.216 to 0.678 s query) and the radar plots of Fig. 2 show SQLite best on these three in all panels. Single laptop, repeats not stated (P-19); not fastest for ingestion or bulk load.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2; S6.3
- **Summary:** Holds for the tested setup.

### B-02: Footprint reduction

**Check.** Reductions recompute: 63.1%, 76.4% (JSON Lines), 61.9% (SQLite) (P-4).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: S6.3
- **Summary:** Recomputes.

### B-03: Query speed-up

**Check.** Ratios from the listed latencies: 3.08, 3.51, 21.7, 3.14, agreeing within rounding. At 1e6 points S6.3 reports the reverse for SQLite (0.016 s single, 0.231 s multi), so this holds at 1e7 (P-19).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: S6.3
- **Summary:** Recomputes at the largest size.

### B-04: Deployed size

**Check.** 11.39 + 2.46 = 13.85. The detail table at 9.24 GiB is 59 bytes per row, plausible for 8 columns.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 5
- **Summary:** Sums are consistent; file not seen.

### B-05: Size if denormalized

**Claim (verbatim).** "A fully denormalized structure that repeated broader metadata alongside each electrical point record would therefore expand the database to several hundred GiB." (p. 5)

**Internal evidence.** No calculation is shown; S6.3 offers "a simple flat-schema heuristic". The paper's own benchmark gives single/multi SQLite = 1543/588 = 2.6, and 1543 MiB / 1e7 = 162 B per row. Applied to 169 million rows: about 26 GiB; 2.6 x 13.85 = 36 GiB.

**Literature.** Not needed.

**Alternatives.** The real schema (336 columns) is wider than the synthetic one; repeating many hundreds of bytes per row could reach 100 GiB or more. The paper does not say which columns it assumes.

**Standard practice.** Show the bytes-per-row estimate (P-4).

**Strongest reading.** A flat table would be several times larger.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: S6.3; p. 5
- **Would settle it:** A row-size estimate with the repeated columns listed, or a measured flat export of a sample.
- **Summary:** No calculation shown; own benchmark suggests tens of GiB.

### B-06: Necessity of normalization

**Claim (verbatim).** "This confirms that the normalized hierarchy is not only a design preference, but a practical requirement for storing and reusing large memristor characterization datasets." (p. 5)

**Internal evidence.** The benchmark shows large savings and faster modification.

**Literature.** Normalization benefits are textbook.

**Alternatives.** Columnar or compressed formats were not tested, so "requirement" is stronger than the comparison.

**Standard practice.** Compare the realistic alternatives.

**Strongest reading.** Normalization is strongly advantageous among the four formats tested.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: S6
- **Would settle it:** A comparison with a compressed columnar flat table.
- **Summary:** Advantage shown; necessity not.

## Group B summary

- Verdicts: 4 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none