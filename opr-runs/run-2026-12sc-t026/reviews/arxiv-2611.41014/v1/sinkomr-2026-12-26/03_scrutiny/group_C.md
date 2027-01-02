# Group C: Thermal coupling and mechanism of the enhancement

### C-01: Retrapping current halves

**Claim (verbatim).** "the retrapping current Iret, measured at 1 K shows an overall downward trend with increasing ion fluence, reaching approximately half of its initial value" (Sec. III A, p. 3; Fig. 3b)

Fig. 3b: 1.135, 1.185, 0.523, 0.542 uA. The ratio of last to first is 0.48. The 100 ions/nm2 point is slightly higher and 500 and 1000 are equal within bars, which 'overall' covers.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3b
- **Summary:** 1.135 to 0.54 uA, a ratio of 0.48.

### C-02: How beta_eff was obtained

**Claim (verbatim).** "In order to analyze the changes in the interfacial thermal boundary conductance, we measure the retrapping current of the detectors" (Sec. III A, p. 3)

The text names Iret but gives no equation, wire width, Tc or Rs for beta_eff. The review reconstructs it: beta = Iret^2 Rs / [w^2 (Tc^4 - Tb^4)] with w = 100 nm, Tb = 1 K and the Film A cloverleaf Tc and Rs of Fig. 4. For F = 0, 100, 500, 1000 this gives 55.4, 71.8, 29.9, 48.9 W m^-2 K^-4; Fig. 3a shows about 55.5, 71.8, 29.9, 48.8. Ref. 22 writes the relation with an extra factor, Jr^2 = sigma (Tc^4 - Tsub^4)/(4 d rho) (its Eq. 2) [C-003]. With that convention the same inputs give values four times larger (about 222, 287, 119, 195). So the paper appears to use a different prefactor from the work it follows, or different inputs; the trend with fluence is unaffected.

So beta_eff is fixed by Iret together with the Tc of a fully irradiated cloverleaf, which enters as Tc^4: a 0.1 K error in Tc at 4 K moves beta by about 10 %. The detectors are only partly irradiated, and their own Tc was not measured. The nominal width is used; no side-oxidation correction is stated.

**Strongest reading.** Iret was measured; beta_eff is a model-derived value whose formula and inputs a reader has to guess; its absolute size should not be compared with ref. 22 without them.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III A, Fig. 3, Fig. 4; C-003
- **Would settle it:** Stating the equation and inputs, and measuring Tc on the nanowires.
- **Summary:** The formula, width, Tc and Rs behind beta_eff are not stated; the absolute scale differs fourfold from ref. 22's convention.

### C-03: beta_eff has no systematic trend

**Claim (verbatim).** "the extracted interfacial thermal boundary conductance shows no clear systematic dependence on fluence" (Sec. III A, p. 3; Fig. 3a)

Fig. 3a goes 56, 72, 30, 49 W m^-2 K^-4: up, down and up. No monotonic dependence is shown. This says nothing about whether the individual changes are significant (C-04).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a
- **Summary:** The four values are non-monotonic.

### C-04: Variation within uncertainty

**Claim (verbatim).** "A slight decrease may be present, especially with the dip for the 500 ions/nm2 device, but the variation remains comparable to the experimental uncertainty." (Sec. III A, p. 3)

Fig. 3a (reading +/-1): 55.5 +/- 3.6, 71.8 +/- 6.2, 29.9 +/- 2.0, 48.8 +/- 8.3. The 500 ions/nm2 value differs from the unirradiated one by 25.6 against a combined bar of 4.1 (about 6), and from the 100 ions/nm2 value by 42 against 6.5 (about 6). The variation is a factor of 2.4, not comparable to the plotted uncertainty.

**Alternatives.** The plotted bars are already wider than the Iret bars alone would give (at F = 0, 0.7 % in Iret gives 1.4 % in beta against 6.5 % plotted), so they seem to include some input uncertainty, though the paper does not define them. They may omit device-to-device scatter or the uncertainty of using cloverleaf Tc (C-02). If so, the true uncertainty is unknown and larger, but the paper does not say this and the statement refers to the uncertainty shown. A device-to-device spread of this size would also mean that one device per fluence cannot test a role for beta.

**Strongest reading.** beta_eff is not monotonic in fluence; its lowest value, about half the reference, is at 500 ions/nm2, well outside the plotted bars.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3a
- **Would settle it:** Repeat devices per fluence giving the device-to-device spread of beta_eff.
- **Summary:** Plotted values differ by many times their error bars.

### C-05: Gap reduction dominates the enhancement

**Claim (verbatim).** "the enhanced detector sensitivity is likely dominated by the reduction of the superconducting energy gap due the decrease in Tc" (Sec. III A, p. 3; Sec. IV, p. 8)

The paper adds that changes in thermal boundary conductance play only a minor role. That rests on beta_eff having no monotonic trend. The data do not show it: beta_eff is lowest (30, about 54 % of the reference) at 500 ions/nm2, where Idet,norm and Isat,norm are also lowest, and it recovers to 49 at 1000, where Isat,norm rises again while Tc has fallen further (5.26, 4.17, 3.78 K for Film A). Between 500 and 1000, Tc drops by 9 % with no further gain in either current. That pattern is what a thermal contribution would give. One point goes the other way: at 100 ions/nm2 beta_eff is 29 % above the reference while both currents are slightly lower. With four single points it proves nothing either way.

**Authors' reply.** The paper hedges ("likely", "appear to") and calls the thermal role "less conclusive" (Sec. III A). The Conclusion nevertheless rests the ranking on beta_eff showing "only a small variation" (Sec. IV), which Fig. 3a does not show.

**Literature.** Ref. 22, on NbTiN with irradiation of the surroundings, concluded that reduced thermal conductance contributes substantially [C-003]. It is a different film and geometry, so it motivates the test and does not decide it.

**Alternatives.** Changes in diffusivity are small (Fig. 9). Changes in resistivity or thickness also affect the hotspot; no model estimate of the expected current shift from the Tc change alone is given.

**Strongest reading.** Tc falls with irradiation and this is expected to lower Idet at fixed photon energy; its share relative to thermal coupling is not determined.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2a, 3a, 4a; C-003
- **Would settle it:** A detection-model estimate of Idet from measured Tc, Rs and D alone, compared with Fig. 2a; or irradiating only the surroundings of the wire.
- **Summary:** Tc lowering can contribute; a thermal contribution is not excluded.

## Group C summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
