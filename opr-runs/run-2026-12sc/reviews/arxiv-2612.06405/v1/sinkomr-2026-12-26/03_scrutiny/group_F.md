# Phase 3: Group F, Outlook

### F-01: transduction at 1 MHz

**Claim (verbatim).** "reduce the transduction to |T | ≈ 0.1 at 1 MHz (Appendix B)" (Outlook, p.7)

**Internal evidence.** Reviewer's solution: 0.092 (constant μ), 0.055 (Snoek μ(f)). Fig. 5 shows the same.

**Literature.** None.

**Alternatives.** None.

**Standard practice.** The abstract and limits use μ(f). (P-16)

**Strongest reading.** About 0.1 for constant μ, about 0.06 in the adopted model.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5, p.9
- **Would settle it:** Quote the value used for the limits.
- **Summary:** 0.1 is the constant-μ value; the μ(f) model used for the limits gives 0.055.

### F-02: flux concentrator

**Claim (verbatim).** "A flux concentrator could enhance the signal by more than an order of magnitude [17]." (Outlook, p.7)

**Internal evidence.** Imported from a simulation.

**Literature.** Gao et al. [C-008] give an enhancement of about 50 and analyse hysteresis noise from the ferrite.

**Alternatives.** The gain in signal-to-noise can be smaller than in signal.

**Standard practice.** The statement is about the signal. (P-14)

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-008
- **Summary:** The cited design study computes about 50 times enhancement; it also treats the added concentrator noise.

### F-03: coil-size scaling

**Claim (verbatim).** "The field noise scales with the pick-up coil diameter as d−3/2 . This field noise could be reduced by more than an order of magnitude by increasing the diameter" (Outlook, p.7)

**Internal evidence.** 5^(3/2) = 11.2.

**Literature.** Storm et al. [C-002] state the scaling for a single-turn coil with matched inductance, for the sensor's own noise.

**Alternatives.** Shield and external noise do not follow it (see F-05).

**Standard practice.** Fine as a statement about sensor noise. (P-14)

**Strongest reading.** For the sensor's intrinsic noise.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-002; paper: p.7
- **Summary:** The source gives S_B^1/2 ∝ d^-3/2 for the intrinsic SQUID noise; 5^1.5 = 11.

### F-04: cooling gain

**Check.** Arithmetic checks. The condition (thermal-noise limit) is stated; in practice SQUID noise can stop falling at sub-kelvin temperature (reviewer's recollection, not checked), consistent with "up to".

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Basis:** paper: p.7
- **Summary:** sqrt(42) = 6.5, and the sentence states its condition and says "up to".

### F-05: projected reach (headline)

**Claim (verbatim).** "With feasible sensor upgrades, the method could surpass current astrophysical bounds." (Abstract; Outlook p.7, Fig. 4 right)

**Internal evidence.** From the typical 2×10⁻¹⁰, the solar-neutrino bound 2.8×10⁻¹¹ [C-011] needs a factor of about 7 and the red-giant bound 1.3×10⁻¹³ [C-010] about 1,500 (about 800 from the best 1.0×10⁻¹⁰). The paper's own total is 10² to 10³ (p.7), and it says this would reach the most stringent astrophysical limits. It also states (p.11) that noise rises below about 20 kHz from mu-metal Johnson noise and below about 100 Hz from external noise. A colder or larger pick-up coil reduces neither, and a concentrator amplifies whatever real field is there, wall noise included. The limits are best at about 0.7–10 kHz, inside that band. The projection band in Fig. 4 is flat below that, where the measured limit rises by more than a decade.

**Literature.** [C-008] adds the concentrator's own noise and assumes a superconducting enclosure, so ambient noise is neglected there; [C-002] gives the scaling for sensor noise.

**Alternatives.** A new shield (ferrite, superconducting outer layers) could lower those noises; this is beyond "sensor upgrades". Higher frequencies are sensor-limited, but |T| is small there for mu-metal.

**Standard practice.** Projections normally list the noise assumed in each band. (P-12, P-14)

**Strongest reading.** Sensor upgrades could improve reach, plausibly past the solar-neutrino bound where sensor noise limits; passing the red-giant bound has not been shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p.7, p.11, Fig. 4 right; C-010; C-011
- **Would settle it:** A noise budget by band (sensor, shield, external) with each upgrade applied only to the part it changes.
- **Summary:** Sensor gains do not reduce shield or external noise, which the paper says dominate below 20 kHz; the red-giant bound needs 800 to 1,500 times.

### F-06: caustic reanalysis

**Claim (verbatim).** "in particular for caustics, assuming the current sensitivity, a reanalysis of this data could search below gae = 10−11" (Outlook, p.7, Fig. 4 right)

**Internal evidence.** The paper gives dispersion (≈100 m/s) and density (10 GeV/cm³) only. The signal scales with the velocity component along the zenith, so direction matters. Fig. 4 shows a minimum near 8×10⁻¹², about 20 times below the halo limit.

**Literature.** [26], [43] not opened.

**Alternatives.** A favourable direction was assumed.

**Standard practice.** Assumptions should be listed. (P-12)

**Strongest reading.** For a suitably aligned flow with the stated density and dispersion, the data could reach about 10⁻¹¹.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p.7, Fig. 4 right
- **Would settle it:** State the flow velocity vector used and the projection onto the sensor axis for each run.
- **Summary:** The gain needs an assumed flow speed and direction, which are not given; runs were timed for the standard halo.

## Group F summary

- Verdicts: 3 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
