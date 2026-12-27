# Group C: Theoretical framework

### C-01: ice mode frequencies

**Check.** The four numbers are attributed to [9]. Only its abstract was read: it deconvolutes the ice Ih O-H band into four sub-bands but states no wavenumbers [C-005].

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-005
- **Would settle it:** the band table of [9].
- **Summary:** The source's full text, where the values would be, was not reachable.

### C-02: Clausius-Clapeyron as a microscopic link

**Check.** Eqs. (4)-(5) relate the slope of the coexistence line to the transition enthalpy and volume change. They contain no vibrational, spectroscopic or microscopic variable. Eq. (5) is a rearrangement of Eqs. (3) and (4).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eqs. (3)-(5), p. 4
- **Would settle it:** a derivation in which a Raman observable appears.
- **Summary:** The relation contains no vibrational quantity, so it connects nothing to the spectra.

### C-03: latent heat amplifies the intensity

**Claim (verbatim).** "…the effective polarizability derivative is enhanced, producing amplification in Raman scattering intensity." (p. 4)

**Internal evidence.** No equation, estimate or measurement links ΔH to "transient vibrational states" or to the polarizability derivative. The Bose factor of Eq. (1) cannot do it: at 3150 cm^-1, hcν/k = 4532 K, so exp(-hcν/kT) is 3e-8 at 263 K and 1e-7 at 283 K; the factor 1/(1-exp) changes by less than 1 part in 10^6 over the whole range. The latent heat of ice is also a fixed property of the transition, not a quantity that "increases" during the experiment.

**Alternatives.** See claim E-01.

**Strongest reading.** A hypothesis.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. (1), p. 4
- **Would settle it:** intensity against an internal standard across melting, compared with a stated predicted magnitude.
- **Summary:** The mechanism is asserted; the thermal-population factor changes by under 1e-6.

### C-04: framework linking frequency shifts and thermodynamics to the spectra

**Claim (verbatim).** "…we relate entropy/enthalpy variations to temperature-dependent changes in peak position and integrated intensity." (Abstract)

**Internal evidence.** No peak position is measured, tabulated or plotted anywhere. The frequency relation (ΔE_HB proportional to Δν, second use of Eq. (7), p. 7) is stated and never applied. Fig. 8a,c label an area axis "v_OH center (cm^-1)", but the plotted values are the Isym areas. The intensity relation is assumed: Eqs. (7)-(8) set entropy proportional to Isym with unknown constants, and the enthalpy of Fig. 9 does not follow from Eq. (9) (claim D-03).

**Literature.** The hydrogen-bond rearrangement energy of liquid water measured by X-ray absorption has been compared with the latent heat of ice [C-003]; that is not a Raman intensity relation.

**Alternatives.** Not applicable to a derivation; its steps fail on their own terms (claims C-02, C-05).

**Standard practice.** A derivation with defined constants, units, and a calibration against calorimetry.

**Strongest reading.** A proposal to use band area as a proxy for entropy, not derived or tested.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: pp. 4, 7, Figs. 8-9
- **Would settle it:** a derivation with constants and units, tested against a measured enthalpy.
- **Summary:** Peak positions are never reported and the intensity-thermodynamics relation is assumed, not derived.

### C-05: entropy from Raman intensity

**Claim (verbatim).** "Entropy variation during the transition can thus be related to the temperature derivative of Raman intensity…" (p. 7)

**Internal evidence.** Eqs. (7)-(8) give S = c1 Isym + c2. No step derives this; no heat flow is measured. It fails against the paper's own premise that melting increases entropy (p. 4). Isym of LN falls from 7.15e6 at 0 C to 0.99e6 at 5 C (Fig. 5), so S = c1 Isym + c2 with c1 > 0 puts liquid water far below ice at 0 C. With c1 < 0, entropy would instead fall on heating within the ice from -10 to 0 C, where Isym rises six-fold. At constant pressure the equilibrium entropy cannot decrease on heating (dS/dT = Cp/T > 0), so neither sign works.

**Literature.** Not needed beyond elementary thermodynamics.

**Alternatives.** Isym depends on acquisition and sample geometry as well as on structure.

**Standard practice.** Test the proxy against a known entropy change (6.01 kJ/mol over 273 K for ice [C-009]).

**Strongest reading.** None: Isym is not a monotonic function of entropy in the paper's own data.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Eqs. (7)-(8), p. 4, Figs. 5, 7a
- **Would settle it:** nothing for this form; a different observable would need calibration against calorimetry.
- **Summary:** A linear S(Isym) makes entropy decrease on heating, contrary to thermodynamics and to p. 4.

## Group C summary

- Verdicts: 0 Supported, 0 Partially Supported, 3 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-04, C-05
- Registry changes made in this phase: none
