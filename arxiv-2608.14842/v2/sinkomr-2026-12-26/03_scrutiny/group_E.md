# Phase 3: Group E

### E-01: Random orientation suppresses the transition

**Claim (verbatim).** "In a polycrystalline altermagnet, QI changes size and sign from grain to grain and averages to zero, so the contributions of differently oriented grains largely cancel and the 0–π transition is strongly suppressed" (IV, p. 6; Fig. 5)

**Internal evidence.** The model gives each grain cos(QI d), multiplied by a decay. The dashed curve of Fig. 5(d), read at Q0 d = 1, 1.5, 2.4, 3 and 3.9, is 0.68, 0.51, 0.23, 0.11 and 0.01. My computation: the average of cos[Q0 d (nx² − ny²)], a d-wave form factor, over current directions n uniform on a sphere, times the damping exp(-0.245 Q0 d) fitted to the solid curve, gives 0.68, 0.51, 0.23, 0.105 and 0.006. So the curve is a three-dimensional random-orientation average. Its reversed lobe is only about -0.04 before damping, against -1 for the oriented case, so "strongly suppressed" holds. The caption says the panels are "drawn in two dimensions"; a uniform average of in-plane angles would instead give J0(Q0 d), which reaches -0.40. The averaging formula is not stated. Since cos is even, cancellation comes from the spread of |QI| between grains, not from the sign of QI itself.

**Literature.** The cited lattice calculation finds 0-π oscillations also for the diagonal orientation, with a different period [C-006]; a single normal-incidence QI per grain omits this.

**Alternatives.** Grains in series along the current, comparable disorder, or absence of the magnetic phase would also remove oscillations.

**Standard practice.** Stating the orientation distribution of the average would help (P-4); a note.

**Strongest reading.** As claimed, for randomly oriented grains in three dimensions in this toy model.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5; C-006
- **Summary:** The dashed curve reproduces as a three-dimensional orientation average, which strongly suppresses the reversed lobe.

### E-02: Same sign of QI needed

**Claim (verbatim).** "The predicted 0–π physics may therefore require a barrier with a well defined crystalline orientation, or at least with a strong enough polycrystalline texture so that QI has the same sign in every grain" (IV, p. 6)

**Internal evidence.** The criterion follows E-01. Because cos(QI d) = cos(-QI d), grains with QI = +Q0 and -Q0 (θ = 0 and 90 deg in Fig. 5(b)) contribute identically in the paper's own model. Equal sign is neither necessary nor the relevant condition; a narrow distribution of |QI| is. A texture that fixes the crystal axis along the current up to a 90 deg in-plane rotation would give mixed signs and full oscillation.

**Literature.** The cited theory assumes an oriented barrier [C-006].

**Alternatives.** Not applicable to a criterion.

**Standard practice.** A criterion should follow from the model's quantity (P-9).

**Strongest reading.** A barrier with a narrow spread of |QI|, such as a suitably oriented one, is favourable.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5, IV p. 6
- **Would settle it:** Replace the sign criterion with one on the spread of |QI|.
- **Summary:** Orientation helps, but same sign of QI is not the condition in this model.

### E-03: Oriented barriers are the key requirement

**Claim (verbatim).** "identify barriers with well-defined crystalline orientation as the key requirement for future work on altermagnetic Josephson junctions." (Abstract; IV; V)

**Internal evidence.** The recommendation rests on the discussion, not on a measurement: no oriented barrier was made. The paper also names the magnetic phase and the short decay length as limits, and notes that epitaxy is the route to the compensated phase, so orientation and phase come together in the proposed route.

**Literature.** The predictions tested here were derived for oriented barriers and depend on orientation [C-006].

**Alternatives.** Absence of the altermagnetic phase or strong pair breaking would each remove the signal in an oriented barrier too; the paper raises both.

**Standard practice.** Appropriate as a forward-looking statement (P-9). The sign criterion in its supporting argument is wrong (E-02), and the average behind E-01 is not stated.

**Strongest reading.** An ordered, oriented barrier in the right magnetic phase is needed to test the cited predictions.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: IV; C-006
- **Summary:** Reasonable as a recommendation from theory, though untested here.

### E-04: Short mean free path explains the short xi

**Claim (verbatim).** "The high resistivity of our barrier, 320 µΩ cm, suggests that a short mean free path is also the most likely origin of the short decay length in Mn5Si3." (IV, p. 7)

**Internal evidence.** The paper offers the resistivity and an analogy with amorphous CoB and CoFeB. Calculation: in a diffusive non-exchange metal the decay length is ξN = [ħD/(2πkBT)]^(1/2). To get 0.31 nm at 4.2 K needs D = 3.3e-7 m2/s. With D = vF ℓ/3 and vF = 2e5 m/s this is ℓ = 0.005 nm, far below an atomic spacing. Even at ℓ = 0.25 nm and this low vF, ξN is 2.2 nm, seven times the measured value (vF = 5e4 m/s still needs ℓ of only 0.02 nm).

**Literature.** The formula is in the cited review [C-003]. The short lengths in CoB, CoFeB and FeCo belong to ferromagnets, where exchange splitting acts together with disorder [C-003, C-026, C-027]. In the intermediate regime used for the CoB data the decay length is taken equal to the mean free path [C-026], but that requires an exchange splitting larger than the scattering rate. The authors could reply that Mn5Si3 is magnetic and the analogy implies such a splitting; the paper does not argue this, leaves the barrier's magnetic phase open (IV) and finds no net magnetization.

**Alternatives.** Pair breaking by disordered or frozen Mn moments (spin-flip scattering or local exchange) would give a short length; the reference film's low-temperature moment and ZFC/FC splitting show magnetic states exist. Interface intermixing does not change a slope. The paper does not discuss pair breaking.

**Standard practice.** A mechanism should be checked by an order-of-magnitude estimate (P-11).

**Strongest reading.** A short mean free path may shorten the length together with magnetic pair breaking; alone it cannot give 0.31 nm.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: IV p. 7, Figs. 1, S1; C-003
- **Would settle it:** IcRN(T) at several thicknesses fitted with Usadel theory including spin-flip scattering, or a non-magnetic control barrier of similar resistivity.
- **Summary:** A mean free path alone would leave ξ several times longer than measured.

### E-05: Shorter than in FeMn, Cr, NiMn

**Claim (verbatim).** "shorter than reported for Josephson junctions containing the metallic antiferromagnets FeMn, Cr, and NiMn." (Abstract; IV, Table I; V)

**Internal evidence.** Table I: 1.2 (FeMn), 2.1-3.4 (Cr), 1.03 (NiMn) against 0.31 nm, ratios of 3.3 to 11.

**Literature.** FeMn: 2.4 nm in the exp(-2d/ξ) convention, so 1.2 nm [C-009]. Cr: 2.13 and 3.44 nm [C-010]. NiMn: 1.0 nm in the abstract [C-011]; full text not reached.

**Alternatives.** Different stacks and measurement temperatures (and tunnel barriers in the Cr study) do not change a ratio of three or more.

**Standard practice.** Conventions converted and stated (P-3).

**Strongest reading.** As claimed.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-009, C-010, C-011
- **Summary:** The cited values are longer by at least a factor of three.

### E-06: Comparable to strong ferromagnetic alloys

**Check.** FeCo ξF1 = 0.22 nm [C-025], Pt/CoB 0.28 nm [C-026], CoFeB 0.10-0.13 nm [C-027] agree with the text. These are decay lengths of oscillating fits in ferromagnets.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-025, C-026, C-027
- **Summary:** Cited values are as quoted.

### E-07: Prior Mn5Si3 altermagnetic phase

**Check.** The preprint of Reichlova et al. gives the enhanced ordering temperature of about 240 K in epitaxial films and a spontaneous Hall response; the published abstract agrees on the response [C-017]. Kounta et al. was not opened.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-017
- **Summary:** Matches the source as read.

## Group E summary

- Verdicts: 5 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01
- Registry changes made in this phase: none
