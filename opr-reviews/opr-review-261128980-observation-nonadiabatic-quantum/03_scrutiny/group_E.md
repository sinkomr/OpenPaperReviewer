# Group E: Theory and simulations

Figures re-examined: Fig. 4 at 200 dpi; Figs. S16, S17, S18.

### E-01: Keldysh theory predicts photon-energy-dependent, multiphoton-like resonances near γK ∼ 1 [5]

**Check.** The original Keldysh paper [5] was not opened (no online copy was reachable; [C-011] unverified). Kruchinin et al. [C-003] describe Keldysh's general rate as having channel-closing structure: the number of photons Ñ = ⌊(Eg + Up)/ħω⌋ + 1 steps with field and frequency, "This non-perturbative phenomenon is important for γNP ≳ 1". Their Fig. 2 compares the general Keldysh rate with the static Zener rate. This supports photon-order structure that persists into the crossover. The paper's own S11 calculation of Keldysh's formula (Fig. S18) shows the same. The statement is supported through C-003.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-02: Single-band square-lattice Hubbard model captures the essential local interactions of NiPS3

**Claim (verbatim).** "Although minimal, this model captures the essential local electron-electron interactions relevant to NiPS3 and treats the light-matter interaction in a non-perturbative manner" (p. 5)

**Internal evidence.** The model is a single-band half-filled square-lattice Hubbard model with U/τ = 10, treated at the Gaussian (time-dependent mean-field) level with AFM order assumed. NiPS3 is a multiorbital honeycomb material that [22] [C-002] and [35] [C-004] describe as charge-transfer (negative charge-transfer in [22]). Its Ni d⁸ configuration has sub-gap d–d excitations at 1.1 and 1.7 eV [C-002], which a single-band model cannot contain. U/τ = 10 here differs from the U/τ ≈ 7.3 used in S9 to obtain ξ. The paper acknowledges (S10) that the lattice choice alters "absolute amplitude, anisotropy, and detailed resonance lineshape" and that the sharp DOS peak is an artefact. The non-perturbative treatment of the drive (Peierls phase) holds.

**Literature.** The approach is documented in [36] [C-005] for the generic square-lattice model. Murakami et al. [C-012] review many methods for driven Mott insulators and describe the multiphoton–tunneling crossover as "the many-body analog of the Keldysh crossover". A mean-field (Gaussian) treatment is one of the simpler approaches.

**Strongest reading.** The model treats the light–matter coupling non-perturbatively and contains a correlation gap with antiferromagnetic order. It is a generic Mott-insulator model, not a model of the NiPS3 charge-transfer gap or its d–d levels.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: S10; C-002; C-005
- **Would settle it:** A calculation with a charge-transfer (d–p) or multiorbital model with NiPS3 parameters, or a parameter sweep showing the features in question are insensitive to these choices.

### E-03: Simulated multiphoton peaks and power laws at γK > 1

**Check.** Fig. 4b (orange, eEa/Δ = 0.15) shows peaks near ħω/Δ ≈ 1/3, 1/4, 1/5, and Fig. 4c shows E⁴ and E⁶ cuts at ħω/Δ = 0.52 and 0.346. The red points (0.52) lie above the E⁴ line at the lowest fields. The orange curve in Fig. 4b has a floor near 1.2 × 10⁻⁴ that does not fall with photon order (Q-12), which suggests a numerical or decoherence (Γ) background. Within the plotted range, the multiphoton exponents are reproduced.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-04: Simulated resonances persist into γK < 1 and approach a near-plateau

**Claim (verbatim).** "Even for γK < 1, pronounced step-like structures remain visible near nominal multiphoton resonances. However, their amplitudes no longer decay exponentially with increasing order and instead approach a near-plateau at low frequencies (Fig. 4b, blue curve)" (pp. 5–6)

**Internal evidence.** Fig. 4b (blue, eEa/Δ = 0.3; γK ≈ 0.3–1.3 by the caption, using γK = ħω/eEa) shows peaks at orders 3–11. Their envelope falls from about 4 × 10⁻² (order 3) to about 1.5 × 10⁻³ (order 11). That is a factor of about 25 over 8 orders, compared with a much steeper fall at eEa/Δ = 0.15. Fig. 4a shows the resonance stripes crossing the γK = 1 line continuously. "Near-plateau" is a fair description of orders 7–11 (factor of 2). The γK labels use ξ = a, not the 1.96a of the experiment (C-03), and the numerical floor seen on the orange curve (E-03) is not discussed. The S11 Keldysh calculation shows the same persistence (Fig. S18b), which is independent support for the feature.

**Strongest reading.** In this model, multiphoton-like resonances persist with a slowly varying envelope where ħω/(eEa) < 1.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-05: Simulated field dependences follow the tunneling law

**Check.** Fig. 4d shows n against eEa/Δ at ħω/Δ = 0.27, 0.22 and 0.12, with tunneling-form fits that follow the points. No power-law fit is shown for comparison, but in the simulation n rises from essentially zero over a wide field range (0–0.4), where the exponential form is better constrained than in the experiment. The simulated cuts rise steeply above eEa/Δ ≈ 0.25 (by roughly a factor of 6 between 0.3 and 0.4 at ħω/Δ = 0.27, read from the plot). That is much steeper than the near-E² rise measured at 0.42 eV (C-05). The paper does not compare the two quantitatively.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-06: Simulated redshift from photocarrier-induced gap suppression

**Check.** S10 and [36] [C-005] explain the redshift: transient doublon occupation reduces S(t) and hence Δ(t) = US(t), bringing a below-threshold pump into resonance. [36] states that this "effectively manifests as a redshift of the multiphoton edge for strong drives". The mechanism is internal to the model and is documented.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### E-07: Gap suppression is minor in NiPS3 because of weak dielectric screening

**Claim (verbatim).** "This effect plays only a minor role in our experiments due to the relatively weak dielectric screening in van der Waals NiPS3, and is discussed elsewhere [36]." (p. 6)

**Internal evidence.** No estimate is given of how large the gap suppression would be in NiPS3 at the experimental carrier densities, and the link between weak dielectric screening and weak photo-induced gap renormalization is not explained. Weaker screening usually makes Coulomb-driven renormalization stronger, not weaker. The ε1 ≈ 9 used in S9 is not small. The arXiv version of [36] read here [C-005] contains no discussion of NiPS3 or of its dielectric screening. A search of its text for "NiPS" and "screening" found only reference titles. The published version (Rep. Prog. Phys. 2026) was not opened, so the citation's support is unresolved rather than refuted.

**Strongest reading.** The experiment shows a net blueshift, so any redshift from gap renormalization must be smaller than the blueshift there. Why it is smaller is not shown.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6; C-005 (arXiv v1)
- **Would settle it:** An estimate of the photo-induced gap change at the experimental densities, for example from the measured ΔR/R amplitude or a transient spectrum near the gap.

### E-08: Hubbard simulations "qualitatively reproduce these features"

**Claim (verbatim).** "Hubbard-model simulations based on a time-dependent Gaussian variational approach qualitatively reproduce these features." (Abstract)

**Internal evidence.** "These features" refers to the abstract's preceding sentence: multiphoton-like resonances, blue-shifted by ponderomotive effects, within a tunneling-dominated channel. The simulations reproduce the persistence of resonances into ħω/(eEa) < 1 (E-04) and tunneling-type field dependence (E-05). They do not reproduce the blueshift: they show a redshift, which the paper attributes to gap suppression (E-06, S10). S11 states that the Hubbard model is used "while treating the direction and magnitude of the experimental resonance shift as material-specific". The blueshift is reproduced only by the separate Keldysh toy calculation (E-09). The simulated field dependence is also steeper than the measured near-E² law (E-05, C-05), a difference the paper does not discuss. The text on p. 6 says the results "closely mirror our experimental findings".

**Strongest reading.** The Hubbard simulations qualitatively reproduce the persistence of multiphoton-like resonances into the tunneling regime and a tunneling-type field dependence. They do not reproduce the blueshift.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4b; paper: p. 6 ("slight redshifted resonance edges"); paper: S10, S11
- **Would settle it:** Simulations that include the ponderomotive dressing and the gap renormalization with NiPS3 parameters, showing which dominates at the experimental fields.

### E-09: Keldysh toy calculation reproduces resonances, tunneling field dependence and blueshift

**Check.** Fig. S18a shows resonance stripes crossing γK = 1 and bending to higher ω/Δ with field. That is the ponderomotive blueshift from the dressed gap (Eq. 45). Fig. S18c shows E⁴ and E⁶ cuts, and Fig. S18d shows tunneling-form fits. The calculation is in atomic units and is explicitly not parameter-free for NiPS3 (S11). As a qualitative demonstration it is supported. Note that it uses the band γK with the same m and Δ that set Ep, so in this calculation the blueshift and the regime placement are mutually consistent, unlike in the experiment's analysis (C-03).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-10: Gaussian beam and pulse averaging negligible for γK,peak, ħω/Δ ≪ 1

**Claim (verbatim).** "when γK,peak and ℏω/∆ are substantially smaller than 1, the influence from the Gaussian distribution of the laser pulse is negligible and conclusions drawn from taking the peak electric field E0 as the single parameter to describe the dynamics are reliable." (S9C)

**Internal evidence.** In S9C's own toy model at γK,peak = 0.35, the fitted threshold is 1.26 times the input (Fig. S16g), and the multiphoton share is below 1% (Fig. S16h). The share of multiphoton carriers is negligible, but the effect on the fitted threshold is not. At γK,peak = 0.7 (S9B, relevant to 0.56 eV) the threshold changes by 2.2 times and 25% of carriers come from the multiphoton channel. S9 also argues that the probe (80 µm) samples the centre of the pump (130 µm). That reduces spatial averaging but not temporal averaging.

**Strongest reading.** At γK,peak ≈ 0.35 the photocarriers come overwhelmingly from the tunneling channel in the toy model. Fitted thresholds are still biased by about 25%.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: S9C, Fig. S16g,h
- **Would settle it:** Fitting the data with a model integrated over the measured pulse and beam profiles.

## Group E summary

- Verdicts: 6 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-08 (headline); E-09 (F-04)
- Registry changes made in this phase: none
