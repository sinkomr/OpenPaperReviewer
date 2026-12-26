# Phase 3: Group B, Installation and readout operations

### B-01: Cold-rated components

**Check.** Operational experience reported without failure counts; it is modest in scope and nothing in the paper conflicts with it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A plain report of operating experience that no conclusion depends on beyond itself.

### B-02: Coax thermal drift

**Claim (verbatim).** "previous work has established that these diurnal temperature changes do not introduce a systematic signal contamination via changes to the physical lengths and dielectric permittivities of the SMuRF systems’ warm coaxial cables" (§4)

**Internal evidence.** No data here; the claim is imported.

**Literature.** Satterthwaite et al. 2026 [C-007] report that the drifts are slow compared with scanning and that their contribution to in-transition noise is within the readout noise budget, for the first LAT deployment.

**Alternatives.** Slow drifts could still matter for large angular scales; the source addresses scan time scales.

**Standard practice.** P-7: state the source's scope.

**Strongest reading.** For the first deployment, warm-coax phase drift adds noise within the readout budget.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-007
- **Would settle it:** Quote the measured drift contribution and budget from the cited study.
- **Summary:** The cited field study says the drift contribution is within the readout noise budget, not that there is none.

### B-03: Minimal intervention

**Claim (verbatim).** "Solving these engagement issues and sourcing components which are robust to the ambient environment are key factors which have enabled us to sustain operation of the readout system with minimal physical intervention." (§4)

**Internal evidence.** §4 describes swapped cables, failed amplifiers that required warming and opening the cryostat, and continuing component replacement. No rate is given.

**Literature.** None needed.

**Alternatives.** Stable operation could reflect short observing baseline or favourable weather.

**Standard practice.** A reliability statement normally carries uptime or failure counts.

**Strongest reading.** The listed fixes were applied and the system was operated in the analysis window.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §4
- **Would settle it:** An uptime and intervention log over the commissioning period, before and after the fixes.
- **Summary:** No uptime, failure or intervention record is given.

### B-04: Tuning once per cooldown

**Check.** Procedure as stated. No drift data are shown, but closed-loop tracking (§5.2) would absorb small shifts, and no result here depends on the statement.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Standard procedure; the tracking loop absorbs small shifts.

### B-05: 20 kHz modulation rate

**Claim (verbatim).** "We target a flux ramp amplitude equivalent to five flux quanta in the SQUIDs as a flux ramp modulation frequency of 20 kHz has been shown empirically to minimize RF phase noise (M. Silva-Feaver 2023)." (§5.2)

**Internal evidence.** 4 kHz × 5 flux quanta = 20 kHz, consistent with Fig. 7. The optimality is not shown here.

**Literature.** The thesis has no DOI and was not opened. Yu et al. [C-008] give a requirement of at least 10 kHz, which 20 kHz meets.

**Alternatives.** Not applicable.

**Standard practice.** Optimization data would normally be shown or published.

**Strongest reading.** 20 kHz meets the published SMuRF requirement; its optimality rests on the thesis.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: §5.2
- **Would settle it:** Access to the thesis, or a plot of phase noise against flux-ramp rate.
- **Summary:** The sole support is a thesis that was not opened.

### B-06: Tracking setup time

**Check.** A procedural description, consistent with the three-stage sequence in §5.2.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Routine procedural statement.

### B-07: UHF instability

**Claim (verbatim).** "Note that we observe instability in the UHF detectors around low bias points due to their fast time constants. However, this does not appreciably affect our measurement of the transition" (§5.3)

**Internal evidence.** Fig. 8b: the 220/280 GHz curves jump at low R/RN and are smooth above roughly 0.2; operation targets 0.5.

**Literature.** Dutcher et al. [C-005] report the same high-saturation-power, fast-detector instability and that it vanishes at low bias power.

**Alternatives.** Oscillation could bias the fitted normal resistance, but RN is taken on the normal branch.

**Standard practice.** Adequate for a setup procedure.

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 8b; C-005
- **Summary:** Fig. 8b shows smooth UHF transitions well above the unstable region.

### B-08: I–V cadence

**Claim (verbatim).** "We find this to be an effective balance between maintaining optimal detector bias points and observing efficiency." (§5.3)

**Internal evidence.** About 10 minutes per I–V set at least every 4 hours is at least 4% of time; no data on the drift it corrects.

**Literature.** None cited.

**Alternatives.** A longer or shorter interval might serve as well.

**Standard practice.** A trade-off claim normally shows both sides.

**Strongest reading.** The cadence has been used in commissioning.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §5.3
- **Would settle it:** Distribution of R_frac drift between successive I–V curves against elapsed time and PWV change.
- **Summary:** No bias drift against time or PWV is shown to support the four-hour cadence.

## Group B summary

- Verdicts: 4 Supported, 1 Partially Supported, 2 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
