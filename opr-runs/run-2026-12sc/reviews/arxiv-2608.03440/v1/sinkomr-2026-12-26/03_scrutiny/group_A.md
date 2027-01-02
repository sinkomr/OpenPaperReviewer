# Group A scrutiny

### A-01: Fitted cavity Kerr coefficient

**Claim (verbatim).** "the induced cavity Kerr coefficient is determined to be Kc /2π = −24.1 kHz" (Sec. II, p.2; SM Sec. XI, Fig. 11)

**Internal evidence.** Fig. 11 shows the fitted curve following the locked branch. No uncertainty is given.

**Literature.** Eq. 9 is the standard expression [C-001].

**Alternatives.** Writing x = K_c n_c, Eq. 7 reads x[(Delta - x)^2 + (kappa/2)^2] = K_c (kappa_ext/2)|S|^2, and Eq. 9 depends on x only. The data therefore fix K_c |S|^2, and |S|^2 is proportional to K_c^-1 times the unknown line transmission: K_c scales as 10^(A/10) with attenuation A in dB. The quoted 58.7 dB is an output of the same fit, against 49 dB of listed attenuators plus unmeasured cables.

**Standard practice.** No independent attenuation or photon-number calibration is described (P-19, P-18). A 3 dB error in A is a factor 2 in K_c.

**Strongest reading.** K_c/2pi = -24 kHz if the total attenuation is 58.7 dB. The product K_c n_c, which sets the frequencies and the suppression, is determined by the fit.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SM Sec. XI, Fig. 11
- **Would settle it:** An independent line-attenuation or photon-number calibration (for example an AC Stark shift of the transmon).
- **Summary:** The fit fixes the product of K_c and line power transmission, not K_c alone.

### A-02: Kerr induced by the qubit with g = 1 MHz

**Claim (verbatim).** "For the simulated dipole coupling strength of gcq /2π = 1 MHz, the qubit induces a self-Kerr nonlinearity in the cavity" (Sec. II, p.2, Eq. 1)

**Internal evidence.** Fig. 10b shows a downward shift and bistability of the flip-chip resonance with probe power, so it is nonlinear. The qubit is stated to be uncharacterized.

**Literature.** Not checked against an outside source.

**Alternatives.** Order of magnitude: (g/Delta)^4 = 24.1 kHz / E_C. Assuming E_C/h = 200 MHz (not given; typical transmon) gives g/Delta = 0.10, so Delta = 10 MHz for g = 1 MHz. That is smaller than the 23 MHz cavity noise and not dispersive. For E_C/h from 100 to 400 MHz, Delta is 8 to 11 MHz. Either g is larger than 1 MHz, the qubit is far closer than Eq. 1 allows, or another nonlinearity contributes.

**Standard practice.** The transmon frequency and E_C are not measured or stated.

**Strongest reading.** The cavity has a negative Kerr nonlinearity, plausibly from the transmon; its size is not explained by the stated g.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II Eq. 1; SM Fig. 10
- **Would settle it:** Measure the qubit frequency and coupling, or correct the quoted g.
- **Summary:** Fig. 10 shows a nonlinear cavity, but Eq. 1 with g = 1 MHz does not give the quoted size without an implausibly small detuning.

### A-03: Weak locking and anti-locking regimes

**Check.** For negative K_c and a red pump below bifurcation, raising the bare frequency moves the resonance away from the pump, lowers n and shifts it up further; the statement follows from Eq. 2.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. III, Eqs. 2-3
- **Summary:** Follows from the sign of dn/dDelta on the low-photon branch.

### A-04: Sign change of the feedback

**Check.** The turning points of Eq. 2 lie between Delta/(3K) and Delta/K. The sign of the feedback differs between the two branches, and the experiment sits on the upper one (K n = -71 to -86 MHz for Delta = -68 MHz, from Eq. 3), not near Delta/(3K) = -23 MHz. State that the sign differs between branches.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III, Eqs. 2-3
- **Would settle it:** a statement of the dependence on branch in the text.
- **Summary:** Delta/3K is near the end of the low-photon branch; the locked branch used has n above Delta/K.

### A-05: Bare-cavity excursions exceed the linewidth

**Check.** The broadened trace and the jumping resonance in Figs. 2 and 3a show this directly.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a,b; Fig. 3a
- **Summary:** Fig. 2a,b and 3a show excursions of tens of MHz against a linewidth of at most 15 MHz.

## Group A summary

- Verdicts: 2 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
