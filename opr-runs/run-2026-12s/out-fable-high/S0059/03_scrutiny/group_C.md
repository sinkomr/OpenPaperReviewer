# Group C: Quantitative analysis

Values used in this group. From Fig. 3 (10⁻³, ±0.03): sinusoidal +0.12, +0.12, +0.05, −0.02, −0.29, −7.12, −5.27 and hysteretic 0.00, 0.33, 0.45, 0.91, 0.99, 2.57, 1.88 at 0, 1, 2, 3, 4, 6, 25 nm. From the SI-3 model, recomputed: Cu sheet resistance 262, 70, 32.9, 19.6, 13.2, 9.6, 1.07 Ω/square at 1, 2, 3, 4, 5, 6, 25 nm; Pt 152 Ω/square; Cu current share 37%, 69%, 82%, 89%, 92%, 94%, 99%.

### C-01: Both amplitudes increase up to 6 nm

**Check.** Fig. 3 shows the hysteretic amplitude rising from 0.00 to 2.57 × 10⁻³ and the magnitude of the sinusoidal amplitude, after its zero crossing near 3 nm, rising to 7.12 × 10⁻³ at 6 nm. The statement matches the figure for the normalised amplitudes. The 5 nm sample, whose scan is in Fig. S1(f), has no point in Fig. 3, and no reason is given (P-14, P-25); it lies in the interval where both amplitudes change most (between 4 and 6 nm). The extraction procedure and R̄xx are not described (P-8).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 3 shows both normalised amplitudes growing up to 6 nm; the 5 nm point is absent and the extraction is not described.

### C-02: Sinusoidal component can be tuned to zero at 2-3 nm

**Claim (verbatim).** "it approaches zero for interlayer thicknesses of 2 − 3 nm, demonstrating that one can eliminate the component unrelated to the Néel vector orientation when choosing an appropriate system geometry, keeping only the signal directly related to the Néel vector orientation in CoO." (p. 8)

**Internal evidence.** Fig. 2(c): at 3 nm the scan is a square wave with plateaus flat to ±1 mΩ against a 47 mΩ step. Fig. 3: sinusoidal amplitude +0.05 at 2 nm and −0.02 at 3 nm against a hysteretic amplitude of 0.45 and 0.91 (10⁻³). The cancellation is shown at 200 K and 11 T only.

**Literature.** C-001 reports that the sinusoidal part in CoO/Cu* grows with field while the hysteretic part saturates, so the thickness at which two field-dependent contributions cancel may shift with field; this is an inference, not something either paper shows.

**Alternatives.** None for the observation itself.

**Standard practice.** P-18: a statement that a component is eliminated by geometry would normally be shown at more than one field and temperature. That would be good to have; the observation at the stated conditions stands without it.

**Strongest reading.** At 200 K and 11 T, the non-hysteretic component is within a few per cent of zero at 3 nm Cu, leaving a signal that switches with the Néel vector.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(c); Fig. 3
- **Summary:** At 200 K and 11 T the 3 nm sample shows a clean square-wave signal with a near-zero sinusoidal part; other fields and temperatures were not measured.

### C-03: Current shares of 82% and 94% in Cu

**Claim (verbatim).** "for a 3 nm thick Cu layer, the sheet resistance is 33 Ω/square, resulting in roughly 82% of the total current flowing through Cu. Increasing the Cu thickness to 6 nm reduces its sheet resistance to 10 Ω/square, increasing the current fraction flowing in Cu to about 94%." (p. 9)

**Internal evidence.** The arithmetic reproduces (P-15): Cu(3 nm) 9.87 × 10⁻⁸ Ωm and 32.9 Ω/square, Cu(6 nm) 9.6 Ω/square, Pt(2 nm) 152 Ω/square; shares 152/(152 + 32.9) = 82% and 152/(152 + 9.6) = 94%. These are model values. The calibration bilayers in SI-3 give 23.5 × 10⁻⁸ Ωm for Pt (model 30 × 10⁻⁸) and 50.4 × 10⁻⁸ Ωm for uncapped Cu(3) (model 9.9 × 10⁻⁸; attributed to oxidation); with the measured Pt value the shares are 78% and 92%. No uncertainty is given (P-3, P-4). The longitudinal resistance of each trilayer was measured, since Fig. 3 is normalised to it, but is not reported; it would give the Cu share by subtraction (P-23).

**Literature.** C-007 (Ref. [39]) gives the 10 nm Pt mean free path as one parameter of a fit that also uses a bulk resistivity of 40 µΩ cm and 80% specular scattering; the paper combines it with 10.6 µΩ cm and diffuse scattering. C-011 (Ref. [38], 39 nm for Cu) was read only as an abstract, which does not give the value; it is unverified.

**Alternatives.** Thin-film scattering beyond the model would lower the Cu share.

**Standard practice.** P-23: measured sheet resistances.

**Strongest reading.** Within the model, most of the current is in the Cu from 3 nm on (about 80% at 3 nm, above 90% at 6 nm); the uncertainty is not stated.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI-3, pp. 18-19; p. 9; C-007
- **Would settle it:** The measured sheet resistance of every trilayer and of the CoO/Pt reference.
- **Summary:** The arithmetic reproduces, but the shares are unvalidated model estimates without uncertainty; the measured trilayer resistances that would give them directly are not reported.

### C-04: Measured Pt and Cu(6) resistivities within about 20% of the model

**Check.** Pt: 23.5 against 30.5 (10⁻⁸ Ωm), 23% below the model. Cu(6): 4.9 against 5.78, 15% below. "Within ∼20%" is a fair description, slightly generous for Pt. Both measured values lie below the model.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The listed values differ from the model by 23% (Pt) and 15% (Cu, 6 nm), both below it.

### C-05: The Cu shares are lower estimates

**Claim (verbatim).** "These values likely represent lower estimates, since the Cu and Pt layers differ in thickness by a factor of three, and the simplified linear form of the ... equation tends to underestimate the resistance increase in Pt more strongly than in Cu." (SI-3, p. 19)

**Internal evidence.** The argument is that the model underestimates the Pt resistivity. The measurement listed on the preceding page goes the other way: the Pt film is 23% less resistive than the model says (23.5 against 30.5 × 10⁻⁸ Ωm). Using the measured Pt and measured Cu(6) values gives a Cu share of 117.5/(117.5 + 8.2) = 93.5% at 6 nm, against the quoted 94%; using measured Pt with the model Cu(3) gives 78% against 82%. The same page says earlier that the Cu share is "likely slightly underestimated" for a different reason. No calculation with the full Fuchs-Sondheimer expression is shown.

**Literature.** None opened.

**Alternatives.** Not applicable.

**Standard practice.** P-4, P-23: a bound on a derived quantity needs the measured inputs or a propagated uncertainty.

**Strongest reading.** The quoted shares are estimates; the paper's own calibration values do not show them to be lower bounds.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI-3, pp. 18-19
- **Would settle it:** The current shares computed from measured sheet resistances of the trilayers.
- **Summary:** The measured Pt resistivity is below the model value, not above it, so the paper's own numbers do not make the quoted Cu shares lower estimates.

### C-06: Saturation at 6 nm shows the current is in the Cu and supports the estimates

**Claim (verbatim).** "The saturation of the signal amplitudes observed at a Cu thickness of 6 nm, together with the absence of further enhancement at larger Cu interlayer thicknesses, indicates that beyond this point the vast majority of the current already flows through the Cu interlayer. This behavior ... supports the quantitative estimates." (p. 9)

**Internal evidence.** "Saturation" rests on two points, 6 and 25 nm, between which both amplitudes fall by about a quarter. The estimates give a Cu share of 89% at 4 nm and 94% at 6 nm, so the share predicts 94% of the 6 nm amplitudes at 4 nm. Fig. 3 gives 39% (hysteretic, 0.99/2.57) and 4% (sinusoidal, 0.29/7.12). Per unit Cu share the hysteretic amplitude is 0.90, 0.66, 1.11, 1.12, 2.73, 1.89 (10⁻³) at 1, 2, 3, 4, 6, 25 nm. Cancellation by the Pt contribution cannot fill the gap: at 0 nm the amplitudes are only 0.00 and +0.12 × 10⁻³.

**Literature.** C-001 reports for CoO/Cu* an amplitude nearly constant (about 0.3% at 150 K) from 3.7 to 5.5 nm; C-010 reads a ratio that stays constant and then "decreases monotonically" as interfacial. Neither matches a 2.6-fold rise from 4 to 6 nm.

**Alternatives.** (a) A strong change of Cu resistivity, and so of the true share, between 4 and 6 nm. (b) A dependence on Cu thickness through a transport length or a volume contribution. (c) A role of the top surface: capped 3-4 nm samples give about a third of the C-001 value.

**Standard practice.** P-7, P-19, P-23.

**Strongest reading.** At 6 and 25 nm the normalised amplitudes agree within about 27%.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3; SI-3, pp. 18-19; p. 9; C-001; C-010
- **Would settle it:** Amplitude against measured Cu current share for every thickness, including 5 nm, compared with an explicit model.
- **Summary:** Amplitudes do not follow the estimated Cu current share (89% of the current but 39% and 4% of the signal at 4 nm), and saturation rests on two points 26% apart.

### C-07: Trend agrees with the current-share hypothesis

**Claim (verbatim).** "This trend is in agreement with the hypothesis that the overall MR signal strengthens due to enhanced coupling of OAM to the orbital moments in CoO as a relatively larger fraction of the current is flowing through the Cu layer." (p. 8)

**Internal evidence.** The direction agrees: more Cu, more current in the Cu, larger normalised amplitude of the sign found in CoO/Cu*. For the hysteretic part the amplitude per unit Cu current is roughly constant from 1 to 4 nm (0.66 to 1.12 × 10⁻³), which fits the hypothesis over that range. It then rises by a factor 2.4 at 6 nm, and the sinusoidal part changes by a factor 25 between 4 and 6 nm, for a change in Cu share from 89% to 94% (numbers under C-06). The hypothesis as stated predicts neither, and the Pt contribution is too small to hide the difference (C-06).

**Literature.** As under C-06 (C-001, C-010).

**Alternatives.** As under C-06. In addition, the sinusoidal part is described by the paper (B-06) and by C-001 as unrelated to the Néel vector, so its growth is not evidence of "coupling of OAM to the orbital moments in CoO" at all.

**Standard practice.** P-7, P-19: agreement with a hypothesis is normally shown by plotting the data against the hypothesis' prediction.

**Strongest reading.** For the hysteretic component between 1 and 4 nm, the normalised amplitude grows roughly in proportion to the estimated Cu current share.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3; SI-3; p. 8; C-001
- **Would settle it:** The same as for C-06: amplitude against measured Cu current share, with the 5 nm sample, compared with the proportionality the hypothesis implies.
- **Summary:** The direction of the trend fits; the size does not: the hysteretic part scales with Cu current share only up to 4 nm and the sinusoidal part not at all.

## Group C summary

- Verdicts: 3 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03, C-06, C-07 (D-02, D-04)
- Registry changes made in this phase: none
