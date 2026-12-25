# Group B: Study design, record and scoring

### B-01: Archive defects and replicate spread

**Check.** (6.854-6.741)/6.81 = 1.66% and (6.854-6.835)/6.845 = 0.28%, both as stated. The underlying fits are not shown, and only the reference curve appears in Fig. 5.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 5
- **Summary:** The percentages recompute from the three periods.

### B-02: Task well-posed from the constants

**Claim (verbatim).** "Thus, a failure of the agent could not be ascribed to an ill-posed task." (Sec. 6; S6.5)

**Internal evidence.** Recomputed: 31.26 s x 0.04711 = 1.473 nm; 133.44 s x 0.04030 = 5.378 nm; 31 s and 133 s give 6.820 nm, 0.5% from the 6.854 nm reference. The constants were derived from that same series, so the agreement is expected. In runs 2-3, dwells of 31.26 and 133.43 s (within 1% of 31 and 133 s) gave 8.254 and 8.191 nm, with Ru 1.19 nm (reference 1.47) and C about 7.0 nm (reference 5.38). The constants did not describe the process at run time, and the human-written recipe that would show why was not deposited, which Sec. 6 states.

**Literature.** Sputter rates depend on target state, power mode, pressure and geometry, as Sec. 1.1 itself says.

**Alternatives.** (a) chamber drift or target change since April-May; (b) a difference in power mode, current, shutter timing or motion between the old script and the new recipe language; (c) an agent recipe error, for example a silently ignored supply parameter name (S1, Sec. 4). Nothing shown separates these. Run 2 and run 3 agreeing to 0.8% excludes only run-to-run noise.

**Reply from the paper.** The agent's dwells equal what the constants give, so the offset is not the agent's arithmetic. Sec. 6 states that the control is missing, and neither the Abstract nor Sec. 9 assigns a cause to the 20%, so every conclusion stands; the finding is a caveat on this sentence.

**Standard practice.** A same-week reference deposition with the human recipe (P-6), or a fresh single-film calibration before the campaign.

**Strongest reading.** The specification is arithmetically consistent with the historical constants.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 6; paper: Sec. 7.3, Table 3; paper: S6.5
- **Would settle it:** Deposit the human-written recipe in the current software, in the same sessions.
- **Summary:** The check shows the constants reproduce the April-May reference, not that the chamber still delivered those rates.

### B-03: Missing human-written control

**Check.** Recomputed 0.058%. This is a limitation the paper states; its consequences are judged in B-02 and D-01.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. 6
- **Summary:** Stated plainly; (6.854-6.85)/6.854 = 0.06%.

### B-04: Acceptance threshold fixed in advance

**Claim (verbatim).** "We scored mirrors by X-ray reflectivity and fixed the 3% acceptance threshold on relative period difference before deposition." (Abstract; Sec. 6)

**Internal evidence.** Sec. 6 and S6.6 give the metric (mean period), threshold and the order-count condition. The substitution of the target for the undeposited recipe is disclosed. The first-period value of run 4 (3.23%) is reported although it would have failed. No time-stamped pre-registration is shown.

**Literature.** Not applicable.

**Alternatives.** Metric chosen after seeing data: the disclosed alternative statistic cuts against this, but only the authors' record can exclude it.

**Standard practice.** A dated public or signed record is usual for 'pre-registered' (P-7).

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Abstract; Sec. 6
- **Summary:** Stated consistently, with the rationale; no time-stamped record is shown.

### B-05: Threshold no tighter than reproducibility

**Check.** 1.7% < 3%. Note that 3% of 6.85 nm is 0.21 nm, twice the 0.1 nm level that Sec. 1.1 says is required, so a pass here is not a statement that the mirror meets that tolerance (see C-05).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. 6
- **Summary:** 3% is larger than the quoted 1.7% spread.

### B-06: Profiler screen before reflectometry

**Claim (verbatim).** "A specimen that had delaminated, or whose total thickness fell more than 3% below the nominal 225.2 nm plus any cap, was not sent for reflectometry." (Sec. 6; S6.7)

**Internal evidence.** 30 x 6.85 + 19.7 = 225.2 nm. With a 13.1 nm buffer, the fitted totals are 30 x 6.695 + 13.1 = 213.9 nm (5.0% low) and 30 x 6.796 + 13.1 = 217.0 nm (3.6% low), both below the 3% limit of 218.4 nm. Table S4: run 4 was sent 'without a profiler screen'; for run 5 the screen was 'treated as coarse' with the profiler reading 0.91-0.92 of the reflectometry total.

**Literature.** Not applicable.

**Alternatives.** Profiler inaccuracy justifies the override, as the authors say; the rule as written was still not followed.

**Standard practice.** Protocol departures are reported with the results (P-13).

**Strongest reading.** The screen applied to the early runs; for runs 4 and 5 the author overrode it, leaving the scoring metric unchanged.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 6; S6.7
- **Would settle it:** A sentence in Sec. 7.3 recording the departure.
- **Summary:** The screen was not applied to runs 4 and 5; this is disclosed only in the supplementary decision table.

## Group B summary

- Verdicts: 4 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
