# 03 Scrutiny, group D: Wiedemann-Franz comparison and apparent Lorenz number

### D-01: The three Al films deviate by 5-15% of the estimate at 300 K.

**Claim (verbatim).** "Compared with WF-based estimates using 𝐿0 and a modeled resistivity, 𝜌model (𝑇) = 𝜌bulk (𝑇) + 𝜌0 , 𝑘𝑚 deviates by 5–20% for Al" (Abstract; Sec. III.E; IV)

**Internal evidence.** From the vector figure at 300 K: thermal Al +15% (293 K), e-beam +6.5%, sputtered Al +5%. Below 300 K the range widens to +30% (thermal, 84 K); the abstract's 'at 300 K' is taken to apply to this range too.

**Literature.** Not needed.

**Alternatives.** The model is anchored to each film's 300 K resistivity (D-05).

**Standard practice.** State the formula and convention (P-2).

**Strongest reading.** At 300 K the Al films lie within 5-15%.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(a)
- **Summary:** The three Al films deviate by 5-15% of the estimate at 300 K.

### D-15: Sputtered Ti deviates by 45% of the estimate (31% of k_m) at 300 K, not 5-20%.

**Claim (verbatim).** "𝑘𝑚 deviates by 5–20% for Al and Ti" (Abstract; Sec. III.E; IV)

**Internal evidence.** The paper's own text gives the Ti L_app as 3.5e-8 near 300 K (Sec. III.D), 43% above L0, which cannot agree with a 5-20% miss when ρ_model equals ρ there. Fig. 5(a) shows k_m = 13.0 W/mK against a dashed estimate of 9.0 at 300 K. The difference is 45% of the estimate and 31% of k_m. Fig. 5(d) agrees: L_app = 3.56 against L0 = 2.44 is 46% higher, and Fig. 5(c) shows ρ_model matching the measured ρ there. Over 80-300 K the Ti deviation runs from -29% to +45%. It is within 20% only between about 100 and 215 K. The text (Sec. III.E) repeats 5-20%.

**Literature.** Not needed: the basis is the paper's own figures.

**Alternatives.** A different normalisation: neither convention gives 5-20% at 300 K. A different temperature: the abstract's figure is tied to 300 K for Ta and no other temperature is named for Ti. A plotting error in Fig. 5 would change the figure, not rescue both 5(a) and 5(d) independently, since both show the same excess.

**Standard practice.** A table of deviations per film, with the formula (P-2, P-15).

**Strongest reply.** "At 300 K" follows only the Ta figure, and between about 100 and 215 K Ti is within 20%. But Sec. III.E and the conclusions compare 5-20% with Ta at 300 K, the Al figures fit 300 K, and the paper states no temperature window for Ti.

**Strongest reading.** Ti deviates by 31-45% at 300 K, about as much as Ta (35-54%).

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 5(a), 5(c), 5(d)
- **Would settle it:** Publish the Ti k_m and k_WF values and the definition of deviation.
- **Summary:** Sputtered Ti deviates by 45% of the estimate (31% of k_m) at 300 K, not 5-20%.

### D-02: Ta deviates 35% of k_m at 300 K (54% of k_WF), consistent with "about 40%" in the first convention.

**Claim (verbatim).** "𝑘𝑚 deviates by 5–20% for Al and Ti and up to 40% for sputtered Ta at 300 K." (Abstract; Sec. III.E; IV)

**Internal evidence.** Fig. 6(a): 8.0 against 5.2 W/mK. (k_m - k_WF)/k_m = 35% at 300 K, maximum 37% near 214 K. Relative to the estimate it is 54%. The paper does not say which it uses; this verdict takes the reading under which the number holds. The Al and Ti range in the same sentence is judged in D-01.

**Literature.** Not needed.

**Alternatives.** Normalisation choice.

**Standard practice.** State the definition (P-15).

**Strongest reading.** A deviation of about 35% of the measured value, or 54% of the estimate.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6(a)
- **Summary:** Ta deviates 35% of k_m at 300 K (54% of k_WF), consistent with "about 40%" in the first convention.

### D-03: The dashed estimate of 5.2 W/mK lies below the 95% interval [6.79, 9.20].

**Claim (verbatim).** "For the sputtered Ta film, the ~40% deviation lies well outside the measurement uncertainty" (Sec. III.E, p.19-20)

**Internal evidence.** Table 2 interval versus k_WF = 5.2 W/mK. L_app = 3.72±0.60 against 2.44. Thickness cancels in k_m ρ for an in-plane measurement, and also in k_m/k_WF when ρ0 is taken from the film.

**Literature.** Not needed.

**Alternatives.** Ta resistivity error would move the estimate; at 300 K the model equals the measured ρ, so it rests on that value (C-07).

**Standard practice.** Uncertainty on k_WF should also be stated (P-19).

**Strongest reading.** At 300 K the Ta measurement differs from the L0 estimate beyond its quoted interval.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table 2, Fig. 6(a)
- **Summary:** The dashed estimate of 5.2 W/mK lies below the 95% interval [6.79, 9.20].

### D-04: The Ta demonstration holds, but Ti, counted among the smaller deviations, departs nearly as much, so the stated contrast does not.

**Claim (verbatim).** "While the smaller deviations are comparable to experimental uncertainty, the large mismatch for Ta demonstrates the limitation of applying the bulk 𝐿0 to highly resistive metal films." (Abstract; IV)

**Internal evidence.** Ta's mismatch exceeds its interval (D-03), and the Ta film (3.72e-8) lies well above bulk Ta (2.60e-8), so the Ta demonstration holds. The contrast with "smaller deviations comparable to experimental uncertainty" does not: Ti's deviation (45% of the estimate, 31% of k_m; D-15) is about as large as Ta's and exceeds its ±22% error bar, though by less. The paper's own bulk curves give L = k_b ρ_b/T = 3.43e-8 WΩ/K² for bulk Ti at 300 K, 40% above L0 (computed here; not plotted). Bulk Ti at 47 µΩ cm is not a disordered film. Ta bulk gives 2.60, Al 2.16.

**Literature.** First-principles work gives a room-temperature phonon conductivity of about 6.7 W/mK for crystalline Ti, roughly a fifth of its total [C-002].

**Alternatives.** Phonon heat transport common to bulk and film (Ti); an error in Ta ρ(T) (C-07).

**Standard practice.** Compare each film with its own bulk Lorenz number (P-24).

**Strongest reading.** Applying L0 to these Ti and Ta films underestimates k by 30-55% of the estimate or measured value. Ta is not the lone exception. For Ti the excess at 300 K is already present in bulk, so it is not shown to be a film or high-resistivity effect.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 5(a), 5(c), 6(a); C-002
- **Would settle it:** L_app of each film compared with bulk values, with electron and phonon parts separated (e.g. magnetothermal or calculated).
- **Summary:** The Ta demonstration holds, but Ti, counted among the smaller deviations, departs nearly as much, so the stated contrast does not.

### D-05: At 300 K ρ_model equals the measured ρ to within 1%, so only the L0 assumption contributes there.

**Claim (verbatim).** "This mismatch arises from the compounding of two approximations." (Sec. III.E, p.20)

**Internal evidence.** Model/measured - 1 at 300 K: thermal Al -0.1%, e-beam -0.8%, sputtered Al -0.9%, Ta +0.6%; Ti about +1%. The headline numbers quoted at 300 K therefore contain no resistivity-model error. Below 300 K ρ_model exceeds ρ (Al by up to 38%, Ta by 63% at 150 K), which lowers k_WF; where L_app < L0 (Al and Ta near 150 K) this opposes and outweighs the L0 error rather than compounding it. Example, e-beam Al at 150 K: with measured ρ, k_m is about 20% below L0T/ρ; with ρ_model it is about 9% above.

**Literature.** Not needed.

**Alternatives.** ρ0 chosen differently; the paper gives no value or rule.

**Standard practice.** State ρ0 and separate the two contributions (P-2, P-9).

**Strongest reading.** At 300 K the deviation is the departure of L_app from L0; at lower T two errors of either sign combine.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 4(c), 4(d), 6(c)
- **Would settle it:** ρ0 values and the two contributions tabulated against T.
- **Summary:** At 300 K ρ_model equals the measured ρ to within 1%, so only the L0 assumption contributes there.

### D-06: The low-T values are up to 22% below L0; the 300 K excess of 6-10% is within or at the error bars.

**Check.** L_app at 150 K: 2.08 (147 K), 1.90, 2.25; at 300 K: 2.68, 2.58, 2.60 (1e-8). Error bars at 300 K are about ±0.23-0.30, so two films include L0 and thermal Al only touches it. A rise with T is shown; an excess over L0 is not resolved (P-19).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4(d)
- **Would settle it:** Smaller uncertainties or more films.
- **Summary:** The low-T values are up to 22% below L0; the 300 K excess of 6-10% is within or at the error bars.

### D-07: Elastic scattering preserves WF; suppression of L comes from inelastic phonon scattering.

**Claim (verbatim).** "At low temperatures, where elastic defect and boundary scattering dominate, 𝐿app is suppressed below 𝐿0 ." (Sec. III.D, p.18)

**Internal evidence.** The paper gives no calculation. Its own Fig. 4(c) shows resistivity still strongly T-dependent at 150 K, so phonon scattering is not negligible there.

**Literature.** With impurity scattering much stronger than phonon scattering, WF is restored; L falls below L0 when phonon scattering dominates below the Debye or Bloch-Grüneisen temperature [C-001]. Ref. 51 states the same [C-002].

**Alternatives.** Inelastic electron-phonon scattering, the standard explanation; or thickness/ρ systematic errors.

**Standard practice.** Compare with the expected inelastic suppression (P-24).

**Strongest reading.** L_app is below L0 at 150 K; elastic scattering is not the reason.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** C-001; C-002
- **Would settle it:** A Bloch-Grüneisen estimate of the inelastic fraction for each film.
- **Summary:** Elastic scattering preserves WF; suppression of L comes from inelastic phonon scattering.

### D-08: Inelastic scattering lowers the electronic L; recovery toward L0 comes from phonon scattering turning quasi-elastic.

**Claim (verbatim).** "Near room temperature, the recovery and slight overshoot are consistent with an increasing role of inelastic electron–phonon scattering" (Sec. III.D, p.18)

**Internal evidence.** No calculation. The sentence also mentions possible non-electronic carriers, which could raise L_app above L0.

**Literature.** The WF law is restored above the Debye or Bloch-Grüneisen temperature because scattering becomes quasi-elastic [C-001].

**Alternatives.** Recovery from less inelasticity plus a phonon term of a few W/mK; crystalline Al has about 8 W/mK phonon conductivity [C-002].

**Standard practice.** Estimate both terms (P-24).

**Strongest reading.** Recovery toward L0 with T fits decreasing inelasticity; any excess would need a non-electronic term.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** C-001; C-002
- **Would settle it:** As D-07.
- **Summary:** Inelastic scattering lowers the electronic L; recovery toward L0 comes from phonon scattering turning quasi-elastic.

### D-09: Central values are 2.82 to 3.56; the two lowest-T points include L0 within error.

**Check.** Fig. 5(d) values match the text within reading and rounding. At 150 and 180 K the lower error bars (2.35, 2.44) reach L0. Recomputing k ρ/T from panels (a) and (c) gives 2.67 at 150 K (interpolated k).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(d)
- **Summary:** Central values are 2.82 to 3.56; the two lowest-T points include L0 within error.

### D-10: The film value equals the bulk Ti value implied by the paper's own curves, so no disorder effect is shown.

**Claim (verbatim).** "In a disordered sputtered microstructure, non-electronic contributions to heat conduction and modified electron–phonon scattering can raise the apparent Lorenz number above the Sommerfeld value.51, 52" (Sec. III.D, p.19)

**Internal evidence.** Film L_app 3.56 at 300 K and 2.82 at 150 K; bulk Ti from the paper's curves 3.43 and 3.53. The film is at or below bulk.

**Literature.** Ref. 51 computes a large phonon share for crystalline Ti (19%) and electronic L/L0 = 0.93 [C-002]; it supports a phonon term, not a disorder effect. Ref. 52 measured cross-plane k of sputtered films and attributes low values to disorder; its abstract reports no Lorenz number [C-013].

**Alternatives.** The bulk metal's own phonon contribution. The paper itself notes that Ti, unlike Al, has lower electronic conductivity and stronger electron-phonon coupling (Sec. III.D), and words the mechanism as "can raise".

**Standard practice.** Compare with bulk (P-24).

**Strongest reading.** A non-electronic contribution is likely in Ti, film or bulk, and L0 underestimates k of this film, as the paper concludes. That disorder enhances it is not shown; the headline form of that attribution is judged in D-13.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5; C-002; C-013
- **Would settle it:** Plot bulk Ti L(T) beside the film.
- **Summary:** The film value equals the bulk Ti value implied by the paper's own curves, so no disorder effect is shown.

### D-11: Fig. 6 values and k ρ/T agree: 1.96 at 150 K, 3.72 at 300 K.

**Check.** k ρ/T from Fig. 6(a,c) gives 2.02 and 3.72. The temperature dependence rests partly on the steep ρ(T) questioned in C-07.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6(a), 6(c), 6(d)
- **Summary:** Fig. 6 values and k ρ/T agree: 1.96 at 150 K, 3.72 at 300 K.

### D-12: An excess of 1.3e-8 needs about 3 W/mK of extra conductivity, a modest and admissible amount; the wording is hedged.

**Claim (verbatim).** "this behavior is consistent with a non-negligible non-electronic contribution to heat conduction and/or a modified electronic Lorenz number in the highly disordered film." (Sec. III.D, p.19)

**Internal evidence.** (3.72-2.44)e-8 × 300 / 1.39e-6 = 2.8 W/mK.

**Literature.** Transition metals carry several W/mK by phonons in crystals [C-002]; disorder would reduce this.

**Alternatives.** Error in ρ(T) (C-07); thickness cancels in k ρ.

**Standard practice.** Separation of k_e and k_ph, which the paper says it did not do (P-7).

**Strongest reading.** The data allow either explanation, provided ρ is right.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Basis:** paper: Fig. 6; C-002
- **Summary:** An excess of 1.3e-8 needs about 3 W/mK of extra conductivity, a modest and admissible amount; the wording is hedged.

### D-13: Departures from L0 are measured, but no film-specific cause is isolated: no structural data and no bulk comparison.

**Claim (verbatim).** "further reveal that deposition-induced disorder, grain-boundary scattering, and possible phase-related effects can modify the correlation between heat and charge transport in thin metal films." (Abstract)

**Internal evidence.** No grain size, phase or composition was measured. Al films with resistivity differing 2.7-fold give the same L_app at 300 K (2.58-2.68). Ti film L_app is close to bulk Ti at 300 K (3.56 against 3.43) and about 20% below it at 150 K (2.82 against 3.53; D-10), so the Ti excess over L0 is not a film enhancement. Al films do exceed the bulk Al value of 2.16 at 300 K, and Ta film (3.72) exceeds bulk Ta (2.60), which points to film effects for those, subject to C-07.

**Literature.** Film Lorenz numbers can differ from bulk in either direction, as cited work reports for Au and Pt.

**Alternatives.** Phonon contribution already present in bulk; substrate-independent systematic errors.

**Standard practice.** Vary disorder with structure measured (P-7, P-24).

**Strongest reading.** Al and Ta films have L_app above their bulk values at 300 K; which microscopic cause is responsible is not determined, and the Ti excess over L0 is not shown to come from the film.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 4(d), 5(d), 6(d)
- **Would settle it:** Films of one metal with varied, characterized disorder, compared with bulk L(T).
- **Summary:** Departures from L0 are measured, but no film-specific cause is isolated: no structural data and no bulk comparison.

### D-14: L_app varies with temperature and metal, but not with deposition route among the three Al films.

**Claim (verbatim).** "Overall, 𝐿app varies systematically with deposition route, temperature, and disorder level across the films investigated." (Sec. III.D, p.19; IV)

**Internal evidence.** At 300 K the thermal, e-beam and sputtered Al films give 2.68, 2.58, 2.60 with error bars ±0.23-0.30; at 150-180 K they also overlap within about two error bars. Resistivity (4.9, 7.2, 13.3 µΩ cm) and k differ strongly. Route is confounded with metal elsewhere (Ti, Ta sputtered only), and disorder was not measured other than through ρ.

**Literature.** Not needed.

**Alternatives.** Metal identity accounts for the differences seen.

**Standard practice.** Systematic variation needs route varied with metal fixed, which only Al does (P-18).

**Strongest reading.** L_app depends on temperature and differs between Al, Ti and Ta; no resolved route or disorder dependence is shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4(d)
- **Would settle it:** Replicate films across routes for one metal with smaller uncertainty.
- **Summary:** L_app varies with temperature and metal, but not with deposition route among the three Al films.

## Group D summary

- Verdicts: 6 Supported, 5 Partially Supported, 0 Unsupported, 4 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01
- Registry changes made in this phase: none
