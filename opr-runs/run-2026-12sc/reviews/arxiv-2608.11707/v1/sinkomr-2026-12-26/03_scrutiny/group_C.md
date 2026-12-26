# Phase 3: Group C, Superconductor-insulator transition in single films

### C-01: 188 nm against 87 nm

**Check.** R(300 K) is about 90 and 200 Ω (ratio 2.2). The 188 nm trace is noisy from 3 to 235 K and scatters between about 0 and 10 Ω below the transition, so its 73.5 K 'zero' point is uncertain. The ratio 2.2 equals the inverse thickness ratio 188/87 = 2.16: for equal contact geometry the resistivity has not changed.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3f
- **Summary:** Values read correctly, but the 188 nm trace is noisy and does not sit at zero below Tc.

### C-02: Trend with thickness

**Check.** Tc0 goes 73.5 K, 60 K, none down to 40 K, and R(300 K) goes about 90 Ω, 200 Ω, 9.2 kΩ for 188, 87, 18 nm. One film per thickness.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 3f, 3g
- **Summary:** The direction holds across the three films measured.

### C-03: Disorder in the 188 nm film

**Check.** Ref. [23] reports 96 K for a-axis films [C-002], so 73.5 K is below what the system can reach. Carbon and oxygen content, which the paper itself says are very sensitive (p. 8), would lower Tc0 as well; 'disorder' is one reading.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3f; C-002
- **Summary:** The film is below the best reported Tc, but disorder is not separated from doping or composition.

### C-04: Thickness-driven SIT

**Claim (verbatim).** "as the thickness decrease the (Cu,C)-1234 film degrades and underwent the superconductor-insulator transition (SIT) from thicker to less than 18 nm." (Abstract)

**Internal evidence.** Fig. 3g: R rises from 9.2 kΩ (300 K) to 34.5 kΩ (40 K), with no transition; the 87 nm film has Tc0 60 K. There are no data below 40 K. R×t is about 17, 17 and 166 kΩ·nm for 188, 87 and 18 nm, a tenfold jump at 18 nm if geometry is the same.

**Literature.** The LSCO study the paper cites for thickness-driven SIT reports superconductivity down to 2 unit cells [C-001].

**Alternatives.** The authors state that (Cu,C)-1234 properties depend strongly on CO2 distribution and growth position (p. 8). A short growth also spends a different time history at temperature. A discontinuous or off-stoichiometry 18 nm film would give the same curve.

**Standard practice.** An SIT is usually shown with several thicknesses, data to low temperature and replicates (P-18).

**Strongest reading.** A film of 18 nm, made this way, is non-superconducting with dR/dT < 0 down to 40 K.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3f, 3g, p. 8
- **Would settle it:** Several films between 18 and 87 nm, measured to 2 K, with a second 18 nm growth.
- **Summary:** One 18 nm film shows no superconductivity down to 40 K; an intrinsic thickness-driven SIT is not isolated.

### C-05: Critical thickness

**Claim (verbatim).** "Isolated (Cu,C)-1234 films exhibit a thickness-driven SIT at a critical thickness of approximately 18 nm." (Sec. 4 summary, p. 13)

**Internal evidence.** The measured thicknesses are 188, 87 and 18 nm (1.2 nm not shown). 18 nm is already non-superconducting, so it is a bound, not the critical value.

**Literature.** No outside source changes this.

**Alternatives.** A transition at 30, 50 or 70 nm would give the same three curves.

**Standard practice.** A critical thickness needs films on both sides close to it (P-18).

**Strongest reading.** Under the reading of C-04, superconductivity is lost at some thickness in the interval 18 nm to below 87 nm.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 3f, 3g
- **Would settle it:** Films at intermediate thickness.
- **Summary:** The data only place a change somewhere between 18 and 87 nm.

### C-06: Form of the insulating curve

**Claim (verbatim).** "When to 18 nm, (Cu,C)-1234 became totally an insulator with infinite resistance to low temperature and the resistance decreased exponentially as the temperature rose." (Sec. 4, p. 12)

**Internal evidence.** Fig. 3g ends at 40 K with about 34.5 kΩ, 3.7 times the 300 K value. ln R (R in Ω) is 10.45, 9.87, 9.36, 9.13 at 40, 100, 200, 300 K. The slope per kelvin is -0.0095, -0.0052, -0.0023, so R is not a simple exponential in T. Against 1/T the slopes are 38, 104 and 139 K, so it is not a single activated law either. An exponential plus a constant fits only roughly (about 10% at 40 K); the sentence may be meant loosely.

**Literature.** No outside source.

**Alternatives.** A weak-localization or variable-range-hopping form might fit; none is tested.

**Standard practice.** Insulating behaviour is classified from data to low temperature and a fitted form (P-18).

**Strongest reading.** dR/dT is negative from 40 to 300 K.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3g
- **Would settle it:** Data to 2 K and a fit.
- **Summary:** The resistance is finite at the lowest point, 40 K, and is not a simple exponential in T.

### C-07: Disorder as the cause

**Claim (verbatim).** "In (Cu,C)-1234, decreased-thickness-induced enhancement of disorder gradually broke down the superconductivity and finally led to its vanishment turning out to be the insulating film." (Sec. 4, p. 12)

**Internal evidence.** With equal geometry, R×t is 16.9 and 17.4 kΩ·nm at 188 and 87 nm, so the normal state shows no added disorder while Tc0 drops by 13.5 K. The 188 nm trace had a connection problem (p. 8), so this pair is weak evidence either way. At 18 nm it is about ten times larger, consistent with a much more disordered or partly disconnected film.

**Literature.** The cited works concern disorder effects in general and do not test this film.

**Alternatives.** Carbon or oxygen content, growth position, strain relaxation, grain-boundary weak links and discontinuity are not excluded; the paper notes the CO2 sensitivity itself.

**Standard practice.** Disorder should be quantified (resistivity, structure per thickness) (P-19).

**Strongest reading.** The 18 nm film is far more resistive than geometry predicts; thickness as the cause and a gradual disorder mechanism are not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3f, 3g, p. 8
- **Would settle it:** Resistivity and composition for each thickness.
- **Summary:** Resistivity jumps at 18 nm but is unchanged from 188 to 87 nm while Tc0 already falls.

## Group C summary

- Verdicts: 1 Supported, 5 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-04
- Registry changes made in this phase: none
