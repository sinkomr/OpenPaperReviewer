# Phase 3: Group A, Devices and electrostatics

### A-01: Device architecture

**Claim (verbatim).** "we investigate high-quality Bernal bilayer graphene placed on a patterned graphite gate, featuring a triangular array of holes" (Abstract)

**Internal evidence.** Fig. S1 shows the hole array and the device; Fig. S2 gives D1 mobility of 2e5 (holes) and 3.4e5 cm^2/Vs (electrons). The mobility on other devices is judged in A-02.

**Literature.** —

**Alternatives.** —

**Standard practice.** —

**Strongest reading.** The claim as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S1
- **Summary:** Images show the patterned gate and finished device; D1 mobility supports the quality statement.

### A-02: Mobility of the devices

**Claim (verbatim).** "The devices exhibit high mobility of 2–3 × 105 cm2 V−1 s−1" (Results, p. 2)

**Internal evidence.** The supplementary text gives D2 as 150,000-200,000 and D3 as 90,000-100,000 cm^2/Vs, outside the range stated for "the devices"; the Fig. S2 caption says D2 and D3 "showed similar values". Fig. S2 is also scattered between about 2e5 and 1e6 at |n| > 0.3e16 m^-2, so the plateau used to read mobility is not clearly saturated.

**Literature.** —

**Alternatives.** —

**Standard practice.** Per-device values with the fitting window (P-8).

**Strongest reading.** D1 has mobility of about 2e5 to 3.4e5 cm^2/Vs; D2 and D3 are lower.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 8 text below Fig. S2
- **Would settle it:** A table of mobility for D1-D4.
- **Summary:** The supplement gives 150,000-200,000 for D2 and 90,000-100,000 for D3.

### A-03: Gate geometry achieved

**Check.** The array in Fig. S1b and Fig. 1a is regular. The COMSOL model (Table S1) takes 25 nm holes, not 30 nm; this changes the hole area fraction from 0.33 to 0.23 and no conclusion depends on the difference.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** SEM shows a regular triangular array; the simulation uses 25 nm holes.

### A-04: Independent control of holey and non-holey regions

**Claim (verbatim).** "the combination of the holey SL gate and global BG allows independent control of displacement fields in holey and non-holey regions" (Introduction, p. 2)

**Internal evidence.** The graphite shields the back gate outside the holes, so V_BG acts through the holes only (Fig. S17; p. 5), giving a second independent knob. V_SL also reaches the holes: in Fig. S13d the density at V_SL = 1 V runs from 1.13e16 (hole centre) to 1.56e16 m^-2 (surround), about 72%. Such cross-talk can be compensated with V_BG, but no response of D to each gate is given, and the range of V_BG through 285 nm of SiO2 limits it.

**Literature.** —

**Alternatives.** Two knobs acting with different weights on two regions can set them separately, within voltage limits.

**Standard practice.** A simulated or measured response of each region to each gate.

**Strongest reading.** The two regional fields can be set separately by combining gates; they do not each follow one gate, and the range is not quantified.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. S13, S17
- **Would settle it:** Electrostatic simulation giving D and n at hole centre and surround per volt of each of the three gates.
- **Summary:** The back gate adds a knob acting through the holes; the patterned gate also reaches the holes, and the cross-talk is not quantified for displacement field.

## Group A summary

- Verdicts: 2 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-04
- Registry changes made in this phase: none
