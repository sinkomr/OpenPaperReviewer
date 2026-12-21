# Group C: Observables and matching procedure

### C-01: Lever-arm extraction

**Claim (verbatim).** "From this relation, ϵ was inferred at each applied gate voltage, and a linear fit of ϵ versus gate voltage offset" (p.3)

**Internal evidence.** The paper gives detailed balance, Γ_A→B/Γ_B→A = exp[−ΔE/(kB Teff)], ΔE = √(t² + ε²) "for small values of detuning", and a linear fit of ε against gate voltage. The values of t and Teff, and how they were obtained, are not given. Every lever arm scales with Teff, since ε = kB Teff ln(rate ratio) once t is known.

**Literature.** [15] (C-001) does not do a per-gate linear fit. It fits ln(Γ10/Γ01) for all five gates jointly with a TLF temperature model T_TLF^4 = T_MC^4 + κ V_DAQ (β = 3 fixed, κ fitted for three datasets, differing by a factor of 20), a tunnel coupling (1.30 [0.00, 2.90] µeV) and offsets, with 95% bounds from the χ² change. It assumes the TLF temperature is set only by T_MC and sensor conductance and says "other sources of heating ... may contribute to an effective TLF temperature elevated above the mixing chamber temperature". So the bounds are conditional on this model.

**Alternatives.** A different Teff model rescales all five λ together while the sensor-shift constraint does not rescale; the dipole magnitude would scale with it and, through the sensor constraint, the depth would shift. The ratios between the five lever arms do not rescale, so the lateral position is less exposed. The 95% bounds of [15] already include the fitted heating parameters, which are fitted jointly with the lever arms, so the open point is the form of the heating model, not the fitted values. The paper does not test this.

**Standard practice.** Lever arms should carry the uncertainty of the model that sets their scale (P-4, P-24). Only the 95% bounds of [15] are carried.

**Strongest reading.** The five lever arms are those of [15] under its thermal model; the paper's description simplifies the extraction and omits the model dependence of the scale.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-001; paper: p.3
- **Would settle it:** the localization repeated with the lever arms rescaled over a plausible Teff range (for example ±20%), or an independent determination of the TLF temperature.
- **Summary:** The lever-arm scale depends on a TLF temperature model the paper does not mention; it carries through to dipole and position.

### C-02: Matching the simulated and measured sensor shift

**Claim (verbatim).** "In our simulations, we determine the change in chemical potential at the sensing dot due to the fluctuating TLF and match this to an experimentally determined ∆µ." (p.3)

**Internal evidence.** The main text gives no value and no uncertainty for ∆µ; Appendix A mentions "200 µV [15]", which with αP = 0.053 eV/V is about 10.6 µeV. The tolerance used in matching the real data is never stated (the synthetic tests use 50 and 20 µV). Fig. 2(b) versus 2(c) shows that the lever arms alone leave the oxide and the top of the SiGe spacer and that the sensor shift narrows the region, so this constraint carries part of the vertical localization.

**Literature.** [15] (C-001) states "we infer an effective P gate-referred voltage dipole for the TLF of approximately 200 µV" and that the apparent amplitude varies with sensor slope, with temperature (through broadening of the Coulomb peak) and with aliasing. So the experimental value has no tight uncertainty in [15] either. 10.6 µeV agrees with the "few to about 10 µeV" amplitudes reported in [15].

**Alternatives.** A 20 to 30% change in the accepted ∆µ, or in αP, changes which dipole and depth combinations pass. Nothing in the paper excludes this.

**Standard practice.** A constraint should come with a value and an uncertainty (P-3, P-4). Here it comes with neither.

**Strongest reading.** The paper matches the simulated shift to about 200 µV (10.6 µeV) with an unstated tolerance.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p.3, Appendix A p.7, Fig. 2(b)(c); C-001
- **Would settle it:** the experimental value and tolerance actually used, and the localization repeated for ±30% on that value.
- **Summary:** One of the six constraints is used without a stated value or tolerance, and [15] gives only "approximately 200 µV".

### C-03: Interval-overlap consistency criterion

**Check.** The sentence is a plain statement of procedure, and Fig. 8 shows it being applied dataset by dataset. It is applied as written (a pass/fail overlap of two intervals per observable) and is not a likelihood or posterior; the consequences for the joint confidence of the result are assessed under D-04.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p.3, Fig. 8
- **Summary:** A clear procedure, applied as described in Fig. 8.

## Group C summary

- Verdicts: 1 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-02, C-03 (D-01, D-03, D-04, D-06, D-07)
- Registry changes made in this phase: none
