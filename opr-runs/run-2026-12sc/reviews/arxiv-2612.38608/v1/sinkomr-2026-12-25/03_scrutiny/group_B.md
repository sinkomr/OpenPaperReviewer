# Phase 3: Group B: DC diode effect and model

### B-01: Diode effect in this interferometer

**Claim (verbatim).** "A hallmark of the JDE in this interferometer is the clear asymmetry between the zero-to-positive switching current Ic+ and the absolute value of the zero-to-negative switching current |Ic−|" (Sec. II.A, p. 2; Fig. 1(c))

**Internal evidence.** At 1 Oe the two zero-start sweeps switch near 340 and 250 nA (Fig. 1c), and the asymmetry reverses periodically with field (Fig. 2b). No statistics of switching events are given, but the difference is far larger than the point-to-point steps of about 4 nA.

**Literature.** Flux-tuned asymmetric SQUIDs behave this way in theory [C-002] and experiment [C-001].

**Alternatives.** Self-heating (excluded by zero-start sweeps), self-field with inductance (LIc/Phi0 about 0.007), trapped flux (would not give periodic sign changes).

**Standard practice.** Switching histograms and an independent device would be normal; neither is needed for the observation.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1(c); paper: Fig. 2(a),(b)
- **Summary:** The asymmetry is large, flux-periodic and seen in two sweep protocols and maps.

### B-02: Half-wave rectification

**Check.** 300 nA lies between the two switching currents, so the outcome follows from Fig. 1(c).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1(d)
- **Summary:** Alternating ±300 nA switches between zero and finite resistance.

### B-03: Switching power

**Check.** (300 nA)^2 x 326 ohm = 29.3 pW. Fig. 1(c) reads nearer 355 ohm at 300 nA (32 pW); the difference does not matter. The authors' earlier devices report 0.56 and 6.4 pW [C-001], so 'extremely low' is relative.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1(c),(d)
- **Summary:** The arithmetic follows from a resistance of about 326 ohm at 300 nA.

### B-04: Non-reciprocity falls with temperature

**Check.** Delta Ic falls from about 83 nA and is zero near 0.45 K; Ic+ and |Ic-| remain finite to about 0.55 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1(f)
- **Summary:** The difference falls and reaches zero near 0.45 K while the critical current persists.

### B-05: Cause of the temperature dependence

**Claim (verbatim).** "This phenomenon arises from the gradual suppression of higher-order harmonics in the CPR as the temperature approaches Tc" (Sec. II.A, p. 2)

**Internal evidence.** Delta Ic and the efficiency fall to zero while both switching currents are still finite (Fig. 1f). With negligible inductance (B-09), a diode effect at fixed finite flux needs higher harmonics [C-002], so its disappearance ahead of the critical current indicates that their relative weight falls. No harmonic is measured directly against temperature.

**Literature.** A current-phase relation approaching a sinusoid as temperature rises relative to the gap is the established expectation; the preprint of ref. 43 states it as the explanation of a vanishing diode effect [C-005], and the authors' earlier paper reads its own data the same way [C-001].

**Alternatives.** Loss of threshold resolution as Ic becomes small; a change of effective asymmetry between the arms with temperature.

**Standard practice.** Show the harmonic ratio against temperature.

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(f); paper: pp. 2-3; C-002; C-005; C-001
- **Summary:** The diode effect needs higher harmonics and vanishes before the critical current does, as expected when harmonics weaken with temperature.

### B-06: Efficiency of 14 percent

**Check.** (340-257)/(340+257) = 13.9 %. It is the maximum over temperature at 1 Oe, not over field.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1(f)
- **Summary:** Recomputed from Fig. 1(f) the value is 14 percent at 1 Oe.

### B-07: Interfering diode effect

**Claim (verbatim).** "The oscillatory behavior of ∆Ic indicates the existence of interfering JDE" (Sec. II.A, p. 2; Fig. 2)

**Internal evidence.** Period about 1.2 Oe, an area near 17 um^2, comparable to the loop in the micrograph.

**Literature.** [C-002].

**Alternatives.** Vortex or self-field mechanisms would not be periodic with the loop area.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2(b),(c); C-002
- **Summary:** The periodic sign change with flux is what interference between two arms gives.

### B-08: Small field, efficiency to 17 percent

**Claim (verbatim).** "The JDE is efficiently induced under a small external magnetic field" (Abstract; Sec. II.A: eta reaches 17%, Fig. 2(c))

**Internal evidence.** Maximum Delta Ic about 100 nA over Ic+ + |Ic-| about 600 nA gives 17 %. No uncertainty is quoted.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2(c)
- **Summary:** Fields below 1 Oe give efficiencies up to about 17 percent.

### B-09: Inductance negligible

**Check.** (10+32) pH x 320 nA / 2.07e-15 Wb = 6.5e-3, as stated. How Lk was obtained is not given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: pp. 2-3
- **Summary:** LIc/Phi0 is small even if the inductance estimate were ten times too low.

### B-10: Two-harmonic model

**Claim (verbatim).** "A minimal model consisting of two JJs connected in parallel provides an approximate description of the JDE in this interferometer" (Sec. II.A, p. 3; Fig. 2(c))

**Internal evidence.** Evaluating the stated formula with the stated parameters gives a maximum efficiency of 11.5 % (data about 17 %) and Delta Ic of 64 nA (data about 100). alpha2 = 0.97 exceeds the largest ratio for a short junction, 0.4 at unit transparency (Fourier coefficients of sin(phi/2): 16/15pi over 8/3pi). The paper calls the fit a rough approximation; a search over the four parameters in this review did not exceed about 65 to 80 nA while matching the critical-current range, so more harmonics or another ingredient is needed.

**Literature.** Same form as in [C-001].

**Alternatives.** Larger junction asymmetry, higher harmonics, inductance, or a parallel path.

**Standard practice.** State how parameters were obtained and keep them physical (P-11).

**Strongest reading.** A two-arm model with higher harmonics reproduces the period, sign and shape of the diode effect qualitatively.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: model and Fig. 2(c)
- **Would settle it:** A fit with stated procedure and bounded harmonic ratios, or independently measured junction CPRs.
- **Summary:** The model gets sign and period but two thirds of the amplitude, with a second-harmonic ratio no short junction can reach.

### B-11: Non-identical junctions give a diode

**Claim (verbatim).** "the asymmetric SQUID pattern indicates that the two non-identical Josephson junctions can indeed give rise to a Josephson diode" (Sec. II.A, p. 3)

**Internal evidence.** The statement does not say what makes them non-identical; see A-02.

**Literature.** [C-002].

**Alternatives.** Covered in B-01.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2; C-002
- **Summary:** A flux-periodic non-reciprocity requires inequivalent arms.

### B-12: Second device

**Claim (verbatim).** "which can also be observed in another device in supplementary Fig. S3" (Sec. II.A, p. 3)

**Internal evidence.** Nothing about the second device appears in the main text.

**Literature.** None.

**Alternatives.** Cannot be assessed.

**Standard practice.** At least one replicated device, shown.

**Strongest reading.** Nothing beyond the statement.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: ref. [39]
- **Would settle it:** Data and widths for the second device.
- **Summary:** The second device is only in material that was not supplied.

### B-13: Three conditions

**Check.** Conditions listed on p. 1. [C-002] states them for this interferometer type; [C-010] uses them experimentally.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-002; C-010
- **Summary:** The cited theory states junction asymmetry, higher harmonics and finite flux.

## Group B summary

- Verdicts: 11 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
