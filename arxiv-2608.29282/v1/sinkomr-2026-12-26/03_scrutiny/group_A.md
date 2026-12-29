# Phase 3: Group A: Temperature dependence: observations

### A-01: Non-monotonic f0(T) in seven devices

**Claim (verbatim).** "all devices show an initial increase in resonance frequency at low temperatures, followed by a maximum between 100 mK and 200 mK, after which the frequency decreases with increasing temperature" (Sec. II, p.3, Fig. 2a)

**Internal evidence.** Fig. 2a shows all seven devices rising from the base temperature. Read at 300 dpi, maxima are 18–51 kHz at about 100–195 mK (reading ±3 kHz, ±10 mK), consistent with the text. No error bars are drawn, but the curves are smooth and the excursions far exceed the point-to-point scatter.

**Literature.** Positive low-temperature or low-power shifts of this kind are stated to have been reported before [C-003].

**Alternatives.** A TLS bath gives the opposite sign below about 0.44 hf0/k (B-01). Slow thermal drift is not excluded by a stated up/down sweep, but seven devices in three cooldowns with a turn-around that tracks film resistivity argue against it.

**Standard practice.** No up and down temperature sweeps and no uncertainties are reported (P-2); neither changes the sign.

**Strongest reading.** The claim as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a
- **Summary:** All seven curves rise, peak near 100–195 mK and fall.

### A-02: Loss nearly flat below 250 mK

**Claim (verbatim).** "The internal loss rate, characterized by the inverse internal quality factor, 1/Qi , seems to remain approximately constant in the same temperature range, until the thermal excitation of quasiparticles starts to dominate at temperatures above 250 mK." (Sec. II, p.3, Fig. 2b)

**Internal evidence.** Fig. 2b and Fig. 5b show 1/Qi flat on a log axis below 250 mK. On the 7.53 GHz device it falls from about 4.9×10⁻⁷ to 3.4×10⁻⁷ near 200 mK, about 30 %; the FN23 devices rise slightly. The caption's stronger 'independent of temperature' is slightly too strong, but the hedged sentence is right.

**Literature.** Saturable loss that decreases with temperature is the usual TLS signature [C-014].

**Alternatives.** Fit error in Qi near over- or critical coupling could add scatter but not hide a change comparable with the model curves (a factor of 100).

**Standard practice.** Uncertainties on Qi are not given (P-2).

**Strongest reading.** The claim as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2b, Fig. 5b
- **Summary:** 1/Qi changes by tens of percent only below 250 mK.

### A-03: Tmax anticorrelates with ρn

**Check.** Fig. 2c gives seven monotonic points, (98 mK, 3831 µΩcm) to (195 mK, 819 µΩcm), matching Table I. Film resistivity is confounded with wafer, substrate, cooldown and strip size, which matters for attributing a cause but not for the correlation as stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2c, Table I
- **Summary:** Monotonic across the seven devices.

### A-04: Comparison of Tmax with Tc

**Claim (verbatim).** "This behavior of Tmax parallels that of grAl films Tc , which decreases by ∼ 10% in the same range of resistivity [54, 55]." (Fig. 2c caption, p.3)

**Internal evidence.** Tmax changes by a factor of two (about 98 to 195 mK). No Tc is measured for these films.

**Literature.** [54] lists Tc of about 2.08, 2.03, 1.99 and 1.91 K at 900, 1600, 2000 and 3000 µΩcm, about 10 % [C-008]; [55] confirms the dome shape [C-009].

**Alternatives.** Grain size, strip geometry or substrate could set Tmax.

**Standard practice.** A parallel of sign is not a scaling.

**Strongest reading.** Both Tmax and Tc fall with increasing ρn above the dome maximum; the sizes differ by an order of magnitude (100 % against 10 %).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2c; C-008
- **Would settle it:** Measure Tc on the same wafers and state a model linking Tmax to Tc.
- **Summary:** Same direction, but a factor of two against about 10 %.

### A-05: High-temperature Mattis-Bardeen behaviour

**Check.** Fig. 5 shows the MB fit (Δ/h = 88 GHz) following both quantities above about 340 mK on the 7.53 GHz device; this gap agrees with the optical value near 4.3 K for films of similar resistivity [C-008]. Other devices show the same steep downturn and loss rise in Fig. 2; the two FN23 devices end at 300 mK.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5; C-008
- **Summary:** Qualitative MB behaviour is visible.

### A-06: 3 kHz loss against 50 kHz shift

**Check.** 7.53 GHz × 4.5×10⁻⁷ = 3.4 kHz, and the peak shift read from Fig. 2a is 51±3 kHz. Only the 7.53 GHz device reaches 50 kHz; for the FN23 devices f0/Qi is about 17 kHz against a 37–45 kHz shift, so the disparity is smaller there.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a, Fig. 2b
- **Summary:** Recomputed numbers agree for the device quoted.

### A-07: Visibility owed to low loss

**Check.** Single-photon Qi is 1.45–2.5×10⁶ for five devices, in line with the group's own low-loss report [C-001], but 0.35×10⁶ for the two FN23 devices, which still show the anomaly clearly. 'Exceptionally low' therefore describes most, not all, devices; the resolving argument holds for those.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table I; C-001
- **Would settle it:** State the loss range and compare with published grAl values.
- **Summary:** True of five devices; two have Qi = 0.35×10⁶.

## Group A summary

- Verdicts: 5 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01, A-02
- Registry changes made in this phase: none
