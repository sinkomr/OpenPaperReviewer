# Phase 3: Group C, Upper critical field

### C-01: Upward curvature

**Claim (verbatim).** "the experimental data exhibit a pronounced upward curvature at low temperatures, deviating significantly from the standard GL prediction" (III.d, p. 7; I; IV)

**Internal evidence.** The points bend upward in both orientations. They cover only T/Tc = 0.69-1 (H perp c, up to 3.5 T) and 0.56-1 (H || c, up to 2 T). 'At low temperatures' has no data behind it. The Fig. 4(a) inset shows at least one transition below the lowest plotted Hc2 point.

**Literature.** An independent study of 2H-NbSe1.8Te0.2 finds nearly linear Bc2(T) to about half Tc with a 50% criterion [C-002].

**Alternatives.** Criterion choice ('intersection') and transition broadening can produce curvature near Tc; the result is shown for one criterion only.

**Standard practice.** Show more than one criterion (P-11).

**Strongest reading.** With this criterion, Hc2(T) of these crystals curves upward between about 0.6 Tc and Tc.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4(a,b); C-002
- **Would settle it:** Hc2 down to 1.6 K in fields up to the 8 T available.
- **Summary:** The curvature is real in the plotted points but lies near Tc; there are no low-temperature data.

### C-02: Single band cannot describe the data

**Claim (verbatim).** "This model explains the data reasonably near Tc but fails highly towards lower temperature" (III.d, p. 7, Fig. 4)

**Internal evidence.** The single-band curves lie above the data between about 0.8 and 1 and below the two highest-field points. The slope used for WHH is not the slope of the data at Tc, which is much smaller; the description 'reasonably near Tc' is the reverse of what the insets show.

**Literature.** Orbital single-band theory gives no upward curvature.

**Alternatives.** See C-01.

**Standard practice.** State how the WHH slope was chosen.

**Strongest reading.** A single-band orbital curve cannot reproduce the plotted curvature.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4 insets
- **Summary:** WHH and GL curves miss the curvature, but the misfit is nearest Tc, not at low temperature.

### C-03: Two-band curve reproduces data

**Claim (verbatim).** "Two-band model reproduces it well" (I, p. 3, Fig. 4)

**Internal evidence.** The drawn curves follow the data in both orientations. Whether Eq. (5) with the printed parameters produces them is judged in C-04.

**Literature.** Not needed.

**Alternatives.** Many curves with upward curvature fit this range (C-06).

**Standard practice.** Adequate as a statement about the plotted curve.

**Strongest reading.** As written, for the plotted curve.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4
- **Summary:** The plotted two-band curves pass through the points.

### C-04: Printed two-band parameters

**Claim (verbatim).** "The parameters for H ⊥ c that we got from the two band are D1 = 2.2708cm2 /sec, D2 = 0.03cm2 /sec, λ11 = 0.199, λ22 = 0.101 and λ12 = 0.085, λ21 = 0.133" (III.d, p. 8, Eq. (5))

**Internal evidence.** Recomputed with Eq. (5) in the Usadel form, s = hbar H D/(2 Phi0 kB T), Tc = 4.77 K. H perp c: 1.0 T at t = 0.69 (measured 3.5 T), 2.0 T at t = 0.4 (plotted curve about 7.9 T), 6.4 T at t = 0.01 (quoted 11.49 T). H || c: 0.75 T near t = 0.67 (measured 1.5 T), 3.1 T at t = 0.01 (plotted 4.45 T). Multiplying both diffusivities by one common factor, which allows for another unit convention, gives best rms 0.21 T and H(0) = 20.6 T (perp c), not the plotted 11.45 T. Exchanging lambda11 and lambda22 fits the points better but gives H(0) = 41 T.

**Literature.** The equation and variable definitions follow the dirty two-band theory [C-005].

**Alternatives.** A slip in units or labelling in the text, with a correct fit behind the figure. The printed values cannot be used as they stand.

**Standard practice.** Quote parameters that regenerate the curve, with uncertainties.

**Strongest reading.** The figure shows a curve through the data; the printed parameters are not the ones that draw it under the stated equation.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Eq. (5), Fig. 4(a,b); C-005
- **Would settle it:** The fitting code, or corrected parameters that regenerate the Fig. 4 curves.
- **Summary:** Eq. (5) with these values gives Hc2 several times below the plotted curve and data.

### C-05: Strongly unequal diffusivities

**Claim (verbatim).** "Hc2(T) analysis within a two-band framework reveals strongly unequal intraband diffusivities" (Abstract; III.d)

**Internal evidence.** See C-04. Six parameters are fitted to 13 (11) points above 0.69 Tc (0.56 Tc), with no uncertainties. Fits of very different parameter sets reproduce the H perp c points to about 0.1 T (C-06).

**Literature.** Upward curvature in this theory does arise from unequal diffusivities [C-005].

**Alternatives.** Curvature from criterion, inhomogeneity or anisotropic single gap; not tested.

**Standard practice.** Parameter uncertainties and correlations (P-3).

**Strongest reading.** If the two-band dirty model is assumed, some diffusivity imbalance can produce the curvature; its size is not determined.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** C-04
- **Basis:** paper: III.d, Fig. 4; C-005; C-002
- **Would settle it:** A fit with stated uncertainties to Hc2 data extending well below 0.5 Tc, with parameters that reproduce the curve.
- **Summary:** The reported values do not reproduce the data and six parameters are not constrained by points near Tc.

### C-06: Zero-temperature Hc2

**Claim (verbatim).** "The Hc2 (0) = 11.49 T is calculated from the extrapolation of two band model" (III.d, p. 8)

**Internal evidence.** The highest point is 3.5 T at 0.69 Tc. In refits of Eq. (5) to the digitised points (diffusivities capped at 20 cm^2/s), curves with H(0) = 10 T fit to rms 0.08 T, and with 30 T to about 0.10 T; a form H0(1-t)^1.5 gives 21 T with rms 0.10 T.

**Literature.** Not needed.

**Alternatives.** Any saturating continuation of the points.

**Standard practice.** Low-temperature data are needed for an extrapolation of this size.

**Strongest reading.** Hc2(0) is at least the 3.5 T measured; its value is open.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4(a)
- **Would settle it:** Measure Hc2 at low temperature, or at least to the 8 T limit of the magnet.
- **Summary:** The extrapolation is more than three times the highest measured field and is not constrained.

### C-07: Pauli limit exceeded

**Claim (verbatim).** "The extrapolated upper critical field exceeds the Pauli paramagnetic limit of 8.87 T, a violation corroborated by the Maki parameter" (IV; Abstract; III.d)

**Internal evidence.** Hp = 1.86 x 4.77 = 8.87 T (4.4 K, the bulk value, gives 8.18 T). No measured point approaches it. The Maki parameter, 1.20 from the WHH slope that the paper says fails, measures the orbital limit against Hp and cannot show that Hc2 exceeds Hp.

**Literature.** Pristine bulk 2H-NbSe2 reaches just below its own limit of about 13 T in-plane [C-003].

**Alternatives.** Hc2(0) below 8.87 T is not excluded by the points.

**Standard practice.** A Pauli-limit violation is normally shown by a measured field above the limit.

**Strongest reading.** One extrapolation of the data lies above Hp.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 4(a), III.d; C-003
- **Would settle it:** Hc2 measured in-plane to low temperature, above 8.87 T.
- **Summary:** The largest measured field is 3.5 T, 39% of the limit; the excess is all extrapolation.

### C-08: Spin-orbit origin of the enhancement

**Claim (verbatim).** "The resulting enhancement of the upper critical field beyond the Pauli limit points to spin-orbit coupling, promoted by Te substitution and the associated local inversion symmetry breaking" (Abstract; III.d)

**Internal evidence.** No WHH spin-orbit or paramagnetic term is fitted; Eq. (5) has neither. No x = 0 Hc2 is measured.

**Literature.** Pristine 2H-NbSe2 layers already lack inversion symmetry and have Ising spin-orbit coupling, and bulk Hc2 comes close to the Pauli limit [C-003]. The Ta2PdxS5 analogy rests on measured fields far above the limit [C-010].

**Alternatives.** Extrapolation error; multiband orbital effects with no limit violation; pre-existing Ising protection; enhanced orbital limit from disorder. None is excluded.

**Standard practice.** A control composition and a fit with a spin-orbit term (P-6).

**Strongest reading.** Te adds spin-orbit scatterers; whether that changes Hc2 here is not shown.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** C-07
- **Basis:** paper: III.d; C-003; C-010
- **Would settle it:** Measured in-plane Hc2 above Hp for x = 0.2, compared with x = 0 grown and measured the same way, with a fit that extracts a spin-orbit rate.
- **Summary:** The excess it explains is not measured, no spin-orbit parameter is extracted and no x = 0 comparison exists.

### C-09: Orbital limits and Maki parameters

**Claim (verbatim).** "αM > 1 demonstrates the significant paramagnetic pair breaking, whereas for H ∥ c the orbital effects are likely responsible for pairbreaking" (III.d, p. 7)

**Internal evidence.** alpha = 1.20 and 0.51 recompute from 7.50 and 3.2 T and Hp = 8.87 T. The orbital limits come from a slope in a model the paper finds inadequate.

**Literature.** Not needed.

**Alternatives.** Different slope choice moves alpha across 1.

**Standard practice.** Paramagnetic pair breaking is inferred from the shape of Hc2(T) at low T.

**Strongest reading.** The orbital estimate perp c is comparable to Hp.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: III.d
- **Would settle it:** A WHH fit including paramagnetic and spin-orbit terms on data to low temperature.
- **Summary:** A Maki parameter from an unconstrained WHH slope does not demonstrate pair breaking, and sits against the claimed violation.

### C-10: Lengths, kappa and type II

**Claim (verbatim).** "We get λ⊥c = 525.2 nm, κ⊥c = 50.2 >" (III.d, p. 9, Eqs. (6)-(8))

**Internal evidence.** Eq. (7) with Hc1 = 24.5 Oe and xi = 8.60 nm gives 525.6 nm. xi = 8.60 and 3.32 nm follow from the two-band H(0) values (about 4.45 and 11.49 T), but kappa = 50.2 solves Eq. (8) only with Hc2 = 3.2 T, the WHH value (4.4 T gives 61).

**Literature.** Not needed.

**Alternatives.** None for type II.

**Standard practice.** Uncertainties (P-4).

**Strongest reading.** The material is strongly type II with xi_ab of order 10 nm.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eqs. (6)-(8)
- **Would settle it:** A consistent set using one Hc2(0), with uncertainties.
- **Summary:** Type II is clear; the values mix two different Hc2(0) and inherit unconstrained inputs.

### C-11: Anisotropy and quasi-2D

**Claim (verbatim).** "The moderate value of γ points to the Quasi 2-Dimensional nature of the system" (III.d, p. 9)

**Internal evidence.** 11.49/4.45 = 2.6, both extrapolations; at measured temperatures the ratio is of similar size.

**Literature.** Pristine NbSe2 has a c-axis coherence length much longer than the layer spacing, so is three-dimensional in this sense [C-003].

**Alternatives.** Anisotropic three-dimensional GL.

**Standard practice.** Angular dependence of Hc2.

**Strongest reading.** The crystals are moderately anisotropic.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: III.d; C-002; C-003
- **Summary:** The anisotropy is moderate; it alone does not establish quasi-two-dimensionality.

## Group C summary

- Verdicts: 1 Supported, 4 Partially Supported, 5 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-04, C-05, C-08
- Registry changes made in this phase: none
