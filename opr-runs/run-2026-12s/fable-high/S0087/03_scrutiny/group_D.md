# Phase 3, Group D: Heat capacity and derived quantities

Passages re-read: Results p. 7-9; Eq. 1 to 4; Fig. 2g to 2j (cropped at 700 dpi). Molar volume used in recomputation: 2.930 × 10^-4 m^3 per mole of formula units (a = 9.9093 Å [C-002], Z = 2).

### D-01: Heat-capacity jump at Tc for x = 0 and 0.1

**Check.** Fig. 2g shows a jump near 4.5 K for x = 0 and x = 0.10 and none for the other compositions down to 2 K. Together with the diamagnetic screening in Fig. 3a (about twice the full-screening value before demagnetisation correction, C-01) this is the standard evidence for a bulk transition.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 2g shows the specific-heat jump for x = 0 and 0.10, and Fig. 3a shows full diamagnetic screening for the same samples.

### D-02: γ = 113 mJ mol^-1 K^-2 for Rh17S15, consistent with earlier values

**Check.** Fig. 2h shows γ = 0.113 J mol^-1 K^-2 for x = 0. Earlier values opened in this run are 108.41 mJ mol^-1 K^-2 [C-002] and 117.1 mJ mol^-1 K^-2 [C-007]; 113 lies between them. The fit range is in the Supplementary Information and no uncertainty is quoted, but agreement at the 5% level with two independent determinations is what the sentence claims.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The value lies between two earlier determinations (108.4 and 117.1) that were opened and read.

### D-03: At x = 0.67, γ = 312 mJ mol^-1 K^-2 and m* = 45 m0

**Claim (verbatim).** "At x = 0.67, m* is enhanced to 45 m0 and γ reaches a maximum value of 312 mJ mol-1 K-2, nearly three times larger than that of the parent compound." (Results, p. 8; abstract; Fig. 2g, 2h)

**Internal evidence.** Fig. 2h shows γ = 0.312 J mol^-1 K^-2 and m*/m0 = 45 for x = 0.67, and 312/113 = 2.8. The number is the T-linear coefficient of a fit of Eq. 1 to C(T). Three features of the paper bear on what that coefficient is.

1. The fit does not follow the data it is fitted to. In Fig. 2g the x = 0.67 fit line lies visibly above the measured points from 2 K to about 8 K and meets them only above that; for the other compositions line and data coincide. The fitting range is "provided in the Supplementary Information".
2. The sample freezes magnetically inside this temperature range: Tf = 7.0 K (Fig. 3a, 3b). Eq. 1 has an electronic and a lattice term and no magnetic term, although Fe moments that freeze must release entropy there. Whatever magnetic heat capacity is present is absorbed into γ, β and δ.
3. The increase scales with the number of Fe atoms, not with any band quantity. From Fig. 2h, (γ − 113)/x = 322, 309, 227 and 297 mJ per mole of Fe per K^2 for x = 0.27, 0.34, 0.48 and 0.67. An entropy check gives the scale: a T-linear term of 199 mJ mol^-1 K^-2 up to 10 K carries 2.0 J mol^-1 K^-1, which is 52% of 0.67 R ln 2, 33% of 0.67 R ln 3 or 20% of 0.67 R ln 6. The whole excess is thus within what the Fe spins alone can supply.

The m* value inherits these points and C-04 (D-04, D-05).

**Literature.** The earlier Fe-substituted sample behaved in the same way: C/T against T^2 was linear "only at temperatures above 14 K", with "a rapid reduction of entropy below 6 K" attributed to "spin glass like order", and a fit in the linear region gave "223 mJ/mol-K2" [C-003].

**Alternatives.** Magnetic (spin-glass or Schottky-like) specific heat of the Fe moments; nothing in the paper separates it: no heat capacity in field, no entropy analysis, no non-magnetic reference.

**Standard practice.** P-22, P-9, P-10: C/T against T^2 shown, the fit restricted to where the model holds, the magnetic part estimated. The claim needs this, because its content is that the term is electronic.

**Strongest reading.** A fit of Eq. 1 to the x = 0.67 data returns a T-linear coefficient of 312 mJ mol^-1 K^-2, 2.8 times that of the parent; the fit overshoots the data below about 8 K, and the coefficient is not shown to be a Sommerfeld term.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2g, 2h; Fig. 3a, 3b; Results p. 8; C-003
- **Would settle it:** C/T against T^2 for all compositions down to 0.4 K, in zero field and in several tesla, with the entropy of the magnetic part.
- **Summary:** The 312 value is a fit coefficient from a fit that overshoots the data below 8 K in a sample freezing at 7 K; the excess scales with Fe content and fits within the Fe spin entropy.

### D-04: Fe doping enhances γ and the electron effective mass

**Claim (verbatim).** "Fe doping results in a further enhancement of both the γ and electron effective masses." (Abstract; Results, p. 8; Fig. 2h)

**Internal evidence.** The fitted T-linear coefficient rises with x (113, 120, 200, 218, 222, 312; Fig. 2h); that part is observed, with the caveat of D-03 on what the coefficient contains. The effective mass is not measured. It is computed "Based on the derived carrier concentration and the heat capacity γ coefficient" (p. 8); the formula is not given. A free-electron single-band relation, m* = 3ħ^2 γ_V/(k_B^2 k_F) with k_F = (3π^2 n)^(1/3) and γ_V = γ divided by the molar volume, reproduces the plotted values to within about 15% (for x = 0.67: n = 2.4 × 10^27 m^-3 and γ = 312 give 49 m0, plotted 45; for x = 0: 32 m0, plotted 28), so this is evidently what was used. The mass therefore stands on two inputs that are each in question: n from a single-band Hall analysis (C-04) and γ taken as wholly electronic (D-03). One point also departs from the pattern: for x = 0.48 the plotted γ (222) and n (2.4 × 10^27 m^-3) are within 2% and 4% of those of x = 0.34, yet m* is plotted at 38 against 30; the same relation gives 35 and 34.

**Literature.** [C-001] uses the same estimate for the parent and calls the carrier number "a crude estimate". No cited work measures a mass directly.

**Alternatives.** An impurity (per-Fe) contribution to C, which raises the fitted coefficient without changing any quasiparticle mass.

**Standard practice.** P-12, P-22, P-23: a second, direct probe of the mass. The claim needs one, because both inputs are model-dependent.

**Strongest reading.** The T-linear fit coefficient of the specific heat increases with Fe content.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2c, 2g, 2h; Results p. 8
- **Would settle it:** a direct mass measurement on doped crystals (quantum oscillations, optical conductivity), or γ after subtraction of a measured magnetic contribution.
- **Summary:** The fitted T-linear coefficient rises with Fe content; the effective mass is a single-band free-electron conversion of that coefficient and the Hall number, neither of which is established as a band quantity.

### D-05: m* = 28 m0 for Rh17S15

**Claim (verbatim).** "For Rh17S15, the calculated m* reaches 28 m0 (m0 is the free electron mass)." (Results, p. 8; Fig. 2h)

**Internal evidence.** With γ = 113 mJ mol^-1 K^-2 and n = 0.40 to 0.47 × 10^27 m^-3 the free-electron relation of D-04 gives 31 to 32 m0, within 15% of 28, so the number follows from its inputs. What it measures is another matter. The carrier number put in is 0.23 per formula unit of 32 atoms (C-04); a small n forces a large m* for any given γ. Applied to the paper's own calculated band value, γ = 35.2, the same relation and the same n give 28 × 35.2/113 = 8.7 m0 for the uncorrelated band structure, which shows that the free-electron number is not a mass relative to the band mass. The paper's direct comparison (B-03) gives an enhancement over the band value of 3.2, or 1.8 with another calculation.

**Literature.** [C-001] obtains 30 m0 in the same way and notes that the carrier-number uncertainty could reach "a factor of 10"; since m* scales as n^(-1/3), that alone is a factor 2.2 in m*.

**Alternatives.** Many bands and pockets (64 atoms per cell) sharing the measured γ, each with an ordinary mass.

**Standard practice.** P-23, P-4, P-2: state the formula, carry the uncertainty of n.

**Strongest reading.** A single-band free-electron conversion of γ and the Hall number gives about 30 m0; relative to the calculated band structure the enhancement is a factor 2 to 3.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c, 2h; Results p. 5, 8; C-001
- **Would settle it:** cyclotron or optical masses for the Fermi-surface sheets.
- **Summary:** The value follows from a single-band free-electron formula with a Hall number of 0.23 carriers per formula unit; against the band calculation the enhancement is only two- to three-fold.

### D-06: γ second only to LiV2O4 among d-electron heavy fermions

**Claim (verbatim).** "This value is only preceded by LiV2O4 (γ = 420 mJ mol-1K-2) ... among all d-electron heavy fermions." (Results, p. 8; abstract)

**Internal evidence.** The paper offers one benchmark number and no table of d-electron compounds. The comparison is made per mole of formula units. A formula unit of Rh17-xFexS15 has 32 atoms, 17 of them transition metals; one of LiV2O4 has 7 atoms and 2 vanadium atoms. Per mole of transition-metal atoms, 312 becomes 18.4 mJ K^-2 and LiV2O4 becomes 210; per mole of atoms, 9.8 against 60. A molar γ grows with the size of the formula unit one chooses, so a ranking by it between compounds of different formula size says nothing about how heavy the electrons are. Beyond this, the 312 is not shown to be electronic (D-03).

**Literature.** The benchmark value is right: for LiV2O4 "the electronic heat capacity coefficient γ≈0.42 J/mol K2 is exceptionally large for a transition metal compound" [C-004]. One of the paper's own comparison references reports C/T approaching "280 mJ K-2 mol-1" for In-doped YMn2Zn20 [C-005], a formula unit with two Mn atoms: below 312 per formula unit, but 140 per Mn atom, 7.6 times the present value per transition-metal atom. Whether any other d-electron compound exceeds 312 per formula unit was not searched exhaustively.

**Alternatives.** Not applicable.

**Standard practice.** P-11, P-14: compare per magnetic or transition-metal atom, or per volume, and list the compounds compared.

**Strongest reading.** Counted per mole of 32-atom formula units, the fitted coefficient of the x = 0.67 sample is larger than the values of the comparison compounds the paper cites other than LiV2O4. Per transition-metal atom it is an order of magnitude below LiV2O4 and YMn2Zn20.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Results p. 8; abstract; C-004; C-005
- **Would settle it:** a table of γ per transition-metal atom (or per unit volume) for the d-electron compounds compared, using an electronic γ for the doped samples.
- **Summary:** The ranking holds only per mole of 32-atom formula units; per transition-metal atom the value is 18 mJ K^-2 against 210 for LiV2O4 and 140 for YMn2Zn20.

### D-07: Debye temperature 472 K, falling to 420 K at x = 0.67

**Check.** Fig. 2i shows Θ_D = 472, 477, 482, 479, 444 and 420 K. Eq. 2 with r = 32 and Θ_D = 472 K corresponds to β = 0.59 mJ mol^-1 K^-4; earlier work reports 456 K [C-002] and about 470 K [C-007]. The text's "abruptly" is a little strong (444 K at x = 0.48 lies between), and for the freezing samples β comes from the same fit as γ (D-03), so the decrease may partly reflect the unmodelled magnetic term; neither point changes the stated values.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The plotted values match the text and, for x = 0, two earlier determinations (456 K and about 470 K).

### D-08: λ_e-p decreases with x, mirroring Tc

**Claim (verbatim).** "As x increases, λe-p decreases gradually, mirroring the suppression trend of Tc (Fig. 2c)." (Results, p. 8; Fig. 2i)

**Internal evidence.** The numbers reproduce from Eq. 3 with μ* = 0.13: (Θ_D, Tc) = (472 K, 5.3 K) gives 0.574; (482 K, 1.95 K) gives 0.464; (444 K, 1.85 K) gives 0.466, against plotted 0.575, 0.465, 0.466. But λ here is not measured; it is obtained by solving the McMillan formula for λ given the measured Tc. That it "mirrors" Tc is therefore built in. The inversion also assumes that Tc is set by electron-phonon coupling alone, whereas the samples contain Fe moments, which lower Tc by pair breaking at fixed coupling, and the paper elsewhere argues that the pairing is not phononic (G-03).

**Literature.** [C-002] makes the same McMillan estimate for the parent (0.58) and remarks that the formula "may not be applicable to Rh17S15".

**Alternatives.** Magnetic pair breaking at constant λ.

**Standard practice.** P-16 is met. An independent λ (from phonon calculations or spectroscopy) would be needed for the sentence to carry information.

**Strongest reading.** The McMillan formula, inverted for the measured Tc and Θ_D, returns λ between 0.57 and 0.46.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. 3; Fig. 2c, 2i; C-002
- **Would settle it:** an electron-phonon coupling obtained independently of Tc.
- **Summary:** The values reproduce, but λ is computed from Tc, so its tracking of Tc is by construction and says nothing independent about the coupling.

### D-09: The samples lie in the unconventional region of the Uemura plot

**Claim (verbatim).** "it is found that Rh17-xFexS15 samples with x ≤ 0.67 fall well within the unconventional superconductivity regime, suggesting that the superconductivity in this system may be unconventional" (Results, p. 9; Fig. 2j)

**Internal evidence.** Fig. 2j has five stars, at T_F of about 100 to 370 K and Tc of 2 to 5.3 K. They reproduce: Eq. 4 with the paper's n and m* gives T_F = 82 K (x = 0), 260 K (x = 0.27), 200 K (x = 0.48). Three points limit what the plot shows.

1. "x ≤ 0.67" is wrong as written: x = 0.67 does not superconduct at ambient pressure (C-02) and has no star. The range is x ≤ 0.48.
2. With the free-electron relations used, Eq. 4 reduces to T_F = π^2 k_B n/(2 γ_V): the abscissa is the Hall number divided by the fitted specific-heat coefficient, both in question as band quantities (C-04, D-03). No uncertainty is drawn.
3. The plot was devised for a Fermi temperature from the superfluid density: the paper's reference [49] is titled "Universal Correlations between Tc and ns/m* (Carrier Density over Effective Mass)". A normal-state Hall number and γ are a substitute.

**Literature.** [C-001] places the parent likewise, allowing a factor of 10 in the carrier number. [48], [49] were not opened.

**Alternatives.** A larger true carrier density moves the points towards the conventional metals.

**Standard practice.** P-4, P-23: a superfluid density, and error bars on T_F.

**Strongest reading.** With single-band estimates of n and m*, the five superconducting compositions (x ≤ 0.48) have Tc/T_F between about 0.007 and 0.07.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2j; Eq. 4; Results p. 6, 9; reference list entry 49; C-001
- **Would settle it:** the superfluid density of the doped crystals (μSR or penetration depth), plotted with uncertainties.
- **Summary:** The stars reproduce from the paper's n and m*, but T_F is the single-band Hall number over the fitted γ, x = 0.67 is not superconducting, and no superfluid density is used.

## Group D summary

- Verdicts: 3 Supported, 6 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03, D-04 (G-02); D-09 (G-03); D-02 (B-03, G-01)
- Registry changes made in this phase: none
