# Group D: Plasma and atomistic simulations

### D-01: simulated stoichiometry profile

**Check.** Fig. 7a shows x ≈ 1.7 up to about 20–25 mm and a fall to ≈ 1.25 at 50 mm, as stated. It is the output of one simulation at 5 % O₂, 0.5 Pa, 300 K and V_rf = 250 V; the experiments cover 5–25 % O₂, 100–200 W and an unstated pressure, and the paper does not say which power V_rf = 250 V corresponds to (P-33). No composition measurement is shown, and the simulated deposition rate is about ten times too low (D-02). The statement is true of the simulation; how well it describes the wafers is judged in D-03 and E-01. Benchmarking of PIC-MCC codes for simple discharges exists (C-011, abstract); the Ar/O₂ sputtering model here is not benchmarked in the paper.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 7a shows what the text says, for one simulated condition.

### D-02: simulated deposition rate ten times low

**Claim (verbatim).** "the plasma simulations were found to underestimate the absolute SiOx deposition by approximately one order of magnitude with respect to experimental deposition rates." (Section II C, p. 13)

**Check.** Neither the simulated nor the experimental rate is given, and no figure shows the comparison; the factor is asserted. It is a limitation the paper states against its own model. For this reason it cannot be tested, but it is not a reason for doubt.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 13
- **Would settle it:** the two rates, with the thickness and time of the experimental depositions.
- **Summary:** An admitted discrepancy of about 10× with no numbers; it matters for D-03.

### D-03: stoichiometry "less sensitive" to the rate error

**Claim (verbatim).** "the simulated Ar+ ion flux and the SiOx stoichiometry represent more direct or relative quantities and are therefore expected to be substantially less sensitive to such cumulative uncertainty propagation." (Section II C, p. 13)

**Internal evidence.** Asserted. The stoichiometry of a growing film is set by the ratio of oxidant arrival to Si arrival at the surface (the paper's own balance of Si deposition against oxidation by O and O₂⁺, p. 12). The authors attribute the rate error to an underestimated sputtering yield, which acts on the Si flux and not on the oxygen flux. A ten-fold low Si flux against an unchanged oxygen flux changes the ratio the stoichiometry depends on; "relative" quantities are insensitive only to errors common to numerator and denominator. By this argument x(r) in Fig. 7a, computed with the underestimated Si flux, is not shown to be robust, and the paper does not use a corrected Si flux for x(r), although it does so for the flux ratio (D-04). The ion flux, which does not depend on the target yield to first order, is a different matter; the argument holds better for Γ_Ar+. The argument is mine and rests on the balance stated in the paper; the paper gives no sensitivity run.

**Literature.** The stoichiometry of reactively sputtered films depends on the balance of metal and reactive-gas fluxes and on target poisoning (the paper's own [14], Berg and Nyberg, C-014, record only; not opened).

**Alternatives.** The oxygen flux is also off by an unknown factor; errors might partly cancel, which the paper neither shows nor claims.

**Standard practice.** P-4, P-31: a sensitivity run with the rate matched to experiment.

**Strongest reading.** The simulated Ar⁺ flux is plausibly less affected by the rate error than the absolute deposition rate. For the stoichiometry the statement is not established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-02
- **Basis:** paper: p. 12 (stoichiometry balance), p. 13
- **Would settle it:** x(r) recomputed with the Si flux scaled to the measured rate, or a sweep of the sputter yield.
- **Summary:** The ratio the stoichiometry depends on includes the Si flux, which is the quantity in error.

### D-04: Ar⁺-to-Si flux ratio about unity

**Check.** The simulated Ar⁺ flux in the centre is ≈ 1.2×10¹⁸ m⁻² s⁻¹ (Fig. 7b). A ratio of one then corresponds to a Si flux of 1.2×10¹⁸ m⁻² s⁻¹, which at 22 Si nm⁻³ (a-SiO₂ density, my calculation) is a growth rate of ≈ 0.054 nm s⁻¹ (3.3 nm min⁻¹). The companion paper gives SiOx layers of "∼2–6.5 nm" (C-001, Section 3) for deposition times of 32–145 s in this paper, which is 0.045–0.06 nm s⁻¹ if one layer corresponds to one deposition. So the claim is consistent with the centre of the wafer, to within the uncertainty of the layer thickness. The experimental rate and thickness are not in this paper, and the radial profile of Γ_Si is not given, so the ratio at the edge, where the ion flux is ≈ 8 % of the centre value (Fig. 7b), is not known.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Summary:** Plausible at the centre by my estimate from the companion paper's thickness; the data are not in this paper and the edge is not given.

### D-05: simulated Ar⁺ flux profile

**Check.** Fig. 7b: flat at ≈ 1.2×10¹⁸ m⁻² s⁻¹ to 20 mm, with a step at 20 mm, then decreasing roughly linearly to ≈ 0.1×10¹⁸ at 50 mm (about 8 % of the centre, not exactly zero). The text matches within reading. The steps at 20 mm in the flux and in the ion energy (Fig. 7c) coincide with the radius where the reconstructed landscape begins to rise (E-01); the paper explains only the bump at 10–20 mm.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The text matches Fig. 7b, with "to zero" meaning to about 8 % of the plateau.

### D-06: the MD ion energy

**Claim (verbatim).** "Ar ions were inserted at random lateral positions with an impact energy of approximately 35 eV, based on the plasma simulations introduced in the preceding section." (Section V C, p. 29; Fig. 8 caption, p. 14)

**Internal evidence.** The plasma simulation gives a mean Ar⁺ energy of "25 − 27 eV per Ar⁺ ion" in the centre and "up to 17 eV" at the edge (p. 12; Fig. 7c shows ≈ 26–28 eV and ≈ 17 eV). 35 eV is 1.3 times the centre value and twice the edge value. The Fig. 8 caption (p. 14) calls it "mean ion energies of 35 eV", while Fig. 7c is labelled "average energy per Ar⁺ ion" (17–28 eV). The paper does not say where 35 eV comes from (a tail of the distribution, a different power or an assumed value). The MD results (Fig. 8) are used for the whole wafer, including the edge where the plasma gives the lowest energy.

**Literature.** None.

**Alternatives.** The 35 eV may belong to another simulated condition or a distribution statistic; nothing in the paper says so.

**Standard practice.** P-16, P-33: the input to the second model should be the output of the first.

**Strongest reading.** The MD was run at one ion energy, about 1.3 to 2 times the simulated mean energy across the wafer.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 12–13 (25–27 eV centre, 17 eV edge), Fig. 7c, p. 29, Fig. 8 caption
- **Would settle it:** the source of the 35 eV and the MD result at 17–27 eV.
- **Summary:** The stated basis (the plasma simulation) gives 17–28 eV, not 35 eV; the effect on Fig. 8 is not shown.

### D-07: the three defect densities

**Claim (verbatim).** "silicon dangling bonds (DBs), non-bridging oxygen defects (NBOs), and oxygen vacancies VO occupy systematically distinct density scales, approximately separated by one order of magnitude each." (Section II C, pp. 13–14)

**Check.** Fig. 8a at 300 dpi, colour read against the log colour bar (±a factor of 1.5): near x = 1.7 and Γ ratio 10⁻², n_DB ≈ 5–8, n_NBO ≈ 2–3 and n_VO ≈ 0.3–0.5 nm⁻³. The order is DB > NBO > V_O and they differ by factors of about 3 and 5, so by about 1.2–1.4 decades in all, not by one order each. The scales are distinct; "one order of magnitude each" overstates.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Basis:** paper: Fig. 8a (p. 14)
- **Would settle it:** the numbers behind Fig. 8a.
- **Summary:** The three densities are distinct and ordered, but by about 3–5× per step.

### D-08: cross-scale consistency of the vacancy density

**Claim (verbatim).** "the comparable range of oxygen vacancy densities obtained from MD and effectively derived from the device simulation ensembles in the previous Section II B provides qualitative cross-scale consistency, despite the fundamentally different physical descriptions of the two approaches." (Section II C, p. 14)

**Internal evidence.** Fig. 8a gives MD n_VO from ≈ 0.05 nm⁻³ (x = 2, low dose) to ≈ 2 nm⁻³ (x = 1.0, flux ratio 1) at the colour reading. The assigned values range from 0.03 to 6 nm⁻³ (Fig. 6a) and the weighted means from 0.1 to ≈ 1 nm⁻³ (Fig. 6b). The ranges overlap over about 1.5 decades, and the two highest assigned values (3 and 6 nm⁻³) lie above the MD maximum. There is no plot of the two on one axis and no direct matching of x(r) to n_VO(r): for example, at the centre (x = 1.7, MD n_VO ≈ 0.3–0.5 nm⁻³) against ⟨n_VO⟩ ≈ 0.1 nm⁻³. Two quantities that each span two decades overlap whatever their meaning, so the test does not discriminate. The paper says in the Methods that the reconstructed values are not "direct physical concentrations" (p. 25–26), and the MD V_O is defined by a geometric criterion with cutoffs that the sensitivity test shows to be the least robust descriptor (19.18 % mean deviation, D-12), which together make a quantitative comparison impossible.

**Literature.** C-001 (the assigned values).

**Alternatives.** Overlap by chance; different meaning of "vacancy" (the stoichiometric deficit at x = 1.7 is about 6.6 nm⁻³, of which MD counts under 10 % as V_O, the rest being Si–Si bonds and dangling bonds).

**Standard practice.** P-17, P-30.

**Strongest reading.** The MD vacancy density and the assigned model values span overlapping ranges.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-02
- **Basis:** paper: Fig. 6a, Fig. 8a, pp. 14, 25–26; C-001
- **Would settle it:** MD V_O at the plasma-simulated composition at each radius, plotted against the reconstructed ⟨n_VO⟩(r) with the same definition of vacancy.
- **Summary:** The ranges overlap, but each spans two decades and neither is quantitative, so this is not a test of consistency.

### D-09: the transition near x ≈ 1.7

**Claim (verbatim).** "the Si-Si to Si-O bond ratio identifies a stoichiometry driven topological transition near x ≈ 1.7, separating two distinct atomistic defect formation regimes." (Section II C, p. 14)

**Internal evidence.** Fig. 8b shows the ratio near zero for x ≥ 1.7 and rising for smaller x in steps of the contour levels, so an onset of Si–Si bonding near 1.7 is visible. The structures are generated at steps Δx = 0.1 and the maps are smoothed with a kernel of σ_x ≈ 0.1 (p. 30), so the position of an onset is resolved to about ±0.1 and the shape of the rise (sharp or gradual) is partly set by the smoothing. Each composition is one realization of a cell of 1150 Si atoms. Bonds are counted with a 2.7 Å cutoff for Si–Si, and a vacancy is a Si pair beyond that cutoff, so a relaxed vacancy appears as a Si–Si bond in the ratio and the "onset" partly reflects that definition. The onset is described by the paper as a transition without a test of sharpness; in Fig. 8a the V_O density changes smoothly with x.

**Literature.** The paper compares with x ≈ 1.5 in [43] (C-017, record only; not opened).

**Alternatives.** A gradual crossover in random-bonding structures starting wherever Si–Si pairs first form.

**Standard practice.** P-11, P-32.

**Strongest reading.** In these ReaxFF models, Si–Si bonds appear for x below about 1.7 ± 0.1 and the Si–Si/Si–O ratio rises with falling x.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 8b, p. 30 (smoothing), SI pp. 46–47
- **Would settle it:** the unsmoothed ratio at Δx = 0.05 over several independent structures, with the bond cutoff varied.
- **Summary:** An onset near 1.7 ± 0.1 is visible; whether it is a transition is set partly by the grid and smoothing.

### D-10: density and stress "within reported ranges"

**Check.** The simulated density at SiO₂-like composition is 2.20–2.30 g cm⁻³ (Fig. 8c), inside the quoted 1.91–2.38 g cm⁻³. The stress range −53.48 to −456.45 MPa is quoted against −1 to −440 MPa [38]: the upper magnitude is 4 % beyond, and the SI shows deviations of up to 166.56 % for stress between the two protocols (SI p. 47), so the comparison is looser than the numbers suggest. The sources [38] (C-015) and [39] (C-016) were not opened (records match), so their ranges are as quoted by the paper. "Supporting the physical plausibility of the reconstructed response mode" is a weak statement; agreement of a density with that of silica is expected for a ReaxFF silica model.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Fig. 8c, Fig. S7, SI p. 47
- **Would settle it:** the full text of [38] and [39], and stress from the equilibrated configurations.
- **Summary:** Density agrees; the stress comparison is marginal and has a large protocol uncertainty.

### D-11: argon uptake

**Claim (verbatim).** "the average incorporated Ar concentration remains nearly constant at 1.23 ± 0.37 nm−3, indicating that the observed structural transitions are governed primarily by the network specific response to ion bombardment rather than differences in Ar uptake itself." (Section II C, p. 13)

**Check.** One number is given, with a spread of 30 %, and no figure shows the Ar density against x or flux ratio. The flux ratio varies over three decades (10⁻³ to 1), so the incorporated Ar cannot be constant at all of them unless the number is an average over the map. The inference that Ar uptake is not responsible follows only if Ar density is constant at each x, which is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 13
- **Would settle it:** n_Ar against x and flux ratio.
- **Summary:** A single averaged number with a 30 % spread; the dependence on dose is not shown.

### D-12: robustness of the descriptors

**Claim (verbatim).** "The resulting structural properties remained largely unaffected, whereas larger deviations were observed for stress-related quantities" (Methods, p. 30)

**Check.** The SI (p. 47) gives mean percentage deviations after additional equilibration of 3.22 % (Si dangling bonds), 1.80 % (NBO), 19.18 % (oxygen vacancies), 0.01 % (Si–O), 1.92 % (Si–Si) and 0.09 % (density), and up to 166.56 % for stress. Five of six structural descriptors are within about 3 %; the oxygen-vacancy density, the descriptor the main text relies on most, changes by about 19 %, which is not "largely unaffected" for a quantity compared across decades only qualitatively. The Si–Si/Si–O ratio is stable (≈ 2 %).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI pp. 46–47
- **Would settle it:** n_VO from the equilibrated structures shown in Fig. 8a.
- **Summary:** True for five of six descriptors; the oxygen-vacancy density shifts by about 19 %.

### D-13: electrons as the origin of structural change

**Claim (verbatim).** "These electron processes are unlikely to constitute the primary origin of the observed structural modifications, although they may contribute to short-lived local relaxation processes." (Section II C, p. 13)

**Check.** The SI (Fig. S5, Table S1) calculates heat from a single 25 eV electron deposited in one surface cell with the full energy as heat, relaxing in about 1–10 ps into the TiN. That shows that thermal heating by electrons is brief. It does not address non-thermal effects of electron impact (electronic excitation, charging, vacancy aggregation under electron injection, which the paper itself mentions with [35, 36]). The statement is hedged ("unlikely") and is a side point.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 13, SI pp. 43, 46
- **Would settle it:** a calculation or measurement of electron-stimulated defect formation at 10–26 eV.
- **Summary:** Thermal effects of electrons are shown to be brief; non-thermal effects are not addressed.

## Group D summary

- Verdicts: 3 Supported, 6 Partially Supported, 3 Unsupported, 1 Contradicted, 0 Cannot Evaluate. (D-01, D-04, D-05 Supported; D-07, D-08, D-09, D-10, D-12, D-13 Partially Supported; D-02, D-03, D-11 Unsupported; D-06 Contradicted.)
- Claims that other groups depend on: D-01, D-03, D-06, D-09
- Registry changes made in this phase: none
