# Group E: Interpretation

### E-01: "coherent, reversible control"

**Claim (verbatim).** "Here we demonstrate coherent, reversible control of the CT energy in the canonical cuprate La2−x Srx CuO4 ." (p. 2)

**Internal evidence.** Reversibility: the CT shift decays to within errors of zero by about 1 ps (Fig. 4c,e). Coherence: not tested. From Fig. 4c at 10 mJ/cm² the fitted shift is about 74 meV at 0 ps and 18(5) meV at 0.5 ps. The pump pulse is 40 fs and the stated resolution 115 fs (Gaussian σ = 49 fs), so a signal that exists only while the field is on would be below 10⁻²⁰ of its peak at 0.5 ps. About a quarter remains. The fit model used by the authors (step plus single exponential, Supp. Note 4) has no field-following component at all. A decay time of about 0.35 ps follows from 74 → 18 meV in 0.5 ps (calculation, assuming a simple exponential).

**Literature.** Baykusheva et al. attribute the long-lived response to 1.55 eV pumping to real carriers: holon–doublon creation across the CT gap, recombining on 100–300 fs scales [C-001].

**Alternatives.** Photoexcited populations (with screening changes and electronic heating) produce a shift that rises with the pulse and decays afterwards, as observed. Nothing in the data separates a virtual, field-driven part from this.

**Reply from the paper.** The two population effects the paper names, reduced Ud and added holes, would both soften the exciton (p. 5–6), and the model peak hardens during the pulse and returns afterwards (Fig. 5b). The first argument does not cover every effect of excited carriers: the paper itself ascribes the surviving positive shift to populations (p. 6), so populations can evidently leave a hardening. The second does not test them, because the closed cluster shows no lasting change after the pulse.

**Standard practice.** P-10: a Floquet claim is normally supported by a signal that tracks a measured pump–probe cross-correlation, or by a dependence on polarization or detuning that populations would not share. None is shown. P-6.

**Strongest reading.** A transient, reversible shift of the CT RIXS feature was produced by the pump.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4c,e; Supp. Note 4; C-001
- **Would settle it:** Higher time resolution with a fit that includes a cross-correlation-shaped term, or pump-detuning and polarization dependence.
- **Summary:** The shift outlasts the pulse by far more than the resolution, and no measurement isolates a coherent part.

### E-02: slow tail ascribed to populations

**Claim (verbatim).** "The measured shift decays more slowly than the pump envelope (Fig. 4c,e), likely reflecting the relaxation of photoexcited populations after the pulse." (p. 6)

**Internal evidence.** The tail is visible in Fig. 4c,e and the authors hedge the explanation with "likely".

**Literature.** Consistent with the population dynamics reported in [C-001].

**Alternatives.** Heating of the lattice or spin system would also give a tail; the sentence does not exclude it and does not need to.

**Standard practice.** P-10.

**Strongest reading.** The part of the shift that survives after the pulse cannot be a field-following effect and probably comes from excited populations.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Reasonable, hedged reading; note that such populations would also contribute at 0 ps.

### E-03: photo-doping excluded by sign

**Claim (verbatim).** "The observed hardening of the CT exciton contrasts with the softening induced by equilibrium hole doping (Supplementary Note 2), suggesting that effective photo-doping cannot account for the transient response." (p. 4–5)

**Internal evidence.** Equilibrium hole doping lowers the CT energy (Supp. Fig. 6b), and the pump raises it.

**Literature.** [C-001] also argues against pump-induced doping using XAS.

**Alternatives.** The comparison excludes an added density of holes that acts like Sr doping. A pumped state holds electron–hole pairs at unchanged total charge, a different distribution from chemical doping, whose effect on this peak is not measured or calculated.

**Reply from the paper.** The sentence is hedged ("suggesting") and speaks of effective photo-doping, which the Discussion words as "an effective increase in hole concentration" (p. 6); screening of Ud is treated separately (p. 5). That leaves a caveat on this sentence. The wider question of excited carriers is counted under E-01.

**Standard practice.** P-5.

**Strongest reading.** The shift does not resemble that of added equilibrium holes.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4–6
- **Would settle it:** A calculation or measurement of the CT feature for a hot or photo-excited population without field, for example at later delays or with a different pump energy.
- **Summary:** Excludes chemical-doping-like behaviour, not the effects of a non-equilibrium carrier population.

### E-04: reduced Ud would soften the exciton

**Check.** No calculation is shown. The sign is supported by [C-001], which finds that the pump-induced Ud reduction closes the Mott gap consistently with a reduced CT gap. It addresses Ud alone, not all effects of excited carriers (E-03).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Direction agrees with the cited work.

### E-05: virtual-state sum causes the observed increase

**Claim (verbatim).** "At 800 nm, the pump is below the CT energy scale and the sum of the virtual states causes the observed increase in energy." (Fig. 5c caption)

**Internal evidence.** The caption applies the model mechanism to the observed shift. The experiment has no test that isolates virtual states (E-01).

**Literature.** The pump is below the CT peak of the parent compound (about 2 eV), but in doped La2−xSrxCuO4 optical weight moves from the CT excitation to a broad continuum below 1.5 eV [C-003, abstract]. Baykusheva et al. state that at x ≈ 0.095 the 1.55 eV pump excites carriers across the CT gap [C-001]. The abstract of [C-003] does not by itself give the absorption at 1.55 eV. The paper's own reading of the slow tail as photoexcited populations (p. 6) also means that the pump is absorbed, not only virtual.

**Reply from the paper.** The caption belongs to a model schematic, and F-04 supports dressing inside the model. The caption speaks of the observed increase, and Methods likewise says the experimentally observed hardening is primarily a Floquet effect, so the statement is about the experiment.

**Alternatives.** Real absorption, carrier population and heating (A-03), all of which can shift the feature.

**Standard practice.** P-5, P-10.

**Strongest reading.** In the three-band cluster model the hardening can be attributed to field dressing (F-04).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c,e; C-001; C-003
- **Would settle it:** Pump-photon-energy dependence across the CT scale, including a sign change expected for blue detuning.
- **Summary:** Nothing isolates virtual dressing in the observed shift, and the pump also leaves real excitations.

## Group E summary

- Verdicts: 2 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01
- Registry changes made in this phase: none
