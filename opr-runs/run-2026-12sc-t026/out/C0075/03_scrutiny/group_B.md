# Phase 3: group B, Injector and linac

### B-01: Injector emittance

**Claim (verbatim).** "With 75 pC bunches, transverse normalized emittances as low as 0.5 mm-mrad have been measured, consistent with expectations" (p.3)

**Internal evidence.** Value and 'consistent with expectations' are stated on p.3; no phase-space data or uncertainty. Table 1 gives 0.5–0.7 against a design of 0.4 mm-mrad; the simulation was scaled to 0.7 (p.5).

**Literature.** The abstract of [17] reports emittance measurements without values [C-009].

**Alternatives.** 'As low as' selects the best of several measurements; slice and projected values differ.

**Standard practice.** P-3, P-5: no uncertainty or definition; these would be good to have.

**Strongest reading.** The best measured emittance was 0.5 mm-mrad, above the design 0.4.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p.3; Table 1
- **Summary:** A reported best value; typical values up to 0.7 are in Table 1.

### B-02: Cavity performance preserved

**Claim (verbatim).** "RF measurements confirmed that cavity performance was well preserved after transport and installation" (p.3)

**Internal evidence.** Citation only.

**Literature.** [23] (SRF2025 proceedings) could not be opened: its host is blocked here and no other copy was found [C-011].

**Alternatives.** —

**Standard practice.** An acceptance table or gradient comparison.

**Strongest reading.** Cannot be judged from the material available.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p.3; C-011
- **Would settle it:** Cavity gradients and Q0 at vendor test and in the tunnel.
- **Summary:** Sole evidence is an unreachable proceedings paper.

### B-03: RF errors against requirements

**Claim (verbatim).** "short-term (∼1 s) phase errors in the 0.01 to 0.02 deg range and amplitude errors of about 0.01%, which are basically consistent with the low-level RF (LLRF) regulations [47] and much better than required [48]" (p.6)

**Internal evidence.** Errors are stated, without data, as 0.01–0.02 deg and about 0.01% over about 1 s.

**Literature.** [47] gives an initial main-linac goal of 0.01 deg and 0.01% for the band above 1 Hz [C-001]. So amplitude meets the goal and phase is one to two times it. [48] could not be opened; a search summary suggests its budget treats cavity errors as uncorrelated, for which per-cavity tolerances can be looser by about the square root of the cavity number (not verified) [C-002].

**Alternatives.** The two comparisons may refer to different quantities (vector sum versus single uncorrelated cavity). The paper says 'individual cavities'.

**Standard practice.** P-18: the requirement numbers and frequency band should be stated next to the measurement.

**Strongest reading.** Amplitude errors are at the 0.01% goal; phase errors are within a factor of two of 0.01 deg.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.6; C-001
- **Would settle it:** The per-cavity tolerance from [48] with its frequency band.
- **Summary:** Phase errors reach twice the 0.01 deg goal; 'much better than required' is not shown.

### B-04: Q0 by nitrogen doping

**Claim (verbatim).** "The dynamic heat load was reduced by an improvement in the cavity quality factor (Q0 ∼ 3 × 1010 ), achieved via a nitrogen doping technique" (p.9)

**Internal evidence.** Q0 about 3×10^10, cited to [61].

**Literature.** [61], read as arXiv, reports about 3×10^10 (2.7×10^10 at 16 MV/m) for two cavities in a test cryomodule [C-012], not the installed linac. A search summary of [21] says the in-tunnel average exceeds 2.7×10^10 with about 20% error; the paper itself was not opened [C-013].

**Alternatives.** Installation can degrade Q0 through trapped flux.

**Standard practice.** The installed-linac value is what a heat-load claim needs.

**Strongest reading.** Nitrogen doping gave Q0 about 3×10^10 in a test cryomodule.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.9; C-012
- **Would settle it:** The measured in-tunnel Q0 distribution.
- **Summary:** The cited source is a test cryomodule, not the installed linac.

### B-05: One 4 kW amplifier per cavity

**Claim (verbatim).** "each of the 296 cavities is powered by a dedicated 4-kW solid-state amplifier" (p.9)

**Internal evidence.** Stated on p.9. 280 + 16 = 296 cavities.

**Literature.** [47] describes one 3.8 kW amplifier per 1.3 GHz cavity (same design series; the version read gives the 280-cavity linac) [C-001]. A Fermilab test-stand report says the 1.3 GHz amplifiers were replaced by smaller 3.9 GHz units of 0.9 kW peak [C-014].

**Alternatives.** The tunnel installation may differ from the test stand.

**Standard practice.** Not needed beyond a correct hardware statement.

**Strongest reading.** Each cavity has its own amplifier; the 4 kW class is documented for the 1.3 GHz cavities.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p.9; C-001; C-014
- **Would settle it:** The installed 3.9 GHz amplifier rating.
- **Summary:** The 3.9 GHz cavities appear to use smaller amplifiers.

### B-06: Microphonics compensated

**Claim (verbatim).** "variations from microphonics, typically 6% of the cavity half bandwidth [62], are readily compensated by cavity piezoelectric actuators" (p.9)

**Internal evidence.** Citation only; no detuning data.

**Literature.** [62] could not be opened [C-015].

**Alternatives.** —

**Standard practice.** A detuning distribution.

**Strongest reading.** Cannot be judged.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p.9; C-015
- **Would settle it:** The detuning r.m.s. distribution in [62].
- **Summary:** Sole evidence is an unreachable proceedings paper.

### B-07: Over-inserted plug cuts dark current

**Claim (verbatim).** "a new plug extending 1 mm further into the gun cavity dramatically suppressed the dark current from ∼3 µA down to the nano-ampere level" (p.9)

**Internal evidence.** Stated on p.9 with before and after currents.

**Literature.** [59], read as arXiv, shows reductions of more than two orders of magnitude by over-inserted plugs in two other VHF guns (ZJLAB/SARI, SHINE) [C-016]. [17] was not opened beyond its abstract, which names gun dark current as a challenge [C-009].

**Alternatives.** Conditioning or cathode change could contribute.

**Standard practice.** A before/after current at fixed gradient.

**Strongest reading.** The LCLS result is a facility measurement consistent with the technique shown elsewhere.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p.9; C-016
- **Summary:** Technique demonstrated on other guns; LCLS numbers are reported values.

### B-08: Halo suppression configuration

**Check.** A statement of the operating configuration; the halo study [40] is the authors' preprint and was opened only in part [C-017].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Configuration statement with a study behind it.

### B-09: Compression to 1 kA

**Check.** Fig. 3c shows a peak current of about 1.1 kA. 75 pC with 1 mm r.m.s. (3.3 ps) gives about 9 A, so about 100 times (reviewer's estimate).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Figure and estimate agree.

### B-10: Beam losses below requirements

**Claim (verbatim).** "Together with successful suppression of dark current in the injector (see Methods), beam losses at high rates can be maintained below requirements" (p.5)

**Internal evidence.** No loss measurement is shown. The text says loss values are anticipated from past observations and that accurate values await calibration of the loss monitors (p.5).

**Literature.** No outside source bears on it.

**Alternatives.** Uncalibrated monitors could under-read.

**Standard practice.** Calibrated loss monitor readings at the operating power.

**Strongest reading.** Operation at 20 kW proceeded under an interlocked protection system (p.5).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.5
- **Would settle it:** Calibrated loss readings by location at 20 kW.
- **Summary:** No loss data; the paper itself says calibration is pending.

## Group B summary

- Verdicts: 4 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
