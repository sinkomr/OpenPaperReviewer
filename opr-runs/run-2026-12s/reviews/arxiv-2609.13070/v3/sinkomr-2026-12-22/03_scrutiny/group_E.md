# Group E: Field-induced pattern

### E-01: periodic field pattern under in-plane field

**Check.** Fig. 4B shows about three periods of about 0.8 µm with extrema near −27 and +43 mG. Raw gradiometry signals and a topography image of the area are not shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4B
- **Summary:** The map shows a clear periodic signal, in one area of one device.

### E-02: polarity reverses with field

**Check.** Feature positions agree between Fig. 4B and 4C within about 0.05 µm with opposite sign; the amplitude in 4C is visibly weaker (about −26/+16 mG against −27/+43 mG).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4B, C
- **Summary:** Extrema positions match and signs invert; the amplitude is lower at −20 G.

### E-03: pattern absent at zero field

**Claim (verbatim).** "When By = 0, the periodic magnetic field domains disappear" (p. 6)

**Internal evidence.** No zero-field map is shown.

**Literature.** None.

**Alternatives.** Not assessable.

**Standard practice.** The null belongs beside Fig. 4B, C.

**Strongest reading.** None from the main text.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 6; SM S11 not supplied
- **Would settle it:** The S11 zero-field map with the same colour scale.
- **Summary:** The zero-field null is only in the Supplement.

### E-04: alternating chiral domains (Josephson vortex lattice)

**Claim (verbatim).** "We further observe alternating chiral domains defined by edge modes, exploring experimental signatures of in-plane magnetic field-induced topology in 45° twisted BSCCO." (Abstract; p. 6, Fig. 4)

**Internal evidence.** Flux quantization fixes the Josephson-vortex period along the junction at l = Φ0/(B d), d the magnetic thickness of the junction; Volkov et al. use exactly this [C-003]. Fig. 4: l ≈ 0.8 µm at B = 2 mT needs d = Φ0/(Bl) ≈ 1.3 µm. The flakes total about 40 nm (p. 2).

**Literature.** d = 1.5 nm (intrinsic spacing) gives l ≈ 690 µm. Meissner screening enlarges d, but in Zhao et al.'s London model [C-001] it stays below about half the summed flake thickness for thin flakes, here about 22 nm (l ≈ 48 µm); their 15-28 nm were measured on thicker flakes. Even d = 40 nm, the whole stack, gives 26 µm.

**Alternatives.** The period is 30 to 900 times too short. Second-harmonic coupling near 45° [C-001] halves it and still leaves at least 15 times. Other stripe sources (gradiometry or topographic artefacts, wrinkles or cracks carrying Meissner currents, scan oscillation) are not excluded.

**Standard practice.** A vortex-lattice claim is normally tested by period ∝ 1/B at several fields (P-9); only ±20 G is shown.

**Strongest reading.** A field-odd periodic signal is seen; it is not the predicted Josephson-vortex domain lattice.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 4B-E, p. 2; C-003; C-001
- **Would settle it:** Maps at several in-plane fields and two field directions, with topography of the same area.
- **Summary:** The 0.8 µm period at 20 G is at least 15 times shorter than flux quantization allows for Josephson vortices in these flakes.

### E-05: current-density values

**Claim (verbatim).** "The peak values of Jy and Jx are determined to be ~2.0 A/m and ~0.8 A/m, respectively" (p. 6, Fig. 4G)

**Internal evidence.** Fig. 4G reads |Jy| ≈ 2 and |Jx| ≈ 0.8 A/m.

**Literature.** None.

**Alternatives.** A stripe sheet current of amplitude J gives at most (µ0 J/2)·exp(−2πz/l) ≈ 7 mG for J = 2 A/m, z = 80 nm, l = 0.8 µm (about 13 mG with no decay), against extrema of 16-26 mG in Fig. 4C (derivation, this review; harmonics decay faster). Gradiometry processing may rescale Bc; it is not described in the main text.

**Standard practice.** Show forward-computed field from the reconstructed current (P-17).

**Strongest reading.** The reconstruction returns these values; their absolute scale is unconfirmed.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4B, C, E, G
- **Would settle it:** Forward-compute Bc from Jx, Jy and overlay on the data; define Bc.
- **Summary:** The values match Fig. 4G but appear too small to produce the field shown.

### E-06: Jy about twice Jx supports the picture

**Claim (verbatim).** "consistent with the physical picture discussed above" (p. 6)

**Internal evidence.** The ratio is about 2.5.

**Literature.** None needed.

**Alternatives.** A divergence-free current reconstructed from one field component has Jx/Jy fixed by the pattern's aspect ratio (periods along x and extent along y), whatever its origin (derivation, this review).

**Standard practice.** A discriminating prediction is required.

**Strongest reading.** Closed current loops are reconstructed.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6, Fig. 4F
- **Would settle it:** Show a prediction that differs between the domain model and a generic periodic source.
- **Summary:** For any closed loops the component ratio is set by loop shape, not by doubling at walls.

## Group E summary

- Verdicts: 2 Supported, 1 Partially Supported, 1 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: E-04
- Registry changes made in this phase: none
