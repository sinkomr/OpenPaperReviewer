# Group B: Thermal and mechanical stability

### B-01: base temperatures

**Check.** Fig. 3a: 6.00 K with the shutter open, falling to 5.17 K about 7 h after closing, still drifting. This matches "∼5.2 K" and "∼6 K". The thermometer is at the STM base plate, not the junction.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 3a shows the two temperatures and the slow recovery.

### B-02: below 6 K

**Claim (verbatim).** "while maintaining temperatures below 6 K" (Abstract)

**Internal evidence.** The red trace in Fig. 3b, with THz on, runs from 6.010 to 6.076 K and is still rising at 10 h; Fig. 3a sits at 6.00 K with the shutter open. The black trace (5.887 K, constant field) is below 6 K.

**Literature.** Not needed.

**Alternatives.** Different runs or cryostat fill levels could explain the two traces.

**Standard practice.** One stated operating range (P-9).

**Strongest reading.** About 5.9–6.1 K at the base plate with the window open.

This number is not treated as headline on its own: the thermal headline, operation near 5–6 K (B-01), does not change with an 80 mK excess.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3a, b
- **Would settle it:** the stated temperature range under each illumination condition.
- **Summary:** With THz on, one trace lies at 6.01–6.08 K, slightly above 6 K.

### B-03: cryogenic performance not compromised

**Claim (verbatim).** "we conclude that the integration of the optical window in the liquid-nitrogen shield and the lens in the liquid-helium shield does not compromise the overall cryogenic performance." (p. 5)

**Internal evidence.** A rise of 0.8 K with the window open and recovery when closed. There is no pre-modification base temperature and no helium hold time. The introduction calls the base instrument "∼4K" (p. 2) against 5.2 K here with the shutter closed.

**Literature.** Not needed.

**Alternatives.** The 1 K difference may be a nominal figure or thermometer placement.

**Standard practice.** Before-and-after temperature and hold time (P-5).

**Strongest reading.** The modified STM works at 5.2 K closed and 6 K open.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 2, Fig. 3a
- **Would settle it:** base temperature and LHe hold time before and after modification.
- **Summary:** No before-and-after comparison; hold time is not reported.

### B-04: stable operation under THz

**Check.** Fig. 3b: about 66 mK rise from 0.067 to 0.93 Emax, with a flat 10 h trace at constant field. The last step had not fully settled after about 50 min. Fig. 3a was taken at Δθwgp = 90°, where the two-polarizer law used in the paper gives nominally zero field, so it tests the open window rather than THz.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** THz raises the base-plate temperature by under 0.1 K.

### B-05: stability not compromised

**Claim (verbatim).** "Importantly, neither the modifications themselves nor the laser illumination compromised the STM’s stability." (Conclusion)

**Internal evidence.** Shown: base-plate temperature under THz (Fig. 3); topographs and spectra (Figs. 6, 7); a constant-height map with feedback off (Fig. 7e). The lattice periodicity recovered from Fig. 7e (D-05) supports junction stability under THz. Not shown: vibration or current noise spectrum, z drift, or any comparison with the unmodified instrument. No temperature or stability data are given with the optical beams on, although 44 mW of 515 nm light (35 nJ per pulse at 1.25 MHz) was used for PES, with the tip retracted more than 500 nm.

**Literature.** The paper itself notes that visible and infrared pulses have traditionally caused thermal instability (p. 4).

**Alternatives.** Stability may be adequate for slow imaging yet degraded.

**Standard practice.** Noise and drift with illumination on and off (P-5, P-16).

**Strongest reading.** With THz on, the base plate stays near 6 K and the junction is steady enough for a small constant-height map.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 3–7
- **Would settle it:** I(t) or z(t) noise spectra and drift with shutter closed, THz on and optical on, against pre-modification values.
- **Summary:** Only THz thermal data are shown; optical illumination and mechanical noise are not tested.

### B-06: noise and baseline unaffected

**Claim (verbatim).** "Thus, the noise performance and low temperature baseline (without radiation) of the STM should remain unaffected" (p. 2)

**Internal evidence.** No noise data. The sentence is an expectation ("should") argued from the unchanged mechanics. The quoted ∼4 K nominal instrument temperature and the 5.2 K measured do not show an unchanged baseline.

**Literature.** Not needed.

**Alternatives.** Extra radiation load through the milled apertures even with the shutter closed.

**Standard practice.** Before-and-after data (P-5).

**Strongest reading.** The mechanical loop was not altered.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 2, Fig. 3a
- **Would settle it:** noise and base temperature before and after.
- **Summary:** An expectation with no measurement behind it.

### B-07: why THz heats little

**Claim (verbatim).** "THz pulses induce minimal heating due to their low photon energy" (p. 4)

**Internal evidence.** Fig. 3b supports small heating at the base plate.

**Literature.** Not checked.

**Alternatives.** For a metal junction, absorbed average power (small THz power, high metallic reflectivity) sets the heating; photon energy alone does not.

**Standard practice.** Absorbed-power estimate or a comparison at equal power (P-16).

**Strongest reading.** THz illumination here heats little.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b
- **Would settle it:** temperature rise for THz and optical beams at equal incident power.
- **Summary:** The small heating is shown; the photon-energy explanation is not.

## Group B summary

- Verdicts: 2 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01
- Registry changes made in this phase: none
