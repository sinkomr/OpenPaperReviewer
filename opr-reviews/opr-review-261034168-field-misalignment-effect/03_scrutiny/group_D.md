# Group D: Fit to sample 4 and the twofold term

Passages re-read: pp. 8–9, Eq. (2); Fig. 4 (page image); Fig. S4 (rendered at 220 dpi); Fig. S5; Fig. 2(b),(c) at 26–50 K.

### D-01: Asymmetric double dip just below Tc^onset

**Check.** The arrows in Fig. 2(b) (32 K), Fig. 2(c) (26 K) and Fig. 4(a) (25 K) mark two minima of unequal depth: for sample 4 at 25 K, about 161.50 Ω near 80° and 161.40 Ω near 280°. "Often" is supported by three of the four samples shown.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-02: The asymmetry cannot come from misalignment alone

**Claim (verbatim).** "which cannot be explained by field misalignment alone." (p. 8)

**Internal evidence.** Under Eq. (1), the two dips of a double-dip curve are the two zero crossings of θ(φ) (C-04), where the field lies in the sample plane. If R depends only on the magnitude of the out-of-plane angle (and B is fixed), both dips have R = R(θ = 0) and must be equal; unequal dips need an additional dependence on the in-plane direction. The logic is sound. It assumes that R(θ) is even in θ, which Fig. S4(a) supports (the cusp is close to symmetric).

**Literature.** Not needed.

**Alternatives.** An R(θ) asymmetric in θ (for example from a Hall contribution mixed into the longitudinal voltage) could also make the two dips unequal only if the dips are not both at θ = 0; at θ = 0 the out-of-plane component vanishes, so this does not apply. The alternative is excluded by the argument.

**Standard practice.** Not applicable.

**Strongest reading.** As written: within the model, unequal dips require a φ-dependent term at θ = 0.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. (1); Fig. 3(i); Fig. S4(a)

### D-03: The added twofold term is an intrinsic in-plane magnetoresistance

**Claim (verbatim).** "To account for this asymmetry, we include in our model an intrinsic in-plane magnetoresistance term Rin-plane(φ) with a general N-fold symmetry form:" (p. 8, Eq. (2))

**Internal evidence.** That a φ-dependent term at θ = 0 is needed is shown (D-02); that it is intrinsic to the FeSe superconductor is not tested. The twofold modulation persists above Tc^onset (Fig. 2(c) at 50 K; Fig. S4(b),(c) at 30 K) with minima near 90° and 270° in all three cases, and survives remounting with the same phase (Fig. S4(b),(c) at 30 K). The paper itself says that "the underlying mechanism of the twofold in-plane magnetoresistance in FeSe/STO remains not fully understood" (p. 9).

**Literature.** Reference [13] found the in-plane upper critical field of FeTe-capped FeSe/STO "isotropic within the resolution limit" once misalignment was excluded [C-001], so an intrinsic superconducting twofold anisotropy is not established in this system by earlier work either.

**Alternatives.**
- Dependence on the angle between field and current: the current runs along the a or b axis and φ is measured from the a or b axis (Fig. 2(a)), so a term in the field-to-current angle (for example from Lorentz-force-driven flux motion, or ordinary anisotropic magnetoresistance) is indistinguishable from a crystal-axis term in these data (AH-3, P-26). Nothing in the paper separates them.
- The 10 UC FeTe capping layer: parent FeTe is antiferromagnetic [C-006, abstract], and a metallic capping layer is a parallel conduction channel whose own anisotropic magnetoresistance would appear in R(φ) (P-30). Not tested.
- The Corbino measurement (Fig. S5(c)), which has no fixed current direction, shows no twofold modulation above noise at 19–25 K (noise about 0.01–0.02 Ω on 18–27 Ω), but it is a different sample with lower Tc, so it neither confirms nor excludes the first alternative.

**Standard practice.** A rotational-symmetry-breaking attribution requires showing that the anisotropy does not come from the measurement geometry, the substrate or other layers (P-34): current along two orthogonal directions on the same film, or a Corbino or multi-terminal geometry on the same film, and a control film with the capping layer alone.

**Strongest reading.** A φ-dependent twofold term at θ = 0, of unknown origin, is required to fit the asymmetric curves; whether it is intrinsic to FeSe is not shown.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(a) (current and φ referenced to the same axis); Fig. 2(c) 50 K; Fig. S4(b),(c) 30 K; Fig. S5(c); p. 9 caveat; C-001; C-006
- **Would settle it:** R(φ) of the same film with current along a and along b (or at 45°), showing whether the twofold term follows the crystal axis or the current.

### D-04: Excellent agreement of the model with sample 4

**Claim (verbatim).** "After effectively incorporating the twofold in-plane anisotropy of the magnetoresistance and the field misalignment effect, our simulated R(φ) curves show excellent agreement with the experimental R(φ) curves of sample 4 measured at various temperatures [Fig. 4(a)]." (p. 9)

**Internal evidence.** Fig. 4(a) shows symbols and lines at 10, 17, 20 and 25 K; visually the lines pass through the symbols across the whole range, including the asymmetric dips at 25 K and the shoulders at 17–20 K. The symbols match the curves of Fig. S4(b) at the same temperatures (same resistance ranges: 0–0.25 Ω at 10 K, about 9–23 Ω at 17 K, 55–70 Ω at 20 K, 161.4–161.9 Ω at 25 K), so Fig. 4(a) replots the S4(b) data, as expected (P-6). What is not shown:
- which parameters were free, whether θfield, θsample and φ0 were shared across temperatures, and the values of A, φ1, Rc (P-35, P-39);
- the objective function, residuals or any goodness-of-fit measure (P-37, P-38);
- how the measured R(θ) entered. The R(θ) minima in Fig. S4(a) (about 7, 27, 70, 98 and 183.5 Ω at 15, 17, 19, 20 and 25 K) lie well above the R(φ) values of Fig. S4(b) at the same nominal temperatures (about 2–9, 10–23, 35–50, 55–70 and 161.4–161.8 Ω). Since R(φ) passes through θ = 0 twice in this mounting, both data sets cannot describe the same state; the polar scan was presumably taken in a different mounting or cooldown (a single-axis rotator needs remounting to change from polar to azimuthal rotation), and the R(θ) curve must have been rescaled or shifted in temperature before use (P-14, Q-4). The procedure is not described.

**Literature.** Not applicable.

**Alternatives.** With φ0, two tilt angles, an amplitude, a phase, an offset and a temperature-dependent R(θ) scale, the model has enough freedom to fit a smooth curve with one- and twofold harmonics; close visual agreement is therefore expected and is weaker evidence than its appearance suggests (P-35). An independent check of the fitted angles (AH-1) would distinguish a good description from a flexible one.

**Standard practice.** A quantitative fit claim normally reports parameters with uncertainties, residuals and the fixed or shared parameters (P-36 to P-40); none is given.

**Strongest reading.** The misalignment model plus a twofold term can reproduce the shapes of the sample 4 curves at 10–25 K closely; how constrained this reproduction is, and how the R(θ) input was scaled, are not shown.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(a); Fig. S4(a) vs S4(b) resistance values; p. 9 (no fit details)
- **Would settle it:** the fit procedure with the free and shared parameters, their values and uncertainties at each temperature, residuals, and the exact R(θ) used (with its temperature and scaling).

### D-05: Simulation reproduces the asymmetric double dip

**Check.** Fig. 4(b)–(d) show that a twofold term of amplitude about 0.09 Ω (Fig. 4(b), 161.35–161.52 Ω) added to the misalignment term gives two unequal dips (Fig. 4(d)). This is a direct consequence of adding a φ-dependent term at the two θ = 0 points; the simulation does what is stated.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-06: Double-dip features at T ≤ 20 K

**Check.** Fig. 4(a) at 17 and 20 K shows two clear minima near 45° and 300° with a weak local maximum near 0°/360° between them; at 10 K the two minima are very shallow on a 0–0.25 Ω scale. Fig. S4(b) at 15 and 19 K shows the same. Supported; at 10 K the feature is marginal.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-07: θfield = 0.34° and θsample = 0.52°

**Claim (verbatim).** "The best fits yield θfield = 0.34° and θsample = 0.52°, consistent with the case θsample > θfield [Fig. 3(g)]." (p. 9)

**Internal evidence.** Recomputed from Eq. (1): these values give θ(φ) from 0° to 0.86°, with zero crossings 98° apart and a local maximum θsample − θfield = 0.18° between them, which matches Fig. 4(c) (maximum about 0.85°, zero crossings near 30° and 300°, local maximum about 0.15° near 0°). An order-of-magnitude check against Fig. S4(a): at 17 K, R rises by about 10 Ω between θ = 0 and θ ≈ 0.9°, while R(φ) at 17 K spans about 13 Ω, so the fitted angles are of the right size. That θsample > θfield follows directly from the double dip (C-04). No uncertainties are given, nor is it stated whether the angles were fitted per temperature or jointly (P-18, P-21, P-40), and they are not measured independently (AH-1). Angles of a few tenths of a degree are plausible for a sample on grease or varnish and a rotator axis slightly off the magnet axis ([14] reports a canting angle of 0.78° in its devices [C-002]).

**Literature.** C-002 as above, for plausibility only.

**Alternatives.** The angles trade off against the R(θ) scaling (D-04) and against each other through the depth of the local maximum; without a correlation estimate (P-36) the individual values are not pinned.

**Standard practice.** Fitted angles need uncertainties and preferably an independent check (P-40, AH-1).

**Strongest reading.** Sample 4 in this mounting has sub-degree misalignment, with θsample > θfield, of the order of a few tenths of a degree each; the specific values lack uncertainties.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(c); Fig. S4(a); Eq. (1) recomputed
- **Would settle it:** uncertainties and correlations of θfield and θsample from the fit, and an independent polar scan at two azimuths in the same mounting.

### D-08: Twofold amplitude vanishingly small at T ≤ 20 K

**Claim (verbatim).** "Notably, the fitted amplitude of the twofold in-plane anisotropy is vanishingly small when T ≤ 20 K." (p. 9)

**Internal evidence.** No value of A at any temperature is given (P-18, P-21). The sensitivity of the fit to A at low temperature is also limited: at 17–20 K the misalignment term modulates R by about 13–15 Ω, so a twofold term of the size found at 25 K (about 0.09 Ω, Fig. 4(b)) would be under 1% of the modulation. "Vanishingly small" may therefore mean "not resolved", which is a different statement from "absent".

**Literature.** Not applicable.

**Alternatives.** The twofold term may persist but be undetectable against the larger misalignment term; in absolute or relative terms this is not distinguished.

**Standard practice.** An amplitude claim needs the value and its uncertainty, and the detection limit (P-18).

**Strongest reading.** No twofold term is needed to describe the sample 4 curves at T ≤ 20 K at the visible quality of the fit.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 9 (no value); Fig. 4(a),(b) scales
- **Would settle it:** A(T) with uncertainties at every temperature, normalised to R(T), with the detection limit.

### D-09: Features near Tc^zero are primarily from misalignment

**Claim (verbatim).** "Therefore, the observed R(φ) features near Tczero are attributed primarily to the out-of-plane magnetic field component arising from the misalignment." (p. 9)

**Internal evidence.** The low-temperature modulations of sample 4 are large (13–15 Ω at 17–20 K, against about 0.5 Ω at 25 K) and change shape after remounting (Fig. S4(b) vs (c), 10–20 K), and the same holds for sample 3 (B-03, B-05). The fit (D-04) agrees, although its details are missing and the amplitude claim it leans on (D-08) is not quantified. The attribution rests on the remounting evidence and on the size of the modulation, not only on D-08.

**Literature.** Agrees with [13] [C-001].

**Alternatives.** As in B-05; an intrinsic term could be present but small (D-08), which "primarily" allows for.

**Standard practice.** As in B-05 (P-9, P-11).

**Strongest reading.** As written, with "primarily".

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(a); Fig. S4(b),(c); Fig. 2(d),(e); C-001

## Group D summary

- Verdicts: 5 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03, D-04, D-07
- Registry changes made in this phase: none (D-07 marked not headline in Phase 2 before scrutiny)
