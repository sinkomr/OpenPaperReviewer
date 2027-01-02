# Phase 3: Group C, Resistivity, magnetoresistance and Hall

### C-01: Metallic temperature dependence

**Check.** Fig. 2c shows a monotonic rise of resistance with temperature at 0, 1 and 3 T. The size of the field effect in this panel is taken up under C-03.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** R(T) rises monotonically at all three fields.

### C-02: Resistance values and residual ratio

**Claim (verbatim).** "The room temperature resistivity of 300K was recorded to be ~1.27 mΩ, while the value of resistivity at the lowest recorded temperature, i.e., at 2 K (2K) was found to be 0.45 mΩ. The residual resistivity (300K/2K) value is 2.903" (p. 9, Fig. 2c)

**Internal evidence.** 1.27/0.45 = 2.82, not 2.903. Fig. 2c reads 0.515 ± 0.005 (not 0.45) at 2 K and 1.285 at 300 K, a ratio of 2.50. The quantity is a resistance (mΩ), not a resistivity. Order of magnitude, with t = 22 nm and an assumed width/probe-spacing ratio w/L of 0.3–3 (dimensions are not given): ρ = R t w/L = 1.28×10⁻³ Ω × 2.2×10⁻⁸ m × (0.3–3) = 0.8–8×10⁻¹¹ Ω m at 300 K. Copper at 300 K is 1.7×10⁻⁸ Ω m, so the flake would be 200–2000 times more conductive than copper.

**Literature.** The copper value is a textbook constant and was not re-opened; the recomputation of the ratio needs no source.

**Alternatives.** A unit error (Ω written as mΩ), a two-terminal or shunted geometry through the Au electrodes under the flake, or a mislabelled axis. A unit error of 10³ would restore an ordinary metal.

**Standard practice.** Resistivity with geometry and uncertainty (P-2, P-8).

**Reply from the paper.** Fig. 2c still shows a metallic R(T) (C-01), which is the conclusion drawn from these numbers, so a correction of the values and units leaves it standing.

**Strongest reading.** The device is metallic with a resistance ratio of about 2.5; the absolute scale is not usable as printed.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2c; paper: p. 9
- **Would settle it:** Raw V/I values with probe spacing, width and thickness, giving resistivity in Ω cm.
- **Summary:** The ratio does not follow from the values, the 2 K value disagrees with the figure, and the units imply an impossible resistivity.

### C-03: Magnetoresistance size and shape

**Claim (verbatim).** "It can be noticed that MR is positive and increases monotonically with increasing B without any signs of saturation" (p. 9, Figs. 2d, S6a)

**Internal evidence.** Figs. 2d and S6a give a positive MR reaching 2.6–3.0 % at 9 T, about 0.4–0.6 % at 3 T at 2 K and under 0.2 % at 3 T at 300 K. Fig. 2c gives, at 3 T against 0 T, (0.540 − 0.515)/0.515 = 4.9 ± 1.4 % at 2 K and (1.365 − 1.285)/1.285 = 6.2 ± 0.6 % at 300 K. Even 1 T shows 4.7 % at 300 K. The disagreement is about a factor of 10 at low temperature and more than 30 at 300 K, far beyond reading error. Fig. S6a’s lowest tick is also printed “5.0” where 0.5 belongs.

**Literature.** Not needed.

**Alternatives.** Different cool-downs, contacts or devices, or offsets between temperature sweeps. None is mentioned.

**Standard practice.** Agreement between R(T,B) and R(B,T) (P-9).

**Reply from the paper.** The claim concerns sign and shape, and Figs. 2d and S6a show both. The magnitude, including the “~3% at 2 K” of the following sentences on p. 9, is what Fig. 2c leaves open; it calls for a correction or explanation.

**Strongest reading.** A positive, unsaturated MR at a fixed temperature; its magnitude is not settled by the paper.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2c; paper: Fig. 2d; paper: Fig. S6a
- **Would settle it:** R(B) raw traces at 2 K and 300 K beside R(T) at fixed fields from the same cool-down.
- **Summary:** Positive non-saturating MR is shown, but Fig. 2c implies an MR several times larger than Figs. 2d and S6a.

### C-04: Non-saturating MR as a sign of topology

**Claim (verbatim).** "This non-saturating MR is somewhat anomalous and cannot be explained using semiclassical theory for a trivial band structure [29]." (p. 9)

**Internal evidence.** The MR is a few per cent and close to B² (Fig. 2d), the ordinary low-field form of orbital magnetoresistance (ω_cτ ≪ 1), which does not saturate in that regime for any band structure.

**Literature.** Ref. 29 (LaSbTe) attributes its large non-saturating MR to near-compensation of electrons and holes found by a semiclassical two-band fit [C-005]; it does not say that a trivial band structure cannot give non-saturating MR.

**Alternatives.** Low-field orbital MR; compensated or anisotropic multiband transport.

**Standard practice.** Fit of the standard model before invoking topology (P-4).

**Strongest reading.** The MR is unsaturated up to 9 T, which by itself says nothing about topology.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2d; C-005
- **Would settle it:** A Kohler-scaling and multiband fit of ρxx and ρxy together.
- **Summary:** The cited work explains its large non-saturating MR with a semiclassical two-band model.

### C-05: Hole-type Hall response

**Check.** Fig. S6b shows a positive, nearly linear ρxy(B) at 2 and 5 K (one tick label is misprinted as 0.50 for 0.05). Assuming the standard sign convention, this is a net hole-like response; Ta3SiTe6 also shows hole-type Hall response.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** ρxy has a positive slope.

### C-06: High hole carrier concentration

**Claim (verbatim).** "Hall measurements reveal a high hole carrier concentration" (Abstract)

**Internal evidence.** The slope of Fig. S6b, 0.15 mΩ cm at 9 T, gives a single-carrier density n = B/(eρxy) = 9 T / (1.6×10⁻¹⁹ C × 1.5×10⁻⁶ Ω m) = 3.7×10²⁵ m⁻³ = 3.7×10¹⁹ cm⁻³. Fig. S6d reports n_h ≈ 9×10²¹ cm⁻³, 240 times larger. A two-band situation can give a net Hall density below either band density, but the quoted parameters do not reproduce the curve (C-07).

**Literature.** Not needed.

**Alternatives.** Wrong units on ρxy or on n_h.

**Standard practice.** State the net Hall density and show the fit reproducing ρxy (P-10).

**Strongest reading.** Transport is net hole-like. How high the hole density is remains undetermined.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. S6b; paper: Fig. S6d
- **Would settle it:** Carrier densities from a joint fit of ρxx and ρxy, with uncertainties, that reproduces both curves.
- **Summary:** Holes dominate the Hall slope, but the quoted densities are inconsistent with that slope.

### C-07: Two-band densities and mobilities

**Claim (verbatim).** "The results indicated that the carrier concentration and mobility of both electrons and holes decreased with increasing temperature, having the hole concentration larger than the electron concentration at all tested temperatures" (p. 9, Figs. S6c–e)

**Internal evidence.** At 2 K, n_e = 9.7×10²⁰, µ_e = 7.85×10⁴, n_h = 8.95×10²¹ cm⁻³, µ_h = 9.4×10⁵ cm²/Vs. Standard two-band tensor: σxx = Σ n e µ/(1+µ²B²), σxy = e B [n_h µ_h²/(1+µ_h²B²) − n_e µ_e²/(1+µ_e²B²)], then invert. At 9 T this gives MR ≈ 190 % (measured ≈ 3 %) and ρxy ≈ 7×10⁻⁴ mΩ cm (measured 0.15 mΩ cm). From 2 K to 80 K the zero-field conductivity implied by the parameters falls about 55-fold, while the measured resistance in Fig. 2c rises only about 1.4-fold. A 3 % MR at 9 T corresponds, for a single-scale estimate MR ~ (µB)², to µ of order 200 cm²/Vs.

**Literature.** The tensor form is that of Eq. (3) in ref. 29 [C-005].

**Alternatives.** Units or powers of ten misprinted on the axes; even so the 55-fold against 1.4-fold temperature mismatch is independent of a common unit factor.

**Standard practice.** Show the fit over both tensor components with uncertainties (P-2, P-10). Fig. S6c shows σxy only, on a scale where data and fit cannot be compared away from B = 0.

**Strongest reading.** No density or mobility value can be relied on.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. S6a; paper: Fig. S6b; paper: Fig. S6d; paper: Fig. S6e; paper: Fig. 2c
- **Would settle it:** Refit ρxx(B) and ρxy(B) simultaneously and plot the model over both.
- **Summary:** Inserting the fitted values into the two-band model misses the measured MR, Hall signal and R(T) by factors of about 40 to 200.

### C-08: Two-band formula

**Claim (verbatim).** "we have further estimated the carrier density and carrier mobilities as a function of temperature from the Hall resistivity data using two model fitting [30]" (p. 9, formula for σxy)

**Internal evidence.** As printed, σxy = [n_e µ_e²/(1+µ_e²B²) + n_h µ_h²/(1+µ_h²B²)] eB, under which electrons and holes could not be told apart from σxy. The two terms must have opposite signs.

**Literature.** Singha et al., Eq. (3), has the difference of the two terms [C-005].

**Alternatives.** A typographical error; whether the fit used the correct form cannot be seen.

**Standard practice.** Correct formula and joint fit (P-5).

**Strongest reading.** A two-band analysis was attempted.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 9 formula; C-005
- **Would settle it:** The formula actually coded in the fit.
- **Summary:** The printed σxy adds electron and hole terms with the same sign.

## Group C summary

- Verdicts: 2 Supported, 3 Partially Supported, 0 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-05, C-07
- Registry changes made in this phase: none
