# Phase 3: Group A, Samples, measurement and data

### A-01: Epitaxial films

**Check.** Ref. 14 shows XRD and STM of epitaxial single-orientation films of this kind.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-002
- **Summary:** Ref. 14 shows XRD and STM of epitaxial single-orientation films of this kind.

### A-02: Measurement conditions

**Check.** Quadrature signals in the deposited sweeps are small compared with the in-phase signals in the sweeps inspected.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. II; C-017
- **Summary:** Quadrature signals in the deposited sweeps are small compared with the in-phase signals in the sweeps inspected.

### A-03: Field-direction symmetry

**Claim (verbatim).** "other signals were predominantly pure xx or xy with the correct symmetry on reversing the field direction." (Sec. II B, p. 7)

**Internal evidence.** Sweeps 29Nov05 (+B) and 29Nov03 (−B), same logged angle 27.3°, 4 BL contacts, L/W = 8 and 20 nA. ρxx(+B)/ρxx(−B) at total field 18.2, 30.4 T: 379/646 Ω, 169/438 Ω; at the fields checked between 5 and 32 T the two differ by factors of 1.3 to 2.8. Between about 17 and 27 T the raw ρxy has the SAME sign, about +3 kΩ, in both directions, so most of it is even in B. The average of the two ρxx traces reproduces Fig. 3a and the half-difference of ρxy reproduces Fig. 3b, so these are the plotted data.

**Literature.** No outside source is needed for this verdict.

**Alternatives.** Current redistribution from inhomogeneity, or contacts that sample both ρxx and ρxy, would give this; nothing in the paper tests either.

**Standard practice.** A two-probe-pair Onsager check, ρ_ij,kl(B) = ρ_kl,ij(−B), is the usual test (P-11, unverified judgement). (Items: P-5, P-11.)

**Strongest reading.** The 100 BL ρxx and low-field Hall signals behave well; the statement does not hold for the 4 BL longitudinal signal at 27°.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. II B, Fig. 3; C-017
- **Would settle it:** Show ±B raw traces for every 4 BL contact set and a reciprocity measurement.
- **Summary:** In the deposited 27.3° sweeps the 4 BL ρxx differs by factors of 1.3 to 2.8 between field directions.

### A-04: Angle calibration

**Claim (verbatim).** "The rotation angle is determined from a mechanical micrometer calibration and that is confirmed in-situ with a measurement of the low magnetic field (B) Hall effect constant (RH) with B < 10 T" (Sec. II B, p. 7)

**Internal evidence.** The deposit log calls later dial settings "uncalibrated" and "hysteretic". Low-field 4 BL Hall slopes in the sweeps logged at 27–42° stay near the 0° value instead of scaling as cos θ; the 100 BL Hall slope changes by a factor of about 3.5 between sweep sets, consistent with a change of wiring. Peak positions of the 100 BL ρxx (ν = 3.5 at B_perp ≈ 24.0 T) do fix the angles to about ±2°.

**Literature.** No outside source is needed for this verdict.

**Alternatives.** A change of Hall contacts would explain the slopes; the paper does not say which contacts were used.

**Standard practice.** State the Hall slopes used and the angle uncertainty per sweep. (Items: P-2, P-12.)

**Strongest reading.** The angles are probably right to a few degrees, from the 100 BL peak positions.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 4, 6; C-017
- **Would settle it:** A table of sweep, dial reading, Hall-derived angle and label.
- **Summary:** No calibration is shown; the deposit log marks later dial readings uncalibrated and one angle label differs between figures.

### A-05: Data deposit

**Check.** The deposit opens and holds raw sweeps from which the transport figures can be rebuilt; analysis scripts beyond a reader example are not included.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-017
- **Summary:** The deposit opens and holds raw sweeps from which the transport figures can be rebuilt; analysis scripts beyond a reader example are not included.

## Group A summary

- Verdicts: 3 Supported, 0 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-03
- Registry changes made in this phase: none
