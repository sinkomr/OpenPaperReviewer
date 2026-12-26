# Phase 3: Group C, Low-power observation and temperature

### C-01: Monotonic change well outside the SEM

**Claim (verbatim).** "sweeping the incident microwave power from −4.5 to −2 dBm reveals a robust, monotonic change in the measured lock-in signal magnitude, establishing a clear trend well outside the standard error of the mean (SEM) of the data (Fig. 2A)." (Observation, p. 4)

**Internal evidence.** The six points do fall monotonically, 0.976 to 0.783 nV. The weighted slope is −0.070 ± 0.032 nV/dB (2.2 standard errors); the end-to-end change 0.19 nV has a combined SEM of 0.10 nV. Over the whole sweep the series has mean 0.885 nV and chi2 = 48.6 for 29 degrees of freedom (p ≈ 0.01), 36.1 for 28 without the +3 dBm point (p ≈ 0.14).

**Literature.** No outside source is needed.

**Authors' reply.** Six strictly decreasing points starting at the first power of the sweep would be rare for independent noise (1 in 720). That weighs against white noise alone, not against drift at the start of a sweep, and the size of the change is still about 2 standard errors.

**Alternatives.** Drift over the sweep (each point takes 300 s; order of powers not stated); chance, given 30 powers in which any short run can be chosen.

**Standard practice.** Repeated, randomized sweeps (P-7).

**Strongest reading.** Six consecutive points decrease, at about 2 standard errors.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2A
- **Would settle it:** Several independent sweeps in random power order, extending below −4.5 dBm.
- **Summary:** The six points fall monotonically, but only at about 2σ, not well outside the SEM.

### C-02: Strict scaling with Eq. (1)

**Claim (verbatim).** "This signal scales in strict accordance with the steady-state magnetization predicted by equation (1)." (Observation, p. 4)

**Internal evidence.** Eq. (1) predicts a magnetization proportional to power. The measured magnitude decreases from −4.5 to −2 dBm; only the difference from the first point increases. That difference fits k × (P − P(−4.5 dBm)) with free k (chi2 = 2.3 for 4 degrees of freedom), but with k about 4 times the plotted simulation's slope. From −1 to +10 dBm the raw signal shows no scaling at all.

**Literature.** Eq. (1) is the Pitaevskii form also used in [15] [C-001].

**Alternatives.** A fixed background in antiphase with a growing Hall term would make the magnitude fall; the lock-in phase and X, Y values that would show this are not given.

**Standard practice.** Plot the signed in-phase voltage against linear power with a fitted line (P-2).

**Strongest reading.** Between −4.5 and −2 dBm the change in magnitude is compatible with a linear-in-power term of free size and sign.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 2A, 2B; paper: Eq. (1)
- **Would settle it:** X and Y lock-in data versus power over a decade below the claimed threshold.
- **Summary:** The measured magnitude falls with power; a rising Hall voltage appears only after an unexplained sign-changing subtraction.

### C-03: Excellent agreement with simulation

**Claim (verbatim).** "While the experimental and simulated trends exhibit excellent qualitative agreement (Fig. 2B), the measured Hall voltage exceeds bare two-fluid calculations by a factor of 29.2." (Observation, p. 4)

**Internal evidence.** The data are set to zero at −4.5 dBm; the simulation is not and reads about 0.073 nV there. Referenced in the same way, the plotted simulation rises only 0.057 nV by −2 dBm, against 0.193 nV measured. The baseline uncertainty (0.084 nV) is common to all points; counting it that way, chi2 over −4 to −1.5 dBm (six points) is 2.1 for the curve as plotted and 3.5 for the referenced curve, so neither is excluded.

**Literature.** No outside source is needed.

**Alternatives.** The visual closeness comes from a fitted amplitude (β) applied to an unreferenced curve.

**Standard practice.** Data and model must be processed identically (P-4).

**Strongest reading.** Both the referenced data and the model increase with power between −4.5 and −2 dBm.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2B and caption
- **Would settle it:** Re-plot with the simulation referenced to −4.5 dBm and refit β.
- **Summary:** Both rise within large errors, but the data are baseline-subtracted and the simulation is not, so the plot is not a like-for-like test.

### C-04: Low-power points are separated from the baseline

**Claim (verbatim).** "the baseline-referenced signals from −3.5 dBm to −2 dBm possess lower standard error of the mean (SEM) boundaries that remain clearly separated from the upper statistical bound of the −4.5 dBm baseline." (Observation, p. 4)

**Internal evidence.** Lower bounds are 0.088, 0.100, 0.113 and 0.134 nV against an upper baseline bound of 0.084 nV: at −3.5 dBm the gap is 0.004 nV. With the baseline SEM propagated into the difference, the four points are 1.4, 1.5, 1.7 and 1.9 standard errors from zero.

**Literature.** No outside source is needed.

**Alternatives.** Chance and drift.

**Standard practice.** Non-overlap of one-SEM bars is not a significance test (P-7).

**Strongest reading.** The one-SEM intervals do not overlap, by small margins.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2A, 2B
- **Would settle it:** A stated test on the difference with propagated errors.
- **Summary:** The intervals barely miss each other; no single point exceeds 2σ on the difference.

### C-05: The low-power signal is a genuine field-induced effect

**Claim (verbatim).** "This distinct separation confirms that the low-power signal represents a genuine field-induced transport phenomenon rather than stochastic noise." (Observation, p. 4)

**Internal evidence.** The largest propagated significance is 1.9 standard errors, among 18 plotted powers. The same subtraction applied to the 110 K and linear-control series gives excursions up to 0.15 and 0.14 nV in magnitude. Even a non-noise change would not by itself be field induced.

**Literature.** No outside source is needed.

**Alternatives.** Noise, drift, pickup that depends on power, unbalanced ports.

**Standard practice.** Replication, field-odd and bias-odd tests (P-5, P-8).

**Strongest reading.** There is a suggestive change below −2 dBm of unknown origin.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 2A, 2B
- **Would settle it:** Repeat sweeps and a bias-reversal test showing the excursion changes sign.
- **Summary:** Below 2σ, comparable to excursions in the null series, and no test ties it to a magnetic field.

### C-06: Response only below Tc

**Claim (verbatim).** "The optomagnetic response emerges exclusively below Tc , vanishes in the normal state" (Abstract)

**Internal evidence.** There are two temperatures, 80 and 110 K, and Tc is not reported. The clear difference between them is a power-independent level (0.885 versus 0.262 nV). A response that follows Eq. (1) is not identified at either. The 110 K magnitude is not zero.

**Literature.** No outside source is needed.

**Alternatives.** Pickup and contact behaviour change with sample resistance and temperature; this would raise or lower a power-independent offset across Tc.

**Standard practice.** A temperature series through a measured Tc is the usual test (P-3).

**Strongest reading.** The power-independent lock-in level is larger at 80 K than at 110 K.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 2A
- **Would settle it:** The power-dependent part measured at several temperatures through Tc, with R(T).
- **Summary:** Two temperatures, no Tc, and the difference between them does not depend on power.

### C-07: Normal-state extinction matches Eq. (2)

**Claim (verbatim).** "This extinction agrees quantitatively with equation (2), which dictates a 10−7 suppression of the gyration coefficient due to rapid carrier scattering once the dissipationless condensate is destroyed." (Observation, p. 6)

**Internal evidence.** The 110 K series is 0.26 nV with SEM 0.07 nV and no trend. With a claimed 80 K effect of about 0.2 nV, such data cannot distinguish a suppression of 1e-7 from one of a factor of a few.

**Literature.** No outside source is needed.

**Alternatives.** Any mechanism weaker in the normal state gives the same null; so does the absence of any IFE signal.

**Standard practice.** Quote an upper limit.

**Strongest reading.** No power dependence is resolved at 110 K, which is consistent with Eq. (2). The suppression is argued from Eq. (2) itself (p. 2), and the temperature claim (C-06) is judged on Fig. 2A, not on this sentence; replacing "agrees quantitatively" by "is consistent with" changes no conclusion.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2A; paper: Eq. (2)
- **Would settle it:** An upper limit on the 110 K power-dependent voltage.
- **Summary:** A null at 0.07 nV cannot test a seven-order suppression.

### C-08: First observation of the steady-state microwave IFE

**Claim (verbatim).** "We report the first experimental observation of a steady-state, microwave-driven inverse Faraday effect in a high-temperature superconductor." (Abstract)

**Internal evidence.** The observation rests on the low-power excursion of Fig. 2B (below 2σ), the 80 K versus 110 K offset and two later peaks. None is shown to be odd in bias, proportional to circular power, or reproducible.

**Literature.** A search in this run found theory ([15], [16]) but no earlier experiment [C-001, C-002]; priority is not the difficulty.

**Alternatives.** Switching pickup, port imbalance, drift and noise (B-01, B-03, C-05).

**Standard practice.** A first observation normally shows helicity, power, bias and temperature dependences with replication.

**Strongest reading.** A helicity-switched measurement was made on a YBCO film and returned a mostly power-independent voltage.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** C-02, C-05, C-06
- **Basis:** paper: Fig. 2A, 2B
- **Would settle it:** A bias-odd voltage that is linear in circular power, changes sign with helicity and vanishes above a measured Tc, in repeated runs.
- **Summary:** The data do not identify an inverse Faraday signal.

## Group C summary

- Verdicts: 0 Supported, 3 Partially Supported, 5 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03, C-05, C-08
- Registry changes made in this phase: none
