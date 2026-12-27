# Group C: Model results

### C-01: Excited state as a second channel

**Claim (verbatim).** "we show that the excited state acts as a second transport channel which competes with the ground-state contribution." (Abstract)

**Internal evidence.** Fig. 2c and Fig. 3 show I_net below I_GS where the two levels straddle the Fermi level and above it where they lie on one side.

**Literature.** Multilevel sequential transport is established [C-007].

**Alternatives.** None needed for a model statement.

**Standard practice.** Recomputed curves agree with Figs. 2c and 3.

**Strongest reading.** In the model the excited level adds a channel that opposes the ground level when they straddle the Fermi level and adds to it otherwise, which the text of III.A and IV states.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2c, 3
- **Summary:** Model curves show the second channel and were reproduced.

### C-02: Enhancement on the positive side

**Check.** Fig. 2c shows it and the recomputation gives -177 pA against -122 pA for I_GS.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Reproduced.

### C-03: Trends with Γ_E and γ

**Check.** Fig. 3 shows both trends at T_L = 0.5 K and the recomputation reproduces them.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Reproduced at the stated parameters.

### C-04: Fast-relaxation limit

**Check.** At γ = 1000 GHz = 20 Γ_E the recomputation gives a single zero; the curve differs from the no-tunnel-out construction by about 1 pA. At much larger Γ_E/Γ_G the same γ/Γ_E can give extra zeros (see C-07), so the limit should be stated for the Γ_E/Γ_G used.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Holds for the plotted parameters.

### C-05: Criterion for extra reversals

**Claim (verbatim).** "Additional zeroes and polarity reversals occur only when the excited-state tunnel rate is faster than both the ground-state tunnel rate and the relaxation rate" (I, p. 3)

**Internal evidence.** Shown at Γ_G = 5 GHz, ΔE = 150 µeV, T_R = 0.1 K with a few values of Γ_E and γ; no scan or analytic condition. Recomputation of Eqs. (1)-(4) (γ=0 steady state gives J proportional to Γ_G Δ_G/(1-s_G) + Γ_E Δ_E/(1-s_E), with Δ=(f_L-f_R)/2, s=(f_L+f_R)/2): (a) γ < Γ_E is not necessary: Γ_E/Γ_G = 10, γ = Γ_E still has three zeros (lobe -0.52 pA), and Γ_E/Γ_G = 100, γ = 10 Γ_E has three zeros (lobe -2.8 pA). (b) Γ_E > Γ_G is not enough for additional zeros: with γ≈0 and T_L = 0.5 K they exist only for Γ_E/Γ_G between about 5.2 and 28. Above that window the one remaining zero sits near -ΔE, so the current between -ΔE and 0 is opposite in sign to the ground-state current. The abstract's statement that strong coupling with slow relaxation produces reversals holds in that sense, but not as additional zeros.

**Literature.** No analytic criterion is cited.

**Alternatives.** Not applicable to a model statement.

**Defence pass.** The counter-examples to γ < Γ_E are weak lobes (0.5 pA) or need extreme rates (Γ_E = 500 GHz), so necessity nearly holds for realistic values. The bounded window in Γ_E/Γ_G, which narrows with temperature, is what the stated criterion misses.

**Standard practice.** A parameter map in (Γ_E/Γ_G, γ, T_L) would be expected (P-12).

**Strongest reading.** For the parameters plotted, extra zeros appear with Γ_E several to a few tens of times Γ_G and relaxation not too fast; the window depends on T_L, ΔE and Γ_E/Γ_G.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eqs. (1)-(4), Figs. 3, 4, S2
- **Would settle it:** A map of the number of zeros over Γ_E/Γ_G, γ/Γ_G and k_BT/ΔE.
- **Summary:** Additional zeros occur in a bounded, temperature-dependent window of Γ_E/Γ_G that the stated criterion does not give.

### C-06: Reversals versus thermal bias

**Claim (verbatim).** "The polarity reversals require 𝛤𝐸 ≫ 𝛤𝐺 , and a relaxation rate which is small compared to the tunnel rate through the excited-state. They become more pronounced with increasing thermal bias, whereas fast relaxation suppresses them at any thermal bias." (IV, pp. 13-14)

**Internal evidence.** Fig. 4a stops at T_L = 0.80 K (Fig. 4b goes to 1.50 K). Recomputation with exactly the Fig. 4a parameters (Γ_G=5, Γ_E=50 GHz, γ=1 MHz, ΔE=150 µeV, T_R=0.1 K): three zeros at T_L = 0.45, 0.6 and 0.8 K; the central positive lobe falls 86, 59, 9 pA while the reversed (negative) lobe next to it grows 13, 37, 77 pA; at 0.85, 0.9, 1.0, 1.2, 1.5 and 2.0 K only one zero remains, at about -0.146 meV. 'Suppresses them at any thermal bias' was not contradicted by the values tried.

**Literature.** None.

**Alternatives.** None; this is the paper's own model.

**Defence pass.** In Fig. 4a the reversed lobe does grow with T_L, and above 0.8 K the current between about -ΔE and 0 stays opposite to the ground-state current. So the reversed sign strengthens. The additional zeros do not: they merge and vanish, leaving what looks like a shifted charge-degeneracy point, which IV says the approach distinguishes from additional zeros.

**Standard practice.** Extend the temperature range (P-12).

**Strongest reading.** The reversed-sign current grows with T_L; additional zeros exist only up to between 0.80 and 0.85 K for these parameters.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4a parameters, Eqs. (1)-(4)
- **Would settle it:** Plot Fig. 4a to T_L = 1.5 K.
- **Summary:** The reversed current grows with thermal bias, but with Fig. 4a parameters the additional zeros vanish above about 0.8 K.

### C-07: Fig. S2 generality

**Check.** For Γ_E = Γ_G, γ = 0 the recomputation gives one zero up to T_L = 10 K. Two parameter sets cannot show the statement for all other parameters, and 'too low' is not quantified.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S2
- **Would settle it:** The bounding values of the two ratios.
- **Summary:** Shown for two examples, confirmed for Γ_E=Γ_G; no quantitative bound given.

### C-08: Shifted zero crossing

**Check.** Recomputed main zero moves from -0.001 meV (Γ_E=5 GHz) to -0.013 meV (100 GHz).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Reproduced.

## Group C summary

- Verdicts: 5 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-05
- Registry changes made in this phase: none
