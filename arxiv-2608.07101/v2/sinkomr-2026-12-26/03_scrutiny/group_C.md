# Group C: Mean-field comparison and scaling

### C-01: Finkel'stein plus fluctuation fit

**Claim (verbatim).** "the combination of the Gaussian fluctuations with the Finkel'stein comtribution (light blue line) describes the the measured Tc0 (RN ) very satisfactorily (dark blue line) with only one free parameter γc = 5.312." (Methods p. 10; ED Fig. 4)

**Internal evidence.** ED Fig. 4: agreement within about 0.7 K at most points. At R300 ≈ 3.0 kΩ the data give 1.6 K and the curve 2.7 K; at 1.8 kΩ, 5.9 against 6.7 K. The curve reaches zero near 3.9 kΩ. The films with Tc0 ≈ 1.0-1.15 K in Fig. 3 are not shown. Tc00 is 14 K on p. 10 and 14.3 K in the caption, so it is a second choice made beside γc.

**Literature.** [3], [55] give the formula; not reopened.

**Alternatives.** Ageing and oxidation may change R300 and Tc0 differently between wafers.

**Standard practice.** Residuals and all films.

**Strongest reading.** One curve reproduces the overall trend of Tc0 with R300.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: ED Fig. 4
- **Would settle it:** The fit with residuals for all films.
- **Summary:** The curve follows the trend but misses one strongly disordered film by about 1.1 K (1.6 K measured, 2.7 K on the curve).

### C-02: printed Finkel'stein formula

**Claim (verbatim).** "where Tc00 is the pairing temperature in the clean case, γc = ln[ℏ/(kB Tc00 τ )] with mean free time τ" (Methods p. 10, Eq. 6; SI Eq. S.11)

**Internal evidence.** Eq. 6 gives ln(Tc0/Tc00) = −1/γ + (2/√t) artanh(√t/2γ). For γ = +5.312 this is +t/(12γ³) ≈ 0: at R300 = 3.5 kΩ, t = 0.213 and the factor is 1.000, while ED Fig. 4 falls to about 1 K. S.11 defines γc = 1/log(Tc00 τ), a negative number (−1/5.312), unlike p. 10. With that definition and the printed tD = (π/2)e²R/h, the argument exceeds 1 above R300 ≈ 2.3 kΩ and the formula is undefined, while the curve runs to 3.9 kΩ. With that definition, Gi = 0.27 RNe²/h and tD ≈ 0.47 e²R/h instead, the bracket printed in the ED Fig. 4 legend reproduces the dark-blue curve to within 0.1 K (checked against pixels of the curve).

**Literature.** The formula is attributed to [55], not reopened.

**Alternatives.** Misprints in the p. 10 definition of γc and in the tD prefactor, with a correct formula in the code. The reproduction with tD ≈ 0.47 e²R/h supports this.

**Standard practice.** Printed equations reproduce the plotted curve (P-12).

**Strongest reading.** The curve is the Finkel'stein-type law of S.11 with the S.11 definition of γc and a different tD prefactor from the printed one.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. 6; paper: Eq. S.11; paper: ED Fig. 4
- **Would settle it:** A corrected definition of γc and tD, or the code used for the curve.
- **Summary:** The p. 10 definition of γc gives no suppression and the printed tD fails above 2.3 kΩ; a different tD prefactor reproduces the curve.

### C-03: Gi in the Methods

**Claim (verbatim).** "Gi(RN ) = RN 7ζ(3) 4e2 /(π 3 h) = 1.086 RN e2 /h is the Ginzburg-Levanyuk number" (Methods p. 9)

**Internal evidence.** p. 5 gives Gi = 7ζ(3)e²RN/(π³h) ≈ 0.27 RNe²/h and uses it in Eq. 5; p. 9 gives four times that. In ED Fig. 4 the light-blue curve (11.1 K at 5 kΩ) is not reproduced by 1.086 (about 4.9 K), nor exactly by 0.27 (about 9.9 K).

**Literature.** König et al. give Gi = 7ζ(3)/(π³g) with TBKT = Tc(1 − 4Gi); with g = h/(e²R), as their K = πgΔ/(16T) implies, this is 0.27 Re²/h [C-005].

**Alternatives.** The factor 4 of Eq. 5 may have been folded into Gi on p. 9; the text does not say so, and the two symbols are the same.

**Standard practice.** One definition throughout (P-11).

**Strongest reading.** The main-text value is correct.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 5; paper: p. 9; C-005
- **Would settle it:** Which value entered the curves of ED Fig. 4 (the dark-blue one is reproduced with 0.27, not with 1.086; see C-02).
- **Summary:** It is four times the value in the main text and in the cited theory.

### C-04: agreement in regimes I and II

**Claim (verbatim).** "It is seen that Js (0) (black circles in Fig. 3f) initially follows the BCS-prediction (black line) JsBCS (0) as obtained from Eq. 4 in regimes I and II." (p. 5; Fig. 3f)

**Internal evidence.** Js(0) points in Fig. 3e sit at 0.66, 0.8, 3.1-5.2 and 12.0-15.5 kΩ. Regime II (about 5 to 11-12 kΩ) has none inside it. From 3.1 to 5.2 kΩ, data and Eq. 4 with measured Tc0 agree to about 10 % (10.5 against 10.6 K at 3.1 kΩ). The two least disordered films lie below it, by about 26 % at 0.66 kΩ (70 against 95 K) and 17 % at 0.8 kΩ. At the first point after the gap, 12.0 kΩ, the ratio is about 0.81 (0.77/0.95 K), no lower than at 0.66-0.8 kΩ.

**Literature.** None needed.

**Alternatives.** The departure could be gradual from 5 kΩ on, or sharp at any point in the gap. Nothing in the paper decides.

**Standard practice.** Films in the 6-11 kΩ range (P-14). Fig. S9 and the Fig. 1c curve near 7.7 kΩ show that such films exist.

**Strongest reading.** Js(0) agrees with the dirty-limit estimate from 3.1 to 5.2 kΩ and lies clearly below it from about 12.3 kΩ on.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3e; paper: Fig. 3f
- **Would settle it:** Js(0) for two or three films between 6 and 11 kΩ.
- **Summary:** There is no Js(0) point between 5.2 and 12 kΩ, so agreement in regime II and the onset of the drop are not shown.

### C-05: deficit beyond 12 kOhm

**Claim (verbatim).** "In regime III, i.e. beyond RN ≃ 12 kΩ, Js (0) falls significantly below its mean-field value (Eq. 4)." (p. 5; Fig. 3f)

**Internal evidence.** Recomputed from Eq. 4 (5679 Ω × Tc0/RN) with Tc0 read from Fig. 3f: ratios of data to estimate 0.81, 0.68, 0.61, 0.60, 0.45 at 12.0, 12.3, 13.0, 13.9, 15.5 kΩ. Reading uncertainty about ±5 % on each value. The same formula lies 17-26 % above the two least disordered films (C-04), so its demonstrated accuracy is no better than that; the deficit at 12.0 kΩ (about 20 %) is within it, those from 12.3 kΩ on (30-55 %) are beyond it.

**Literature.** Mondal et al. found the same kind of shortfall, about 50 % in the most disordered NbN film of their series, using a measured gap ratio [C-003].

**Alternatives.** The baseline depends on two choices. RN = Rmax: using the room-temperature value (3.0-3.5 kΩ here) would raise the estimate about fourfold and enlarge the deficit, but would also break the agreement at moderate disorder. Gap: Eq. 4 assumes Δ = 1.76 kBTc0; the measured Eg is larger, which would enlarge the deficit.

**Standard practice.** State the baseline's sensitivity (P-3, P-17).

**Strongest reading.** The claim as written, for the stated definitions.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3f; paper: Eq. 4; C-003
- **Summary:** The data are a factor 1.2 to 2.2 below Eq. 4 with the measured Tc0.

### C-06: TBKT against Eq. 5

**Check.** Read from Fig. 3f, data over red line are about 0.5/0.68 at 13 kΩ and 0.26/0.36 at 15.5 kΩ (±10 %); at 12 kΩ the two agree. ED Fig. 1a shows the same (its axis is off by ten, see A-06).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** TBKT is about 0.7 of Eq. 5 at 13 and 15.5 kΩ.

### C-07: stiffness vanishes, Tc0 finite

**Claim (verbatim).** "as disorder approaches the critical value, the zero temperature superfluid phase stiffness, Js (0), is found to vanish rapidly while Tc0 remains finite" (Abstract)

**Internal evidence.** From Fig. 3f: Js(0) 0.77 → 0.19 K and Tc0 2.0 → 1.15 K between 12 and 15.5 kΩ; Js/Tc0 falls from 0.39 to 0.17; Tc0 ≈ 1.0 K at 16.5 kΩ. 'Vanish' at Rc is an extrapolation from 0.19 K.

**Literature.** Consistent in kind with [36] [C-003].

**Alternatives.** A jump to zero between 15.5 kΩ and Rc is not excluded (see E-03); it does not change the measured rapid fall.

**Standard practice.** Uncertainties on Js(0) (P-2).

**Strongest reading.** The claim as written, read as a rapid fall towards Rc.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3f
- **Summary:** Js(0) falls fourfold from 12 to 15.5 kΩ while Tc0 falls 1.7-fold and stays near 1 K.

### C-08: exponent 0.67

**Claim (verbatim).** "Black and red dotted lines indicate that our data are consistent with the value ν = 0.67." (p. 5; Fig. 3f inset)

**Internal evidence.** Log-log fits of Js(0) against (Rc − RN)/Rc to the five region-III points (read from Fig. 3f) give exponents 0.55 ± 0.13 (Rc = 16 kΩ), 0.78 ± 0.17 (16.5), 0.98 ± 0.20 (17), 1.36 ± 0.26 (18); TBKT gives 0.49 to 1.21. The paper does not state Rc, the fit range in δg (under one decade) or an uncertainty. The inset and p. 5 also write δg with opposite signs.

**Literature.** zν = 2/3 for TBKT in LaAlO3/SrTiO3 is as cited [C-009].

**Alternatives.** With Rc free, the data do not separate 2/3 from 1.

**Standard practice.** Fit Rc and the exponent jointly, or fix Rc independently (P-18).

**Strongest reading.** Exponent 2/3 is compatible with the data if Rc is near the bottom of the stated range (about 16-16.5 kΩ).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3f inset; paper: p. 2 (range of Rc)
- **Would settle it:** More films between 15.5 kΩ and Rc and an independent Rc.
- **Summary:** The exponent fitted to the five points runs from about 0.55 to 1.4 as Rc moves over the stated range.

### C-09: relation at the SIT

**Claim (verbatim).** "Close to the SIT, we find approximately Js (0) ≃ Js (TBKT ) = πTBKT /2" (p. 5)

**Internal evidence.** At 15.5 kΩ, TBKT = 0.26 K gives πTBKT/2 = 0.41 K, twice Js(0) = 0.19 K. The paper's own relation two paragraphs earlier is TBKT = 2Js(TBKT)/π, so Js(TBKT) = πTBKT/2 holds algebraically, but it cannot also approximate Js(0): TBKT/Js(0) is 1.16-1.37, so Js(TBKT)/Js(0) = πTBKT/(2Js(0)) would be 1.8-2.1.

**Literature.** The universal relation is as used in [21] and [48] [C-001], [C-002].

**Alternatives.** Js(TBKT) = 2TBKT/π was meant; then Js(TBKT)/Js(0) = 0.74-0.87, and the approximation is rough but usable.

**Standard practice.** Recompute (P-12).

**Strongest reading.** TBKT is roughly proportional to Js(0) near the SIT, with TBKT ≈ 1.2-1.4 Js(0).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3f; paper: p. 3
- **Would settle it:** Correcting the formula.
- **Summary:** The universal relation is Js(TBKT) = 2TBKT/π; πTBKT/2 exceeds the measured Js(0).

### C-10: z close to 1

**Claim (verbatim).** "implying z ≃ 1" (p. 5)

**Internal evidence.** The fitted TBKT exponent is about 0.89 of the Js exponent for any Rc tried, so z is near 0.9 on these data. Because TBKT is set by Js(TBKT), proportionality of the two is expected whenever Js(T)/Js(0) at the transition changes slowly.

**Literature.** Scaling relations as in [4]-[6]; not reopened.

**Alternatives.** The relation reflects BKT physics at finite temperature, whatever the zero-temperature critical behaviour.

**Standard practice.** An independent temperature-resistance scaling would test z.

**Strongest reading.** The data are compatible with z near 1.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3f inset
- **Would settle it:** Finite-temperature scaling of R(T, RN) near Rc.
- **Summary:** The equal exponents follow from the BKT relation and a nearly constant TBKT/Js(0), not from an independent measurement.

## Group C summary

- Verdicts: 3 Supported, 4 Partially Supported, 0 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-04, C-05, C-07, C-08
- Registry changes made in this phase: none
