# Group D: Power dependence

### D-01: Linear in power at every gate voltage

**Claim (verbatim).** "In all cases, IaS /IS increases approximately linearly over the investigated power range" (Results, p. 10; Fig. 3b)

**Internal evidence.** Read from Fig. 3b: +0.3 V gives 0.025, 0.045, 0.037, 0.041 at 1.5-3.0 mW; +0.5 V gives 0.016, 0.028, 0.024, 0.028. A free straight line explains 37% and 55% of their variance (reviewer refit), against 88-96% for the other three. The -0.3 V point at 2.0 mW is not visible. No error bars.

**Literature.** No outside source needed.

**Alternatives.** Drift, gate hysteresis or spot changes between points could cause the outliers; the order of acquisition is not given.

**Standard practice.** Power series normally carry error bars and repeat points (P-23).

**Strongest reading.** The ratio is higher at 3 mW than at 1.5 mW at all five voltages; approximate linearity is shown for 0, -0.3 and -0.5 V.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3b
- **Note:** Minor because the ratio is higher at 3.0 than at 1.5 mW at all five voltages (Fig. 3b) and the largest rise is at neutrality, so no conclusion depends on exact linearity.
- **Would settle it:** A repeated power series with error bars, up and down in power.
- **Summary:** Three gate voltages rise roughly linearly; at +0.3 V and +0.5 V the points are not monotonic and a line describes them poorly.

### D-02: Power response peaks at neutrality

**Claim (verbatim).** "displays a pronounced, gate-dependent power response with maximum sensitivity at charge neutrality" (Abstract)

**Internal evidence.** Fig. 3c slopes are from lines forced through 0.0011 at zero power. The reviewer's refit of the read points reproduces them (20.7, 16.4, 15.5, 11.0, 9.9 W^-1). With free intercepts they become 24 +/- 5 (0 V), 18 +/- 4 (-0.3), 8 +/- 8 (+0.3), 8 +/- 2 (-0.5) and 6 +/- 4 (+0.5) W^-1.

**Literature.** No outside source needed.

**Alternatives.** A doping-dependent intercept, or heating that is not linear in power over 0-1.5 mW (unmeasured), would change the slopes. Nothing is measured below 1.5 mW.

**Standard practice.** A constrained fit needs the constraint tested by low-power data (P-24).

The free intercepts (-0.007 +/- 0.011, -0.003 +/- 0.009, 0.018 +/- 0.018, 0.008 +/- 0.005, 0.010 +/- 0.009) all agree with the thermal value within about 1.3 standard errors, so the data do not contradict the constraint. In both fits the slope is largest at 0 V and clearly smaller at +/-0.5 V (free fit: about three standard errors, four points each).

**Strongest reading.** As written. Intermediate values, symmetry and error sizes are judged under D-04.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b,c
- **Summary:** The neutral point has the steepest slope with or without the fixed intercept, and +/-0.5 V are clearly lower; the data are few and have no error bars.

### D-03: Value of the thermal intercept

**Check.** At 300 K, hbar w_G/kT = 1582 x 1.4388/300 = 7.587 and exp(-7.587) = 5.07e-4. The cube of (15803+1582)/(15803-1582) is 1.83, giving 9.3e-4; the fourth power gives 1.13e-3. The effect on slopes (about 0.1 W^-1) is negligible.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. 2, p. 10
- **Would settle it:** Correct the value or Eq. 2.
- **Summary:** Eq. 2 with its cubic prefactor gives 0.00093; 0.0011 results from a fourth power.

### D-04: Symmetric decrease of slopes

**Claim (verbatim).** "The extracted effective slopes, summarized in Fig. 3c, exhibit a symmetric decrease as the Fermi level shifts away from the Dirac point." (Results, p. 11; Fig. 3c)

**Internal evidence.** As D-02: with free intercepts the slopes at -0.3 and +0.3 V are 18 +/- 4 and 8 +/- 8 W^-1. The plotted errors (about +/-0.6 to 1.7) do not reflect the choice of intercept.

**Literature.** No outside source needed.

**Alternatives.** The symmetry may come partly from the shared anchor, which dominates fits to four points far from it.

**Standard practice.** Report sensitivity to the constraint (P-11).

**Strongest reading.** Slopes fall from 0 V on both sides, in the free fit too; equality of the two sides is shown only for the constrained fit, and the free fit does not resolve an asymmetry. The abstract claim (D-02) does not depend on the symmetry (Fig. 3b,c), so this calls for a stated caveat.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3b,c
- **Would settle it:** Power series extending well below 1.5 mW, fitted with a free intercept.
- **Summary:** The symmetry holds for the constrained fit only.

### D-05: Power dependence does not separate mechanisms

**Check.** Heating and correlated scattering both predict an increasing ratio over this narrow range (factor of two in power) [C-005].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Both heating-type and correlated contributions can give a ratio rising with power.

## Group D summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
