# Phase 3: Group D: Comparison of model and data

### D-01: Calculations capture the anisotropy

**Claim (verbatim).** "Microscopic calculations of the stiffness tensor capture the observed anisotropy driven by the interplay of Zeeman and orbital Fulde-Ferrell effects." (Abstract)

**Internal evidence.** The model curves follow the onset and shape of the parallel and perpendicular data of the 0° and 45° devices after each is rescaled. The data anisotropy is about four (0°) and two (45°) times that predicted (p.7), and is matched by the fitted factor γ⊥ = 4γ∥ (SI VIII). Zeeman only, orbital only and combined curves nearly coincide (Fig. 4), so the data do not show an interplay. The 90° device is not compared.

**Literature.** Ref. [29] states that the clean model used in Ref. [28] described those data only qualitatively, because it neglected disorder [C-002].

**Alternatives.** Disorder, a gapped-phase anisotropy or device variation (B-06) could set the size of the anisotropy.

**Standard practice.** Discrimination between mechanisms needs distinct predictions (P-11).

**Strongest reading.** The calculations give an anisotropy of the right sign with a similar field shape, but not its size, and do not single out the combination.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4; p.7; SI VIII
- **Would settle it:** A prediction of both components with one common scale factor and disorder included.
- **Summary:** Size of anisotropy is fitted; interplay is not discriminated.

### D-02: Combination describes data most accurately

**Claim (verbatim).** "We demonstrate that the electrodynamics of these systems is most accurately described by a combination of both Zeeman and orbital mechanisms" (p.1)

**Internal evidence.** p.7 says the combined model "yields also a similar fit". No misfit values are given. In Fig. 4 the three line styles overlap over most of the range and the combined curve has more free parameters (Bc1, Bc2, Teff against Bc, Teff). The two abrupt drops predicted by the combined model (Fig. 3k) are not resolved in the data.

**Literature.** Not needed.

**Alternatives.** Either mechanism alone fits equally. A physical argument could favour including orbital effects: Zeeman only needs g = 35–40, well above the 3–11 quoted for such wells in Ref. [28] [C-001]; this argues against Zeeman only, not for the combination over orbital only.

**Standard practice.** A model comparison with stated residuals and parameter counts (P-11).

**Strongest reading.** A combined model is compatible with the data; so is an orbital-only model.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p.7; Fig. 4; C-001
- **Would settle it:** Report residuals for the three fits, or find a regime (two onsets) where they differ.
- **Summary:** All three scenarios fit similarly by the paper's own account.

### D-03: Response at 45 degrees is the average

**Claim (verbatim).** "In the intermediate 45◦ (blue) and 135◦ (red) cases, the response along the wire’s direction corresponds approximately to the average of the main tensor components (// and ⊥ to the field)." (p.7)

**Internal evidence.** Fig. 4(a) at 0.15 T: parallel −0.35 %, perpendicular −2.45 %, average −1.4 %; the 45°/135° data are at −2.35 ± 0.05 %, close to the perpendicular value. Below about 0.1 T the average holds. The data step from about −1.6 to −2.2 % near 0.11 T. In Fig. 4(b) the data (−2.4 %) also exceed the model (−2.0 %). The model curves do equal the average; the data do not.

**Literature.** Not needed.

**Alternatives.** A field-compensation or vortex event near 0.11 T, or a state whose stiffness is not a simple tensor in the field frame (finite momentum depends on field direction). Neither is examined.

**Standard practice.** The departure should be reported (P-6).

**Strongest reading.** The average rule holds up to about 0.1 T.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4(a,b)
- **Would settle it:** Fine field sweeps at 45° through 0.11 T, repeated after separate cool-downs.
- **Summary:** Above about 0.11 T the 45° data of the 0° device sit far from the average.

### D-04: Zeeman-only fit values

**Claim (verbatim).** "For purely Zeeman-driven BFS, we find that an isotropic g-factor of g =35 (=39.5) for resonator a (b) yields a critical field of Bc =0.079 T (=0.07 T) and provides a good qualitative fit to the data" (p.7)

**Internal evidence.** Arithmetic checks: Bc = 2Δ0/(g µB) gives 0.079 and 0.070 T. No uncertainties.

**Literature.** Ref. [28] quotes 3–11 for g in similar wells [C-001].

**Alternatives.** A g of 35–40 more likely signals that a Zeeman-only picture is wrong than that it is the material value; the paper does not discuss this.

**Standard practice.** Fitted values should be compared with independent ones.

**Strongest reading.** A qualitative fit is possible only with an implausibly large g.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001; paper: p.7
- **Would settle it:** State that g is implausible, or measure g independently.
- **Summary:** Fit works numerically with g far above reported values.

### D-05: Combined fit values

**Claim (verbatim).** "With these values, g=5.47 (=5.88) and ηD =0.102 (=0.110) for an effective temperature Teff =176 mK." (p.7)

**Internal evidence.** The numbers are self-consistent: VD = 1.02 and VZ = 0.158 meV/T give Bc1 = 0.068 and Bc2 = 0.093 T. No uncertainties or correlations are given, and an orbital-only fit with VZ = 0 does as well, so g is not constrained. All scale with the unsourced Δ0.

**Literature.** Not needed.

**Alternatives.** Degeneracy between g and ηD.

**Standard practice.** Confidence intervals are expected (P-2).

**Strongest reading.** One parameter set that reproduces the curves.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.7; Fig. 4
- **Would settle it:** Show the misfit surface in (g, ηD).
- **Summary:** Values are consistent but not constrained by the data.

### D-06: Anisotropy larger than clean theory

**Claim (verbatim).** "the experimental data for resonator a (b) reveals an anisotropy magnitude roughly a factor of four (two) larger than predicted for a pristine system." (p.7)

**Internal evidence.** The clean curves of Fig. 3(k) give a perpendicular-to-parallel ratio of about 2; Fig. 4 data give about 5–9 (0°) and 3–5 (45°), consistent with the stated factors. The SI quotes only γ⊥ = 4γ∥.

**Literature.** Not needed.

**Alternatives.** Al depairing in the parallel signal would raise the true factor.

**Standard practice.** Stated as observed.

**Strongest reading.** As written, approximately.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; Fig. 3(k)
- **Summary:** Ratios read from the figures agree with the statement.

### D-07: Disorder explains the enhancement

**Claim (verbatim).** "Rather than a simple discrepancy, this enhancement highlights the critical role of disorder in gapless superconducting phases." (p.7)

**Internal evidence.** No disorder calculation is done; γ is defined from the data (D(B⊥) = γ D(B∥)). The text then says Ref. [29] established that scattering of zero-energy quasiparticles further suppresses the stiffness, strongly depending on direction.

**Literature.** Ref. [29] shows that disorder smooths the drop of the superfluid density, moves its onset to larger fields and widens the gapless range; in its Fig. 2 (Zeeman field, isotropic g) the difference between the perpendicular and parallel components shrinks as disorder increases, the opposite of the enhancement attributed to it [C-002]. Ref. [39] is a perspective on overdoped cuprates and does not treat this system or this effect [C-007].

**Alternatives.** Device or orientation variation (B-06: the factor differs between devices, four against two), Al contribution, or a different gap or g anisotropy.

**Standard practice.** A claim of mechanism needs a calculation or a disorder-varied measurement (P-10).

**Strongest reading.** The clean model does not give the measured anisotropy; why is open.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** C-002; C-007; paper: p.7, SI VIII
- **Would settle it:** Compute the disordered stiffness tensor, or compare wafers of different mobility.
- **Summary:** Neither the paper nor the cited works show a directional disorder enhancement.

### D-08: Excellent quantitative agreement

**Claim (verbatim).** "By incorporating this disorder-driven enhancement, the theoretical framework achieves excellent quantitative agreement with the experimental data" (p.7)

**Internal evidence.** With the parallel and perpendicular scales fitted separately, the 45°/135° curves, which are not separately scaled, miss the data: Fig. 4(a) at 0.15 T model −1.45 % against data −2.35 % (about 40 % short); Fig. 4(b) −2.0 % against −2.4 %. Fig. 4(b) perpendicular data stay near −3.3 % where the model rises to −2.8 %. The 90° device is omitted.

**Literature.** Not needed.

**Alternatives.** None applies: this is a direct comparison within Fig. 4.

**Standard practice.** Residuals or a goodness measure should accompany "quantitative" (P-11).

**Strongest reading.** Good agreement for the rescaled parallel and perpendicular curves over part of the field range.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4(a,b)
- **Would settle it:** Residuals for all curves with a common scale.
- **Summary:** Fig. 4 shows departures of up to about 40 % at 45°.

### D-09: Teff represents quasiparticle broadening

**Claim (verbatim).** "Temperature here is a parameter that controls the broadening of the transition due to thermal and microwave-induced quasiparticles" (p.7)

**Internal evidence.** The bath temperature of the field sweeps and the microwave power are not stated. Fig. S7(a,c) shows little change up to about 300 mK, and no power dependence is shown.

**Literature.** Ref. [29] shows that disorder alone broadens the onset [C-002].

**Alternatives.** Disorder broadening; spatial variation of gap or g.

**Standard practice.** A power sweep would test microwave-induced quasiparticles.

**Strongest reading.** Teff is an empirical broadening parameter.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI VI, Fig. S7; C-002
- **Would settle it:** Measure the onset width against power and bath temperature.
- **Summary:** Physical origin of the broadening is not tested.

## Group D summary

- Verdicts: 1 Supported, 5 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02
- Registry changes made in this phase: none
