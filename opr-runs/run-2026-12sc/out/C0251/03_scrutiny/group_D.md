# Group D: readout and sensitivity

### D-01: order of 100 pm/√Hz near 167 Hz

**Claim (verbatim).** In the registry (Abstract).

**Internal evidence.** Fig. 4(a): the floor around 150–180 Hz is about 1×10^-10 m/√Hz with the cryocooler off and 2–4×10^-10 with it on (read from the plot, factor 1.5). Both are of order 100 pm/√Hz. The better value needs the cryocooler off. The calibration is one sentence, "from the interferometer response and optical wavelength" (P-5, P-21); the absolute scale cannot be re-derived from the paper.

**Literature.** The earlier sphere setup, also phase locked with acousto-optic modulators, found the lock suppressed the signal by about 8 and calibrated it with a piezo mirror and a magnetic drive [C-001]. The present paper does not say whether the same correction applies here. The same work reached about 1 nm/√Hz on a rough sphere, so a tenfold gain on a smooth mirror is plausible.

**Alternatives.** An uncorrected lock suppression would make the true floor higher; nothing in the text excludes it, and nothing indicates it.

**Standard practice.** Known-amplitude calibration tone with uncertainty.

**Strongest reading.** As written, to order of magnitude, assuming the calibration was done as in the earlier work.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(a), p. 14; C-001
- **Summary:** The spectrum shows a floor of order 100 pm/√Hz; the calibration is described only in outline.

### D-02: 16 pm/√Hz at 1 kHz

**Check.** The dashed line lies within a raw, broad noise band spanning more than a decade around 1 kHz (Fig. 4a); how 16 pm/√Hz was estimated, the record length and the averaging are not stated (P-8, P-10), and the calibration is not described enough to check the scale (P-21).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(a), p. 14; C-001
- **Would settle it:** the averaged spectrum with estimator stated and a calibration tone.
- **Summary:** A floor of tens of pm/√Hz is visible; the quoted value has no stated estimator or calibration check.

### D-03: shot-noise limit 2.5 pm/√Hz

**Claim (verbatim).** In the registry (p. 9).

**Internal evidence.** About 10 pW reaches the detector: n = 10^-11 W / 3.12×10^-19 J = 3.2×10^7 photons/s.

**Literature.** The formula of ref. [15], sqrt(2λ²/(64π² n)) [C-001], reproduces its own 11 pm/√Hz at 10^7 /s. With n = 3.2×10^7: λ/(8π) = 2.53×10^-8 m; divided by sqrt(n) = 5.7×10^3 gives 4.5×10^-12; times √2 gives 6.3 pm/√Hz. A limit of 2.5 pm/√Hz needs 2×10^8 /s, about 64 pW.

**Alternatives.** 10 pW may not be the whole detected power (both ports, or a different run); the paper gives no other number. A two-sided convention gives 4.5 pm/√Hz, still not 2.5.

**Standard practice.** State the formula, efficiency and power (P-22).

**Strongest reading.** The shot-noise limit is several pm/√Hz and the measured floor is above it.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 9 (10 pW); C-001
- **Would settle it:** the detected photon rate and formula behind 2.5 pm/√Hz.
- **Summary:** 10 pW detected gives about 6 pm/√Hz, not 2.5.

### D-04: excess noise from the interferometer and laser frequency noise

**Check.** No noise budget, laser-off or fixed-mirror spectrum, or frequency-noise measurement is shown (P-6, P-7).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 9
- **Would settle it:** a spectrum on a static mirror at the same power, with the arm-length imbalance stated.
- **Summary:** The noise sources are named, not measured.

### D-05: cryocooler off reduces low-frequency noise

**Check.** Fig. 4(a) shows the blue trace below the red over roughly 50–300 Hz. A single comparison, with a clear difference.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4(a)
- **Summary:** The on/off comparison shows the reduction.

## Group D summary

- Verdicts: 2 Supported, 1 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01
- Registry changes made in this phase: none
