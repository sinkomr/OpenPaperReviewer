# Group B: Seebeck coefficient

Fig. 3 values (μV/K, ±3) at 300, 350, 400, 450, 500, 550, 600 K: 82 nm 266, 270, 275, 280, 284, 290, 303; 199 nm 309, 313, 332, 344, 361, 355, 373; 616 nm 318, 330, 340, 355, 383, 392, 406; 813 nm 314, 324, 346, 358, 377, 382, 402. Comparison curve ("He et al.", ref. [32]) 211 at 300 K rising to 320 at 600 K.

### B-01: Positive Seebeck coefficient, p-type

**Check.** Every film point in Fig. 3 lies between 266 and 406 μV/K, so the sign is positive throughout and p-type conduction follows. Of the two references attached, [31] concerns YbB6 by its record title and adds nothing for SnS; the claim does not need it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** All Seebeck values in Fig. 3 are positive (266-406 μV/K), which indicates p-type conduction.

### B-02: Films have higher Seebeck coefficient than undoped bulk SnS

**Claim (verbatim).** "Compared with undoped bulk SnS materials[32], the SnS films in this study demonstrate generally higher Seebeck coefficients." (Sec. 3, p. 6; Fig. 3)

**Internal evidence.** In Fig. 3 the 199, 616 and 813 nm films lie 50 to 110 μV/K above the "He et al." curve at every temperature. The 82 nm film lies above it up to about 520 K and below it at 550 and 600 K (290 against about 297, 303 against 320).

**Literature.** The abstract of [32] describes its samples as "hole-doped tin sulfide (SnS) crystals" with a power factor of "~30 … μW cm-1 K-2 at 300 K" [C-001]. The paper's bulk curve gives S²σ = (211 μV/K)² × 6.9×10⁴ S/m = 30.7 μW cm⁻¹ K⁻² at 300 K, which matches that hole-doped crystal. The comparison material is therefore a deliberately doped single crystal, not "undoped bulk SnS". The full text of [32] was not accessible.

**Alternatives.** A doped crystal has a higher carrier concentration than an undoped film, and the Seebeck coefficient falls as carrier concentration rises (the paper's own Eq. (4)). A higher Seebeck coefficient in the films than in a hole-doped crystal is what a lower hole concentration alone would give; nothing in the paper separates this from an effect of film structure (P-6).

**Standard practice.** A reference of the same doping state (P-6).

**Strongest reading.** Three of the four films have a higher Seebeck coefficient than the hole-doped SnS crystal of [32] over 300 to 600 K; the 82 nm film does so only below about 520 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3; C-001
- **Would settle it:** the Seebeck coefficient and Hall carrier concentration of undoped bulk SnS (ideally a polycrystal from the sputtering target) alongside the films.
- **Summary:** Three films exceed the comparison curve at all temperatures, but that curve is a hole-doped crystal per the abstract of [32], not undoped bulk, and the 82 nm film falls below it above 520 K.

### B-03: Enhancement attributed to energy filtering

**Claim (verbatim).** "This enhancement is primarily attributed to the unique energy filtering effect in low-dimensional materials." (Sec. 3, p. 6)

**Internal evidence.** None is offered. The paper shows no grain-boundary barrier height, no carrier concentration, no mobility and no comparison at fixed carrier concentration. Its own conductivity data argue against barrier-controlled transport: σ falls with temperature in every film, by a factor of 2.2 to 2.9 between 300 and 600 K (Fig. 4), close to the T^-1.5 of phonon-limited mobility (2^1.5 = 2.8); the paper itself explains this by phonon scattering (C-04). Transport limited by grain-boundary barriers is thermally activated and would rise with temperature.

**Literature.** [33] concerns skutterudites by its record title and was not opened. The comparison that defines the "enhancement" is with a hole-doped crystal [C-001] (B-02).

**Alternatives.** Lower hole concentration than the doped reference crystal explains a higher Seebeck coefficient without any filtering; nothing excludes it. The thickness trend also runs against a boundary effect: the thinnest film, with the most boundary per volume, has the lowest Seebeck coefficient (B-05).

**Standard practice.** An energy-filtering claim is normally supported by a Seebeck coefficient above the value expected at the measured carrier concentration (a Pisarenko comparison), with Hall data (P-29; judgement, no benchmark source opened), and by a test of the alternative (P-8). The claim needs these.

**Strongest reading.** Energy filtering is a possible contribution that the paper does not test.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 3, p. 6 (no data offered); Fig. 4 (σ falls with temperature); Fig. 3 (thinnest film lowest); C-001
- **Would settle it:** Hall carrier concentrations for the films and a Pisarenko plot against bulk SnS at the same carrier concentration.
- **Summary:** No carrier, mobility or barrier data are offered; the lower doping of the films relative to the hole-doped reference crystal explains the difference without energy filtering.

### B-04: Quantum confinement enhances the Seebeck coefficient

**Claim (verbatim).** "Furthermore, quantum confinement effects reshape the electronic band structure. The resulting density of states (DOS) peak near the Fermi level increases the energy derivative of carriers at the band edge, which further enhances the Seebeck coefficient[34]." (Sec. 3, p. 6)

**Internal evidence.** None is offered: no optical gap, photoemission, band-structure calculation or any size-dependent electronic signature.

**First-principles size check.** Confinement changes the density of states when the level spacing is at least comparable to k_BT. For a film of thickness d the lowest subband energy is E₁ = h²/(8m*d²). With d = 82 nm and m* between 0.2 and 1 electron masses, E₁ = 0.28 to 0.06 meV, against k_BT = 25.9 meV at 300 K: smaller by a factor of 90 to 460. For the thicker films it is smaller still. (Reviewer's estimate; the mass range spans the hole masses of 0.21 to 1.35 electron masses calculated for SnS in [C-004], and the conclusion holds for any mass above about 0.01 electron masses.)

**Literature.** [18], which the paper cites for confinement, sets the condition: enhancement occurs "when the ratio L/Λ is smaller than one (L < Λ)", with thermal de Broglie wavelengths of 4.5 nm (Si), 5 nm (PbTe) and 32 nm (Bi) [C-003]. With its definition, Λ at 300 K is 4.3 to 9.6 nm for m* of 1 to 0.2 electron masses (reviewer's calculation), so the films are 9 to 190 times too thick. [34] concerns bulk semiconductors by its record title and was not opened.

**Alternatives.** The paper also suggests confinement "similar to those in quantum dots" at grain boundaries (p. 6). That would need grains or barrier-defined regions of a few nanometres; Fig. 1 shows grains of tens to hundreds of nanometres, and no such structure is shown.

**Data against it.** The trend with thickness is opposite to what confinement would give: the Seebeck coefficient rises with thickness (B-05), and the paper says the two thickest films "more closely resemble those of bulk materials" (p. 8).

**Standard practice.** A size check against the de Broglie wavelength [C-003] (P-26) and direct evidence of a changed electronic structure (P-12).

**Strongest reading.** Nothing in the paper indicates quantum confinement in these films; the paper's own cited theory and thickness trend point the other way.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 3, p. 6 (asserted); Fig. 3 (S rises with thickness); C-003; C-004
- **Would settle it:** an estimate of the carrier de Broglie wavelength in SnS against film thickness and grain size, or a measured size-dependent change of the band gap.
- **Summary:** No evidence is offered; films of 82-813 nm are far above the de Broglie-wavelength scale that cited ref. [18] requires, and S rises with thickness, opposite to confinement.

### B-05: Seebeck coefficient increases with thickness

**Check.** At every temperature in Fig. 3 the order is 82 nm < 199 nm < 616 nm ≈ 813 nm (for example 266, 309, 318, 314 μV/K at 300 K). The two thickest films are within the reading uncertainty of each other at several temperatures, which "generally" covers. No measurement uncertainty is given (P-3), but the 82 nm film is 40 to 100 μV/K below the others, well beyond any plausible instrument error.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 3 shows S ordered 82 < 199 < 616 ≈ 813 nm at every temperature.

### B-06: Thickness trend explained by carrier concentration

**Claim (verbatim).** "This phenomenon can be explained by changes in carrier concentration. Typically, thinner films contain more lattice defects. These defects introduce additional electrons or holes, leading to higher carrier concentrations[41]." (Sec. 3, p. 8; Eq. (4))

**Internal evidence.** No carrier concentration was measured. The conductivity gives no independent support: σ at 300 K is 31 to 35×10³ S/m for all four films (Fig. 4), so a higher carrier concentration in the 82 nm film would have to be offset by a lower mobility, which is also unmeasured. Eq. (4) is the expression for a degenerate semiconductor and predicts S proportional to T at fixed n; the 82 nm film's S rises by 14 % while T doubles, so the equation is being applied outside its range or n changes strongly with temperature.

**Literature.** [41] concerns two-dimensional WS2 by its record title; it was not opened.

**Alternatives.** Different composition or phase content between films (A-04), or a substrate or interface layer that matters more in the thinnest film; nothing excludes these.

**Standard practice.** Hall measurements on each film (P-29; judgement, no benchmark source opened). The claim needs them.

**Strongest reading.** A reasonable hypothesis, consistent in sign with Eq. (4), that the paper does not test.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3, p. 8 (no carrier data); Fig. 4
- **Would settle it:** Hall carrier concentration of each film.
- **Summary:** A plausible explanation, but no carrier concentration was measured and the conductivity is the same for all thicknesses.

### B-07: Seebeck coefficient rises with temperature

**Check.** All four film curves and the comparison curve in Fig. 3 rise from 300 to 600 K (82 nm by 14 %, the others by 21 to 28 %, the comparison curve by 52 %), apart from a single dip of the 199 nm film at 550 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 3 shows S rising from 300 to 600 K for all four films and for the comparison curve.

### B-08: The rise with temperature is caused by grain-boundary energy filtering

**Claim (verbatim).** "This behavior arises because grain boundaries reduce carrier mobility and influence the Seebeck coefficient through energy filtering[9]." (Sec. 3, p. 8; restated in Conclusion 2: "the Seebeck coefficient rises due to energy filtering")

**Internal evidence.** None beyond the trend itself. The paper's own figure contains a control that speaks against the explanation: the comparison curve, a crystal per the abstract of [32] [C-001] and so without the grain boundaries of a sputtered film, rises more steeply than any film (211 to 320 μV/K, +52 %, against +14 % to +28 %). The same sentence in the paper covers "SnS films … and bulk SnS" with one grain-boundary explanation.

**Literature.** [9] is a study of SnTe nano-films by its abstract [C-007]; the abstract does not mention energy filtering, and the full text was not accessible.

**Alternatives.** A Seebeck coefficient that rises with temperature at roughly constant carrier concentration is the ordinary behaviour of an extrinsic semiconductor (the paper's Eq. (4) has S increasing with T). Nothing in the paper excludes this simpler account, and the bulk curve favours it (P-6, P-8).

**Standard practice.** A test that distinguishes filtering from ordinary band transport, such as the temperature dependence of mobility together with S at known carrier concentration (P-29).

**Strongest reading.** The Seebeck coefficient rises with temperature; the cause is not identified, and grain boundaries are not needed to explain it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3 (the crystal comparison curve rises more steeply than the films); C-001
- **Would settle it:** temperature-dependent Hall mobility and carrier concentration for one film, compared with the bulk trend.
- **Summary:** The comparison crystal, which has no film grain boundaries, shows a steeper rise of S with temperature than the films, so the rise does not require energy filtering.

### B-09: High-temperature slowing and decline of the Seebeck coefficient

**Claim (verbatim).** "However, the trend reverses in the high-temperature region. The rate of increase for the 82 nm sample slows down, while the 199 nm sample even shows a decline after 550 K." (Sec. 3, p. 8; Fig. 3)

**Internal evidence.** Fig. 3 shows otherwise on both points. The 82 nm film's successive steps are +4, +5, +5, +4, +6 and +13 μV/K: the last step, 550 to 600 K, is the largest, so the rise speeds up. The 199 nm film falls between 500 and 550 K (361 to 355) and then rises to 373 at 600 K, its highest value; it does not decline after 550 K. The 6 μV/K dip is about twice the reading uncertainty and is one point with no stated measurement uncertainty. The 616 and 813 nm films and the comparison curve show no reversal.

**Literature.** None needed.

**Alternatives.** A single-point dip of this size is within what an unrepeated measurement can produce (P-20, P-21).

**Standard practice.** Text that matches the figure (P-18).

**Strongest reading.** One film shows one low point at 550 K; no curve reverses.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3 against Sec. 3, p. 8
- **Would settle it:** repeat measurements of the 199 nm film at 500-600 K with uncertainties.
- **Summary:** Fig. 3 shows the 82 nm rise accelerating (largest step last) and the 199 nm film rising after 550 K to its maximum at 600 K, the opposite of the text.

### B-10: Weakened filtering and bipolar conduction cause the decline

**Claim (verbatim).** "This suggests that carriers acquire sufficient kinetic energy at high temperatures to overcome grain boundary barriers, thereby weakening the filtering effect on low-energy carriers[9]. Additionally, the bipolar effect[44], which occurs readily in narrow-bandgap materials at high temperatures, contributes significantly to this decline." (Sec. 3, p. 8)

**Internal evidence.** The decline to be explained is not in the data (B-09). The explanation also conflicts with B-08 and Conclusion 2, where energy filtering is what makes S rise with temperature.

**Literature.** [8] gives the band gap of SnS as 1.2 eV and calls it "relatively wide" [C-002]. [44] concerns CaMg2Bi2 by its record title; not opened.

**Order-of-magnitude check.** With a 1.2 eV gap, the intrinsic carrier density at 600 K is about N·exp(−E_g/2k_BT) = 7×10¹⁹ cm⁻³ × exp(−11.6) ≈ 6×10¹⁴ cm⁻³ (effective masses of one electron mass assumed). A Seebeck coefficient of 300 to 400 μV/K at 600 K corresponds to a hole density of order 5×10¹⁸ to 2×10¹⁹ cm⁻³ in the same single-band estimate. Minority carriers are then some four orders of magnitude fewer than holes and cannot contribute "significantly". The estimate is insensitive to the assumed masses at this level.

**Alternatives.** Measurement scatter (B-09).

**Standard practice.** An explanation should follow an established observation (P-8).

**Strongest reading.** None: there is no decline, and bipolar conduction is negligible for a 1.2 eV gap below 600 K.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** B-09
- **Basis:** paper: Fig. 3; C-002
- **Would settle it:** repeat measurements establishing whether any downturn exists, and Hall data above 500 K.
- **Summary:** The decline it explains is not in Fig. 3, and bipolar conduction is negligible below 600 K for the 1.2 eV gap given in the paper's ref. [8].

### B-11: Maximum Seebeck coefficient

**Check.** The 616 nm point at 600 K in Fig. 3 reads 406 ± 3 μV/K and is the highest point in the figure (813 nm: 402). No measurement uncertainty is stated (P-3); the two thickest films are not distinguishable at this level, which does not affect the value quoted.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 3 shows 406 μV/K for the 616 nm film at 600 K, the highest value plotted.

## Group B summary

- Verdicts: 4 Supported, 1 Partially Supported, 5 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02, B-03, B-04, B-05
- Registry changes made in this phase: none
