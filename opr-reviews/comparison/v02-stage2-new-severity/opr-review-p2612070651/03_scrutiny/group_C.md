# Group C: Lattice response

### C-01: No resolvable (0 0 9) shift in the first picoseconds

**Check.** Fig. 2a shows Δq within the shaded standard-error band (about +-0.2e-3 Å^-1) until about 3 ps, and SI Fig. 4c shows the onset at about 3-4 ps. The band is about 20% of the maximum shift (-1.1e-3 Å^-1), so a shift of up to a fifth of the maximum in the first picoseconds cannot be excluded; "no resolvable peak-position shift" is stated with respect to that noise and is accurate.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 2a is flat to about 3 ps within a band of about a fifth of the maximum shift.

### C-02: Shift develops over tens of ps, maximum near 15 ps

**Claim (verbatim).** "A clear shift develops only on the extended, tens-of-picosecond timescale, reaching its maximum displacement at approximately 15 ps before partially recovering" (p. 12)

**Internal evidence.** Fig. 2a and SI Fig. 4c show a smooth onset at 3-4 ps, a minimum of -1.1e-3 Å^-1 at 15-16 ps and a partial recovery to about -0.75e-3 Å^-1 at 50 ps. The SR trace (Fig. 2d, SI Fig. 5c) gives -1.3e-3 Å^-1 near 0.2 ns, consistent in sign and size. Both come from the same fits of Gaussian peaks with stated bands. The 15-ps value is read from the delay of the extremum, without a stated uncertainty, and is consistent between text, abstract and SI (16 ps in SI p. 9). The linear fluence scaling at +15 ps (SI Fig. 6a, intercept (-2 +- 3)e-5 Å^-1) supports a regime where the shift scales with absorbed energy. The scope is the c-axis strain only: (0 0 9) does not report in-plane strain or internal coordinates.

**Literature.** Strain waves in thin-film ferroelectrics with acoustically limited rise are standard (ref. 10; ref. 8 for a model).

**Alternatives.** A non-propagating thermal expansion of the heated absorption depth would also produce an expansion on a time set by absorption depth over sound velocity (see C-03).

**Standard practice.** A delay scan with stated band, repeated at different fluences. Done for the fixed delay of +15 ps.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The (0 0 9) shift rises over about 15 ps and partly recovers, with the same numbers in text, figure and SI.

### C-03: The rise is a strain wave crossing the film

**Claim (verbatim).** "This delayed rise is consistent with a photoinduced strain wave launched at the excited film surface and propagating as an acoustic phonon through the ~100-nm film thickness (Methods) toward the substrate interface." (pp. 13-14)

**Internal evidence.** The only evidence is the timing: onset at 3-4 ps, maximum at 15-16 ps, against a transit time of 100 nm / 5.88 nm ps^-1 = 17 ps (see C-04). No depth-resolved simulation, no film-thickness series, no second sample. The Δq(t) shape (smooth rise to an extremum, then partial recovery) is what a strain pulse that has crossed the film and then reflected or relaxed produces, and the paper's wording "consistent with" is hedged, although the abstract states the strain wave as a fact. Film thickness is given as "~100 nm" and its method is not described beyond the XRF composition (Methods p. 24).

**Literature.** The same inference is standard for thin-film pump-probe XRD (ref. 10). Ref. 8 models the strain wave with a two-temperature model (C-003) and Fig. 4's schematic follows that picture.

**Alternatives.** A thermal expansion of the heated film developing over the electron-phonon and heat-flow time and giving a maximum at similar delays; and a laterally non-uniform response. Both give a similar timing; they cannot be separated by timing alone. They do not alter the conclusion that the c-axis expansion is slow compared with the 30-fs-to-300-fs response, which is what the paper uses it for.

**Standard practice.** Strain-wave identification is normally supported by a velocity check and, ideally, by thickness dependence. A velocity check is given (C-04), a thickness series is not (P-28).

**Strongest reading.** The c-axis expansion develops over about 15 ps, on the time scale expected for sound crossing the 100-nm film. That is what the paper claims.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The timing fits a strain wave crossing the film, as the wording "consistent with" says.

### C-04: Transit-time velocity agrees with the measured sound velocity

**Check.** 100 nm / 15 ps = 6.7 nm ps^-1 (recomputed). Against 5.88 nm ps^-1 this is 13% higher, and a velocity of 5.88 predicts 17.0 ps. The paper gives no uncertainty on either number. The reading of "15 ps" is an extremum of Δq, not a fit of a transit time, and the film thickness is quoted as "~100 nm" without an uncertainty. The source value comes from ref. 42, the abstract of which (the only part opened, C-004) reports coherent acoustic-phonon oscillations in LuFe2O4 crystals but not the velocity; deriving a velocity from a Brillouin-type oscillation needs the refractive index, which the paper does not give. The check is an order-of-magnitude one, applied to a different compound (LuFe2O4, bulk crystals). The claim "agrees well" is acceptable at that level, given 13% against unquoted uncertainties.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 14; C-004
- **Would settle it:** Uncertainties on the thickness and on the 15-ps reading, and the source of 5.88 nm ps^-1 in ref. 42.
- **Summary:** About 13% apart with no uncertainty on either number; the sound velocity is from a different compound and its value was not verifiable here.

### C-05: Δc/c ≈ +0.05%

**Check.** Δq/q = 1.1e-3 / 2.252 = 0.049%; Δc = 25.11 × 0.00049 = 0.0123 Å. Both agree with the text. The value has no uncertainty but is only used for scale.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputed from Δq and q; agrees.

## Group C summary

- Verdicts: 4 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-03 (G-02, G-06)
- Registry changes made in this phase: none
