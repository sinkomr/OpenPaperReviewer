# Phase 3: Group C: Magneto-infrared spectroscopy

### C-01: 'Non-monotonic' transition energies

**Check.** Figs. 2e, f show all three energies monotonic within scatter: T_alpha and T_gamma fall, T_beta rises, each saturating. The intended word is probably 'non-linear'; the next clause says so.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 2e, Fig. 2f
- **Would settle it:** Reword.
- **Summary:** The plotted energies are monotonic.

### C-02: Energies scale with magnetization

**Check.** The shaded curves follow the points to 7 T, where M data stop; they are wide (about +-30 meV) and no residuals or fit quality are given. The saturating shape is clearly that of M(H). The same law holds in EuCd2X2 [C-008, C-009].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e, Fig. 2f; C-008
- **Summary:** The shifts follow M(H) up to 7 T.

### C-03: Shifts beyond 300 meV rule out Zeeman

**Check.** From Fig. 2e, f (+-20 meV), T_beta at 3 T is about 940-955 meV against a 644 meV intercept, so about 300-310 meV. A g = 2 Zeeman shift at 3 T is 2 x 0.058 meV/T x 3 T = 0.35 meV, and even g = 20 gives 3.5 meV.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2e, Fig. 2f
- **Summary:** About 300 meV, two to three orders above Zeeman.

### C-04: Giant exchange coupling identified

**Claim (verbatim).** "Here, a giant exchange coupling is identified in the newly predicted topological magnet Eu3In2As4" (Abstract)

**Internal evidence.** Reflectivity features move by 100-340 meV, following M(H), in two field geometries.

**Literature.** Giant M-proportional optical shifts from Eu 4f exchange are established in EuCd2As2 and relatives [C-008, C-009, C-010].

**Alternatives.** Zeeman and Landau quantization are excluded by size and by saturation. Magnetostriction is not tested but is not a plausible source of shifts this large.

**Standard practice.** P-3: no compositional or high-temperature control, but the saturating field dependence serves as an internal one.

**Strongest reading.** Exchange between Eu moments and band states shifts optical structures by hundreds of meV.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2; C-008
- **Summary:** Large M-following shifts with a well-established mechanism.

### C-05: Band shifts of up to 300 meV

**Claim (verbatim).** "giving rise to magnetization-dependent band shifts of up to 300 meV." (Abstract; Discussion)

**Internal evidence.** The measured quantity is the shift of a feature in R_B/R_0, assigned to a transition energy, which is a difference between two bands. No band shift is measured. In the paper's own level scheme, with each band splitting symmetrically, T_alpha = -(dMB - dLB) and T_beta = dMB + dLB; with about -115 and +340 meV at 12 T this gives single-branch shifts of about 230 meV (MB) and 110 meV (LB).

**Literature.** Related work quotes such numbers as gap or transition shifts [C-008].

**Alternatives.** A different assignment gives different band shifts. Ratio-spectrum maxima need not sit at interband energies; no dielectric-function fit is shown.

**Standard practice.** P-12: reflectivity is normally modelled before transition energies are quoted.

**Strongest reading.** Optical transition features shift by up to about 300 meV (about 340 meV at 12 T). Shifts of individual bands are model-dependent.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e, Fig. 2g, p. 6
- **Would settle it:** Fit R(omega) to get transition energies, and match them to calculated bands.
- **Summary:** 300 meV is a transition-feature shift, not a measured band shift.

### C-06: Level scheme and ~500 meV splitting

**Claim (verbatim).** "the exchange splitting parameters can be quantitatively extracted, yielding a giant band splitting approaching ~500 meV for MB (at 12 T) (see Tables S4–S5)." (Sec. 2.2, p. 6; Fig. 2g)

**Internal evidence.** 500 meV is T_beta minus T_alpha at 12 T (about 460-495 meV from Fig. 2e, f). In Fig. 2g, T_beta runs from LB up to MB down: a spin flip, forbidden for electric-dipole light without spin-orbit mixing, and the schematic neglects spin-orbit coupling. Yet T_beta is among the strongest features. T_alpha and T_beta also merge into one zero-field transition. The absence of the other expected transitions is explained case by case.

**Literature.** The two-edge splitting in EuCd2As2 is analysed in terms of circular polarization [C-008].

**Alternatives.** T_beta and T_alpha could involve different bands, or spin-orbit-mixed states, or be the two lobes of a single shifting reflectivity structure. None is tested.

**Standard practice.** P-12: circular-polarization or matrix-element calculation.

**Strongest reading.** Two features separate by about 0.5 eV. That this is the MB exchange splitting is a hypothesis.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2g, p. 6
- **Would settle it:** Optical conductivity from the DFT bands with spin-orbit coupling, plus circularly polarized magneto-reflectivity.
- **Summary:** The splitting rests on an assignment with a spin-flip arrow and no test.

### C-07: Common band origin

**Check.** The printed fits have intercepts 644, 644 and 1178 meV: T_gamma is 534 meV away from the other two. If the meaning is that each transition has the same intercept in both geometries, that is expected for one crystal at zero field and does not show a shared band. The exactly equal 644 for T_alpha and T_beta looks imposed; the paper does not say.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2e, Fig. 2f
- **Would settle it:** State whether intercepts were constrained and give free-fit values.
- **Summary:** Three intercepts are not near-identical, and equal ones appear assumed.

### C-08: Splitting formula

**Check.** From Eq. 1 with s = +-1/2 and <S> = S M/Msat, one spin branch moves by -2 J_ex (+-1/2) S M/Msat = -+J_ex S M/Msat, so the splitting is 2 J_ex S M/Msat. Eq. 2's J_ex S M/Msat is the one-branch shift, not the splitting, and the following sentence halves it again. A J_ex taken from Eq. 2 as a splitting would be off by a factor of 2; none is quoted in the main text.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. 1, Eq. 2, p. 6
- **Would settle it:** Correct the factor and check Tables S4-S5.
- **Summary:** Factor of 2 between Eq. 1 and the splitting in Eq. 2.

### C-09: Energy scale drives gap closure

**Claim (verbatim).** "the extracted exchange energy scale is sufficiently large to drive gap closure and band inversion in the calculated fully spin-polarized phase, thereby providing a direct experimental basis for exchange-driven low-energy band reconstruction and topological phase transitions." (Sec. 2.2, p. 7)

**Internal evidence.** The optical features lie at 0.5-1.2 eV. The gap and inversion in Fig. 1h are on a 10-100 meV scale at Gamma near E_F. LB, MB and UB are never identified with calculated bands, and no calculated optical response is compared.

**Literature.** A large exchange shift can leave a Eu compound gapped [C-008].

**Alternatives.** Large splitting of high-energy bands says little about the bands at E_F; Eu-exchange differs strongly between orbitals [C-008].

**Standard practice.** P-12.

**Strongest reading.** Exchange in this material is large enough that reconstruction of low-energy bands is plausible.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1h, Fig. 2g, p. 7; C-008
- **Would settle it:** Identify LB, MB, UB in the DFT bands and reproduce the measured energies and shifts.
- **Summary:** The optical bands are not linked to the calculated low-energy bands.

### C-10: Faraday-Voigt exchange anisotropy

**Check.** The two runs differ in field axis (a versus c) and also in the orientation of field relative to light propagation and polarization, which changes which matrix elements and magneto-optical terms enter. The Faraday panel is labelled 'H // E', impossible for light propagating along H. Coefficient differences of 12-35 % without errors cannot be assigned to exchange anisotropy.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2a, Fig. 2e, Fig. 2f
- **Would settle it:** Change the field axis at fixed geometry, with defined polarization.
- **Summary:** Geometry and field axis are changed together.

### C-11: Plasma-frequency redshift

**Check.** Fig. S14 was not supplied. 600-800 cm^-1 is 74-99 meV, far below the response of an InSb detector (the only one named in Sec. 5.3), whose window is the 0.4-1.2 eV of Fig. 2 (the InSb cut-off of roughly 0.23 eV is recalled, not checked). The range may be in meV, or a detector is missing from the methods.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6, Sec. 5.3
- **Would settle it:** Fig. S14 with units and detector.
- **Summary:** Evidence missing and the stated range does not fit the stated detector.

## Group C summary

- Verdicts: 3 Supported, 1 Partially Supported, 4 Unsupported, 2 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-02, C-03, C-04
- Registry changes made in this phase: none
