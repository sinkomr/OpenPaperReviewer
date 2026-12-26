# Scrutiny, group E: Superconducting-fluctuation interpretation

### E-01: Large contribution consistent with SC order above Tc

**Claim (verbatim).** "Instead, the magnetothermopower contains a large additional contribution whose field and temperature dependence is consistent with the presence of short-range superconducting order well above Tc ." (Abstract)

**Internal evidence.** Fig. 4D shows an extra field-suppressed part in OD6K (Tc 5.9 K) up to about 13–18 K, at or slightly above Tc* (Fig. 1A), and none at 26–33 K. The vortex comparison (Fig. 5) is for OD23K only, mostly below Tc; its highest temperatures (24, 33 K) are 1.0 and 1.4 Tc. At 26–40 K the measured rise with H still exceeds the simulation many-fold (Fig. 4B), with the opposite slope, so the largest departure from Boltzmann at high T is not the SC-like one.

**Literature.** Ref. [43] reports a vortex-like Nernst signal to about 2 Tc in overdoped Bi2201 [C-007]. Ref. [38] finds gaps persisting in nanoscale puddles beyond the dome [C-005].

**Alternatives.** Proximity to the van Hove (Lifshitz) point near p ≈ 0.27, spin or Zeeman effects, and multiband-like orbital response are not tested. Being beyond p* removes pseudogap or stripe origins only. No non-superconducting reference is measured; OD1K (Tc < 2 K) still shows suppression at 3.6 K.

**Standard practice.** A control in which fluctuations are absent (P-4, P-5) and same-crystal inputs would be expected.

**Strongest reading.** Below roughly 3 Tc the MTEP has a field-suppressed part whose shape resembles vortex or fluctuation thermoelectricity.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4C, 4D, 5D
- **Would settle it:** Nernst, resistivity and MTEP on one crystal, with S_f predicted without a free factor over T from below Tc to several Tc.
- **Summary:** Compatible below a few times Tc, but not tested quantitatively well above Tc, and the high-temperature excess is left unexplained.

### E-02: Vortex formula reproduces 10 K data with factor 8–10

**Check.** Fig. 5C: Sf peaks near 1.3 µV/K at about 20 T, close to OD23K at 12 K. Roughly half of Sf is the Sqp term, which is the measured ρ(H) times a chosen constant Sn/ρn whose value is not given. The factor on Svx is explained by a different Hall angle, although the text states α is taken equal to the normal-state one (P-16).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5B, 5C
- **Would settle it:** Independent measurement of the vortex Hall angle, or all inputs from one crystal.
- **Summary:** The peak and negative slope are reproduced, but with an 8–10-fold free factor and inputs from two other crystals.

### E-03: Mixed-state response reproduces the data

**Claim (verbatim).** "we find that the experimental MTEP can be qualitatively and semi-quantitatively reproduced using a thermoelectric response of a superconductor in the field-induced mixed state." (p.5; Fig. 5D)

**Internal evidence.** Fig. 5D: calculated curves at 4.2–30 K resemble experiment at 3.7–33 K in shape and size, within roughly 0.3 µV/K. At 30 K the calculated curve changes by about 0.4 µV/K against about 0.55 measured (read ±0.05).

**Literature.** Eq. (2) follows Refs. [59, 60]; only abstracts were read [C-011]. The factor α ≈ 30 attributed to Ref. [60] could not be checked (E-04).

**Alternatives.** Sqp is proportional to ρ(H), so much of the low-field rise follows from any resistive transition. The distinctive part is the scaled vortex term.

**Standard practice.** A reproduction used as evidence normally fixes all scales independently (P-16).

**Strongest reading.** A flux-flow expression with one fitted factor can mimic the OD23K mixed-state thermopower.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5D; p.5
- **Would settle it:** Repeat for OD15K and OD6K above Tc with same-crystal Nernst and resistivity.
- **Summary:** Shown only for OD23K, mostly below Tc, with a free factor and borrowed inputs; it does not establish the reading above Tc.

### E-04: Precedent for the scaling factor

**Check.** The abstract [C-011] describes a diffusion model with finite Hall angles that agrees with YBCO film data; no factor of 30 appears. No open copy was found.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-011
- **Would settle it:** Point to the table or figure of Ref. [60] that gives the factor.
- **Summary:** Ref. [60] could be read only as an abstract, which gives no scaling factor.

### E-05: Negative slope requires short-lived pairs

**Claim (verbatim).** "we conclude that the negative slope of |S/T | must signify a finite contribution from short-lived Cooper pairs." (Summary of thermopower data, p.5)

**Internal evidence.** "Must" rests on the normal term ρf Sn/ρn rising monotonically because Sn is assumed constant. The paper itself fits a field-dependent normal-state term at high T (Fig. 4C), so Sn(H) is not constant.

**Literature.** Not applicable.

**Alternatives.** In a normal metal the field coefficient of S can have either sign once σxy αxy terms are kept (D-01). Multiband compensation can also give negative slopes.

**Standard practice.** P-5.

**Strongest reading.** The negative slope appearing on cooling toward Tc is consistent with superconducting fluctuations.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. (2), Eq. (9); C-011
- **Would settle it:** Exclude a negative normal-state field coefficient with the full tensor, or show the slope vanishes with Tc in a control.
- **Summary:** The necessity follows only inside Eq. (2) with a field-independent Sn; other normal-state responses can give a negative slope.

### E-06: Attribution across the doping series

**Check.** The argument is by elimination from the pseudogap alone. At 26–40 K the OD6K MTEP rises with H and is described by the paper as normal-state (Fig. 4C), so not all of the "sizable MTEP" is attributable to fluctuations.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, Fig. 4C, 4D
- **Would settle it:** As for E-01.
- **Summary:** Being beyond p* excludes pseudogap origins, not other normal-state ones; much of the high-T field dependence is not SC-like.

### E-07: Window of 2 to 40 times Tc

**Claim (verbatim).** "contains a large non-Boltzmann contribution that tracks SC fluctuations over a temperature window that is between 2 and 40 times the zero-field Tc value." (Introduction, p.2)

**Internal evidence.** Read as the reach of the effect across samples, the highest temperatures measured (about 40–45 K) are about 1.8 Tc (OD23K), 3 Tc (OD15K), 7 Tc (OD6K) and more than 20 Tc (OD1K, Tc < 2 K; 40 if Tc is 1 K). For OD6K the Fig. 4D traces at 26 and 33 K are flat at zero within noise. In OD1K the excess is not isolated, and its Tc* in Fig. 1A is about 8 K. The paper's summary ties the vortex-like term to T < Tc* (p.5).

**Literature.** Not applicable.

**Alternatives.** The 40 may mean 40 K divided by a nominal Tc of 1 K. Temperatures measured are not temperatures over which fluctuations are detected.

**Standard practice.** P-10.

**Strongest reading.** A field-suppressed contribution is seen from below Tc to about 3 Tc in OD6K; the range may differ between samples.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1A, Fig. 3D, Fig. 4C, 4D; p.5
- **Would settle it:** State, for each sample, the temperature range over which the extra contribution is resolved.
- **Summary:** Shown to about 3 Tc in OD6K; a reach of 40 Tc would need an isolated excess near 40 K in OD1K, which is not shown.

### E-08: Thermopower as a diagnostic

**Check.** MTEP clearly responds to vortices below Tc. Its use as a fluctuation diagnostic above Tc is limited by the unresolved normal background (D-01, E-05).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, Fig. 5
- **Would settle it:** A calibration on a sample with a known fluctuation regime.
- **Summary:** Sensitivity to the mixed state is shown; separation from normal-state field effects, and anything about how superconductivity breaks down, is not.

## Group E summary

- Verdicts: 0 Supported, 7 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: E-01
- Registry changes made in this phase: none
