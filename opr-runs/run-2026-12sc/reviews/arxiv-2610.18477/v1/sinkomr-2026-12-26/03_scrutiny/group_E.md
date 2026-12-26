# Group E: Scalability calculations

### E-01: Collision moved below the gate band

**Claim (verbatim).** "Positive coupler anharmonicity shifts this collision below the fixed 5.55 GHz–6.10 GHz gate-control band" (Sec. V)

**Internal evidence.** Fig. 4(b) computes ω_col = ω̄q - α_c/2 treating α_c as a constant, and places the device at +703 MHz, the half-flux value (A-05). The collision occurs near 5.5 GHz, where the same circuit model has a different anharmonicity: solving 2 f_c(Φ) + α_c(Φ) = f1 + f2 = 10.764 GHz with Eq. (D1) gives f_c = 5.46-5.51 GHz with α_c = -0.16 to -0.25 GHz over the parameter variants of Methods Topic 2. That is 45-90 MHz below the band edge at the device's mean frequency. At the top of the paper's allocation (mean 5.47 GHz, inferred from the 431.5 and 580 MHz figures) the collision falls 10-60 MHz inside the band, against the claimed minimum clearance of 431.5 MHz. These are bare-level positions, as in the paper.

**Literature.** C-shunt anharmonicity is positive near degeneracy only [C-003, C-005]. The comparison values for transmon couplers are -370 MHz [C-006] and -140 MHz [C-007].

**Alternatives.** The authors could say Fig. 4(b) is a design study in α_c. The algebra holds for a constant positive α_c (E-03), but the text and figure assign +703 MHz and 431.5 MHz to this device.

**Standard practice.** Use α_c(Φ) at the collision (P-18) and carry its uncertainty (P-4).

**Strongest reading.** At the device's mean frequency the model collision still lies just below the band, not because of positive anharmonicity; a hypothetical coupler with constant positive α_c would move it further.

Not headline: neither title nor abstract depends on Sec. V. The finding narrows a conclusion (Sec. VI).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eqs. (D1), (D2), Table II, Fig. 4(b); C-005
- **Would settle it:** Measured coupler two-excitation frequency against flux, or a full-circuit calculation of the |020⟩-|101⟩ crossing.
- **Summary:** With the model's flux-dependent anharmonicity the clearance is under 0.1 GHz or negative, not 432 MHz.

### E-02: Comparison anharmonicities

**Check.** Ref. [22] gives α_c/2π = -370 MHz [C-006] and Ref. [26] uses -140 MHz for its bus [C-007], both read in arXiv versions.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Both cited values are in the sources.

### E-03: Positive anharmonicity alleviates the constraint

**Claim (verbatim).** "These numerical results indicate that positive coupler anharmonicity can alleviate the frequency constraint imposed by this two-excitation collision." (Sec. V)

**Internal evidence.** For a coupler whose α_c is positive at the collision it follows from ω_col = ω̄q - α_c/2 (Sec. V), which Fig. 4(b) plots. The sentence is a "can" statement about the sign of α_c and does not need the device value of E-01.

**Literature.** A published C-shunt proposal has positive anharmonicity only at low coupler frequencies [C-005].

**Alternatives.** Choosing a different gate band or allocation also moves a transmon coupler's collision.

**Standard practice.** P-9.

**Strongest reading.** As written. It does not show that this device has positive α_c at the collision (E-01).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Holds as a statement about any coupler with positive anharmonicity at the collision; not about this device.

### E-04: Localised ZZ changes

**Claim (verbatim).** "The response is therefore concentrated near the activated cell." (Sec. V)

**Internal evidence.** Fig. 4(c): 3.97 MHz on the target link, 9.18 kHz adjacent, 20.3 Hz at distance 2, in a nearest-neighbour model that the figure labels as such. Qubit frequencies and coupler anharmonicities at 6.630 and 5.860 GHz are not given, so the numbers cannot be reproduced; next-nearest couplings are absent by construction.

**Alternatives.** Not applicable.

**Standard practice.** State inputs (P-2).

**Strongest reading.** In the nearest-neighbour model the change decays fast with distance.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Expected locality in a nearest-neighbour model; inputs incomplete.

## Group E summary

- Verdicts: 3 Supported, 0 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01
- Registry changes made in this phase: none
