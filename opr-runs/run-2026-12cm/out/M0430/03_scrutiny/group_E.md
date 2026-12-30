# Group E: Molecular dynamics

### E-01: Initial-state independence

**Claim (verbatim).** "For 16-012CN, simulations with 14 molecules per layer yielded similar tilted molecular arrangements from both SmA-like and SmC-like starting configurations" (Sec. 2.6, p. 13)

**Internal evidence.** SI Fig. 65b,d show tilted molecules from both starts after 100 ns at 335 K. No tilt angle or its distribution is quoted.

**Literature.** Not needed.

**Alternatives.** Both starts share the imposed oblique box (β = 66°, SI Table 11) and antiparallel columns, so the tilt may follow from them.

**Standard practice.** Quoted tilt angles and replicas would be normal (P-21).

**Strongest reading.** As written: similar tilt from two starts in the same box.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: SI Fig. 65
- **Summary:** Both runs end with tilted columns in the snapshots.

### E-02: Model selection

**Check.** SI Note 4 gives the three sets of values. The agreement is therefore a selection criterion and cannot also count as a test.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** 13.86/5.67 nm is closer to 14.09/5.77 nm than 12.30/5.40 nm.

### E-03: MD support for tilted packing

**Claim (verbatim).** "These results support tilted, SmC-type local packing in the simulated oblique phase." (Conclusion, p. 17)

**Internal evidence.** Fig. 8d and SI Fig. 65b,d show tilted, offset molecules, from both starting arrangements (E-01). The claim is limited to the simulated phase, and Sec. 2.5 says the measurements do not establish local tilt in 16. Columns, polarity, box angle and molecule number are inputs (SI Note 4, Table 11), so this says nothing independent about the material; that is weighed under F-01. The layering that makes the packing "SmC-type" is weak (E-04).

**Literature.** Not needed for the argument.

**Alternatives.** Tilt may follow from the oblique periodic box; GAFF has not been validated here against a measured property.

**Standard practice.** A quoted tilt angle, and a free cell from unmodulated starts (P-21, P-22).

**Strongest reading.** As written, for the simulation only.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 8d; SI Fig. 65; SI Note 4
- **Summary:** The simulated columns are tilted from both starts; the statement is confined to the simulation, inside an imposed cell, and is not evidence about the material.

### E-04: Local layering in MD

**Check.** Fig. 8b shows regular oscillations. Fig. 8e, especially profile 2, has small irregular variations; the paper itself calls it weaker.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 8b,e
- **Would settle it:** Structure factor or autocorrelation of the profiles with block-averaged errors.
- **Summary:** Clear for 12; for 16 the modulation is weak and barely above fluctuations.

### E-05: Molecular number and density

**Check.** M(12-012-CN) = 743.7 g/mol (C40H36F7NO5); two columns × 7 in 5.91 × 4.63 × 0.4 nm^3 give 1.58 g/cm^3; 6 would give 1.36. For 16 (M = 799.8), 16-17 give 1.43-1.52.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI Note 5
- **Would settle it:** Simulated equilibrium densities, or a measured density.
- **Summary:** Seven molecules give 1.58 g/cm^3, above the 1.3-1.54 range cited as the basis.

## Group E summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-03
- Registry changes made in this phase: none
