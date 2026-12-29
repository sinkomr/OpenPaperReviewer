# Group B

### B-01: Arrhenius behaviour

**Check.** Fig. 2D: both rates follow the fitted curves over about 1.96–2.45 K; the slow rate spans about a factor 50.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Data follow the fitted law.

### B-02: barrier heights

**Check.** My reading of the end points of Fig. 2D gives V/kB ≈ 38 K (slow) and 28 K (fast), each ±2 K from reading error, consistent with 40 and 30 K. No fit uncertainty is quoted.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputed values agree within reading error.

### B-03: millikelvin sensor

**Claim (verbatim).** "realize a molecular temperature sensor with millikelvin sensitivity at liquid-helium temperatures." (Abstract; p. 2)

**Internal evidence.** Fig. 2F gives σ_T following 7 mK/√Hz down to a floor near 0.6 mK; Fig. 2E resolves a 45 mK step. The sensitivity (1/r)dr/dT = V/(kB T²) = 40/(2.1)² = 9 per K = 0.9 %/mK agrees with the quoted 0.8 %/mK.

**Literature.** Comparable or better cryogenic sensitivity exists with other sensor types [C-004]; the claim does not say otherwise.

**Alternatives.** Cryostat drift limits absolute readings, which the paper states. The T_TLS against T_cryo inset is the fit itself and is not an independent check of accuracy.

**Standard practice.** Uncertainty against integration time is shown (P-2). Long-term reproducibility of the calibration across cool-downs is not.

**Strongest reading.** A TLS-coupled molecule resolves temperature changes at the mK level near 2 K, with equilibrium heating.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Noise analysis supports mK resolution for changes near 2 K.

### B-04: order of magnitude better than single-emitter thermometers

**Claim (verbatim).** "We reach mK temperature resolution for integration times of seconds. This surpasses previously reported values for single-emitter-based nanothermometry by more than an order of magnitude (3, 4)." (p. 2)

**Internal evidence.** Paper value: 7 mK/√Hz near 2 K (Fig. 2F).

**Literature.** Reference 3 reports 4 K/√Hz at 5 K [C-001], so the margin over it is more than 500. Reference 4 (read as preprint) reports resolutions of 0.01–0.1 K over 5–10 K and speaks in its abstract of resolutions 'on the order of mK' [C-002]; no integration time was found for these, so a like-for-like factor cannot be formed.

**Alternatives.** The comparison is across different temperatures: this sensor works below 2.5 K, references 3 and 4 above 3 K.

**Standard practice.** A comparison states each value, temperature and integration time (P-11). The paper gives only its own.

**Strongest reading.** The sensor is far more sensitive than reference 3; an order-of-magnitude advantage over reference 4 is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001; C-002
- **Would settle it:** A table of noise in mK/√Hz and operating temperature for each compared sensor.
- **Summary:** Holds against ref. 3; margin over ref. 4 not established.

### B-05: prior techniques limited

**Claim (verbatim).** "these have been limited in their sensitivity, spatial resolution and ease of access." (p. 1)

**Internal evidence.** Asserted, naming scanning thermal microscopy, SQUID-on-tip, EELS and emitter sensing together.

**Literature.** The SQUID-on-tip work the paper cites reports below 1 µK/√Hz at 4.2 K with a sub-50 nm sensor [C-004], about 7000 times lower noise than 7 mK/√Hz and finer in space.

**Alternatives.** The sentence may mean the three limits jointly, with ease of access the SQUID's weak point.

**Standard practice.** Prior work should be described by its reported figures (P-11).

**Strongest reading.** Some listed techniques need complex instruments; SQUID-on-tip is not limited in sensitivity or resolution compared with this work.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-004
- **Would settle it:** Rewording with the reported figures of each technique.
- **Summary:** SQUID-on-tip is far more sensitive than this sensor.

### B-06: 45 mK modulation

**Check.** Fig. 2E shows steps between about 2015 and 2062 mK with the chopping period of 100 s.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Visible in Fig. 2E.

### B-07: noise of 7 mK/√Hz

**Check.** Fig. 2F data follow sqrt(a²/t+σ0²) with a = 7; at 1 s the point is near 7 mK. No uncertainty on a is given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Figure and text agree.

### B-08: 1.4 mK with 5 ms resolution

**Claim (verbatim).** "a small change of ΔT = 1.4 mK could clearly be resolved with a high temporal resolution of 5 ms." (p. 3; Fig. 2G)

**Internal evidence.** Fig. 2G shows a square wave of ±0.72 mK with scatter of about 0.3 mK, matching 1.4 mK. The caption says each point was integrated for about 1000 s.

**Literature.** Not applicable.

**Alternatives.** The 5 ms is the bin of a periodically repeated, phase-folded signal. 7 mK/√Hz at 5 ms of single-shot data would give about 100 mK.

**Standard practice.** State that this is a synchronous average (P-5).

**Strongest reading.** A periodic 1.4 mK modulation is recovered in 5 ms phase bins after about 1000 s per bin.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2F, 2G
- **Would settle it:** Stating the total averaging time beside the 5 ms figure.
- **Summary:** 5 ms applies only to a repeated signal averaged for long times.

### B-09: sub-mK precision

**Check.** Fig. 2F reaches about 0.6 mK and Fig. 2G a scatter of about 0.3 mK at about 1000 s. This is precision on changes, not accuracy.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Shown for long integration.

### B-10: power absorbed by a TLS

**Claim (verbatim).** "The typical power absorbed by the TLS can be estimated as PTLS ≈ V × r, which amounts to about 10 aW at 2 K." (p. 2)

**Internal evidence.** V×r with V/kB = 40 K and r = 16–25 per ms gives 9–14 aW for the slow TLS, matching 'about 10 aW'. The fast TLS (30 K, about 500 per ms) gives about 200 aW; 'the TLS' is the slow one.

**Literature.** Thermal activation is a two-way exchange with the bath (standard statistical physics).

**Alternatives.** In equilibrium the energy taken on activation returns to the lattice on relaxation; net absorbed power is zero.

**Standard practice.** Name the quantity for what it is (P-7).

**Strongest reading.** V×r is the order of the energy per unit time cycled through the slow TLS.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 2
- **Would settle it:** Rewording as energy exchanged per unit time.
- **Summary:** It is energy turnover, not net absorption.

## Group B summary

- Verdicts: 6 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-02, B-03
- Registry changes made in this phase: B-04 set to not headline (not in abstract or conclusions)
