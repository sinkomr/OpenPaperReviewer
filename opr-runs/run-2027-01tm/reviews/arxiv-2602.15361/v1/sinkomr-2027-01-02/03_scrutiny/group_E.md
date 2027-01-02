# Group E: AHE scaling, strain tuning and outlook

### E-01: Distinct scaling of relaxed film

**Claim (verbatim).** "for 𝜌DD < 0.6, the coherently strained films (t = 10 and 20 nm) and the strain-relaxed film (t = 60 nm) exhibit distinct scaling" (Sec. III.C, p. 11, Fig. 8(a))

**Internal evidence.** Digitised Fig. 8: at ρ' near 0.38 the 60 nm curve is lower by about 0.1-0.14, consistent with the quoted 0.104; 10 and 20 nm overlap.

**Literature.** Haham et al. find that normalised coefficient curves of films 6-90 nm thick collapse [C-001].

**Alternatives.** The offset depends on ρ0, fixed by a sign change sampled by few points, and on dividing by no magnetisation (E-02). Rescaling ρ' of the 60 nm data by 1.04 narrows but does not remove the gap in my test.

**Standard practice.** Uncertainty on ρ0 and replicate films (P-15).

**Strongest reading.** The plotted 60 nm curve differs modestly from the 10 and 20 nm curves. "Strain-relaxed" is judged under A-04.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 8(a)
- **Summary:** The 60 nm curve lies visibly to the low-ρ side of the other two; its cause is judged under E-05.

### E-02: Scaling law reproduces data

**Claim (verbatim).** "the data are well reproduced by the scaling relation in Eq. (4), indicating that the AHE in SRO (111) films has a common origin arising from a combination of the Karplus-Luttinger and side-jump mechanisms." (Sec. III.C, p. 11, Figs. 8(b),(c))

**Internal evidence.** Digitised data reproduce the quoted fits (rms residual 0.04 and 0.06 in ρ'xy). The curves miss the minimum (-0.96, -0.92 against -1) systematically. At ρ' = 1, where ρ'xy is zero by definition, Eq. (4) with the quoted parameters gives +0.36 (60 nm) and +0.29; the fitted curves cross zero near 0.94-0.95. Only a1/Δ², a2/Δ² and a3 are determined: multiplying a1, a2 and Δ² by one factor leaves Eq. (4) unchanged, so the four quoted parameters are not unique, and no uncertainties are given. a1/Δ² is -12.1 for both groups, although a1 itself is quoted as -5.44 and -19.44.

**Literature.** Haham et al. first form Rs = ρAHE/M⊥ and fit Rs = ρ²B/(Δ² + (ħ/τ)²) + Cρ² [C-001]. The paper applies the same form to the remanent ρxy, which still contains M(T).

**Alternatives.** Any two-term form with opposite signs and one decaying term gives a sign-changing dip; a model with an added skew term (∝ρ) fits better (rms about 0.03 and 0.045).

**Standard practice.** Fit the coefficient, include or justify dropping skew scattering, quote uncertainties (P-16).

**Strongest reading.** A two-term expression of this shape describes the normalised data approximately. That is not a test of the mechanisms.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. (4); paper: Figs. 8(b),(c); C-001
- **Would settle it:** Refit ρxy/M(T) with the three identifiable parameters, with and without a skew term, and report covariances.
- **Summary:** Eq. (4) was derived for the coefficient Rs = ρAHE/M, but is fitted to the remanent resistivity without dividing by M.

### E-03: Separation of intrinsic and extrinsic AHE

**Claim (verbatim).** "Hall-effect measurements and temperature scaling separate intrinsic (Karplus–Luttinger) and extrinsic (side-jump) contributions to the anomalous Hall effect" (Abstract; Sec. IV)

**Internal evidence.** Fig. 8(d) shows a coefficient ratio, not contributions in physical units; ρxy is divided by its own maximum, and no magnitudes of it are tabulated.

**Literature.** The two-mechanism model follows Haham et al. [C-001], applied there to Rs.

**Alternatives.** Skew scattering (listed by the paper at p. 11 and then omitted), temperature dependence of M and of the band structure. With an added linear term the ratio at low ρ rises from 2.6 (60 nm) and 1.9 (10+20 nm) to between 4 and 5 for both, in two independent digitisations of Fig. 8.

**Authors' best reply.** Haham et al. expect skew scattering to dominate only above 10^6 Ω⁻¹cm⁻¹ [C-001], about five times the 60 nm film's conductivity at 2 K, and fit without it. The paper does not make this argument, dividing by M is still missing, and the abstract drops the caveat of p. 12.

**Standard practice.** Model comparison (P-16). The paper states that microscopic attribution remains open (p. 12), but the abstract and conclusion say the contributions are separated.

**Strongest reading.** Under an assumed two-term model without skew scattering, the data can be decomposed into two terms of opposite sign.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. (4); paper: Fig. 8(d); C-001
- **Would settle it:** The refit of E-02, with model comparison.
- **Summary:** Only a model-dependent decomposition of a normalised, magnetisation-weighted signal is obtained.

### E-04: KL grows on cooling

**Claim (verbatim).** "In both cases, the contribution from the Karplus-Luttinger term becomes more dominant with decreasing temperature." (Sec. III.C, p. 12, Fig. 8(d))

**Internal evidence.** The ratio |a1/(Δ² + a2ρ'²)|/a3 falls with ρ' whenever a2 > 0. Recomputed at ρ' = 0: 2.63 and 1.92; at ρ' = 1: 0.92 and 0.95, matching Fig. 8(d).

**Literature.** Haham et al. describe the same decay of the K-L term with scattering rate [C-001].

**Alternatives.** A different decomposition would give a different trend.

**Standard practice.** As E-02.

**Strongest reading.** Within the assumed model, the K-L to side-jump ratio is larger at low resistivity.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (4); paper: Fig. 8(d)
- **Would settle it:** As E-02.
- **Summary:** It is built into Eq. (4) for any positive a2, so it is a property of the model and not a finding from the data.

### E-05: Strain tunes the AHE balance

**Claim (verbatim).** "(111) epitaxial strain serves as a practical knob to tune the AHE mechanism balance in SRO (111)" (Sec. III.C, p. 12; Abstract; Sec. IV)

**Internal evidence.** Fig. 1 shows that the average lattice of the 60 nm film equals that of the coherent 20 nm film (A-04). The difference in Fig. 8 therefore occurs without a demonstrated difference in strain.

**Literature.** No outside source is needed.

**Alternatives.** Thickness, RRR (45.5 against 8-16), the two structural variants at 60 nm, M(T) shape (Fig. 4(a): M(140 K)/M(2 K) about 0.58 and 0.53 at 60 and 20 nm) and the choice of ρ0. None is excluded, and any can differ between 60 nm and 10-20 nm.

**Standard practice.** Vary strain at fixed thickness, for example with different substrates or a buffer (P-4). The paper states that microscopic origin is open (p. 12); it does not state that strain itself is confounded.

**Authors' best reply.** The 60 nm film is structurally different (split peaks, domains), and that difference is itself a product of epitaxy. That would not show that strain is a knob: thickness, not strain, was varied.

**Strongest reading.** The fitted AHE curve of the 60 nm film differs from those of the 10 and 20 nm films. The cause is not identified, and the data shown argue against average strain.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** A-04, E-03
- **Basis:** paper: Fig. 1(a); paper: Fig. 1(b); paper: Fig. 8
- **Would settle it:** Films of one thickness at measured, different strain states.
- **Summary:** The films compared show no difference in average strain, so the data do not show that strain causes their different AHE curves.

### E-06: Platform for devices

**Claim (verbatim).** "Together, these results position SRO (111) as a materials platform for (111)-oriented oxide heterostructures and spin-topological devices." (Sec. IV, p. 12)

**Internal evidence.** None beyond film quality.

**Literature.** The paper cites predictions for (111) bilayers ([18], not opened); they are not tested here.

**Alternatives.** Not applicable.

**Standard practice.** An outlook worded as a prospect.

**Strongest reading.** The films are a candidate starting point. It becomes testable with a named device property and target.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV
- **Would settle it:** A demonstrated heterostructure or a stated figure of merit.
- **Summary:** No heterostructure, device or device-relevant figure of merit is given.

## Group E summary

- Verdicts: 1 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
