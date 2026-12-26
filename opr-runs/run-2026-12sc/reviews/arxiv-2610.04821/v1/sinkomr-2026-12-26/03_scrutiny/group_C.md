# Group C: Energy relaxation

### C-01: Single-trace T1

**Claim (verbatim).** "yielding 𝑇𝑇1 = 24.7 μs" (Sec. 3, p.7, Fig. 4a)

**Internal evidence.** One trace, the largest of the 188 values in Fig. 4b, without an uncertainty. The first two points sit well above the fit. Digitized points: all delays 25.0 µs; from 3 µs 29–30 µs (rms 0.042, as good as two exponentials, so the departure rests on the first two or three points); up to 60 µs 21 µs; up to 40 µs 17 µs; two exponentials about 2–2.5 µs and 31 µs.

**Literature.** A fast initial decay followed by a slower one is reported for flux qubits with fluctuating quasiparticles [C-010].

**Alternatives.** Quasiparticle fluctuations, higher-level population after the π pulse, or readout or drive transients. None is tested.

**Standard practice.** Exponentiality shown, or a model that fits (P-14, P-8).

**Strongest reading.** This trace has a slow decay of order 20–30 µs plus a faster initial component; it is the best of 188 traces. The paper's abstract and conclusion rest on the range over 188 repeats (Sec. 3, p.8, Fig. 4b), not on this trace, and they stand whether it is read as 25 or 30 µs.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a; C-010
- **Would settle it:** Residuals and a two-component fit of this and the other traces, with delays well beyond 80 µs.
- **Summary:** The decay is not a single exponential; the fitted time runs from about 17 to 30 µs with the fit window.

### C-02: Range of T1

**Claim (verbatim).** "The lifetime of the SSFQ reached 13 – 25 μs" (Abstract; Conclusion; Fig. 4b)

**Internal evidence.** The digitized histogram holds 188 counts from about 13.1 to 24.7 µs, median about 16.1 µs. The fit model has the limitation of C-01.

**Literature.** T1 fluctuation of this size is usual [C-011].

**Alternatives.** Fit-model bias could shift individual values; only one trace is shown.

**Standard practice.** Repeats over a day are a strength (P-15). One device.

**Strongest reading.** As written, as a range of fitted values; typical value about 16 µs.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b
- **Summary:** 188 single-exponential fit values lie between about 13 and 25 µs.

### C-03: Against NbN C-shunt qubits

**Claim (verbatim).** "These values are comparable to those reported for the NbN-based C-shunt flux qubits while the maximum 𝑇𝑇1 was higher" (Sec. 3, p.8; Abstract)

**Internal evidence.** Median about 16.1 µs, maximum 24.7 µs.

**Literature.** [10]: mean 16.3 µs, range 8–20 µs [C-001]; [20]: 15.8 µs [C-008].

**Alternatives.** Not applicable to a comparison of times.

**Standard practice.** Note (P-17): [10] is at 6.61 GHz, so its quality factor is about twice that here (6.8e5 against 3.3e5).

**Strongest reading.** As written for times; not for loss or quality factor.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-001; C-008
- **Summary:** 16 µs typical against 16.3 µs [10] and 15.8 µs [20].

### C-04: Against Al flux qubits

**Claim (verbatim).** "the lifetime of our NbN-based SSFQ is comparable to their best values despite the junction size of the SSFQ is more than 10 times larger" (Sec. 3, p.8; Abstract; Conclusion)

**Internal evidence.** Typical 16 µs, best 24.7 µs (with the caveat of C-01).

**Literature.** [11]: reproducible 15–20 µs, longest 32 µs, junction about 0.05 µm2 [C-002]. [12]: 12 µs [C-003].

**Alternatives.** The paper pairs its best value with the highest reported ones (Sec. 3, p.7: 24.7 µs "comparable to the highest values reported"), 24.7 against 32 µs [11] and 12 µs [12]. The typical 16 µs against 32 µs would be a different, weaker comparison.

**Standard practice.** Compare like statistics and state the values compared (P-17); the paper does not quote 32 µs or 12 µs.

**Strongest reading.** As written, best against best and in times, not quality factors.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-002; C-003; paper: Fig. 4
- **Summary:** Best here 24.7 µs against best 32 µs [11] and 12 µs [12]; typical values also match [11].

### C-05: Why T1 matches despite a lossy resonator

**Claim (verbatim).** "This may be attributed to the absence of a shunt capacitor in the SSFQ, which concentrates the electric field around the junction" (Sec. 3, p.8)

**Internal evidence.** No field simulation. 1/Qi alone would give T1 of 0.86 µs at 3.23 GHz, so the lossy regions of the resonator must contribute at least about 18 times less to the qubit.

**Literature.** [10] relates its T1 to capacitor participation [C-001].

**Alternatives.** Different frequency; resonator-specific loss (etched surfaces, unstated drive power); chip-to-chip differences. Each could explain the mismatch.

**Standard practice.** A same-chip control and a participation calculation (P-5, P-6).

**Strongest reading.** A plausible hypothesis; the qubit is less exposed to whatever limits this resonator.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3; C-001
- **Would settle it:** Participation-ratio simulation and SSFQ and C-shunt qubits on one chip.
- **Summary:** Hedged explanation with no participation calculation or control; other differences are not excluded.

### C-06: Log-normal description

**Claim (verbatim).** "with a center value of 15.5 μs and a standard deviation of 0.15 by a log-normal distribution fit" (Sec. 3, p.8, Fig. 4b)

**Internal evidence.** No bin below about 13.1 µs; a log-normal with these parameters puts about 20 of 188 there (19.5 under the plotted curve, which peaks at 15.5 µs). Sample median 16.1 µs, mean 16.6 µs.

**Literature.** T1 distributions can be multimodal or skewed [C-011].

**Alternatives.** Rejection of some fits, or a skewed or two-state distribution. The paper states neither.

**Standard practice.** Say what was excluded and give sample statistics (P-13).

**Strongest reading.** Typical T1 about 16 µs; the log-normal parameters are a rough summary.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b
- **Would settle it:** The T1 time series and the rule for rejecting fits.
- **Summary:** The fitted curve predicts about 20 values below 13 µs where there are none.

## Group C summary

- Verdicts: 3 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-02
- Registry changes made in this phase: C-06 split from C-02
