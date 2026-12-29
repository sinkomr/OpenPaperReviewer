# Group E: Continuum model

### E-01: Scaling law

**Claim (verbatim).** "A continuum model condenses these results into a single scaling law: the aligning energy per unit area is proportional to V1′ 2 /(κq 4 )" (Abstract)

**Internal evidence.** Minimising (3/4)κq⁴w² − (3/2)V1′w gives w = V1′/κq⁴ and −(3/4)V1′²/κq⁴. q(0°), q(30°) = 0.846, 1.54 Å⁻¹ reproduce; q⁻⁴ gives angular ratios 0.41 and 0.84 as quoted. As a check, q⁻² would give 0.30, 0.73 and q⁻⁶ 0.52, 0.91, so q⁻⁴ fits the MD (0.44, 0.83) best.

**Literature.** Plate theory is standard; refs [40, 41 of SI] not opened.

**Alternatives.** V1′ and κ dependence are not varied in any simulation; they follow from the model.

**Standard practice.** With V1′ from the pair potential the well is 0.5–1.1 against 3.7 meV/nm² in MD (stated in SI S16); the main text does not say this.

**Strongest reading.** Within linear plate theory, the stated law; its angular form is confirmed by MD.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: SI S16, S10
- **Summary:** The derivation checks and the q dependence matches simulation; absolute depth is only indicative, as the SI says.

### E-02: Suppression of corrugation with k

**Claim (verbatim).** "the same expression reproduces the monotonic suppression of the corrugation with k (Fig. 3(f))" (Sec. II.D)

**Internal evidence.** The amplitude ratio is 36/(36+k) (κq⁴A_at + k_s ≈ 36 N/m): 0.97 at 1, 0.92 at 3, 0.82 at 8 N/m. Deposited ΔRMSDz relative to 100 N/m, normalised to k = 0: 0.34 at 1, 0.07 at 3, 0.01 at 8 N/m, half gone below 1 N/m (C-002). SI S16 says long-wavelength deformation dominates the θ = 0° interfacial energy in Fig. 3f, which the moiré expression does not describe.

**Literature.** No outside source is needed.

**Alternatives.** The sentence may mean only that both decrease monotonically, which is true. With a small long-wavelength q the same functional form could fit; the paper gives no such fit.

**Standard practice.** P-9: "reproduces" suggests more agreement than the figure shows.

**Strongest reading.** Both fall monotonically with k; the scales differ by more than an order of magnitude.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3f, SI S16; C-002
- **Would settle it:** Plot the expression over Fig. 3f, or compare the moiré Fourier amplitude of the simulated sheet against k.
- **Summary:** Only the monotonic trend matches: at 8 N/m the expression keeps about 80% of the corrugation, while Fig. 3f has lost about 99%.

### E-03: Switch-off stiffness

**Claim (verbatim).** "This sets the scale k ≃ κq 4 Aat ≃ 31 N/m above which the moiré corrugation, and with it the angular selection, is switched off." (Sec. II.D)

**Internal evidence.** At k = κq⁴A_at the model factor 36/(36+31) = 0.54. At 100 N/m the model leaves about 0.21 of the angular energy, and the restrained runs still show 0.14 to 0.33 eV (C-04).

**Literature.** No outside source is needed.

**Alternatives.** Not applicable.

**Standard practice.** A crossover scale should be called that.

**Strongest reading.** Selection is progressively weakened on a stiffness scale of a few tens of N/m.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI S16; C-002
- **Would settle it:** Show the angular energy against k.
- **Summary:** 31 N/m is where the model halves the response, not where it vanishes; at 100 N/m about a fifth survives.

### E-04: Predicted selected orientation

**Claim (verbatim).** "None of these quantities is specific to Pb or to graphene, so the same rule is expected to hold for rigid crystals physisorbed on two-dimensional sheets" (Sec. III)

**Internal evidence.** Only Pb/graphene is measured and simulated. The model omits edge torque, adsorbate compliance and in-plane sheet relaxation, each of which may dominate elsewhere. The wording "expected" marks it as a prediction.

**Literature.** Ref. [55] finds the graphene moiré controls the MoS2/graphite twist energy, a related but 2D case [C-004].

**Alternatives.** Edge-dominated torque [C-006, C-007] or adsorbate relaxation could select other angles.

**Standard practice.** One further interface with a non-zero predicted angle would test it.

**Strongest reading.** A testable prediction for similar weakly bound rigid islands.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III
- **Would settle it:** Test a second lattice ratio for which the rule predicts non-zero twist.
- **Summary:** A reasonable expectation from the model, tested on one interface and one force field.

## Group E summary

- Verdicts: 1 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-04
- Registry changes made in this phase: none
