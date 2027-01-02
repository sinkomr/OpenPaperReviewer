# Group D: Field-dependent model results and interpretation

### D-01: Extended model and polarized dynamics

**Claim (verbatim).** "when extended to coupled Zeeman branches, accounts for the pronounced differences between their polarization-resolved dynamics" (Sec. V)

**Internal evidence.** Fig. 6c,d,f reproduces the main features of 6a,b,e. Only 9 T is shown and only as colour maps, with no line cuts, so quantitative agreement is hard to judge.

**Literature.** Spin-flip coupling with detailed balance is standard.

**Alternatives.** Different radiative rates or feeding of the two branches could also give an imbalance; the model assumes equal feeding.

**Standard practice.** Cuts and residuals at several fields (P-4) would be normal; optional for the qualitative claim.

**Strongest reading.** As written, qualitatively. The paper states the underestimate of σ- persistence (p. 7).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6
- **Summary:** At 9 T the simulation reproduces intensity imbalance, energy separation and faster σ- decay; the low-energy σ- misfit is stated.

### D-02: Effective exciton g-factors

**Claim (verbatim).** "yielding effective exciton g-factors on the quantum well between −1.07 and −1.56" (Abstract)

**Internal evidence.** g comes from ΔZ fitted in the steady-state model: for B, 0.69 meV at 9 T, |g| = 0.685/(0.05788 × 9) = 1.31. Three things disagree with this.
(1) The dashed lines of Fig. 6c,d, the time-resolved fit of the same sample and field, sit at 946.87 and 948.16 meV: ΔZ = 1.29 meV, |g| = 2.48. This series is absent from Fig. 8b and Table III.
(2) In Fig. 7 the fitted peaks are closer than the measured ones: fit/data = 0.96/2.21 meV (A), 1.44/2.26 (B), 1.55/2.31 (C), each ±0.2.
(3) The raw separation in Fig. 2b is 2.6 meV (an apparent |g| of 5).
The quoted ±0.02-0.05 are slope-fit errors only.

**Literature.** No GaSb-well exciton g-factor was found to compare with; the paper cites none.

**Alternatives.** The raw separation can exceed ΔZ through kinetics, which is why a model is reasonable. But then the model has to reproduce the separation, and the steady-state fits reach 43-67 % of it.

**Standard practice.** P-8, P-2: quote g with its dependence on the analysis.

**Strongest reading.** The effective g-factor is negative (σ+ lies lower). Its magnitude is model dependent; the paper's own analyses of Sample B give 1.3 and 2.5.

The sign convention rests on field reversal and is not independently calibrated.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 6c,d; paper: Fig. 7; paper: Fig. 8b; paper: Table III; paper: Fig. 2b
- **Would settle it:** A fit that reproduces the measured σ+/σ- peak positions and agrees between steady-state and time-resolved data.
- **Summary:** Negative sign holds; the magnitude does not: the same sample's time-resolved fit implies 2.5, and the steady-state fits under-reproduce the measured splitting.

### D-03: Spin-flip times

**Claim (verbatim).** "spin-flip times of 0.2-0.6 ns" (Abstract; Sec. IV; Fig. 8f)

**Internal evidence.** 1/γs falls from about 0.6 to 0.22 ns with field (Fig. 8f), plotted with fit error bars of a few per cent or less. No correlation with ΔZ is given. The paper calls γs an effective rate (p. 6) and states that one energy-independent τs may transfer population too efficiently at the lowest energies (p. 10). The instrument response in Fig. 5c is roughly 0.4 ns wide. The upward rate is γs·exp(-ΔZ/kT) (Eq. 11): at 4 K and 9 T the factor is 0.024 with ΔZ = 1.29 meV (Fig. 6) and 0.14 with 0.69 meV (Fig. 8b), so carrying τs into the steady-state fits is a concern for D-04.

**Literature.** The paper cites GaAs values of 10-100 ps and longer channel times; not opened here.

**Alternatives.** Unequal branch loss rates or feeding, or energy-dependent τs (which the paper raises), can trade against γs.

**Standard practice.** P-2, P-10. Excitation is linearly polarized and non-resonant, so no spin is prepared.

**Strongest reading.** As written: effective inter-branch times of a model with equal feeding and one energy-independent rate, which is how the paper presents them.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 8f; paper: Fig. 6; paper: Fig. 5c; paper: Sec. IV, p. 11
- **Would settle it:** Correlation with ΔZ and sensitivity to the response function, ideally with polarized excitation.
- **Summary:** Effective model times with fit error bars and a stated limitation; the errors do not include model or splitting uncertainty.

### D-04: Steady-state reproduction across structures

**Claim (verbatim).** "With kinetic parameters constrained by time-resolved measurements, the model also reproduces the steady-state spectra across different well structures" (Abstract)

**Internal evidence.** Fig. 7 follows each line near its maximum over two to three decades. Against that: only γhop(Eg) and τs are stated to be carried over (pp. 8 and 10); E0, E1, ΔD and ΔZ are refitted for each sample and field (Fig. 8), and the free set is not listed. For B the refitted E0 and E1 differ from the time-resolved values (3.5 vs 3.14 meV, 2.05 vs 1.85 meV at 0 T). The 9 T peak separations are 0.96, 1.44, 1.55 meV in the fits against 2.2-2.3 meV in the data. Low-energy tails lie well above the curves. A and C have no time-resolved magneto data against which the carried-over values could be tested.

**Literature.** Not applicable.

**Alternatives.** A flexible sigmoidal-DOS line shape can follow a single asymmetric peak whatever the kinetics.

**Standard practice.** P-4, P-5.

**Strongest reading.** The model's line shape can be fitted to the steady-state peaks of A-C with two rates fixed from Sample B.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 7; paper: Fig. 8d,e; paper: Sec. III.D
- **Would settle it:** Steady-state predictions with the time-resolved parameters held fixed, with a list of free parameters and residuals.
- **Summary:** Line shapes are followed near the maxima, but most parameters are refitted per sample and field and the 9 T peak splitting is missed by a third to more than half.

### D-05: Persistence of low-energy σ- emission

**Claim (verbatim).** "the persistence of low-energy emission in the weaker Zeeman branch suggests that spin relaxation may become less efficient in more strongly localized states" (Sec. V)

**Internal evidence.** The simulation underestimates late low-energy σ- intensity (p. 7).

**Literature.** The cited works concern GaAs-family wells; not opened.

**Alternatives.** Errors in ΔZ (see D-02), in the feeding scheme, or imperfect polarization separation would give a similar misfit; none is excluded.

**Standard practice.** Refit with τs(E) and compare (P-3).

**Strongest reading.** The single-τs model fails for late low-energy σ- emission.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6b,d; paper: Sec. IV
- **Would settle it:** A fit with an energy-dependent τs.
- **Summary:** The misfit is real; energy-dependent spin relaxation is one untested explanation, stated tentatively.

### D-06: Reduced mass

**Claim (verbatim).** "m∗ = 0.059–0.066 m0 , the latter within the 0.052–0.077 m0 range previously obtained from magnetoluminescence of GaSb/AlGaSb QWs of comparable thickness [31]" (Sec. III.D)

**Internal evidence.** Eq. 14 with m* = 0.066 and l0 = 24 nm gives 6.15 meV at 9 T, matching Fig. 8a. The ±0.001 uncertainties are fit statistics.

**Literature.** Ref. [31]'s abstract confirms magnetoluminescence of 5-40 ML GaSb wells and a reduced mass depending on width [C-004]; no numbers. No open copy was found.

**Alternatives.** Eq. 14 omits the electron-hole interaction, which changes the fitted mass.

**Standard practice.** P-9.

**Strongest reading.** Effective masses of this two-parameter parametrization.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-004
- **Would settle it:** The full text of Ref. [31].
- **Summary:** The cited abstract confirms a width-dependent reduced mass was deduced but gives no range.

### D-07: Range of confinement lengths

**Check.** Table III lists l0 = 22 ± 1, 24 ± 1, 29 ± 1 nm. The upper limit 38 nm may come from a fit that is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table III
- **Would settle it:** A corrected range, or the fit that gave 38 nm.
- **Summary:** Table III gives 22, 24 and 29 nm; no 38 nm value appears.

### D-08: Comparable lateral localization

**Claim (verbatim).** "The similar scale of the extracted confinement lengths across the three samples indicates broadly comparable lateral localization" (Sec. III.D)

**Internal evidence.** Eq. 14 is a single particle of mass m* in a parabola, so l0 absorbs whatever limits the wavefunction, including electron-hole attraction.

**Literature.** Ref. [30], which the paper cites, shows that localization reduces the diamagnetic shift relative to the free exciton, matters little when its range far exceeds the exciton Bohr radius, and that the unknown free-exciton shift limits the method [C-010].

**Alternatives.** Similar l0 may reflect similar exciton radii in three similar wells. Order of magnitude (recalled constants, not verified: ε ≈ 15.7, so a_B ≈ 0.053 nm × 15.7/0.06 ≈ 14 nm) puts the exciton size in the range of l0.

**Standard practice.** P-9.

**Strongest reading.** The three samples have similar diamagnetic response.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. 14; C-010
- **Would settle it:** Comparison with the free-exciton diamagnetic shift in an equivalent well, with Coulomb interaction.
- **Summary:** A fit without Coulomb interaction cannot separate disorder confinement from the exciton's own size.

### D-09: Zero-field Urbach energies

**Check.** Fig. 8d shows 2.29, 3.52 and 2.76 meV. The time-resolved value for B is 3.14 meV (see B-04).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 8d
- **Summary:** Matches the plotted values; they are steady-state fit outputs.

### D-10: Field dependence of E0

**Check.** A goes 2.29 to 2.20 to 2.27 meV; B and C fall to 3.08 and 2.41 meV. These are fitted parameters.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 8d
- **Summary:** Fig. 8d shows this for A and a persistent decrease for B and C.

### D-11: Smallest E0 in Sample A

**Claim (verbatim).** "Downhill relaxation may thus favor emission from a narrower range of localized states in Sample A, consistent with its smallest E0" (Sec. IV)

**Internal evidence.** E0 orders B > C > A while thickness orders A < B < C (Table I); A alone contains In.

**Literature.** Ref. [32] concerns GaAs wells; not opened.

**Alternatives.** Alloy composition, growth variation, the fractional monolayer in B (which the paper raises). One sample each.

**Standard practice.** P-3, P-7.

**Strongest reading.** A has the smallest fitted E0.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table I; paper: Fig. 8d
- **Would settle it:** Samples that vary thickness at fixed composition.
- **Summary:** Thickness, composition and fractional monolayer coverage all vary among three samples and E0 is not monotonic in thickness.

### D-12: Field reduces E1 by hindering transfer

**Claim (verbatim).** "These effects provide a possible microscopic origin for the decrease of E1" (Sec. IV)

**Internal evidence.** Fig. 8e: A decreases steadily; B (steady state) is nearly flat above 4 T; C falls to 1.30 meV at 5 T and rises to 1.40; B time-resolved falls to 1.58 and rises to 1.65.

**Literature.** Refs. [56], [57] concern GaAs-family wells; not opened.

**Alternatives.** Parameter correlation with E0 and τloss in the fit.

**Standard practice.** P-3, P-4.

**Strongest reading.** E1 is smaller at 9 T than at 0 T; the origin is offered as possible.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 8e
- **Would settle it:** An account of the rise of E1 above 5 T in two series.
- **Summary:** E1 falls overall, but rises again above about 5 T for Sample C and the time-resolved series, which the mechanism does not cover.

### D-13: Possible Γ-L contribution

**Claim (verbatim).** "states with increased L-valley character could provide an additional population reservoir or transfer pathway" (Sec. IV)

**Internal evidence.** None; the paper states it cannot distinguish this (p. 10).

**Literature.** Ref. [1] estimates an indirect-direct crossover near 6 nm for [100] GaSb wells, sensitive to the Γ-L separation used [C-008].

**Alternatives.** Traps or other slow reservoirs.

**Strongest reading.** As written, a possibility.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-008
- **Summary:** A hedged possibility with a stated limitation; the growth group's earlier work places the well crossover near these thicknesses.

## Group D summary

- Verdicts: 5 Supported, 5 Partially Supported, 2 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
