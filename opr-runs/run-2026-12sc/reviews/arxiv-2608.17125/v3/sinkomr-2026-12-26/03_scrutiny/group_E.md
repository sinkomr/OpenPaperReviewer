# Phase 3: Group E

### E-01: 3D model matches cooling data

**Claim (verbatim).** "A 3D simulation model was developed and matches the cooling data as a function of drive current." (Abstract; summary p. 17; Fig. 8)

**Internal evidence.** Fig. 8 has one bath temperature, 120 mK. The black line joins a few computed points. Above about 3 uA it follows the data closely, but there the thermometer reads well above the bath (heating). In the cooling region (below about 2 uA) the data lie above the model, by about 38 mK at 0.1 uA and by 10 to 20 mK from 0.3 uA up, and the model holds 71 to 72 mK from 0.1 to 0.24 uA where only one data sample reaches 70 mK. RcA was fitted to these data. No residuals or other temperatures are compared, and Fig. 12 is not modelled, although the summary says the model matches 'this cooling data'.

**Literature.** Diffusion-and-recombination models of this kind are established [C-009].

**Alternatives.** A free back-leak parameter can absorb errors in heat lift, hot-side temperature or calibration.

**Standard practice.** Validation needs data not used in the fit (P-15).

**Strongest reading.** With one fitted parameter the model reproduces the heating branch at 120 mK and the qualitative V shape.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 8
- **Would settle it:** Compare the fixed-parameter model with Fig. 12a over all bath temperatures.
- **Summary:** Agreement is good only where the device heats; cooling region misses by 10 mK to about 38 mK.

### E-02: phonon-only model cannot fit

**Check.** No phonon-only curve, range of coefficients tried or goodness measure is shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 10
- **Would settle it:** Add phonon-only curves to Fig. 8.
- **Summary:** The failed fits are not shown.

### E-03: electronic back-leak channel

**Claim (verbatim).** "When Equation 2 is used in parallel with AMM interfacial phonon conductance, using (RcBRTAcBRT) = 0.157 [Ωμm2], the COMSOL model's predicted values and curve shape agree better with the data" (p. 10)

**Internal evidence.** The improvement is obtained by adding a term with one free parameter, RcA = 0.157 ohm um^2, not measured independently. At 120 mK, y = gap/kT = 16.6 and Eq. 2 gives about 0.2 W m^-2 K^-1, against 4.4 W m^-2 K^-1 for the AMM phonon term, about 5 % (calculation with the paper's values). The electronic term overtakes phonons only near 150 mK and above, so it is constrained mainly by the high-current, hot branch.

**Literature.** BRT treats bulk thermal conductivity; the abstract does not address interfaces [C-007]. The interface adaptation is cited to an unpublished manuscript.

**Alternatives.** Hot-side chip heating, which by Fig. 11 reaches several hundred mK at microwatt powers, or a wrong AMM coefficient could give a similar current dependence.

**Standard practice.** A contact resistance should be measured on a test structure with the same Al/Ti/Au stack (P-15).

**Strongest reading.** Eq. 2 is consistent with the standard low-temperature BCS form; that it is the missing leak in this device is a fit-based hypothesis.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 10; Fig. 8
- **Would settle it:** Measure the bump contact resistance; a value far from 0.157 ohm um^2 would falsify it.
- **Summary:** One fitted parameter, no independent measurement, no comparison shown.

### E-04: definition of T in Eq. 2

**Check.** T enters with y = gap/(k_B T) and as a prefactor, so it is the temperature, not the transition temperature. The formula itself equals Wiedemann-Franz times (12/pi^2) e^-y (1 + y + y^2/2), the low-temperature BCS ratio (derivation check).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: p. 10, Eq. 2
- **Would settle it:** Define T as temperature.
- **Summary:** Wording error; the equation is consistent.

### E-05: recombination below 1 %

**Check.** The diffusion constant, recombination coefficient and quasiparticle density used are not listed; Fig. 7 gives only a density colour scale.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 9
- **Would settle it:** List the parameters and the computed loss against current.
- **Summary:** Model inputs are missing.

### E-06: temperature jump at the bump

**Check.** Fig. 6 shows the 2D model with the main step at the bump to counter-electrode interface. This is a statement about the model, which there uses AMM only and extra normal metal.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Visible in the model output.

### E-07: Sigma and n for TiW

**Check.** The source is a 2017 meeting abstract (ref 37) that could not be reached; transfer to W is stated as an assumption. The printed unit K5 should be K^-5.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 11
- **Would settle it:** Report Sigma measured on the device's own bilayer.
- **Summary:** Source not accessible.

### E-08: extensions give large improvements

**Claim (verbatim).** "Extending this model shows that additional, tenable, material and geometry revisions may provide large cooling performance improvements." (Abstract; summary p. 17)

**Internal evidence.** Fig. 6 shows one 2D case with extra normal metal, without a side-by-side result for the built layout. No simulated curve is shown for the three summary proposals or for 'several hundred mK'.

**Literature.** No source needed.

**Alternatives.** Higher electrical contact resistance also impedes heat removal into the trap for quasiparticles; its net effect needs the model.

**Standard practice.** Forward projections are normally shown as model runs with the fitted parameters held (P-15).

**Strongest reading.** The equations used point to directions that would reduce back-leak and improve coupling; their size is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-01, E-03
- **Basis:** paper: Fig. 6; p. 17
- **Would settle it:** Plot model curves for each proposed change against the present design.
- **Summary:** Directions are reasonable; magnitudes are not shown.

## Group E summary

- Verdicts: 1 Supported, 2 Partially Supported, 3 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: E-01, E-03
- Registry changes made in this phase: splits or merges, or none: none
