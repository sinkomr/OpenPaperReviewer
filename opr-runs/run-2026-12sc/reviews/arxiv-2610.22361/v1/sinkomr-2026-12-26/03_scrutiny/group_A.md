# Phase 3: Group A, Normal state and sample regime

### A-01: Two-band magnetotransport fixes the normal-state carriers

**Check.** At 10 K the printed values give RH = -6.9e-10 m3/C (-5.8 nOhm m at 8.5 T) and a magnetoresistance of about 3% at 8.5 T, both as in Fig. S1; the ratio is flat from 10 to 50 K. Compensation is imposed; the paper cites [26] and [31] for it, and the abstracts read here [C-006], [C-007] do not state it. Extrapolation below 10 K is a mild step. The abstract's statement that the mobilities determine the normal-state electronic degrees of freedom holds within this model. No uncertainties on n or the mobilities are printed.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S1; paper: Fig. 1(b)
- **Summary:** Recomputed Hall resistivity and magnetoresistance at 10 K match Fig. S1; compensation is an imposed, stated assumption.

### A-02: Wiedemann-Franz recovery fixes the electronic thermal conductivity

**Check.** Fig. 1(c) shows Lxx/L0 falling from 1.11 at 10 K to about 1.0 at 2-3 K, so the estimate is sound for the normal state. At 10 K Fig. S3 gives a conductivity about 10% below the two-band value of Fig. S1, which is worth reconciling.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1(c); paper: Fig. S3
- **Summary:** Lxx/L0 approaches 1 near 2 K at 9 T.

### A-03: Constant normal-state thermal Hall prefactor

**Claim (verbatim).** "In the normal state, κxy /(µ0 HT ) = −λ0 is field- and temperature-independent [34], with λ0 ≈ 1.6 × 10−3 W K−2 m−1 T−1 , and the transverse Lorenz ratio remains close to L0" (p. 3; Fig. 1(c), Fig. 2)

**Internal evidence.** Normal-state points of Figs. 2(a,b) give 1.3-1.7e-3 W K-2 m-1 T-1. Fig. 1(c) has Lxy/L0 between 0.70 and 0.95, so constancy holds at the 20% level and "close to L0" is loose.

**Literature.** [34] is a textbook and was not opened.

**Alternatives.** Scatter in the small transverse signal.

**Standard practice.** Uncertainties on λ0 and Lxy would let the statement be tested (P-2).

**Strongest reading.** A λ0 of about 1.6e-3, constant to roughly 20% over the range shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(c); paper: Fig. S3
- **Would settle it:** Error bars on κxy/(HT) above Tc.
- **Summary:** λ0 has the stated size, but the transverse Lorenz ratio ranges from 0.70 to 0.95 and varies with temperature.

### A-04: Predicted prefactor agrees with the measured one

**Claim (verbatim).** "predicts λ0 ≈ 1.7 × 10−3 W K−2 m−1 T−1 , in excellent agreement with the value λ0 ≈ 1.6 × 10−3 W K−2 m−1 T−1 measured directly from κxy(n)" (SM item 3, Eq. (10))

**Internal evidence.** Recomputed: (Lxy/L0)(0.30 W K-2 m-1)(84 cm2/Vs) = 1.75e-3 for 0.7, 2.13e-3 for 0.85. The SM quotes 0.7-0.85 and uses 0.7 here; its RH = -5e-10 m3/C from Eq. (11) needs about 0.87 (0.7 gives -6.2e-10).

**Literature.** Not needed.

**Alternatives.** None.

**Standard practice.** Use one value with an uncertainty (P-2).

**Strongest reading.** Agreement within about 30%.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (10); paper: Fig. 1(c)
- **Would settle it:** One stated Lxy/L0 with uncertainty, used in both equations.
- **Summary:** Agreement depends on taking the lowest Lorenz ratio; other values in the quoted range give up to 2.1e-3.

### A-05: Band mass and scattering-time ratios

**Claim (verbatim).** "This confirms that the electron sheets (which carry predominantly Ce 4f character near Γ) are nearly five times heavier than the hole sheets in an effective two-band model." (SM item 2, Eqs. (8), (9))

**Internal evidence.** A zero-field heat capacity gives two weights, 0.83 and 0.18, not which carrier owns which. That labelling comes from the κxy argument (p. 2: "assignments are established by κxy below"), so Eq. (8) restates it. With n = 1.8e21 cm-3 and γn = 28.1, the weights imply m* of about 37 and 8 electron masses (calculation: m* = 3ħ²γ_V/(kB² kF), molar volume from a = 7.53 Å). These are not compared with quantum-oscillation masses.

**Literature.** The band calculation [C-007] lists a large multiply connected hole sheet besides several electron sheets; only its abstract was read. Quantum oscillations [C-006] were read as abstract only.

**Alternatives.** Heavy mass on the hole side if the assignment were reversed.

**Standard practice.** Compare with cyclotron masses, as the cited oscillation study allows.

**Strongest reading.** If the assignment is granted, the ratio of effective Sommerfeld weights is about 0.22. p. 2 says the assignments come from κxy, so rewording "confirms" as "implies" leaves the conclusions standing.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table S1; paper: Eq. (8); C-007
- **Would settle it:** Sheet-resolved masses from quantum oscillations or photoemission set against the 37 and 8 electron masses implied here.
- **Summary:** The specific-heat weights are assigned to electron and hole bands by assumption, so the mass ratio confirms nothing independently.

### A-06: Crystals are in the moderately dirty limit

**Claim (verbatim).** "Both carrier sheets therefore operate in the moderately dirty limit (ℓi ≤ ξ0 ), consistent with the residual resistivity ratio RRR = 5–8." (SM item 2)

**Internal evidence.** kF = (3π²·1.8e27 m-3)^(1/3) = 3.76e9 m-1 (3.76 nm-1; the paper prints "3.8 nm"). ℓ = ħkFµ/e = (1.055e-34)(3.76e9)(0.0254)/(1.602e-19) = 6.3e-8 m = 63 nm for electrons and 42 nm for holes. ξ0 = sqrt(Φ0/(2π·6.5 T)) = 7.1 nm, as printed. So ℓ/ξ0 is about 9 and 6: the clean side. The printed 6.3 and 4.2 nm are smaller by a factor of ten.

**Literature.** Not needed: the calculation uses the paper's numbers.

**Alternatives.** A much larger true carrier density would raise kF and lengthen ℓ further, not shorten it.

**Standard practice.** Length scales should be recomputed (P-10). A ξ0 built from the heavy-band velocity would be shorter still.

**Strongest reading.** The crystals are in the clean limit by the paper's own parameters.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: SM item 2 (n, mobilities, Hc2); paper: main text p. 3
- **Would settle it:** Recomputed mean free paths; an independent estimate from the residual resistivity of the measured bar.
- **Summary:** The printed density and mobilities give mean free paths of 63 and 42 nm, ten times the printed values and well above ξ0.

### A-07: Scattering time is pinned below Tc

**Claim (verbatim).** "elastic impurity scattering dominates the normal-state relaxation rate, pinning τi below Tc so that the temperature evolution of κxy /T at fixed field is governed by the BQP freeze-out Ri (T )." (p. 3)

**Internal evidence.** The sentence argues from the dirty limit, which the paper's numbers contradict (A-06). RRR of 5-8 and Lxx/L0 near 1 at 2 K (Fig. 1(c), 9 T) do support elastic scattering dominating the normal-state rate, whatever ℓ/ξ0 is. Neither constrains scattering in the vortex state below Tc, and p. 4 itself names a field-dependent τi as a possible source of the H|H| term.

**Literature.** In CeCoIn5 the low-field κxy peak was traced to a steep rise of the quasiparticle mean free path below Tc [C-010]; in Ba1-xKxFe2As2 the mean free path was extracted from κxx(H) and found to grow below Tc [C-011]. Both are different materials with clean crystals.

**Alternatives.** Band-dependent growth of τ below Tc would change the electron-hole balance and could give a sign change without the assumed gap hierarchy.

**Standard practice.** Extract τ(T) from κxx(H) or microwave conductivity (P-9).

**Strongest reading.** Elastic scattering dominates the normal-state rate; constant τ in the mixed state is a working assumption.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: SM item 2; C-010; C-011
- **Would settle it:** Quasiparticle lifetime below Tc, per band, from κxx(H) fits or microwave surface impedance.
- **Summary:** Elastic scattering plausibly dominates above Tc, but the dirty-limit argument is wrong and no lifetime below Tc, in the vortex state, is measured.

## Group A summary

- Verdicts: 2 Supported, 2 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02, A-06, A-07
- Registry changes made in this phase: none
