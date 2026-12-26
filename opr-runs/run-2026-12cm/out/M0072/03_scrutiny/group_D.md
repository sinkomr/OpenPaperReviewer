# Phase 3: Group D

### D-01: Resonance splitting

**Check.** Fig. 3a shows a clear doublet. The statement about all devices and the 0.86 GHz median is given without the distribution.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Splitting is shown; the median is stated without the data.

### D-02: Intrinsic Q up to 1.31 million

**Claim (verbatim).** "For the best devices, we measured Qi up to 1.31 × 106 [Fig. 3(a)]" (p. 5)

**Internal evidence.** Fig. 3a fits a doublet and gives Qi = 1.31e6. The linewidths visible (about 0.2 GHz at 193 THz, loaded Q near 1e6) are consistent with it. Fig. 3b places the best device near 1.29e6. The fit model and fit uncertainty are not stated.

**Literature.** Qi above 1e6 has been reported in monolithic BaTiO3 [C-006, C-007].

**Alternatives.** A wrong coupling-regime choice changes Qi; with a dip to 0.6 the two choices differ, and the undercoupled assignment at 1 µm gap is the natural one.

**Standard practice.** Fit model, uncertainty and number of resonances (P-11, P-15).

**Strongest reading.** The best resonances have Qi near 1.3e6.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a, 3b
- **Summary:** The shown resonance and linewidth support the value.

### D-03: Comparable to the best reported

**Claim (verbatim).** "comparable to the best values reported for thin-film BaTiO3 resonators to date" (p. 5)

**Internal evidence.** Compares D-02 with refs. 10, 23 and 33.

**Literature.** Kim et al. report Qi = 1.35e6 [C-006]; Berman et al. report over 1 million [C-007]. The number in ref. 33 could not be read [C-011].

**Alternatives.** Best single resonances are being compared; the median here (0.76e6) is lower.

**Standard practice.** Same statistic on both sides (P-10).

**Strongest reading.** The best resonance matches the best published ones.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-006; C-007
- **Summary:** Within a few per cent of the best value opened.

### D-04: Median Qi and gap dependence

**Check.** Fig. 3b: median near 0.76e6 to 0.78e6 by my reading. Qi at 0.5 µm is about 0.55e6 and at 1.0 µm about 1.06e6, but devices at one gap span 0.22e6 to 0.95e6 (0.7 µm), with two to four devices per gap. No functional form is fitted; coupling does not scale as 1/gap (it falls roughly exponentially). The criterion for under- and overcoupled is not stated.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3b
- **Would settle it:** Gap sweep with several devices per gap and a fit of coupling and intrinsic rates.
- **Summary:** The median holds; the gap trend is weak within large device-to-device scatter.

### D-05: Propagation loss bound

**Claim (verbatim).** "We find a propagation loss of < 0.35 dB cm−1 in etched waveguides" (Abstract; p. 5)

**Internal evidence.** The bound is α from Qi > 1e6 for the 1 µm-gap rings (three points in Fig. 3b: about 1.06, 1.06, 1.29e6). With α = 2πn_g/(Qi λ) × 4.343, λ = 1.55 µm and Qi = 1e6, α < 0.35 dB/cm requires n_g < 1.99. The paper gives no n_g and no free spectral range. An effective-index estimate for a 200 nm film, 90 nm slab, 1.5 µm rib on SiO2 with air above, n_BTO = 2.20 to 2.35, gives n_g = 2.0 to 2.3 and α = 0.35 to 0.40 dB/cm at Qi = 1e6. This is the reviewer's approximate calculation. At the median Qi of 0.76e6 the same n_g gives 0.46 to 0.53 dB/cm. At the three rings' own Qi (1.06, 1.06 and 1.29e6) it gives 0.27 to 0.38 dB/cm, so the excess over 0.35 is at most about 0.03 dB/cm there. The body (p. 5) states that only the 1 µm-gap rings are used; the Abstract does not.

**Literature.** The same relation is stated by Kim et al., who report 0.32 dB/cm at Qi = 1.35e6 [C-006]; Berman et al. obtain 0.45 ± 0.08 dB/cm from racetracks [C-007].

**Alternatives.** Intrinsic ring loss includes bending and coupler loss, so it bounds straight-waveguide loss from above; this favours the claim, but the size of that margin was not measured.

**Standard practice.** State n_g or the free spectral range, and separate straight and bend loss (P-9, P-17).

**Strongest reading.** Ring loss in the three best-gap devices is roughly 0.3 to 0.4 dB/cm; the typical device is near 0.5 dB/cm.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 5; Fig. 3b
- **Would settle it:** The measured free spectral range (giving n_g) and the loss for all 18 devices.
- **Summary:** The bound needs an unstated group index below about 2 and uses only the best-gap rings.

## Group D summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02
- Registry changes made in this phase: none
