# Phase 3: Group D, Coupling model

### D-01: Lowest-order allowed coupling of Mz, Pz, M-perp and Q

**Claim (verbatim).** "The lowest order term coupling these components, which satisfies the constraints within the allowed symmetries of the crystal has the form" (Results, p. 8)

**Internal evidence (derivation).** Under inversion Pz and Q change sign, M does not: the product is even. Each of Mz M⊥ is time-odd once, so their product is even. In D6h, M⊥·Q transforms as A1u, Pz as A2u, Mz as A2g; A2g x A2u x A1u = A1g.

**Literature.** Not needed.

**Alternatives.** Other terms of the same order, such as Q²Mz² and Q²Pz², couple Q to only one order parameter.

**Standard practice.** Symmetry analysis; the full expansion is in the unavailable supplement.

**Strongest reading.** As written, for coupling all four components.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The quadrilinear term is invariant under the parent group.

### D-02: In bulk no phonon-driven effect should occur

**Claim (verbatim).** "In this case, ΔΦ = 0, and no phonon-driven effect should be present, as we observe in our experimental measurements." (Results, p. 8)

**Internal evidence.** The quadrilinear term vanishes for Pz = 0. The paper itself mentions biquadratic couplings of the IR mode to P and M (p. 10), which do not need static Pz.

**Literature.** Not needed.

**Alternatives.** The bulk and unstrained null must then mean those terms are small, which is not quantified.

**Standard practice.** State all symmetry-allowed terms to the order used.

**Strongest reading.** This particular term does not act when Pz = 0.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: pp. 8, 10
- **Would settle it:** Estimate of the biquadratic terms for bulk and strained film.
- **Summary:** Biquadratic Q²M² and Q²P² terms are allowed in bulk, so a phonon-driven effect is not forbidden there.

### D-03: Strain-enabled bilinear dynamical magnetoelectric coupling

**Claim (verbatim).** "This form suggests an effective coupling between the z-axis magnetization and polarization which can be driven by activating the IR phonons: a dynamical magnetoelectric effect." (Results, p. 8)

**Internal evidence.** η′ = η(M⊥·Q). (i) In equilibrium the film is described as easy-axis, so M⊥ = 0 to leading order; no canting is measured (no in-plane MOKE). (ii) Q is a 17.4 THz oscillation: unless M⊥ oscillates in phase at 17.4 THz, the average of M⊥·Q over a period is zero, so η′ gives no quasi-static force on Pz or Mz. p. 9 says the canting arises through a coupling between M⊥ and Q, so the paper does intend M⊥ to follow Q; it does not show that spins can follow a 17.4 THz drive (my judgement is that this response would be strongly suppressed), and an induced M⊥ ∝ Q would give a term of higher order (∝ η²Q²), not the bilinear η′ with fixed coefficient. (iii) Q is driven by a 0.4 ps pulse and, on the paper's own fast time scale, is gone by about 2 ps, yet p. 9 says the coupling is introduced by light-induced strain at long times, when Q = 0 and hence η′ = 0. These are derivations from the printed equation.

**Literature.** No cited work opened establishes this coupling.

**Alternatives.** Heating reducing M (C-05), with independent strain or χ(2) changes raising SHG, gives an anticorrelation of SHG and Kerr signals with no coupling; biquadratic Q²M² and Q²P terms (rectified) also give simultaneous changes.

**Standard practice.** Direct evidence of coupling, such as switching or field control of one order by the other, or measured canting (P-13).

**Strongest reading.** A quadrilinear invariant exists (D-01). That it operates, and produces the observed changes, is not shown.

**Possible reply.** The canting is induced by the phonon (p. 9), so M⊥·Q ∝ Q² has a non-zero average; and the supplement's extended model may include rectified terms. Neither the spin response at 17.4 THz nor the canting is shown, the supplement was not supplied, and at long delays, where Q = 0, the coupling still vanishes.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: pp. 8-9
- **Would settle it:** A derivation with a non-zero cycle-averaged coupling, plus a measurement of M⊥ or of P-M cross-control.
- **Summary:** η′ contains M⊥·Q: the required canting is neither measured nor shown to follow a 17.4 THz phonon, and vanishes once the phonon has decayed.

### D-04: Measured Mz/M0 and Pz/P0 values in Fig. 5b

**Claim (verbatim).** "To verify this model, we plot the experimentally measured total magnetization (Mz/M0) against the total polarization (Pz/P0) as a function of fluence, up to 35 mJ/cm2 (Fig. 5b, purple markers)." (Results, p. 9; Fig. 5b)

**Internal evidence (calculation).** Methods give θ linear in M, and Fig. 3a labels Δθ/θ0 as ΔM/M0, so Mz/M0 = 1 + Δθ/θ0. At 35 mJ/cm2 the Fig. 5a fits give Δθ/θ0 ≈ -0.33 (11 ps) and -0.23 (2 ps), so Mz/M0 ≈ 0.67 and 0.77. Fig. 5b's lowest points are 0.82 and 0.88. Those equal √0.67 = 0.82 and √0.77 = 0.88. The abscissa matches √(I/I0): √1.28 = 1.13 and √1.039 = 1.019. It appears that the square root, right for an intensity, was applied to the Kerr angle too; this is an inference from the values. Reading uncertainty is about ±0.005 in Fig. 5b and ±0.02 in Δθ/θ0, far smaller than the 0.11-0.15 gap. With 0.67, the late points fall below the lower limit of the ā = -3.61 curve (about 0.715).

**Literature.** Not needed.

**Alternatives.** An ellipticity correction (eqs. 12-17) could rescale δM, and the Methods defer such an analysis to the supplement. None is stated for Fig. 5b, and p. 5 equates rotation with magnetization, with changes "up to ~40%" (p. 7).

**Possible reply.** Fig. 5b plots an ellipticity-corrected magnetization. That would conflict with the equivalence on p. 5, but cannot be excluded without the supplement. The SHG rise and Kerr fall with fluence (Fig. 5a) survive either way; the quantitative model test must be redone.

**Standard practice.** State the conversion from signals to Mz/M0 and Pz/P0 (P-17).

**Strongest reading.** SHG and Kerr signals change together with fluence; the plotted magnetization scale is wrong or undocumented.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 5a, 5b; pp. 5, 17-19
- **Would settle it:** The conversion used, and a refit of ā with Mz/M0 = 1 + δM.
- **Summary:** Plotted Mz/M0 values are about half the Kerr changes of Fig. 5a that they are said to come from.

### D-05: Mz falls linearly with Pz at both delays

**Claim (verbatim).** "We see a linear correlation, where the enhancement of Pz corresponds to a linearly decreasing Mz, consistent for both short- and long-time delays (light and dark purple, respectively)." (Results, p. 9; Fig. 5b)

**Internal evidence.** The early (light) points are consistent with a line within large errors. The late (dark) points lie along the strongly curved ā = -3.61 line with Pz changing by at most 2%, comparable with the error bars, so linearity in Pz is not testable. Values inherit D-04. SHG at 0.3 and 4 ps is paired with MOKE at 2 and 11 ps, so the pairs are not simultaneous.

**Literature.** Not needed.

**Alternatives.** Any two monotonic functions of fluence plotted against each other give a smooth curve.

**Standard practice.** Simultaneous delays and the same fluences (P-22).

**Strongest reading.** Both signals change monotonically with fluence.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-04
- **Basis:** paper: Figs. 5a, 5b; p. 19
- **Would settle it:** SHG and MOKE at identical delays and fluences.
- **Summary:** Early points are roughly linear; late points follow a strongly curved model and use values in doubt.

### D-06: Early-delay barrier 0.72 meV: weak ferroelectric regime

**Claim (verbatim).** "Using known values for the magnetic anisotropy energy and the best fit value of 𝑎 ≈ −1, we find that ∆Ep ≈ 0.72 meV at early time-delays (Supplementary Information)." (Results, p. 9)

**Internal evidence.** ā ≈ -1 gives ΔEp = ā²ΔEκ/2 = 0.72 meV, so ΔEκ ≈ 1.44 meV. No source for ΔEκ is given in the main text. The fitted Mz values are those of D-04.

**Literature.** Zhang et al. [C-009] (abstract) assign the paraelectric nature from on-site and inter-site dipole energies; the ~1 meV value was not verified. The effective Hamiltonian of Ref. 37 [C-001] at 1.1% strain implies a single-site well depth of about 8 meV (interpolating F²/4G between -1% and -1.5% in its Supplementary Table 2), about ten times 0.72 meV. The two definitions may differ.

**Alternatives.** Not applicable.

**Standard practice.** Uncertainty on fitted parameters and stated inputs (P-3, P-4).

**Strongest reading.** A small fitted parameter for early delays within the paper's model.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-04
- **Basis:** paper: p. 9; C-001
- **Would settle it:** Refit with corrected data, stated ΔEκ and uncertainty.
- **Summary:** Fit uses the doubtful Mz values, has no uncertainty, and relies on an unavailable derivation.

### D-07: Long times: long-range ordered ferroelectric state

**Claim (verbatim).** "At long times, the build-up of light-induced strain introduces the dynamical magnetoelectric coupling that modifies the free energy landscape (as in Fig. 4b), driving the system into a long-range ordered ferroelectric state with strongly coupled ferroelectric and magnetic degrees of freedom." (Results, p. 9)

**Internal evidence.** The inference rests on one fit parameter (ā ≈ -3.6) from data with a Pz change of at most 2% and doubtful Mz values (D-04). No correlation length, domain or switching measurement is shown; Fig. 2 and Ref. 37 show nanometre-scale regions at equilibrium. 

**Calculation.** kT at 300 K = 25.9 meV > 9.3 meV. A barrier larger than the inter-site interaction (~1 meV, paper's figure, about 12 K) makes sites hard to flip but does not align them; ordering temperature is set by the interaction.

**Literature.** Ref. 37 [C-001] states that the applied strain "remains below the predicted threshold for achieving long-range ferroelectricity". That is for equilibrium; it does not exclude a light-induced state.

**Alternatives.** A 4-9% SHG rise from strain, temperature or optical-constant changes in a film that stays short-range ordered.

**Standard practice.** Scattering, microscopy or hysteretic switching to show long-range order (P-12).

**Strongest reading.** The pumped strained film shows a modest long-lasting increase of SHG.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** D-04
- **Basis:** paper: p. 9, Conclusions; C-001
- **Would settle it:** Time-resolved diffraction or SHG imaging of domain correlation length.
- **Summary:** No order is measured, and a 9 meV barrier below kT does not imply long-range order.

### D-08: Extended model fits all data quantitatively

**Check.** Only the statement is in the main text.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 10
- **Would settle it:** Supply the extended model, parameters and fits.
- **Summary:** The extended model and its fits are not available.

### D-09: Coupling acts like DMI: tunable canting

**Claim (verbatim).** "Here, the new dynamical coupling channel plays the same role, where the canting arises through a coupling between the in-plane components of M and Q and is therefore tunable with the phonon amplitude." (Results, p. 9)

**Internal evidence.** No in-plane magnetization probe; the argument follows from D-03.

**Literature.** Not checked.

**Alternatives.** As D-03.

**Standard practice.** Longitudinal or transverse MOKE, or diffraction, to see canting (P-13).

**Strongest reading.** A proposed analogy.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-03
- **Basis:** paper: p. 9
- **Would settle it:** In-plane magnetization measurement under pumping.
- **Summary:** Canting is never measured and the tunability follows only from the disputed coupling.

### D-10: Fig. 5 caption: early is dark, late is light

**Check.** Caption: early (dark), late (light). Text p. 9: "light and dark purple, respectively" for short and long delays; the light points follow the early-delay fit ā ≈ -1.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 5b caption; p. 9
- **Would settle it:** Correct the caption.
- **Summary:** Caption assigns dark to early; the text and the data assign dark to late.

### D-11: Paraelectric parent phase is P63mc

**Check.** The paper's own p. 16 gives the unstrained sample point group D6h; P63mc belongs to C6v. Ref. 37 [C-001] states the unstrained parent is centrosymmetric. The invariance argument uses the centrosymmetric group, so D-01 stands.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: pp. 8, 16; C-001
- **Would settle it:** Write P63/mmc.
- **Summary:** The paraelectric parent is centrosymmetric P63/mmc; P63mc is polar.

## Group D summary

- Verdicts: 1 Supported, 2 Partially Supported, 4 Unsupported, 3 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-01, D-03, D-04
- Registry changes made in this phase: none
