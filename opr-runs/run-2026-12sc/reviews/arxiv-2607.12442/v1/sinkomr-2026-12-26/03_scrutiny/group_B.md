# Scrutiny, group B: Zero-field thermopower and Boltzmann analysis

### B-01: Zero-field S(T) captured

**Claim (verbatim).** "Whereas the temperature dependence of the zero-field Seebeck coefficient S(T ) can be captured using Boltzmann transport theory" (Abstract)

**Internal evidence.** For OD6K the sine-form curve in Fig. 2C follows the data closely up to 40 K, and in Fig. 4A the simulation (about 0.176 µV/K²) is within about 5 % of the zero-field squares (about 0.185). For OD23K, OD15K and OD1K the paper says the agreement is "not as good" and only qualitative. Fig. 2D uses a cosine form for OD23K, an isotropic one for OD15K and a sine form for OD1K; near 40 K the OD23K simulation is about 1.5 times the measured magnitude (read from Fig. 2D, ±20 %). The overall scale of the OD6K data differs between figures (C-04), so the 5 % figure depends on which scale is right.

**Literature.** Ref. [45] reports that Boltzmann theory with the ARPES band structure quantitatively reproduces S(T) of optimally and overdoped Bi2201 (abstract only) [C-009]. This supports that the framework can work.

**Alternatives.** With a free choice of anisotropy form per sample, agreement in magnitude is less discriminating than a single form would be. The tight-binding parameters per doping are not given.

**Standard practice.** Parameters, their source and the sensitivity of S to them would normally be listed (P-2, P-12). Missing.

**Strongest reading.** Boltzmann theory with band-structure input gives the sign, order of magnitude and near-linear T dependence of S, and a close match for OD6K with a chosen τ(φ).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2C, 2D; p.4
- **Would settle it:** One τ(φ, p) parametrisation with stated tight-binding parameters that reproduces all four S(T) curves with uncertainties.
- **Summary:** Quantitative only for OD6K after choosing among three anisotropy forms; other dopings are qualitative and need different forms.

### B-02: Sign explanation from Mott formula

**Claim (verbatim).** "As the maximum of σ(ϵ) lies below the chemical potential for OD Bi2201, σxx decreases as ϵ increases" (p.3, after Eq. (1))

**Internal evidence.** Eq. (1) reads S = +(π²/3)(kBT/e) ∂ln σxx/∂ε, and Eq. (9) has S = (1/|e|T) ∫σ(ε−µ)∂f/∂ε / ∫σ ∂f/∂ε, which in the Sommerfeld limit also gives +(π²/3)(kB²T/|e|) σ′/σ. For electron energies and e > 0 the sign is negative.

**Literature.** Georges and Mravlje define S = −L12/(e L11) with e the absolute charge, so S has the sign of −∂ln σ/∂ε [C-001]. Then σ′ < 0 gives S > 0.

**Alternatives.** The observed negative S is recovered if σ′ > 0 at µ. A check by this review with three generic single-band tight-binding sets (not those of Ref. [45]) at p = 0.20 gave ∂ln σxx/∂ε > 0 for isotropic and both anisotropic τ (05_methods.md, Topic 3), even with the van Hove energy below µ. So the likely repair is that both the formula sign and the statement about σ′ are reversed, and the computed curves may be right.

**Standard practice.** The sign convention should be stated and checked against a free-electron limit (P-10).

**Strongest reading.** S is negative because of particle-hole asymmetry of σ(ε); the direction of that asymmetry is misstated.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. (1), Eq. (9); C-001
- **Would settle it:** Plot σxx(ε) from the tight-binding model used, and state the sign convention.
- **Summary:** With the standard Mott sign, a decreasing σ(ε) gives positive S, opposite to the data; the argument as written has the sign reversed.

### B-03: Mott formula and Eq. (9) as printed

**Check.** Units of Eq. (1): (kB T/e) is a voltage and ∂ln σ/∂ε is 1/energy, giving V/J, not V/K; kB² T/e is needed. Sign: see B-02 [C-001]. This is a correction after which the zero-field curves stand, provided the code is right, which cannot be checked from the paper.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (1), Eq. (9); C-001
- **Would settle it:** Correct the two equations and confirm the code uses the corrected forms.
- **Summary:** Eq. (1) lacks a factor kB and is dimensionally wrong; Eqs. (1) and (9) carry the opposite of the standard sign.

### B-04: Best anisotropy form for OD6K

**Check.** Fig. 2C shows the sine form closest; cosine gives about half the magnitude and isotropic is in between. "Best" is among three forms; no fit statistic is given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2B, 2C
- **Summary:** Among the three forms shown, the sine form is closest to the OD6K data.

### B-05: Likeness to Nd-LSCO scattering

**Check.** Ref. [51] finds 1/τ largest near the antinodes and smallest at the nodes [C-006]. The sine form sin¹²(2φ) is largest at the nodes (Fig. 2B shows τ dipping at 45°). The paper says τ is maximal at the antinodes, so the difference is visible to a careful reader, but "similar form" hides that the anisotropy is rotated by 45°.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.3, Fig. 2B; C-006
- **Would settle it:** State that the angular dependence is opposite and discuss why.
- **Summary:** Same exponent, but the Nd-LSCO scattering peaks at the antinodes while the sine form used here peaks at the nodes.

### B-06: Consistency with photoemission

**Check.** The abstract [C-010] says scattering near (π,0) is dominated by electron-electron and near the node by electron-phonon processes; it gives no magnitudes. No open copy was found. The paper's own phrase "nevertheless" signals a tension that needs the numbers.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-010
- **Would settle it:** Quote the nodal and antinodal lifetimes of Ref. [53] beside Fig. 2B.
- **Summary:** Only the abstract of Ref. [53] could be read; it does not say whether nodal or antinodal scattering is larger.

### B-07: Doping evolution captured qualitatively

**Check.** Fig. 2D: |S| grows from OD23K to OD1K in data and simulation, but the form is cos, iso, sin, sin across the series (P-12), so part of the trend is put in by the choice. No simulation with one common form is shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2D caption
- **Would settle it:** The four simulations with one common form and only band filling changed.
- **Summary:** The ordering of magnitudes is reproduced only with a different anisotropy form for each doping.

## Group B summary

- Verdicts: 1 Supported, 3 Partially Supported, 0 Unsupported, 2 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-01
- Registry changes made in this phase: none
