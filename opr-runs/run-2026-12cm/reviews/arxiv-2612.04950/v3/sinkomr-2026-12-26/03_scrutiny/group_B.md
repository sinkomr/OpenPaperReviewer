# Group B: Wet-route EPR and power saturation

### B-01: composite signal

**Check.** Fig. 1 at 2 mW shows a narrow line (6 G peak to peak, crossing at 3509.6 G, g about 2.005 at 9.85 GHz) on top of much weaker broader features near 3485 and 3540 G. Two kinds of structure are visible; that they are two species is the natural reading.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** A narrow line and weak broader structure are both visible.

### B-02: origin of the sharp line

**Claim (verbatim).** "this secondary population represents a localized, matrix-isolated defect state trapped within the organic acetylacetonate lattice, generated via secondary hydroxyl (HO•) radical attack" (Sec. III.A)

**Internal evidence.** Asserted. The line has g about 2.005 and no resolved hyperfine structure; that does not single out its chemistry.

**Alternatives.** A ligand-centred radical formed by O2 or heating; a reagent impurity; a signal from tube or cavity. No blank is shown. That it is absent from the dry product (Fig. 3) fits the authors' reading but also the others, since the two products differ in precursor, additive and heating.

**Standard practice.** Blank spectra and a radical-trap or peroxide-free control (P-3, P-4).

**Strongest reading.** The wet product has a narrow signal near g = 2.005 that the dry product lacks.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1
- **Would settle it:** spectra of blanks and of the preparation without H2O2.
- **Summary:** The hydroxyl-radical origin is assigned without a test.

### B-03: selective attenuation at 20 mW

**Claim (verbatim).** "increasing the microwave power from 2 mW to 20 mW drives a pronounced, selective attenuation of the uncoupled matrix defect signal relative to the robust (acac)2Co(III)–O–O• lines" (Sec. III.A)

**Internal evidence.** Read from Fig. 1 as ratios within each trace (no y-axis or gain is given, so only ratios are usable). Broad-feature amplitude divided by the sharp-line step: 0.029, 0.056, 0.025 at 2 mW and 0.048, 0.081, 0.037 at 20 mW, for the features near 3485, 3540 and 3557 G. The ratio rises by a factor of about 1.4 to 1.7 (reading error of roughly ±20 %). Unsaturated signals would grow by √10 = 3.16 and keep their ratios.

**Alternatives.** Power broadening or partial saturation of the narrow line alone would give the same change; so would a change of baseline or scale.

**Standard practice.** A power series of amplitude against √P for each component (P-10).

**Strongest reading.** The sharp line loses some weight relative to the broad features, so it saturates more readily.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1
- **Would settle it:** a saturation series at five or more powers.
- **Summary:** The relative change is real but modest, from two powers.

### B-04: the octet is cleanly exposed

**Claim (verbatim).** "This differential power saturation acts as a dynamic spectroscopic filter, cleanly exposing the eight-line hyperfine splitting multiplet" (Sec. III.A)

**Internal evidence.** In the 20 mW trace the sharp line is still by far the largest feature, about 12 to 30 times the broad ones, so the Co signal does not "dominate" as the Fig. 1 caption says. Eight blue dots are drawn at 3452, 3467, 3485, 3501, 3523, 3542, 3561 and 3580 G. At 3452 and 3467 G the trace shows no feature beyond its noise and slope. Spacings run from 15 to 23 G, and the dots mark a mix of maxima and minima. See `figures/fig1_power.png`.

**Alternatives.** The visible wiggles, spaced about 17 to 20 G, may be part of a 59Co multiplet; with fewer than eight clear lines and a large central line, the count is not fixed by the data.

**Standard practice.** Subtraction of the narrow component or a two-component simulation (P-5).

**Strongest reading.** At 20 mW several weak features with roughly 17 to 20 G spacing are visible beside the sharp line, consistent with cobalt hyperfine structure.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1
- **Would settle it:** higher signal-to-noise spectra over a power series, fitted with two components.
- **Summary:** The sharp line still dominates at 20 mW and two of the eight marked lines are not visible.

### B-05: why the cobalt signal resists saturation

**Claim (verbatim).** "the inner-sphere (acac)2Co(III)–O–O• center exhibits high resilience to power saturation due to strong spin-orbit coupling to the heavy transition-metal core" (Sec. III.A)

**Internal evidence.** No relaxation time is measured. The fitted g values (2.000 to 2.004) indicate very little orbital moment, which sits awkwardly with "strong spin-orbit coupling".

**Alternatives.** Broad lines saturate at higher power simply because they are broad (shorter T2 or inhomogeneous width); spin-spin relaxation with nearby Co(II) would also shorten T1.

**Standard practice.** P1/2 values or pulsed T1 (P-10).

**Strongest reading.** The broad features saturate less than the narrow line.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1; Sec. III.B g values
- **Would settle it:** measured T1 for both components.
- **Summary:** The mechanism is asserted; no T1 is measured.

### B-06: saturation behaviour confirms inner-sphere coordination

**Claim (verbatim).** "This relaxation-filtering behavior confirms that the trapped superoxide radical is directly coordinated within the inner sphere of a diamagnetic Co3+ site" (Sec. III.A)

**Internal evidence.** Rests on B-03 and B-05. A change of relative amplitude between two powers carries no information on which atom a spin is bonded to.

**Alternatives.** Any second species with a shorter T1, coordinated or not, would behave this way.

**Standard practice.** Coordination is read from the hyperfine tensor, ideally with 17O labelling (P-4).

**Strongest reading.** Some of the signal relaxes faster than the narrow line.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** B-05
- **Basis:** paper: Fig. 1
- **Would settle it:** a fitted 59Co tensor for this product and 17O-enriched O2.
- **Summary:** Two-power saturation behaviour cannot establish coordination.

## Group B summary

- Verdicts: 1 Supported, 2 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-04
- Registry changes made in this phase: none
