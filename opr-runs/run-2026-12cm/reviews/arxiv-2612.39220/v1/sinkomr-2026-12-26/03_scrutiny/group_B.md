# Phase 3: Group B, Polarization measurements

### B-01: Picosecond features in rotation

**Claim (verbatim).** "the polarization-rotation signal exhibits sharp picosecond-scale features with a characteristic rise time of ~2 ps" (Abstract)

**Internal evidence.** Figs. 2a, c and 3b show narrow reversals well above the noise (about 1 µrad). From the 5 ps bar in the Fig. 2c insets, trough-to-peak takes about 3-4 ps, so a 10-90% rise near 2 ps is compatible. The paper does not say how "~2 ps" was obtained; the body says "less than 5 ps". Fig. S9 shows content only to about 0.3 THz, whose 10-90% scale, about 0.35/0.3 THz = 1.2 ps, allows it.

**Literature.** Not needed.

**Alternatives.** Noise is excluded by repetition over spots and fluences; an optical artefact of the pump is excluded by the remote geometry and the fluence-dependent arrival.

**Standard practice.** Define the rise time and give its spread (P-6); not needed for the claim.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a, Fig. 2c insets
- **Summary:** Narrow features are visible and reproducible; the rise time is read from them.

### B-02: Ellipticity slower

**Claim (verbatim).** "considerably slower ellipticity modulation follows a typical photoelastic temporal response for layers thicker than 10 nm" (Abstract)

**Internal evidence.** Lead and trail ellipticity features are broader than the rotation features at the same spots (Fig. 2b-d).

**Literature.** Ref. 48 is cited for the conventional two-peak shape [C-009], read as an abstract that concerns strain generation.

**Alternatives.** Different noise or filtering: both use the same detector.

**Standard practice.** Widths could be tabulated; optional.

**Strongest reading.** As written; "conventional" means durations of order d/s.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d, Fig. 3d
- **Summary:** Ellipticity is visibly smoother and broad.

### B-03: Reproducibility across spots

**Check.** Figs. 2c and S11b show the features at several spots, with independent noise (P-9). The number of spots is visible but not stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Six spots show the same features with different noise.

### B-04: Fluence-dependent onset

**Check.** Onsets move from about -15 to -35 ps between 2.5 and 20 mJ/cm2, as expected for supersonic compressive shocks. This also shows the signal is acoustic.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Clear monotonic advance, a signature of acoustic origin.

### B-05: Reflectivity comparison

**Claim (verbatim).** "Unlike the polarization-rotation response, the reflectivity signal does not exhibit pronounced picosecond-scale features." (Results, p. 5; S6)

**Internal evidence.** Fig. S7a: signal about 3 mV against ±0.6 mV noise (ratio about 5); rotation 0.8 mV against ±0.04 mV (about 20).

**Literature.** None needed.

**Alternatives.** Features present but hidden by noise; not excluded.

**Standard practice.** Average longer, then compare (P-4).

**Strongest reading.** No picosecond structure is resolved in reflectivity at its noise level.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S7a
- **Would settle it:** Reflectivity averaged to a signal-to-noise ratio of 20 or more.
- **Summary:** Reflectivity is too noisy to exclude comparable relative structure.

### B-06: Balanced detection noise

**Check.** The noise bands in Fig. S7 are about ±0.6 mV and ±0.04 mV, supporting "more than an order of magnitude" lower noise.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Noise bands differ about 15-fold.

### B-07: Polarization selection rule

**Check.** Time traces at 0, 90 and 180 deg are flat to within noise and the sign reverses across 90 deg. The amplitudes follow |sin 2 phi| only roughly (deviations exceed the bars at some angles), which the figure presents as a guide.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Traces at 0, 90 and 180 deg are flat within noise.

### B-08: No strong first-order magneto-optics

**Claim (verbatim).** "From this behavior, we can readily infer the absence of strong Faraday rotation" (Results, p. 7)

**Internal evidence.** A first-order (antisymmetric) off-diagonal term gives a rotation independent of probe angle; the data instead reverse sign about the crystal axes.

**Literature.** Standard optics.

**Alternatives.** A weak field-odd term, which the paper explicitly leaves open.

**Standard practice.** Field reversal was done (Fig. 2b).

**Strongest reading.** As written ("strong"; in reflection this is Kerr rather than Faraday rotation).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3
- **Summary:** A dominant first-order term would not vanish with probe angle.

### B-09: Field dependence

**Check.** Fig. S11 shows field-to-field differences no larger than spot-to-spot ones; the statement is correctly limited.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Field variation is comparable to spot-to-spot variation.

### B-10: Origin of 10 ps oscillations

**Claim (verbatim).** "These oscillations cannot be explained by elastic vibrations of the Mn3Sn layer, taking into account additional thin nanometre layers of Ta and W" (Results, p. 7; S2)

**Internal evidence.** Fig. S3 gives a decaying 18 ps ringing for the modelled Ta/W stack, not about 10 ps.

**Literature.** None.

**Alternatives.** Only the nominal, bonded stack was modelled. A rough estimate by this review shows that simple debonding does not obviously explain them either: a free-standing 30 nm film rings at s/2d (about 70-80 GHz) and twice that, not near 100-110 GHz. Other interface conditions were not explored.

**Standard practice.** Show the stack response over a range of interface parameters (P-5).

**Strongest reading.** The nominal stack does not predict them.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Fig. S3
- **Would settle it:** Stack simulation with varied interface coupling, or the oscillation period at two film thicknesses.
- **Summary:** The modelled stack does not ring at 10 ps, but the exclusion depends on assumed parameters.

## Group B summary

- Verdicts: 8 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01
- Registry changes made in this phase: none
