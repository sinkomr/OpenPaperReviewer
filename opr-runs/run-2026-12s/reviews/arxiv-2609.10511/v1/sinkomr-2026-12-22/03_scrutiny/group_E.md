# Group E: interpretation, significance, availability

### E-01: predominantly hydrodynamic response

**Claim (verbatim).** "the observed magnetoresistance is predominantly governed by the bulk hydrodynamic response" (Abstract; Sec. I)

**Internal evidence.** Data over Ohmic baseline at 10 K: 0.59, 0.63, 0.74 (11, 12, 18 um); 0.85-0.88 at 30 K for 11 and 12 um; about 1 for 18 um from 28 K. Phi, the factor multiplying the Ohmic term, carries all the viscous information (SM Sec. II).

**Literature.** The Ohmic Corbino term alone is quadratic and of this size [C-003].

**Alternatives.** Reduced effective mobility from size effects or disorder near contacts would lower alpha in the same direction (SM Sec. II.C says such a reduction is not unexpected).

**Standard practice.** Show the viscous part as a fraction of the signal.

**Strongest reading.** The magnetoresistance is predominantly a bulk response of the annulus, mainly Ohmic, with a deficit at low T that a viscous model can describe.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. S3, Eqs. (1), (7); C-003
- **Would settle it:** Plot alpha/alpha_Ohm(T) in the main text with the uncertainty from rho0(T).
- **Summary:** By the paper's own model the signal is mostly the Ohmic Corbino term, reduced by a viscous deficit of at most about 40 percent and under 20 percent above 30 K.

### E-02: boundary contribution is a correction

**Claim (verbatim).** "The remaining boundary contribution should therefore be regarded as a correction rather than the origin of the observed effect." (Sec. IV, p. 7; Abstract)

**Internal evidence.** alpha_boun is not computed or bounded. The (lee/d)^2 estimate, which the paper invokes only for the strict Stokes regime, is with Table I about 7, 5, 1 at 10 K for 11, 12, 18 um and 0.5, 0.3, 0.07 at 20 K. The stated support (agreement across radii and with Hall bar) is partly imposed by the fit (D-04, D-10). The paper says the full boundary term is unavailable and sets the accuracy of the viscous parameters (Sec. III, p. 6; Sec. IV, p. 7).

**Literature.** The source of the boundary theory reports strong sensitivity in this range of lee and cyclotron radius [C-004].

**Alternatives.** A boundary term of either sign, absorbed by tau2 and ls.

**Standard practice.** Vary Ra and Rb more widely or use multiterminal devices to separate contact and bulk parts.

**Strongest reading.** Since alpha is comparable to the bulk Ohmic prediction, no large extra boundary term is needed to explain its magnitude; its size at the 10-40 percent level of the viscous deficit is unknown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. IV, Eq. S28, Fig. S3; C-004
- **Would settle it:** Estimate alpha_boun with Raichev's expression for these parameters, or measure it with several Ra at fixed d.
- **Summary:** The signal does not exceed what bulk transport can give, except slightly at 18 um; the boundary term is never estimated, a limitation the paper states.

### E-03: evidence for hydrodynamics

**Claim (verbatim).** "The hydrodynamic interpretation is instead based on the systematic temperature and size dependence of the magnetoresistance within the Stokes–Ohm crossover." (Sec. V, pp. 7-8)

**Internal evidence.** At 10 K the ratio to the Ohmic baseline rises with Rb (0.59, 0.63, 0.74), as Stokes-Ohm predicts. Above 45 K the 11 and 12 um ratios fall again (Fig. S3) although the model tends to 1, and 18 um exceeds 1; these are not reproduced.

**Literature.** The viscous model used assumes lee shorter than the cyclotron radius [C-002], not met at low T.

**Alternatives.** Ballistic or finite-size reduction of effective mobility (momentum mean free path about 19 um at 10 K exceeds the channel d = 5-12 um) also gives a size-ordered deficit; errors in rho0(T) shift all ratios. Neither is tested.

**Standard practice.** A control where the viscous deficit should vanish, or one far larger radius.

**Strongest reading.** The size-ordered deficit at low T is compatible with a Stokes-Ohm interpretation; it does not by itself establish it.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3, S3; SM Sec. II.C; C-002; C-003
- **Would settle it:** Add radii spanning a decade and compare with a ballistic/size-effect model; test the field-window dependence (C-05).
- **Summary:** The low-T deficit below the Ohmic term orders with size as the model predicts, but alternatives are not excluded and the high-T behaviour is not captured.

### E-04: Corbino as a viscosity probe

**Claim (verbatim).** "These results show that Corbino magnetotransport can serve as a complementary bulk-sensitive probe of viscous electron flow." (Abstract; Sec. V)

**Internal evidence.** The viscous signal is a deficit relative to a baseline fixed by rho0(T), which needs Hall-bar input, and ls is not determined by the data (D-09).

**Literature.** Proposed theoretically for Corbino disks [C-002, C-003].

**Alternatives.** See E-03.

**Standard practice.** Demonstration of recovered viscosity with uncertainty.

**Strongest reading.** Corbino magnetoresistance is sensitive to viscosity at low T when rho0(T) is known independently; it can complement, not replace, Hall-bar analysis.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Secs. IV-V, SM Sec. IV
- **Would settle it:** Recover tau2(T) with no Hall-bar priors and state its uncertainty.
- **Summary:** It is a plausible route, but here the viscous parameters rest on priors and break down over much of the range.

### E-05: crossover regime

**Claim (verbatim).** "The experimental devices occupy the intermediate Stokes–Ohm crossover rather than either asymptotic limit." (Sec. IV, p. 7)

**Internal evidence.** Recomputed Phi with Table I: 0.60-0.76 at 10 K, 0.90-0.95 at 40 K, 0.96-0.98 at 60 K.

**Strongest reading.** The devices are in the crossover below about 30 K and close to diffusive above.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table I, Eq. (6)
- **Would settle it:** Quote Phi(T) for each device.
- **Summary:** True at low T; at high T the fitted Phi is 0.94-0.98, effectively the diffusive limit.

### E-06: approach to diffusive limit

**Claim (verbatim).** "At low temperature the larger Gurzhi length enhances the viscous correction, whereas increasing temperature reduces lG and continuously drives the response toward the diffusive limit." (Sec. IV, p. 7)

**Internal evidence.** Fig. S3: the ratio rises to a maximum near 40-45 K and then falls to 0.83-0.97 at 60 K.

**Strongest reading.** The model behaves so, and the data follow it up to about 40 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S3
- **Would settle it:** Discuss the high-T downturn (for example rho0(T) not linear).
- **Summary:** A property of the model; the measured ratio to the diffusive value turns back down above about 45 K.

### E-07: data availability

**Claim (verbatim).** "The data that support the findings of this article are openly available [43]." (Data availability)

**Internal evidence.** zenodo.org and the DataCite API were blocked by the session network policy, so neither the record nor its contents were checked.

**Strongest reading.** A DOI is given.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: reference [43]
- **Would settle it:** Open doi:10.5281/zenodo.20814354.
- **Summary:** The repository could not be reached from this run.

## Group E summary

- Verdicts: 0 Supported, 6 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
