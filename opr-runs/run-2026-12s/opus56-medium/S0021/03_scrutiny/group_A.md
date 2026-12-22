# Group A: samples and methods

### A-01: film thicknesses

**Claim (verbatim).** "The results confirm that the sample thicknesses are 82 nm, 199 nm, 616 nm, and 813 nm, respectively." (Sec. 2, p. 4; Fig. 1)

**Internal evidence.** Four cross-sections are shown, one per film. Measured on the panels cropped and enlarged, the 100 nm bar gives for the SnS arrows: (a) 254/240 px = 106 nm against 81.96 nm printed (+29%); (b) 381/245 px = 156 nm against 199.2 nm (-22%); (c) 671/123 px = 546 nm against 615.9 nm (-11%); (d) 657/84 px = 782 nm against 812.8 nm (-4%). Reading uncertainty is about 3% in (a) and (b) and 5% in (c) and (d). The ratio of the SnS arrow to the Al arrow agrees with the printed ratio in (a), (b) and (c) to 1%, so the arrows and labels are consistent with each other and the bars are the odd element out.

**Literature.** No outside source needed.

**Alternatives.** The bars may have been redrawn for publication at the wrong length. Nothing in the paper says so.

**Standard practice.** P-3 and P-17: a thickness with its uncertainty, and a scale bar that agrees with it. Conductivity scales as 1/thickness, and the TDTR result depends on thickness too, so a 29% error at 82 nm would exceed the whole 2-16% ZT margin claimed for that film (E-01).

**Strongest reading.** Four films of clearly different thickness, nominally 82 to 813 nm, with values uncertain by up to about 30% until the bars are explained.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1, p. 4
- **Would settle it:** The original micrographs with the instrument scale bar, or thickness from a second method (profilometry, X-ray reflectivity).
- **Summary:** The order of thicknesses is clear, but the scale bars in Fig. 1 disagree with the printed values by -4% to +29%.

### A-02: elements present

**Check.** The Sn and S maps of the 199 nm film share a bright band of roughly 170 nm on the 500 nm bar. Only elements are claimed, not stoichiometry or phase; the consequences of having neither are taken up in A-05 and Topic 1.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The maps show Sn and S in one band of about the right thickness; no ratio, phase or dopant information is given.

### A-03: sputtered films

**Check.** Fig. 1 shows columnar films consistent with sputtering. The Methods section gives no deposition conditions and never names the substrate, which matters for A-05.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A routine statement of method; no target, substrate, temperature, pressure or anneal is given.

### A-04: temperature range measured

**Check.** Counted in Figs. 3, 4, 5, 7 and 8: four films, seven temperatures each. The text sometimes calls the 813 nm film "800 nm".

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** All four films have seven temperatures from 300 to 600 K in Figs. 3, 4, 5, 7 and 8.

### A-05: electrical measurement of the films

**Claim (verbatim).** "ZEM-3 is used to comprehensively measure the Seebeck coefficient and electrical conductivity of the films" (Sec. 1, p. 4)

**Internal evidence.** Sec. 2 describes how a ZEM-3 works on a bar-shaped sample. It does not say how a film was mounted, what the substrate is, or whether its contribution was measured. At 300 K Fig. 4 gives 31-35 x 10^3 S/m (310-350 S/cm) for all four films, and no dopant is mentioned.

**Literature.** Sputtered undoped SnS is reported at 4.2 x 10^-3 to 6.9 x 10^-2 S/cm, and an undoped single crystal at 0.18 S/cm, with 10^15 to 10^16 carriers per cm^3 usual for undoped films [C-003]. The present films are about 2000 times more conductive than that crystal. A substrate can cause a large deviation between measured and film properties [C-007].

**Alternatives.** (1) Unstated or unintended doping, or a Sn-rich or second phase: not tested. (2) Conduction in the substrate: a shunt of fixed sheet conductance would make apparent conductivity rise as 1/thickness, and Fig. 4 shows nearly the same value from 82 to 813 nm, which argues against a large shunt. (3) A real, highly doped SnS film: possible, but then doping, not size, sets the properties.

**Standard practice.** P-24 and P-27 need the substrate, a blank, and a carrier density. For values this far from the literature these are required, not optional.

**Strongest reading.** A ZEM-3 measurement returned positive Seebeck coefficients and conductivities near 3 x 10^4 S/m that scale properly with thickness; what material state they represent is not established.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 2, pp. 4-5; paper: Fig. 4, p. 9; C-003; C-007
- **Would settle it:** Hall measurement of each film, the substrate and dopant named, and a bare-substrate run in the same instrument.
- **Summary:** The instrument is suitable, but substrate and dopant are not stated and the conductivity is thousands of times that reported for undoped sputtered SnS.

### A-06: quality of the TDTR fits

**Check.** In Fig. 6 the curves pass through the data. Panels (a) and (b) scatter by up to about 0.05 below 200 ps and their points are quantized in steps of 0.01. Only 300, 400, 500 and 600 K are shown; 350, 450 and 550 K are not.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The fitted curves follow the data in all four panels, with more scatter at short delay for the two thinnest films.

### A-07: reliability of the conductivity values

**Claim (verbatim).** "confirming the reliability of the adopted heat transport model and the extracted thermal conductivity values" (Sec. 3, p. 10)

**Internal evidence.** The paper names Eq. (3) for error propagation but lists no input value, sensitivity, modulation frequency or spot size. In Fig. 6(a) the 300 K and 400 K data and fits for the 82 nm film coincide within about 0.01, while Fig. 7 reports 2.1 and 1.5 W/(m K), a 29% drop. Fig. 6(c) is similar for 616 nm (2.8 and 2.2). So the reported change must come from changes in other inputs, which are not shown. The fit behind the highest ZT (550 K) is not shown.

**Literature.** For a well-conducting film on a poorly conducting substrate, a single-frequency TDTR result has high uncertainty from low sensitivity to the film and high sensitivity to the Al thickness [C-013]. SnS conducts poorly, which is the easier case, so this shows only that sensitivity depends on the sample and has to be reported.

**Alternatives.** Temperature-dependent heat capacities and interface conductance can legitimately produce different conductivities from equal ratio curves. That is possible here, but the paper does not show it. In its favour, Eq. (3) says input errors are carried into the error bars, the values fall roughly as 1/T, and the thick films match the crystal; these make the values plausible without showing what the fit fixes.

**Standard practice.** P-25: sensitivity analysis and a reference sample are usual. For 82 nm the heat penetrates into the substrate: with 2.1 W/(m K), 1.5 MJ/(m^3 K) and 10 MHz (assumed values), depth = sqrt(k/(pi f C)) = 211 nm.

**Strongest reading.** The heat model can describe the signals; the conductivities, with error bars of roughly 8-11%, are plausible in size but their reliability is asserted.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 6(a) and Fig. 7, pp. 11-12; C-013
- **Would settle it:** The sensitivity curves and the full list of model inputs (Al thickness, heat capacities, spot size, modulation frequency, interface conductance) at each temperature.
- **Summary:** A good fit does not show that conductivity is the parameter fixed; model inputs and sensitivities are not given, and two curves that coincide yield values 29% apart.

## Group A summary

- Verdicts: 4 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01, A-02, A-05, A-07
- Registry changes made in this phase: none
