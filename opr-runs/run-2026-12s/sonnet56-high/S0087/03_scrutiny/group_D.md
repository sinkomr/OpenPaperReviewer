# Phase 3, group D: specific heat, effective mass and derived quantities

### D-01: specific-heat jumps at x = 0 and 0.1

**Check.** Fig. 2g and SI S4i, S6i show jumps at the resistive Tc, establishing bulk superconductivity at ambient pressure for these two compositions.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Clear jumps at Tc in both compositions.

### D-02: γ = 113 mJ mol⁻¹K⁻² for the parent

**Check.** SI S4i fits C = γT + βT³ + δT⁵ over 6–10 K. The value agrees with 105–117 mJ mol⁻¹K⁻² in the literature [C-006, C-009]. No uncertainty is given (P-3).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The value reproduces independent measurements.

### D-03: γ comparable to f-electron heavy fermions

**Claim (verbatim).** "This value is remarkably large among d-electron based materials and comparable to that of f-electron heavy-fermion materials" (Results, p. 8; γ = 200 mJ for x = 0.27)

**Internal evidence.** γ is per mole of a formula unit with 17 transition-metal atoms: 200/17 ≈ 12 mJ K⁻² per atom. The fit window (5–10 K) lies just above Tf = 2.7 K.

**Literature.** LiV2O4 has about 214 mJ K⁻² per V [C-003] and Ca2−xSrxRuO4 255 per Ru [C-005]. Spin glasses carry a magnetic specific heat roughly linear in T [C-013].

**Alternatives.** Calculation: the excess over the parent, 87 mJ mol⁻¹K⁻², up to 10 K is an entropy of 0.87 J mol⁻¹K⁻¹, less than the spin entropy of 0.27 Fe (0.27 R ln 2 to 0.27 R ln 5 = 1.6 to 3.6). Fe magnetic specific heat can supply all of it. Per Fe, the excess is about 320 mJ K⁻².

**Standard practice.** Normalise per magnetic or transition-metal atom and separate the magnetic term (P-23, P-24).

**Strongest reading.** The molar C/T of the doped crystal is large because the formula unit is large and Fe adds magnetic entropy.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2g, SI S7h; C-003; C-005; C-013
- **Would settle it:** C/T below 1 K in zero and high field, with the Fe magnetic term separated.
- **Summary:** Per transition-metal atom the value is small, and the excess can be Fe spin entropy.

### D-04: m* = 28 m0 for the parent

**Claim (verbatim).** "For Rh17S15, the calculated m* reaches 28 m0" (Results, p. 8; Fig. 2h)

**Internal evidence.** The formula is not given. A free-electron single-band estimate, m* = 3ħ²γ_V/[k_B²(3π²n)^1/3], with γ_V = 0.113/2.93×10⁻⁴ = 386 J m⁻³K⁻² and n = 0.45×10²⁷ m⁻³, gives 31 m0: the same within the approximations.

**Literature.** Earlier work also reports a strongly enhanced mass [C-008].

**Alternatives.** n is a single-band Hall number in a multiband metal (C-04). m* scales as n^−1/3, so an n wrong by a factor of 5 changes m* by 1.7. With γ_exp/γ_band ≈ 3, a free-electron-scale m* of 28 would imply a band mass near 9 m0.

**Standard practice.** State the formula and the one-band assumption (P-2, P-4, P-13).

**Strongest reading.** A nominal one-band mass of order 30 m0; the model-independent statement is the enhancement over band theory.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2h; p. 8
- **Would settle it:** Quantum-oscillation masses, or the formula with a multiband error estimate.
- **Summary:** A one-band estimate from a Hall number in a multiband metal; formula not stated.

### D-05: γ = 312 mJ mol⁻¹K⁻² at x = 0.67

**Claim (verbatim).** "At a doping level of x = 0.67 in Rh17-xFexS15, γ reaches 312 mJ mol-1K-2" (Abstract; Results p. 8; Fig. 2h)

**Internal evidence.** SI S14g is the only data behind the value. The fit C = γT + βT³ + δT⁵ uses 8–15 K and gives γ = 312.5. Below 8 K the data leave the fitted curve and fall well under it: at 2 K the data give C ≈ 0.30 J mol⁻¹K⁻¹ against about 0.63 for the fit. Digitised C/T (mJ mol⁻¹K⁻²): about 150 ± 30 at 2 K, 170, 190, 220, 250 at 5 K, 275, 290, 310 at 8 K. C/T falls steadily on cooling, by half between 8 and 2 K. The other compositions are fitted from 5 or 6 K to 10 K; the change of window is stated in the caption but not justified for x = 0.67 beyond avoiding the glass.

**Literature.** A spin glass can have a broad maximum of magnetic specific heat near Tf, and many have a term linear in T at low temperature [C-013]. Here Tf = 7 K, so the fit window (1.1 to 2.1 Tf) lies where such a broad feature is expected to extend.

**Alternatives.** The authors could say 312 is the γ of the state above the glass. The data still give the low-temperature limit: a magnetic term only adds to C, so the electronic C/T at 2 K cannot exceed the measured total of about 150. The 8–15 K slope is dominated by Fe magnetic specific heat (ordinary, not excluded). The negative δ and the larger β (0.84 against 0.55–0.71) are what a fit absorbing such a hump would produce.

**Standard practice.** γ is the T → 0 limit of the electronic C/T; it is taken from data that follow the fitted form, with magnetic terms separated (P-8, P-18, P-21, P-23).

**Strongest reading.** C/T of the x = 0.67 crystal is about 310 mJ mol⁻¹K⁻² at 8 K and about half that at 2 K, including all magnetic contributions.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: SI Fig. S14g; Fig. 2g
- **Would settle it:** C(T, H) of x = 0.67 to below 0.5 K, with the magnetic part subtracted or driven out by field.
- **Summary:** The paper's own low-temperature data lie at about half the extrapolated 312.

### D-06: m* = 45 m0 at x = 0.67

**Claim (verbatim).** "At x = 0.67, m* is enhanced to 45 m0" (Results, p. 8; Fig. 2h)

**Internal evidence.** m* is proportional to γ. With C/T ≈ 150 at 2 K in place of 312, the same scaling gives 45 × 150/312 ≈ 22 m0 (17 to 26 m0 over 150 ± 30), below the parent value of 28.

**Literature.** As D-05.

**Alternatives.** As D-05, plus the one-band assumption of D-04.

**Strongest reading.** No mass enhancement over the parent is established at x = 0.67.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-05
- **Basis:** paper: SI Fig. S14g; Fig. 2h
- **Would settle it:** As D-05.
- **Summary:** The mass is computed from a γ that the low-temperature data do not support.

### D-07: Fe doping enhances γ and m*

**Claim (verbatim).** "Fe doping results in a further enhancement of both the γ and electron effective masses." (Abstract; Results p. 8)

**Internal evidence.** For x = 0.27–0.48 the total C/T near 2 K (about 200, from Fig. 2g and the SI panels, with fit lines overlapping some points) is larger than the parent's γ. It contains the spin-glass contribution, which the fits above Tf do not remove. At x = 0.67 C/T at 2 K is lower than at x = 0.48.

**Literature.** Spin-glass magnetic specific heat is roughly linear in T at low temperature [C-013].

**Alternatives.** Fe magnetic specific heat (see D-03: entropy budget allows all the excess). This is the ordinary explanation and nothing in the paper excludes it.

**Standard practice.** Separate magnetic from electronic terms before quoting a mass (P-8, P-9, P-23).

**Strongest reading.** Fe substitution raises the low-temperature specific heat for x = 0.27–0.48.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 2g, 2h; SI S7h, S14g; C-013
- **Would settle it:** An electronic mass probe insensitive to local-moment entropy (quantum oscillations, ARPES, optics), or field-separated specific heat.
- **Summary:** The added specific heat is not shown to be electronic; Fe spins can account for it.

### D-08: second only to LiV2O4

**Claim (verbatim).** "second only to the well-documented d-electron heavy-fermion material LiV2O4." (Abstract; Results p. 8)

**Internal evidence.** Rests on 312 (D-05).

**Literature.** LiV2O4 has γ ≈ 420–428 mJ per mole of LiV2O4, two V atoms [C-002, C-003]. Per transition-metal atom that is about 214, against 312/17 ≈ 18 here. Ca2−xSrxRuO4 reaches 255 per Ru [C-005], also far above 18. No source cited by the paper ranks Rh17−xFexS15.

**Alternatives.** The per-formula-unit ranking depends on how large the formula unit is.

**Standard practice.** Compare per atom, and with values taken at comparable temperatures (P-11, P-24).

**Strongest reading.** None: with γ ≈ 150 per formula unit the compound is below the layered ruthenate even on a molar basis (255 [C-005]).

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** D-05
- **Basis:** paper: SI Fig. S14g; C-003; C-005
- **Would settle it:** A measured electronic γ(0), compared per transition-metal atom.
- **Summary:** The ranking rests on an unsupported γ and a per-formula-unit comparison.

### D-09: Debye temperature trend

**Claim (verbatim).** "ΘD remains nearly constant up to x = 0.34 and then decreases abruptly to 420 K at x = 0.67." (Results, p. 8; Fig. 2i)

**Internal evidence.** Recomputed from β in the SI (0.59, 0.57, 0.55, 0.56, 0.71, 0.84): 472, 478, 484, 481, 444 and 420 K. The fall begins by x = 0.48, not after it, and the x = 0.67 value comes from a different fit window on a magnetic background.

**Literature.** Not needed.

**Alternatives.** The fit absorbing magnetic specific heat into β.

**Strongest reading.** Fitted ΘD is flat to 0.34 and lower at 0.48 and 0.67.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI β values; Fig. 2i
- **Would settle it:** Fits with a common window and an explicit magnetic term.
- **Summary:** Numbers recompute, but the drop is partly fit-window and magnetic background.

### D-10: λ mirrors Tc

**Claim (verbatim).** "λe-p decreases gradually, mirroring the suppression trend of Tc" (Results, p. 8; Fig. 2i)

**Internal evidence.** λ is computed from Tc and ΘD by the McMillan formula (Eq. 3), so it follows Tc by construction. Recomputed: 0.57 (x = 0), 0.47 (x = 0.48).

**Literature.** The McMillan inversion assumes phonon pairing without magnetic pair breaking.

**Alternatives.** Magnetic pair breaking by Fe lowers Tc with λ unchanged: the ordinary explanation, and at odds with the paper's own spin-fluctuation proposal.

**Strongest reading.** A formal McMillan λ computed from Tc falls with x.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. 3, Fig. 2i
- **Would settle it:** An independent λ (calculation or tunnelling).
- **Summary:** The trend is built into the formula and ignores magnetic pair breaking.

### D-11: unconventional regime on the Uemura plot

**Claim (verbatim).** "Rh17-xFexS15 samples with x ≤ 0.67 fall well within the unconventional superconductivity regime" (Results, p. 8; Fig. 2j)

**Internal evidence.** Fig. 2j shows five points; x = 0.67 has no Tc, so "x ≤ 0.67" overreaches. T_F comes from the one-band n and m* (about 90 K at x = 0, above 200 K for x ≥ 0.27).

**Literature.** The Uemura band is an empirical guide, not a test of pairing [C-006 reports a nodeless gap for the parent].

**Alternatives.** A heavy band with phonon pairing also has large Tc/T_F.

**Strongest reading.** Nominal Tc/T_F for x ≤ 0.48 lies near the range where many unconventional superconductors sit.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2j, Eq. 4
- **Would settle it:** Superfluid density from penetration depth or µSR to get T_F.
- **Summary:** Rests on one-band estimates, includes a non-superconducting composition and does not test pairing.

## Group D summary

- Verdicts: 2 Supported, 4 Partially Supported, 2 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02, D-04, D-05, D-07, D-11
- Registry changes made in this phase: none
