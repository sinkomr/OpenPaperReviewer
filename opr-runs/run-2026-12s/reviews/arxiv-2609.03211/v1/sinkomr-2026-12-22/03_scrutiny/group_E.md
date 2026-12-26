# Group E

### E-01: heating rate alone changes PLQY

**Claim (verbatim).** "in MAPbI3, where the heating rate alone changes the photoluminescence quantum efficiency across its phase transition" (Abstract; Conclusions)

**Internal evidence.** Fig. 4g shows integrated PL intensity for two heating runs. PLQY is not measured. The curves differ by about 5 % already at 320 K (0.897 against 0.852), far below the transition, so something other than the transition differs between runs. Around the transition the fast run steps by about 0.025 and the slow run by about 0.046 (plus a smaller drop near 328 K). One run per rate is shown; no crystal, spot or repeat information.

**Literature.** Earlier work measured external PLQE versus temperature [C-002]; none is measured here.

**Alternatives.** Run-to-run differences: Methods say crystals were cleaved immediately before each measurement, so the two runs were very likely on different surfaces (also spot, focus, alignment); cumulative thermal exposure or drift (the slow run takes 20 times longer, 140 min against 7 min for 320–334 K; Methods report no laser-induced change at the 1 kHz rate used, so laser damage is less likely); degradation above 320 K.

The authors' reply from Methods (stable signal, no laser damage, field-integrated, automatic focus) removes some causes of drift within a run, not differences between two runs.

**Standard practice.** Repeat runs, alternate the order, show reversibility and measure PLQY or demonstrate proportionality (P-3, P-13, P-18).

**Strongest reading.** In one run per rate, total PL differed between the runs, with a larger step near 330 K in the slower one.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 4g, Methods
- **Would settle it:** Several alternating-order runs on the same spot with absolute PLQY.
- **Summary:** One run per rate with an offset away from the transition cannot isolate heating rate; PLQY was not measured.

### E-02: ~1 K rate-dependent PL shift

**Check.** The jumps in Fig. 4g,i are at about 330.0–330.1 K (0.1 K/min) and 330.6 K (2 K/min): 0.5 ± 0.1 K. A sensor-to-crystal lag would also produce this.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4g,i
- **Summary:** The figures show about 0.5 K, half the stated value.

### E-03: deeper PL dip for slow heating

**Check.** The step is larger in the single slow run (about 0.046 against 0.025, ±0.005). It is a step, not a dip that recovers, and there are no replicates or uncertainties.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4g
- **Summary:** Seen in one run per rate only.

### E-04: Voc highly sensitive to ramp rates

**Claim (verbatim).** "these results imply that the Voc of perovskite solar cells will be highly sensitive to heating and cooling rates" (p. 12)

**Internal evidence.** For Voc, ΔVoc = (kT/q) ln(PLQY2/PLQY1). At 330 K kT/q = 28.4 mV. The largest ratio between the two curves in Fig. 4g is about 1.12, giving about 3 mV; the step difference at the transition (factors ≈1.07 and ≈1.035) is about 1 mV. This assumes PL intensity is proportional to PLQY, as the authors do.

**Alternatives.** Single-crystal surface PL at 1 kHz pulsed excitation is not a device operating condition.

**Standard practice.** Device measurements (P-7).

**Strongest reading.** Even taking the data at face value, the implied Voc change is a few millivolts.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4g (computed with the radiative-limit relation)
- **Would settle it:** Voc of devices after controlled ramps.
- **Summary:** The paper's own PL ratio implies only about 1–3 mV.

### E-05: thermal history as design variable

**Claim (verbatim).** "thermal history may shape the local structure, and hence the optoelectronic response, during fabrication and throughout operation ... establishes thermal history, alongside composition, as a design variable" (Abstract)

**Internal evidence.** The support is D-01 and E-01. The wording 'may' hedges operation effects, but 'establishes' is not hedged. No device, film or cycling experiment is reported.

**Alternatives.** Films have different strain, grain size and transition behaviour from millimetre crystals.

**Standard practice.** Show a controlled and reversible property change in the relevant material form (P-7, P-8).

**Strongest reading.** Cooling history, at least extreme quenching, can change low-temperature structure in some FA crystals; an optoelectronic design lever is a hypothesis.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; C-003
- **Would settle it:** Reproducible rate-controlled property changes in films or devices.
- **Summary:** History can change structure (quench); an optoelectronic design lever is not shown.

### E-06: devices see the same transitions and rates

**Check.** The structural effects shown involve quenching at 200–500 K/s or ramps down to 0.02 K/min, and PL was measured on heating a crystal. Module ramps of 1.66–3.33 K/min are compared, but device films were not studied and the rate effect shown for MAPbI3 structure used 0.02 K/min.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4, p. 13
- **Summary:** The effect has not been shown in devices or at both relevant rates.

### E-07: rate range 0.02–3 K/min

**Check.** The paper also uses 0.01 K/min (DSC, Fig. 4h) and a quench of about 200–500 K/s (Fig. 4a, Methods).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4a, 4h, Methods
- **Summary:** The experiments span far beyond the stated range.

### E-08: space cycling −180 to 120 °C, 6,500 cycles

**Check.** The main text of [49], read in full, describes a protocol of −80 to +80 °C and about 6,000 cycles per year in orbit; neither −180 °C, 120 °C nor 6,500 cycles appears in it [C-006]. Its supplementary tables were not read. The numbers may be right from another source, so they are not shown rather than contradicted.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-006
- **Summary:** The cited source does not give these numbers in its main text.

## Group E summary

- Verdicts: 0 Supported, 2 Partially Supported, 3 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01
- Registry changes made in this phase: none
