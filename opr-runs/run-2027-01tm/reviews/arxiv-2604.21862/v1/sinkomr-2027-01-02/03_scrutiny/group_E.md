# Phase 3: Group E, Magnetotransport

### E-01

**Check.** Fig. 3c at 2 K is close to linear in |H| up to 7 T (2.34 % at 7 T); at higher temperatures it is rounded at low field. "Proximitized" is not demonstrated (D-03), and where the current flows is not established (E-03); the claim is judged for the plotted shape.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c
- **Summary:** The 5 nm film shows a V-shaped, near-linear MR at 2 K.

### E-02

**Claim (verbatim).** "linear magnetoresistance and a Hall sign reversal" (Abstract)

**Internal evidence.** The main text refers the sign change to Figs. S6(a,b). Its own fit values have ne > nh at both thicknesses; a sign difference can still arise from mobilities, which are not given in the main text.

**Literature.** None.

**Alternatives.** Contact misalignment mixing ρxx into ρxy; conduction in the Si substrate.

**Standard practice.** Hall data in the paper.

**Strongest reading.** Not assessable.

- **Headline:** yes
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 8, Fig. S6 not supplied
- **Would settle it:** ρxy(H) for both thicknesses with geometry and the two-band fits.
- **Summary:** The Hall data are only in the missing supplement.

### E-03

**Claim (verbatim).** "indicative of quantum-confinement-driven surface-dominated transport." (Abstract)

**Internal evidence.** Only two thicknesses (5 and 20 nm) are compared. From Δσ(7 T) and MR(7 T), σ(0) = |Δσ|(1+MR)/MR gives about 1.4–1.5 × 10⁶ S/m for 5 nm and 1.0 × 10⁵ S/m for 20 nm, consistently at 2, 10 and 50 K. That is a sheet resistance near 140 Ω for the thin film and 500 Ω for the four-times-thicker one. The ratio of conductivities (about 14) is close to the ratio of the paper's own total carrier densities (2.27 × 10¹⁹ against 2.0 × 10¹⁸ cm⁻³, about 11; p. 8), so the two figures and the densities are compatible; the implied mobilities, about 4 × 10³ and 3 × 10³ cm²/Vs, do not show the higher mobility that p. 7 suggests for the thicker film. The films sit on "highly conducting Si(100)" under 10 nm of EuO, described as Eu-rich with oxygen vacancies; no control excludes conduction through them.

**Strongest reply, and why it does not answer.** Page 8 links the higher carrier density of the thin film to surface conduction. A surface sheet density that is the same in both films, added to the same bulk density, can raise n by at most the thickness ratio, 4; the reported electron and total densities differ by 13 and 11, and the thin film holds about three times more carriers per area. So something other than a common surface channel differs between the samples, or conducts beside them.

**Literature.** Marcano et al. attribute Hall behaviour of thin Bi on oxidised (insulating) Si to surface states using a thickness series [C-016].

**Alternatives.** Parallel conduction in Si or Eu-rich EuO; disorder-induced linear MR; multiband semimetal MR.

**Standard practice.** P-15: parallel paths must be excluded.

**Strongest reading.** MR differs in size and shape between the two films.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Figs. 3c, 3d, 4a, 4b; Sec. II
- **Would settle it:** Transport on bare EuO/Si and on films on an insulating substrate, a thickness series, and the ρxx(T) and sheet resistances.
- **Summary:** Neither confinement nor surface conduction is isolated: two thicknesses only, no substrate control, and carrier densities a common surface channel would not explain.

### E-04

**Check.** Fig. 3c reads 2.34 % and Fig. 3d 8.0 % at 7 T and 2 K, as stated. The explanation is hedged. The shunting question (E-03) affects what the percentages belong to.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3c, 3d
- **Summary:** The values match the figures; the cause is offered only as a possibility.

### E-05

**Claim (verbatim).** "The magnetoconductivity curve for 5 nm film at 2 K has a clear WAL cusp" (Sec. III)

**Internal evidence.** Figs. 4a, 4c and 4e show a broad conductivity maximum at low field: σ falls almost linearly with |H| from about 0.3 T (dσ/dH flat at ±5000 S m⁻¹ T⁻¹ in Fig. 4e), and Fig. 3c shows the matching V-shaped positive MR at 2 K, which rounds at higher temperature. That has the sign of antilocalization. Inside ±0.25 T, however, Figs. 4a–d show a notch of the opposite sign (a local minimum at H = 0, about 2 × 10³ S/m deep), which the paper does not discuss; Fig. 3c does not resolve it. The broad maximum continues to 7 T and is some ten times larger than HLN allows with the stated α (E-06), so its identification as antilocalization, rather than ordinary linear MR, is not established.

**Literature.** No outside source is needed for the sign.

**Alternatives.** Classical linear MR for the broad maximum; for the notch, a sweep or symmetrisation artefact, or weak localization from magnetic scattering by the EuO superposed on antilocalization, as occurs in magnetically doped topological insulators [C-019].

**Standard practice.** P-15.

**Strongest reading.** The 5 nm film has a sharp low-field conductivity maximum at 2 K, of the sign antilocalization would give, with an unexplained notch at its tip.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a–e, Fig. 3c; C-019
- **Would settle it:** Raw symmetrised σxx(H) within ±0.5 T with fine field steps, and a fit that accounts for both the notch and the broad term.
- **Summary:** A low-field maximum of the antilocalization sign is plotted, but its size does not fit HLN and an opposite-sign notch at zero field is not addressed.

### E-06

**Claim (verbatim).** "The obtained value of the pre-factor (α) remains within -0.2 to -1.2 for both the thicknesses." (Sec. III)

**Internal evidence.** HLN, Δσ_sheet = α (e²/2π²ħ)[ψ(1/2+Bϕ/B) − ln(Bϕ/B)] with Bϕ = ħ/(4eLϕ²). At 2 T and 2 K: 5 nm film, Lϕ = 18.3 nm gives Bϕ = 0.49 T, bracket 0.307; |α| = 1.2 gives 4.5 × 10⁻⁶ S, i.e. 9.1 × 10² S/m over 5 nm, against 9.3 × 10³ S/m plotted (needs |α| ≈ 12). 20 nm film, Lϕ = 8.15 nm gives Bϕ = 2.48 T, bracket 0.0247; |α| = 1.2 gives 3.7 × 10⁻⁷ S, i.e. 18 S/m, against 1.04 × 10³ S/m (needs |α| ≈ 68). Also, the plotted curves do not pass through Δσ = 0 at H = 0 (about −900 S/m and −100 S/m at 2 K), which the HLN expression requires, and they miss the low-field data. A separate classical background could account for the magnitude, but none is stated; then the quoted fits are not the ones described.

**Literature.** HLN expression as written in Liu et al. (the paper's [44]) [C-019]; the original [43] was not opened.

**Alternatives.** An unstated quadratic background or offset.

**Standard practice.** P-5, P-15.

**Strongest reading.** Smooth curves can be drawn through the high-field part of the data.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c, 4d, p. 8
- **Would settle it:** The fit expression, including any offset or classical background, and the fitted α at each temperature.
- **Summary:** With the plotted Lϕ, HLN at |α| ≤ 1.2 gives a magnetoconductance 10 to 60 times smaller than plotted.

### E-07

**Claim (verbatim).** "This crossover vanishes at T = 100 K. All MC curves become quadratic in the entire applied magnetic field regime." (Sec. III)

**Internal evidence.** A quadratic magnetoconductance has a derivative that is a straight line over the whole range. The 100 K data of Fig. 4e (red) level off above about 2.5 T, i.e. linear magnetoconductance at high field; the 100 K data of Fig. 4f are an S-shaped curve that flattens toward 7 T. Fig. 3c at 100 K is likewise near-linear at high field. In Fig. 4e the sloped line used to locate B* follows the 100 K points (right axis) while the horizontal lines follow the 2 K plateaus (left axis), so that B* is not a crossing of features of one data set.

**Literature.** None needed.

**Alternatives.** None.

**Standard practice.** P-5.

**Effect.** The 100 K statement feeds no conclusion: p. 7 and the Conclusion rest on the low-temperature and thickness crossovers. The B* construction should still be corrected, since at 2 K the derivative is already flat down to about 0.3 T.

**Strongest reading.** The high-field linear regime sets in at a somewhat higher field at 100 K.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4e, 4f, Fig. 3c
- **Would settle it:** dσ/dH with the fit lines drawn separately for each temperature on the same sample.
- **Summary:** At 100 K the derivative still saturates (5 nm) or bends (20 nm), so the curves are not quadratic.

### E-08

**Claim (verbatim).** "The positive magnetoresistance with a sharp low-field cusp in a quantum spin Hall insulator reflects the breakdown of time-reversal symmetry–protected helical edge transport" (Sec. III)

**Internal evidence.** The films measured are 5 nm thick, not the 0.66 nm bilayer studied by STS, and their conductivity (E-03) is metallic. Edges of millimetre devices would carry a negligible share. The EuO already breaks time-reversal symmetry below TC. The sharp V-shaped MR of the 5 nm film at 2 K (Fig. 3c) does not by itself identify an edge channel.

**Literature.** None needed.

**Alternatives.** Bulk and surface-state conduction.

**Standard practice.** P-6.

**Strongest reading.** The thin film has positive MR.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** B-02
- **Basis:** paper: Figs. 3c, 4a; Sec. III
- **Would settle it:** Non-local or gated transport on the bilayer itself, with bulk conduction frozen out.
- **Summary:** The 5 nm film is a metal on millimetre devices; no edge conduction is isolated.

### E-09

**Check.** Fig. S5 is not supplied.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S5 not supplied
- **Would settle it:** The supplementary figure.
- **Summary:** The Kohler plots are not available.

### E-10

**Check.** The fit and data are in the missing supplement. Four significant figures are given with no uncertainty.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 8, Fig. S6 not supplied
- **Would settle it:** ρxy and ρxx data with the joint two-band fit and parameter uncertainties.
- **Summary:** The two-band fits are not available and the values carry no uncertainties.

### E-11

**Check.** 1.745 × 10¹⁹ / 10¹⁷ ≈ 175 and /10¹⁸ ≈ 17. The cited sources span 5.0 × 10¹⁶ cm⁻³ for selected low-carrier Cd3As2 crystals [C-011] to 5.3 × 10¹⁸ cm⁻³ [C-010], so the quoted range also omits part of them. The Na3Bi preprint gives about 1.0 × 10¹⁷ cm⁻³ [C-018]. Against He et al.'s value alone the 5 nm density is within a factor of about 3; the claim fails against the ranges the sentence itself states.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 8; C-010; C-011; C-018
- **Would settle it:** Nothing further; correct the comparison.
- **Summary:** 1.7 × 10¹⁹ cm⁻³ is over 100 times the quoted Cd3As2 upper value.

### E-12

**Claim (verbatim).** "provide compelling evidence of spin–orbit-coupled, phase-coherent transport in Bi/EuO" (Sec. III)

**Internal evidence.** Linear MR and carrier compensation do not show phase coherence. The only phase-coherent signature offered is the HLN analysis (E-05, E-06). The narrow zero-field notch may be a localization effect, which would show coherence, but the paper does not analyse it.

**Literature.** None needed.

**Alternatives.** Classical magnetotransport.

**Standard practice.** P-15.

**Strongest reading.** A small low-field feature may reflect quantum interference.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** E-05, E-06
- **Basis:** paper: Figs. 4a–f
- **Would settle it:** As E-05 and E-06.
- **Summary:** The only quantum-interference evidence, the antilocalization analysis, is not established and its fit does not reproduce the data.

## Group E summary

- Verdicts: 2 Supported, 0 Partially Supported, 4 Unsupported, 3 Contradicted, 3 Cannot Evaluate
- Claims that other groups depend on: E-05, E-06
- Registry changes made in this phase: none
