# Group B: Resistivity, thickness dependence and parallel conduction

### B-01: "Five-order-of-magnitude reduction"

**Check.** Read from Fig. 3(a): at 2 K the pO2 = 3e-4 Torr film has ~3e-3 ohm cm and the 3e-5 Torr film ~7e-8 ohm cm (ratio ~4e4, 4.6 orders); at 300 K ~0.1 against ~2.7e-4 ohm cm (ratio ~370, 2.6 orders). The caption says four orders and the text five. The film thicknesses are not given. Neither wording matches both temperatures.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 3(a); caption of Fig. 3
- **Summary:** The drop is ~4.6 orders at 2 K and ~2.6 at 300 K, not five, and the caption says four.

### B-02: RRR from 31 to 3897

**Check.** Fig. 3(a): 0.1/3e-3 = 33 and 2.7e-4/7e-8 = 3.9e3, matching the printed 31 and 3897; the ratio 125 is "two orders".

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The two RRR values are consistent with the plotted curves.

### B-03: RRR as a metric of crystalline defects

**Claim (verbatim).** "The residual resistivity ratio (RRR = ρ300 K /ρ2 K ), which serves as a metric for crystalline defect concentration" (p. 4)

**Internal evidence.** Asserted. The paper later argues that the measured resistivity is a parallel combination of the film, the interface and the substrate (p. 5), which cannot then measure the film's defects.

**Literature.** [28] (C-003, full text) reports RRR ~1e4 for STA on STO and a value similar to SrVO3 for the same film on insulating GdScO3 and concludes "the single-slab-interpretation is not valid".

**Alternatives.** RRR here is set by the substrate and interface channels.

**Standard practice.** An insulating-substrate control (P-32); not done.

**Strongest reading.** RRR is a description of the composite sample's resistance ratio; it is not a defect metric of the film.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-003; paper: p. 5
- **Would settle it:** the same film on an insulating substrate.
- **Summary:** The cited source shows RRR of STA/STO reflects parallel channels, not film defects.

### B-04: Transport correlates with XPS Ta4+

**Claim (verbatim).** "This metallic transport behavior correlates directly with our XPS results, confirming that films deposited at pO2 = 3 × 10−5 torr and Td = 750 ◦C maximize the concentration of the metallic Ta4+ state." (p. 4)

**Internal evidence.** Ta4+ rises from 7.9% to 10.7% (x1.35, Fig. 2d) between 3e-4 and 3e-5 Torr, while rho(2 K) falls by ~4e4 and RRR rises from 31 to ~3900 (Fig. 3a). The Td series has no XPS. XPS is surface-sensitive on air-exposed films. A change of 1.35 in the valence fraction does not account for a factor of 4e4 through carrier density alone; the Hall n was not measured for the 3e-4 film.

**Literature.** [28] (C-003): low-temperature conduction of STA/STO is carried by interface and substrate channels; the same film on an insulating substrate is poorly conducting.

**Alternatives.** Oxygen vacancies in the STO substrate (also set by pO2) supply the highly conducting parallel channel.

**Standard practice.** A control (bare STO through the growth atmosphere; film on an insulating substrate) and a quantitative link (P-7, P-34).

**Strongest reading.** Both the surface Ta4+ fraction and the conductance rise as pO2 falls; a direct link is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(d), Fig. 3(a), (b); C-003
- **Would settle it:** Hall n and rho of films at several pO2 on STO and on an insulating substrate.
- **Summary:** Ta4+ and conductance both rise at low pO2 but in very different proportions; "correlates directly" is not shown.

### B-05: Low-temperature resistivity of ~1e-8 ohm cm

**Check.** Fig. 3(c) at 2 K: 3.3e-8 (11.4 nm) to 1.9e-7 (41.2 nm) ohm cm (+/- 20%); the 8.3 nm film (RRR 3897) 7e-8. Not ~1e-8; the ratio to 300 K is 3.6 orders (8.3 nm). [28] (C-003) reports ~8e-9, so the present values are 4-20 times higher, "the same order" only loosely.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3(c); C-003
- **Summary:** The plotted 2 K values are 3e-8 to 2e-7 ohm cm, not about 1e-8.

### B-06: Resistivity versus thickness

**Check.** Fig. 3(d), read: rho(300 K) = 3.7, 3.6, 2.05, 1.4, 1.05, 2.64 (x1e-4 ohm cm) for 56.8, 41.2, 32.5, 22.3, 11.4, 8.3 nm. Falls with thinning to 11.4 nm and rises at 8.3 nm; RRR is non-monotonic as stated (3.9, 3.2, 1.6, 2.3, 1.8, 2.5 x1e3 for 8.3 to 56.8 nm). The statement "down to 8.3 nm" is not what the figure shows.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3(d)
- **Summary:** Resistivity falls on thinning down to 11.4 nm, not to 8.3 nm.

### B-07: Parallel channels required by the thickness trend

**Claim (verbatim).** "This anomaly strongly suggests that electrical transport cannot be fully accounted for by intrinsic conduction through the bulk STA layer alone. Instead, parallel conduction channels—specifically the STO/STA interfacial 2DEG and an oxygen-deficient bulk STO substrate—must be taken into account." (p. 5)

**Internal evidence.** The trend (B-06) is the only evidence offered here. The low-temperature Hall non-linearity (Fig. 6a) and the Hall n of 2.4e21 (11.4 nm) against 0.8e21 cm^-3 (32.5 nm) (Fig. S9c) also say the "bulk" quantities are not thickness independent.

**Literature.** [28] (C-003) shows parallel substrate and interface conduction for STA/STO by an insulating-substrate control. [30] (C-001) finds the same non-monotonic rho(300 K) versus thickness (minimum near 25 nm) on insulating LSAT, attributing it to instability of thick STA; so the trend itself does not require parallel channels.

**Alternatives.** Thickness-dependent film quality (as in [30]); disorder near the interface.

**Standard practice.** A control on an insulating substrate (P-6, P-32).

**Strongest reading.** Parallel conduction is likely for STA/STO (from [28] and the Hall non-linearity); the thickness trend alone does not establish it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-003; C-001; paper: Fig. 3(d)
- **Would settle it:** the same series grown on an insulating substrate.
- **Summary:** Parallel conduction is supported by other evidence, but the thickness trend is also seen on an insulating substrate.

### B-08: Fermi-liquid fit

**Claim (verbatim).** "The metallic temperature dependence of resistivity from T = 2 K to 200 K across all investigated thicknesses follows the Fermi-liquid relation [38–40]" (p. 5)

**Internal evidence.** Fig. S7 shows fits of rho0 + A T^2 + B T^3 over 2-250 K (the text says 2-200 K) with both coefficients free; Table S1 lists them. A two-term polynomial with a free T^3 term will follow a smooth metallic curve over a decade; "follows the Fermi-liquid relation" means only that the fit is good. In Table S1, B T^3 exceeds A T^2 above ~18 K for the 11.4, 22.3, 32.5 nm films (A/B = 17-19 K), so T^2 dominates only below that.

**Literature.** Not needed beyond [38]-[40] (background).

**Alternatives.** The measured resistivity includes parallel channels (B-07), which need not follow a single-band form.

**Standard practice.** T^2 shown over a restricted low-T window with the physical phonon term (P-33).

**Strongest reading.** Below ~20 K the resistivity is fitted by rho0 + A T^2; the extended form describes the curve.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S7, Table S1
- **Summary:** The fit describes the curves; the T^2 regime is narrower than stated and the range differs between text and supplement.

### B-09: Quoted coefficients "consistent with" SrNbO3

**Claim (verbatim).** "The extracted values for residual resistivity ρ0 (0.102 µΩ · cm) and the coefficients A (5.54 × 10−6 µΩ · cm · K−2 ) and B (5.54×10−8 µΩ · cm · K−3 ) are consistent with prior findings for related correlated oxides such as SrNbO3 [41]." (p. 6)

**Check.** Table S1 gives rho0 = 0.035-0.185 uohm cm (mean 0.101), A = 0.7e-4 to 2.1e-4 uohm cm K^-2 and B = 0.11e-6 to 7.7e-6 uohm cm K^-3. The text's A is 12-38 times below the table and its B is 2-140 times below; A and B share the mantissa 5.54. The film and temperature range are not stated. The text values and the table values cannot both be right. The comparison with [41] was not opened (background).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 6 against Table S1 (p. 22)
- **Would settle it:** the correct values with the film and fit range.
- **Summary:** The coefficients quoted in the text disagree with Table S1 by one to two orders.

### B-10: Electron-electron scattering dominates

**Claim (verbatim).** "Because the electron-phonon coefficient B is found to be orders of magnitude smaller than the electron-electron coefficient A, the resistivity follows a dominant T 2 dependence. This confirms that low-temperature transport is primarily governed by electron-electron interactions" (p. 6)

**Check.** A (uohm cm K^-2) and B (uohm cm K^-3) have different units and cannot be compared as orders of magnitude; what matters is A T^2 against B T^3. From Table S1, at 50 K A T^2 = 0.18-0.33 and B T^3 = 0.50-0.96 uohm cm for three films, so the T^3 term is larger there. A T^2 term in the sample's resistivity does not isolate the film's scattering when parallel channels carry the current (B-07, C-003). A T^2 dependence alone does not prove electron-electron scattering.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table S1; C-003
- **Would settle it:** the same series on an insulating substrate and a Kadowaki-Woods-type check.
- **Summary:** The coefficient comparison is not meaningful and the T^3 term dominates above ~18 K in three films.

### B-11: No low-temperature upturn

**Claim (verbatim).** "plotting the resistivity curves on a log-log scale [Figs. 3(a), (b), and (c)] confirms the complete absence of any low-temperature resistivity upturns across all the investigated STA thin films." (p. 6)

**Check.** Fig. 3(a), pO2 = 3e-4 Torr: rho is ~2.7e-3 ohm cm at 4-6 K and ~3.3e-3 at 2 K, a rise of ~20%. Fig. 3(c) shows no clear upturn for the optimized series (differences between 2 and 4 K are within ~20% and of mixed sign). The upturn film in Fig. 3(a) is not the optimized one.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3(a)
- **Summary:** The pO2 = 3e-4 Torr film in Fig. 3(a) shows a rise of ~20% below ~5 K.

### B-12: Ohmic contacts

**Check.** Asserted without I-V curves or contact resistance. Al wires bonded ultrasonically onto the film can penetrate to the substrate or interface, which would feed current into the substrate channel (not tested). [30] states that "Ohmic contacts were confirmed down to the lowest temperature".

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Would settle it:** I-V curves at 2 K and a bonding-depth check.
- **Summary:** Ohmic behaviour is asserted, not shown.

## Group B summary

- Verdicts: 1 Supported, 6 Partially Supported, 3 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-07, B-03
- Registry changes made in this phase: none
