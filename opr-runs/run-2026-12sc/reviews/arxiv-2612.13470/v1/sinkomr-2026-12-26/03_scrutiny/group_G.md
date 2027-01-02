# Group G: Significance

### G-01: Two lines reduced to one

**Claim (verbatim).** "The approach reduces the number of control lines per flux-tunable qubit from two to one" (Abstract; Sec. V)

**Internal evidence.** Fig. 7b: one line per qubit through the cryostat, combined at room temperature.

**Literature.** C-008 and C-007 show earlier single-line schemes; the paper cites them and claims the higher attenuation as the difference.

**Alternatives.** None.

**Standard practice.** Demonstrated on one characterized qubit.

**Strongest reading.** As written for flux-tunable qubits of this kind.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 7b
- **Summary:** One coaxial line per qubit from room temperature is demonstrated.

### G-02: Room-temperature thermal noise suppressed

**Claim (verbatim).** "suppressing flux crosstalk and thermal noise from room temperature at the qubit frequency" (Abstract)

**Internal evidence.** 1250 x 10^-6.6 = 3.1e-4 (paper 3.3e-4). Relative to the standard drive line the suppression is 8 dB weaker (C-01). Total photons including attenuator emission are 9e-4 to 9e-3.

**Literature.** C-003 wiring model.

**Alternatives.** Not applicable.

**Standard practice.** Adequate.

**Strongest reading.** Suppressed in absolute terms; not more than with two lines.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: App. D; Fig. 1d
- **Summary:** 66 dB leaves about 3e-4 room-temperature photons.

### G-03: No new hardware

**Claim (verbatim).** "The line needs no new room-temperature electronics, cryostat wiring or fabrication steps" (Sec. V)

**Internal evidence.** App. C adds a diplexer; Sec. IV and App. D a custom-built Eccosorb CR-124 filter with 11.3 dB at 5 GHz. Electronics sources and fabrication process are otherwise the same.

**Literature.** None.

**Alternatives.** Not applicable.

**Standard practice.** P-6.

**Strongest reading.** No new instrument types or fabrication steps; two added passive components.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 7b; Sec. IV; App. C
- **Would settle it:** Wording.
- **Summary:** The setup adds a diplexer at room temperature and a custom-built Eccosorb filter in the cryostat.

## Group G summary

- Verdicts: 2 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
