# Group D: Hall effect and the interfacial channel

Re-read for this group: pp. 8-11, Fig. 6 (rendered and viewed), Fig. S9, Table S1.

Recomputed quantities used below (11.4-nm film unless stated):
- High temperature: Fig. 6(b) and S9(a), Rxy(9 T, 300 K) ≈ −2.0 Ω, so |RH| ≈ 0.22 Ω/T; n = 1/(e t RH) = 1/(1.602×10⁻¹⁹ × 1.14×10⁻⁸ m × 0.22) ≈ 2.5×10²⁷ m⁻³ = 2.5×10²¹ cm⁻³, consistent with Fig. S9(c). Rs(300 K) ≈ 92 Ω (Group B), so µH = RH/Rs ≈ 2.4×10⁻³ m²/Vs ≈ 24 cm²/Vs, consistent with the stated 25.
- Sheet carrier density at 300 K from Fig. S9(c): 11.4 nm, 2.0×10²¹ cm⁻³ × 1.14×10⁻⁶ cm ≈ 2.3×10¹⁵ cm⁻²; 32.5 nm, ≈0.7×10²¹ × 3.25×10⁻⁶ ≈ 2.3×10¹⁵ cm⁻². The same sheet density for a 2.85-fold change in thickness.
- Low temperature: Fig. 6(a), 2 K, low-field slope |RH| ≈ 0.65 Ω/T (Rxy ≈ ∓1.3 Ω at ±2 T), high-field ≈ 0.8 Ω/T. Rs(2 K) = 0.031 Ω (Table S1). For any set of parallel Drude channels, |RH(B→0)|/Rs = |Σ sᵢσᵢµᵢ|/Σσᵢ ≤ maxᵢ µᵢ. So maxᵢ µᵢ ≥ 0.65/0.031 ≈ 21 m²/Vs ≈ 2×10⁵ cm²/Vs. Even a ten-fold error in Rs leaves ≥ 2×10⁴ cm²/Vs.
- Zero-field sheet conductance implied by the paper's fit parameters at 2 K: STA (n = 2×10²¹ cm⁻³ × 11.4 nm = 2.3×10¹⁵ cm⁻², µ = 25 cm²/Vs) ≈ 9×10⁻³ S; 2DEG (0.32×10¹⁴ cm⁻², 3050 cm²/Vs, Fig. 6(c,d)) ≈ 1.6×10⁻² S; STO (10¹⁶ cm⁻³, 1000 cm²/Vs, over an assumed 0.5-mm substrate, thickness not stated) ≈ 8×10⁻² S. Total ≈ 0.1 S, i.e. Rs ≈ 10 Ω, against the measured ≈ 0.03 Ω (≈ 300 times lower).

### D-01: Linear, negative Hall at 100-300 K

**Check.** Fig. 6(b) and S9(a) show straight Rxy(B) with negative slope at 100-300 K. Electron-dominated transport in that range is shown.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-02: n ≈ 2×10²¹ cm⁻³, temperature-independent

**Check.** Fig. S9(c): the 11.4-nm film gives 1.9-2.3×10²¹ cm⁻³, roughly flat; the 32.5-nm film gives ≈0.7×10²¹ cm⁻³, which the text does not mention. The recomputed value from Fig. 6(b) agrees for 11.4 nm.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S9(c), Fig. 6(b)
- **Would settle it:** stating both thicknesses' densities.

### D-03: n consistent with STA/STO reports and n_theory

**Check.** 2×10²¹ is 7.8 times below the one-electron-per-cell value 1.55×10²² cm⁻³, which is not "reasonable agreement" for a film assumed to carry the current alone. [37] gives the STA carrier density as "of order 1022 cm-3" [C-002]; [29]'s abstract gives no 3D density [C-006]. The 32.5-nm film's 0.7×10²¹ cm⁻³ is 22 times below. The equal sheet densities of the two thicknesses (above) suggest the Hall signal does not come from a uniform film.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S9(c); C-002
- **Would settle it:** Hall density of a film on an insulating substrate.

### D-04: High-temperature conduction dominated by bulk STA

**Claim (verbatim).** "Based on these high-temperature transport characteristics, we deduce that conduction is overwhelmingly dominated by the intrinsic bulk STA layer, with parallel conduction channels such as the STA/STO interfacial 2DEG and the oxygen-deficient STO substrate playing a negligible role in this high temperature regime." (pp. 8-9)

**Internal evidence.** A linear Hall trace shows one dominant carrier type, not which layer carries it. The paper's own 300 K data say otherwise: ρ300K falls as the film gets thinner (Fig. 3(d)), which the paper attributes to parallel channels (p. 5, B-08); Rs(300 K) is 63-92 Ω for films from 11.4 to 56.8 nm instead of falling five-fold; and the 300 K sheet carrier density is ≈2.3×10¹⁵ cm⁻² for both 11.4 and 32.5 nm (Fig. S9(c)). A bulk-dominated film would give sheet conductance and sheet density proportional to thickness.

**Literature.** [37] finds STA on insulating GdScO3 has ρ ≈ 1×10⁻⁴ Ω cm and RRR ~1, so most of the temperature dependence of STA/STO is not the film's [C-002].

**Alternatives.** Thickness-dependent film quality could change ρ with thickness, but the paper reports thickness-independent c and rocking-curve width (A-04, A-06) and argues the opposite on p. 5.

**Standard practice.** P-24, P-35.

**Strongest reading.** At 100-300 K a single electron-like carrier type dominates the Hall signal; which layer carries it is not shown, and the thickness dependence points to a channel that does not scale with the film.

- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(d); paper: p. 5; paper: Fig. S9(c)
- **Would settle it:** sheet conductance and Hall density versus thickness compared with a film on an insulating substrate and a bare annealed substrate.

### D-05: µ ≈ 25 cm²/Vs at 300 K, rising on cooling

**Check.** Fig. S9(b) shows the 11.4-nm Hall mobility near 25 cm²/Vs at 300 K rising to ≈730 cm²/Vs at 100 K; recomputed µH at 300 K ≈ 24 cm²/Vs. Stands as a whole-stack Hall mobility.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-06: Non-linear Hall shows coexisting hole- and electron-like carriers

**Claim (verbatim).** "The emergence of this non-linear Hall response provides clear evidence for multi-channel conduction involving coexisting hole- and electron-like charge carriers." (p. 9)

**Internal evidence.** Fig. 6(a) at 2-20 K: Rxy is negative for positive B throughout, with a low-field slope (≈0.65 Ω/T) smaller in magnitude than the high-field slope (≈0.8 Ω/T) at 2 K. For parallel channels of the same sign the low-field |RH| is never smaller than the high-field value, so a smaller low-field slope requires a contribution of opposite sign. The effect is modest and read from a plot.

**Literature.** [37] makes the same argument for STA/STO and notes the hole-like contribution may come from "portions of the Fermi surface with negative curvature" rather than physical holes [C-002].

**Alternatives.** An anomalous Hall contribution (no magnetism is reported); field-dependent mixing of ρxx into Rxy (removed by antisymmetrization, p. 8). Neither is likely.

**Standard practice.** P-26: the multi-carrier fit is the standard next step.

**Strongest reading.** The claim as written, with "hole-like" meaning a positive Hall contribution.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6(a); C-002

### D-07: The hole-like channel is an interfacial 2DEG

**Claim (verbatim).** "uncovering the presence of a high-mobility hole-like interfacial two-dimensional gas (2DEG)" (Abstract)

**Internal evidence.** The location is an input, not an output: the fit sets "s2DEG = +1 to represent hole-like transport at the interface" (p. 10). No measurement localizes the hole-like channel: there is no comparison of its sheet density across film thickness (only two films, Fig. 6(d), with n2DEG differing and erratic), no gating, no film on an insulating substrate, no interface characterization (P-34).

**Literature.** [37], the source of this model, chose the hole-like band to be the 2DEG "because bulk SrTiO3 in the carrier density range of 1016-1017 cm-3 is only known to exhibit electron-like Hall slopes", and its band-alignment picture puts transferred electrons into STO [C-002]. The interfacial gas expected from charge transfer is therefore electron-doped STO, with any hole-like Hall response a band-curvature effect.

**Alternatives.** A hole-like contribution from Fermi-surface curvature in the STA film itself or in a heavily reduced STO region (C-002); none is tested.

**Standard practice.** P-8, P-10, P-35, P-48.

**Strongest reading.** At 2-20 K the Hall signal contains a positive (hole-like) contribution from some channel (D-06); that it is an interfacial 2DEG is assumed.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: p. 10; paper: Fig. 6(d); C-002
- **Would settle it:** the Hall response of STA on an insulating substrate and of a bare reduced STO substrate, or gate dependence of the hole-like component.

### D-08: Fixing nSTA, µSTA at room-temperature values

**Claim (verbatim).** "we constrained three variables—nSTA , µSTA , and µSTO —to ensure a unique and physically meaningful convergence. Specifically, nSTA and µSTA were fixed to the values extracted from our room-temperature Hall measurements" (p. 10)

**Internal evidence.** Fixing parameters ensures convergence, not physical meaning. The paper attributes the high-temperature Hall mobility to the STA film (D-04), and that mobility rises from ≈25 cm²/Vs at 300 K to 730-1050 cm²/Vs at 100 K (Fig. S9(b)). Using 25 cm²/Vs at 2-20 K is inconsistent with the paper's own data under its own attribution. µSTO ≈ 1000 cm²/Vs is fixed from literature without a source opened here; no sensitivity of the results to these choices is shown (P-53).

**Literature.** [62] and [28] are cited for µSTO; [62] was not read. Not needed for the verdict, which rests on the paper's own data.

**Alternatives.** Not applicable.

**Standard practice.** P-15, P-53: show how the fitted 2DEG parameters move when fixed values change.

**Strongest reading.** The fit converges with these constraints; the constraint on µSTA contradicts the measured temperature dependence.

- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 10; paper: Fig. S9(b)
- **Would settle it:** a fit with µSTA free or extrapolated from Fig. S9(b), with the spread of fitted 2DEG values reported.

### D-09: Eq. 3 reproduces the Hall data

**Check.** The fitted curves overlie Rxy(B) in Fig. 6(a). Only Rxy is fitted; ρxx(B) and ρxx(0) are not fitted jointly, residuals and uncertainties are not shown (P-51, P-54), and the parameter set does not reproduce the measured zero-field conductance (D-10). The statement about Rxy stands; the fit is not shown to describe the sample.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6(a); paper: Table S1
- **Would settle it:** a joint fit of ρxx(B) and ρxy(B).

### D-10: nSTO ≈ 10¹⁶ cm⁻³

**Claim (verbatim).** "The fitting yields an estimated substrate carrier concentration of nSTO ≈ 10¹⁶ cm−3 , which matches with values reported for oxygen-deficient STO in prior literature (10¹⁶ − 10²⁰ cm−3 ) [28, 63, 64]." (pp. 10-11)

**Internal evidence.** With the paper's parameters, the three channels give a zero-field sheet conductance of ≈0.1 S (Rs ≈ 10 Ω) for an assumed 0.5-mm substrate; the measured Rs at 2 K is ≈0.031 Ω (Table S1). Reaching 32 S with µSTO = 1000 cm²/Vs needs a sheet density ≈2×10¹⁷ cm⁻², i.e. ≈4×10¹⁸ cm⁻³ over 0.5 mm, or 10¹⁶ cm⁻³ over ~20 cm. Separately, the low-field Hall data require a channel with µ ≥ ~2×10⁵ cm²/Vs (bound above), whereas the fit's highest mobility is 3000. The substrate thickness is not stated, so the conversion uses an assumed value; the mobility bound does not depend on it.

**Literature.** [37] reports nSTO in the range of 10¹⁶ cm⁻³ from its own fits, and notes that "2DEGs in SrTiO3 are characterized by extremely high mobilities, in excess of 100,000 cm2V-1s-1" [C-002]. Low-pO2 growth on STO gives µH,4K ≈ 1.8×10⁴ cm²/Vs and Rsheet,4K ~10⁻² Ω through the substrate bulk [C-004].

**Alternatives.** The substrate channel is far more conductive and mobile than the fit allows.

**Standard practice.** P-24, P-48.

**Strongest reading.** The Rxy shape can be fitted with nSTO ≈ 10¹⁶ cm⁻³ at fixed µSTO; that parameter set is inconsistent with the measured zero-field conductance and the low-field Hall coefficient.

- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table S1 (ρ0, 11.4 nm); paper: Fig. 6(a); paper: p. 10; C-004
- **Would settle it:** a joint ρxx-ρxy fit with all mobilities free and the substrate thickness stated, or a mobility-spectrum analysis.

### D-11: µ2DEG ≈ 3000 cm²/Vs at 2 K

**Claim (verbatim).** "the interfacial mobility increases rapidly with decreasing temperature, reaching a maximum value of µ2DEG ≈ 3000 cm2 V−1 s−1 at 2 K for the 32.5-nm STA film." (p. 11)

**Internal evidence.** Fig. 6(c) shows ≈3050 (11.4 nm) and ≈2900 cm²/Vs (32.5 nm) at 2 K, no uncertainties. The value comes from a fit whose fixed parameters contradict the paper's own data (D-08) and whose parameter set cannot reproduce the measured conductance or low-field Hall coefficient (D-10). Fig. 6(d)'s n2DEG jumps non-monotonically (D-12), a sign of poorly determined parameters (P-49).

**Literature.** [37] reports 2DEG mobilities "of the range of several thousand" from the same model [C-002], so the order of magnitude is not new.

**Alternatives.** The highest-mobility carriers in the sample have µ ≥ ~2×10⁵ cm²/Vs (bound above); the 3000 cm²/Vs channel may be an artefact of the constrained fit.

**Standard practice.** P-17, P-53, P-54, P-55.

**Strongest reading.** A constrained three-carrier fit to Rxy gives a hole-like component with µ ≈ 3000 cm²/Vs; the sample also contains a much higher-mobility channel.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** D-08, D-10
- **Basis:** paper: Fig. 6(a,c), Table S1, Fig. S9(b)
- **Would settle it:** a joint, unconstrained multi-carrier or mobility-spectrum fit of ρxx and ρxy with uncertainties.

### D-12: n2DEG nearly temperature-independent

**Check.** Fig. 6(d): 11.4 nm goes 0.32 → 1.02 (12 K) → 0.58 (15 K) → 0.96×10¹⁴ cm⁻²; 32.5 nm goes 0.25 → 1.14×10¹⁴ cm⁻² from 2 to 20 K. Changes of 3-5 times, non-monotonic for 11.4 nm.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6(d)
- **Would settle it:** correcting the text and giving fit uncertainties.

### D-13: An order of magnitude above LAO/STO

**Claim (verbatim).** "this interfacial mobility is an order of magnitude higher than that of conventional oxide 2DEGs such as the LaAlO3 /SrTiO3 (LAO/STO) heterointerface [14, 30, 31]." (p. 11)

**Internal evidence.** Citation only.

**Literature.** LAO/STO grown at low pO2 shows "µH,4K = 1.8×10⁴ cm2/Vs and Rsheet,4K ∼ 10−2 Ω", "in good agreement with data reported" previously [C-004]; [31] is titled "A high-mobility electron gas at the LaAlO3/SrTiO3 heterointerface" (record only, text not reached) [C-008]. [30] concerns STA on LSAT and reports no 2DEG mobility [C-001]. 3000 cm²/Vs is not ten times the LAO/STO values in the cited literature.

**Alternatives.** If "conventional" means oxygen-annealed LAO/STO, the comparison changes, but the paper does not say so and cites [31].

**Standard practice.** P-60.

**Strongest reading.** 3000 cm²/Vs is within the range reported for LAO/STO, not above it.

- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** C-004
- **Would settle it:** a specific comparison with the LAO/STO sample type and temperature meant.

### D-14: Consistent with STA reports [29, 65]

**Check.** [29]'s abstract gives a highest mobility of 430 cm²/Vs for STA/KTaO3 [C-006], not ~3000; [65] concerns CaIrO3 and was not read. [37] (not cited here) reports "several thousand" for the STA/STO 2DEG fit [C-002]. The statement is consistent with prior STA/STO work but not with the sources cited for it.

- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Basis:** C-006; C-002
- **Would settle it:** citing the source that reports the comparable value.

## Group D summary

- Verdicts: 3 Supported, 4 Partially Supported, 2 Unsupported, 5 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-06, D-07, D-11, D-13 (E-01, E-02); the mobility bound (C-06)
- Registry changes made in this phase: none
