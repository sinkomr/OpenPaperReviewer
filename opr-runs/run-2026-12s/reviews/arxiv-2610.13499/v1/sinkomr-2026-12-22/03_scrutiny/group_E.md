# Group E: Temperature-dependent conductivity

### E-01: Conductivity range and semiconducting behaviour

**Claim (verbatim).** "Electrical conductivity of the system increased from 10-11-10-10 Sm- 1 at 30 K to 10-5 -10-4 Sm-1 at 300 K and confirmed semiconductor behavior." (Abstract; Fig. 8)

**Internal evidence.** Table 5 gives 4.6e-6 to 4.3e-5 S/m at 300 K. Fig. 8 has low-T values from about 4e-12 (B07E02) to 1e-9 S/m. For BM, Fig. 8a reads about 5e-5 S/m at 300 K (factor 2) against 4.74e-6 in Table 5 and from Fig. 10. At 1.8e-11 S/m, I = sigma E A = 1.8e-11 x 2e4 x 3.85e-5 = 14 pA; at 4e-12 S/m, 3 pA.

**Alternatives.** Low-T plateau from leakage, offset or thermally stimulated currents on a warming ramp.

**Standard practice.** State the floor (P-2, P-3).

**Strongest reading.** Conductivity rises by four or more orders of magnitude on warming to about 1e-6 to 1e-4 S/m.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 8, Table 5
- **Would settle it:** Open-circuit and reference-resistor runs giving the current floor, and dwell or warm/cool repeats.
- **Summary:** Strong thermal activation at high T is shown; the quoted ranges and low-T values are not secure.

### E-02: Insulator to semiconductor transition

**Claim (verbatim).** "The dc electrical conductivity demonstrated a transition from insulator state to semiconductor state typically above 93 – 230 K, depending on the Eu/ Ba ratio." (Conclusions; Fig. 8)

**Internal evidence.** The "insulator" region has almost no temperature dependence, which is opposite to what an insulator does; T_IS marks where the activated current rises above the plateau, so it depends on the floor. The text says T_IS falls with Eu/Ba with two exceptions; the values 133, 123, 230, 120, 93, 132 K show no clear trend.

**Alternatives.** Measurement floor; water or ice on the sample.

**Strongest reading.** The activated conduction becomes visible above a sample-dependent temperature.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 8
- **Would settle it:** As E-01.
- **Summary:** A nearly flat low-T current is not an insulating state.

### E-03: Efros-Shklovskii hopping at low temperature

**Claim (verbatim).** "We have observed that the low temperature region (~ 37–120 K) is well described by the ESVRH model" (Sec. 3.6.1, p.18; Abstract)

**Internal evidence.** Fig. 9 plots ln(sigma T). The BM fit line rises by about 0.78 from 37 to 90 K, while ln T alone rises by ln(90/37) = 0.89: sigma itself falls by about 10 %, as the flat plateau in Fig. 8a also shows. The hopping length R/xi = (1/4)(T0/T)^0.5 [C-003] with T0 = 174 K is 0.35 to 0.54, and with 691 K (B09E01) 0.66 to 0.80, so hops shorter than the localization length, although the paper itself requires R > xi for Mott hopping. For the other four it is only 0.9 to 1.8: their conductivity does rise, but over a narrow range at the edge of validity.

**Alternatives.** Leakage or offset current: the straight line is then mostly the factor T in the ordinate.

**Standard practice.** P-11.

**Strongest reading.** No hopping law is established below about 120 K.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 9a, Fig. 8a; C-003
- **Would settle it:** Floor-free data over decades in conductivity, analysed with the reduced activation energy d ln sigma / d ln T.
- **Summary:** For BM the conductivity does not rise with temperature in the fit window, and fitted T0 violates the hopping condition.

### E-04: Mott hopping at higher temperature

**Claim (verbatim).** "the Mott variable range hopping conduction mechanism is applicable near to room temperature." (Abstract; Fig. 9g-l; Table 5)

**Internal evidence.** The fits are straight, but T^-1/4 spans only about 0.24 to 0.29. T0 of 3e9 to 8e9 K with an assumed xi (twice Fe-O) gives derived N(E_F), R and W that reproduce arithmetically (BM: 1.64e24 eV-1 m-3, 4.87 nm, 0.26 eV). B10E02 gives R = 0.30 nm < xi, which the paper notes. BM is fitted only to 245 K.

**Alternatives.** Arrhenius or small-polaron activation; mixed conduction in a two-phase ceramic.

**Standard practice.** P-11.

**Strongest reading.** Activated conduction with local activation energy of a few tenths of eV that rises with T in most samples.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 9g-l, Table 5
- **Would settle it:** Compare T^-1, T^-1/2 and T^-1/4 fits with residuals, or the reduced activation energy.
- **Summary:** Data are compatible with T^-1/4 but no competing law is excluded and one sample fails.

### E-05: Small polaron window

**Claim (verbatim).** "high-temperature conduction region (~250–300 K) of the BM and B10E02 samples is well fitted by SPH model" (Sec. 3.6.1, p.18; Fig. S2)

**Internal evidence.** Fits cover 257-273 K and 253-274 K only, with T0 about 1.5e4 K (1.3 to 1.4 eV), on the same sharp activation-energy peak near 265 K seen in both samples.

**Alternatives.** Water desorption or other history effect during the ramp (hypothesis).

**Strongest reading.** Conductivity steps up steeply near 265 K in BM and B10E02.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S2, Fig. 8
- **Would settle it:** Repeat cooling and warming through 230-300 K in vacuum.
- **Summary:** A 16 to 21 K window on a sharp step cannot identify a mechanism.

## Group E summary

- Verdicts: 0 Supported, 2 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
