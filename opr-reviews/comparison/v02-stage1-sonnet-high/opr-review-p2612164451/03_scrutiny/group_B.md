# Group B: Zero-field transport

### B-01: Metallic behaviour in all films

**Check.** Fig. 3(a)-(c) show resistivity falling on cooling in every film, which establishes metallic behaviour. "Monotonically down to 2 K" fails by a small margin for one film: the pO2 = 3e-4 Torr curve in Fig. 3(a) rises from about 2.7e-3 to about 3.3e-3 ohm cm between 4 K and 2 K (see B-08). The conclusion (metallic) does not depend on that.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** All films show a positive d(rho)/dT over most of the range; one film has a small upturn below 4 K.

### B-02: "Five-order-of-magnitude" resistivity reduction

**Check.** Fig. 3(a) has two pO2 values. Read off the log axis (factor 1.5): 300 K, about 9e-2 against 2.7e-4 ohm cm (ratio about 330, 2.5 orders); 2 K, about 3.3e-3 against 7e-8 ohm cm (ratio about 4.7e4, 4.7 orders). The text says five orders, the caption says four, and neither describes the 300 K gap. The film thicknesses of the two samples are not stated, and Fig. 3(d) shows that rho_300K varies by a factor of 3.5 with thickness alone.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: p. 5, Fig. 3(a) and caption
- **Would settle it:** The thickness of each sample and one consistent statement of the ratio at a stated temperature.
- **Summary:** The 2 K ratio is about 4.7 orders, the 300 K ratio about 2.5; text says five, caption four.

### B-03: RRR as a defect metric

**Check.** The values 31 and 3897 give a ratio of 126, so "two orders" holds, but the two samples may differ in thickness and Fig. 3(d) shows RRR varying between 1.45e3 and 3.9e3 across thicknesses at fixed growth conditions. As a defect metric, RRR assumes that rho_2K is the film's residual resistivity. The paper itself argues (p. 5) that parallel channels in the STO side carry current, and the study it builds on [28] (C-002) states that STA grown on an insulating substrate shows an RRR similar to SrVO3 (of order a few) and that "the single-slab-interpretation is not valid". RRR here therefore mixes film defect content with substrate and interface conduction.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 5, Fig. 3(a), (d); C-002
- **Would settle it:** RRR of STA films of equal thickness on an insulating substrate, grown at the same pO2.
- **Summary:** The RRR values are shown, but [28] and the paper's own parallel-channel argument undermine reading them as film defect density.

### B-04: Transport correlates with XPS; the optimal growth condition maximises Ta4+

**Check.** XPS was done at three pO2 at 750 C (Fig. 2); transport was measured at two pO2 and two Td (Fig. 3). The pO2 trend in Ta4+ and the pO2 trend in resistivity agree. The Td dependence was not measured by XPS, and the Td = 600 C film has an RRR (3440) close to the 750 C film (3897), so nothing shows that 750 C "maximises" Ta4+. The Ta4+ fraction is also still rising at the lowest pO2 tested, so 3e-5 Torr is the lowest value tried, not a maximum.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4-5, Figs. 2, 3
- **Would settle it:** XPS on the Td series and on films grown below 3e-5 Torr.
- **Summary:** The pO2 trend is shown; the Td and "maximum" parts are not.

### B-05: Low-temperature resistivity "approximately 10^-8 ohm cm", four orders smaller

**Check.** Fig. 3(c) and Table S1 give 2 K values of 3.5e-8 to 1.9e-7 ohm cm for the six films (rho0 = 3.53e-2 to 1.85e-1 microohm cm). Against 1.0-3.7e-4 ohm cm at room temperature, that is 3 to 3.6 orders smaller, not four, and 3.5 to 19 times higher than 1e-8. The 8e-9 ohm cm of [28] (C-002) is the closest to the quoted figure. The word "nominal" is appropriate: the value is a sheet resistance times thickness.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 3(c), (d), Table S1
- **Would settle it:** A table of rho_2K, rho_300K and RRR per film.
- **Summary:** Measured 2 K values are 3.5e-8 to 1.9e-7 ohm cm, three to 3.6 orders below room temperature.

### B-06: Thickness trend implies parallel conduction

**Check.** Fig. 3(d) shows rho_300K non-monotonic: 2.65e-4 (8.3 nm), 1.05e-4 (11.4), 1.4e-4 (22.3), 2.05e-4 (32.5), 3.6e-4 (41.2), 3.7e-4 ohm cm (56.8). The trend is unusual for a single metallic layer, so a thickness-dependent contribution of something else is plausible, and [28] (C-002) analyses such parallel conduction. But the paper's own text on p. 8-9 says conduction at high temperature is "overwhelmingly dominated by the intrinsic bulk STA layer", with the interface and substrate "negligible", and the anomaly is in the 300 K resistivity. Ordinary explanations are not excluded: thickness-dependent oxygen content (thicker films are reduced less in the same growth), or the degradation of thick STA films documented in [30] (C-001), where conductivity and mobility fall above 25-42 nm. No control on an insulating substrate is shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5, p. 8-9, Fig. 3(d); C-001; C-002
- **Would settle it:** The same thickness series on an insulating substrate (e.g. LSAT or GdScO3) grown at the same pO2.
- **Summary:** The thickness trend is unusual, but the paper's own high-temperature statement and untested alternatives leave the parallel-channel reading open.

### B-07: B much smaller than A, so T^2 dominates

**Check.** Table S1 (A in microohm cm K^-2, B in microohm cm K^-3): 8.3 nm 1.14e-4 and 0.11e-6; 11.4 nm 0.71e-4 and 4.01e-6; 22.3 nm 1.0e-4 and 5.23e-6; 32.5 nm 1.31e-4 and 7.7e-6; 44.6 nm 1.10e-4 and 0.14e-6; 56.8 nm 2.11e-4 and 0.14e-6. The terms are equal at T = A/B: about 17.7, 19 and 17 K for the 11.4, 22.3 and 32.5 nm films (T^3 dominates above that, by a factor of 5 at 100 K); about 790-1500 K for the other three. The coefficients have different units, so "orders of magnitude smaller" compares unlike quantities. The main-text values (rho0 0.102, A 5.54e-6, B 5.54e-8, with the same mantissa) are not in Table S1. At 2-10 K the T^2 term (at most 0.01 microohm cm at 10 K) is below rho0 (0.035-0.19), so A is weakly determined. T^2 is dominant for three of six films, and only below about 17-19 K for the other three.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 6, Table S1
- **Would settle it:** One table of fitted rho0, A and B with uncertainties, and the fit range per film.
- **Summary:** In Table S1 T^3 exceeds T^2 above about 17-19 K in three of six films, and the main-text coefficients are not in the table.

### B-08: No low-temperature upturns

**Check.** Fig. 3(a) shows a rise of about 20% below 4 K for the pO2 = 3e-4 Torr film. In Fig. 3(c) the 41.2 and 56.8 nm curves start at 4 K, so no 2 K point is shown for them. For the optimised films nothing visible rises below the minimum within the plotted range. "Complete absence ... across all" is an overstatement; it also differs from the weak-localisation upturns seen for STA on LSAT in [30] (C-001), which is of interest for the 2D/3D question in Group D.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Basis:** paper: p. 6, Fig. 3(a), (c)
- **Would settle it:** rho(T) down to the lowest temperature for every film, on linear axes below 20 K.
- **Summary:** One film (3e-4 Torr) shows a visible upturn below 4 K in Fig. 3(a).

## Group B summary

- Verdicts: 1 Supported, 7 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-06
- Registry changes made in this phase: none
