# Phase 3: Group D

### D-01: no published gamma(H)

**Check.** The paper's own Ref. [32] computes specific heat of the Kondo model in fields [C-003], and Hewson et al. state how gamma(H) follows from the Bethe-ansatz susceptibility [C-002].

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-002; C-003
- **Would settle it:** None needed: the two sources give it.
- **Summary:** The theory needed was available.

### D-02: gamma proportional to spectral density

**Claim (verbatim).** "γ(H) should be proportional to A(H)." (p5)

**Internal evidence.** Asserted without derivation.

**Literature.** In the Kondo limit the specific-heat coefficient is proportional to the spin susceptibility dM/dH at that field [C-002]. The spectral density at the Fermi level is sin^2 of the phase shift, set by M itself [C-001]. These are different functions of H. Exact Bethe-ansatz evaluation by the review (S = 1/2, chi(0) = (g mu_B)^2/4 k_B T_K): at g mu_B H/k_B T_K = 2, gamma(H)/gamma(0) = 0.21 while A(H)/A(0) = 0.41.

**Alternatives.** None: this is a statement about theory.

**Standard practice.** P-19: the compared observable must be the model's observable.

**Strongest reading.** Both quantities fall monotonically with field, so A(H) can be rescaled to resemble gamma(H) phenomenologically.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** C-002; C-001
- **Would settle it:** Replot Fig. 3a with dM/dH of the Kondo model.
- **Summary:** The model's gamma(H) is not its Fermi-level spectral density.

### D-03: agreement of Fig. 3a

**Claim (verbatim).** "Figure 3(a) shows a very good agreement between the theoretical A(H) taken from Fig. 2 of [31] and the scaled experimental γ(H)." (p5)

**Internal evidence.** The dashed curve, read from the PDF vectors, is 0.181 at H = 0, 0.129 at H/H* = 0.42 and 0.083 at 0.84, with the data close to it.

**Literature.** The source gives A_up(0) = 1/(2 pi) = 0.159 by the Friedel sum rule, about 0.115 at H/TK = 0.42 and 0.075 at 0.84 [C-001]. The plotted curve is 11-14% above the source at low field and agrees with it near H/TK = 2. The data point gamma(0)/alpha = 0.159 lies on the source's value, not on the plotted curve.

**Alternatives.** A digitisation or interpolation error would explain the difference; the paper does not say how the curve was taken. The paper's two scale factors are free: refitting them with the source's curve matches the data as closely as the plotted curve does (rms 0.070 J/mol_Ce K2 both), with alpha about 15.0 and H* about 2.4 T.

**Standard practice.** P-5, P-16.

**Strongest reading.** At the paper's own H* and alpha the data lie about 15% above the source's curve near 1-2 T; after a refit the visual agreement is recovered, so the figure and two numbers need correction.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001; paper: Fig. 3a
- **Would settle it:** The tabulated curve used, with its origin, and alpha and H* refitted.
- **Summary:** The plotted curve is not the cited one at low field; refitting the two free scales with the cited curve restores similar agreement.

### D-04: gamma(H) within single-ion Kondo

**Claim (verbatim).** "the field dependence of the electronic specific heat coefficient can be described phenomenologically within a single-ion Kondo framework" (Abstract)

**Internal evidence.** Rests on Fig. 3a (D-02, D-03).

**Literature.** Refit by the review with the correct single-ion quantity [C-002], gamma(H) = gamma(0) chi(H)/chi(0), gamma(0) = 2.2 and one field scale: rms misfit 0.08 J/mol_Ce K2; data lie below the curve by about 0.08 at 1.5-2 T and above it by about 0.10 at 7-8 T, where the measured value is about 1.45 times the prediction. Letting gamma(0) float changes this little.

**Alternatives.** Intersite correlations, a g-factor that changes with field or mixing with higher CEF levels could account for the excess; none is tested.

**Standard practice.** P-15: no uncertainties on gamma are given; reading error is about 0.02.

**Strongest reading.** A single-ion form reproduces the overall fall of gamma from 2.2 to about 0.3, with deviations up to tens of percent at 7-8 T.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-002; paper: Figs. 2c, 3a
- **Would settle it:** Refit with the Bethe-ansatz gamma(H), showing residuals and uncertainties.
- **Summary:** The trend is reproduced only approximately once the right theory curve is used.

### D-05: TK definitions and 3.96 K

**Claim (verbatim).** "We checked that the definition of TK in [31] corresponds to the definition in [32]. Then γ = 2.2 J/K2 molCe results in T K,γ(0) = 3.96 K." (p5)

**Internal evidence.** 3.96 K follows from gamma = pi R/(3 TK) (8.71/2.2).

**Literature.** [31] defines TK as the half width of the resonance [C-001]. With chi(0) = (g mu_B)^2/4 k_B T_chi and Wilson ratio 2 [C-002], gamma = pi^2 R/(6 T_chi), so T_chi = 6.2 K. Matching the review's Bethe-ansatz curve to the plateaus of [31] gives T_chi = 0.49 TK(HWHM), so TK(HWHM) is about 12.8 K. The formula's TK is 2 T_chi/pi.

**Alternatives.** None.

**Standard practice.** P-20.

**Strongest reading.** gamma(0) = 2.2 implies a Kondo scale of 4-13 K depending on definition. The paper's conclusion that the field scale is small (p8) survives a consistent definition (D-06), so this is a correction of the statement and its numbers.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001
- **Would settle it:** Use one definition and convert the others explicitly.
- **Summary:** The cited source states a different definition of TK.

### D-06: field scale smaller than expected

**Claim (verbatim).** "the field scale is smaller than expected, i.e., the sensitivity of heavy quasiparticles to an external field is stronger than expected" (pp. 5-6)

**Internal evidence.** Paper: H* = 2.25 T, TK from field 1.51 K (g = 1) or 2.42 K (g = 1.6) against 3.96 K; g = 2.62 needed.

**Literature.** The comparison mixes definitions (D-05). Redone by the review with one definition: the gamma(H) refit of D-04 gives a field unit of 2.2 T, so T_chi(field) = 0.672 g x 2.18 = 1.47 g K, against 6.2 K from gamma(0). Agreement needs g about 4.2, a saturation moment about 2.1 mu_B.

**Alternatives.** Anisotropy and an unknown field direction for C (P-22) change g; a g near 4 would be at the upper limit for the doublet and above the measured M(H).

**Standard practice.** P-20.

**Strongest reading.** The field scale is indeed smaller than a single S = 1/2 ion with the measured moment would give, by a larger factor than stated. The conclusion as worded (pp. 5-6, p8) stands; the numbers behind it need correcting.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: pp. 5-6; C-001, C-002
- **Would settle it:** Stated field direction and g factor of the doublet, and a single TK convention.
- **Summary:** The direction of the conclusion holds; its numbers do not.

## Group D summary

- Verdicts: 0 Supported, 2 Partially Supported, 0 Unsupported, 4 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02, D-03
- Registry changes made in this phase: none
