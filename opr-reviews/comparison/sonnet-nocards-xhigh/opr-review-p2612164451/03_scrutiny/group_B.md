# Phase 3: Scrutiny, group B: Resistivity and its interpretation

Re-read for this group: Sec. III.B (pp. 4-6), Fig. 3, Fig. S7, Table S1. Fig. 3 and Fig. S7 were viewed at high resolution and read quantitatively (values given in the blocks are read from the plots and are approximate).

### B-01: No low-temperature upturn in any film

**Claim (verbatim).** "Additionally, plotting the resistivity curves on a log-log scale [Figs. 3(a), (b), and (c)] confirms the complete absence of any low-temperature resistivity upturns across all the investigated STA thin films." (Sec. III.B, p. 6; Fig. 3(a)-(c))

**Internal evidence.** The text above it says resistivity 'decreases monotonically with decreasing temperature down to 2 K' for 'all synthesized' films. In Fig. 3(a) the film grown at pO2 = 3e-4 Torr has its lowest-temperature point (about 2 K, 3.3e-3 ohm cm) above its minimum at 4-6 K (about 2.6e-3 ohm cm), that is, a rise of about 25 % on cooling, and its curve flattens above 4 K. The optimized films in Fig. 3(b,c) do not upturn above 2 K. A log-log plot does not show an upturn better than a linear plot.

**Literature.** [30], studying STA on an insulating LSAT substrate, reports resistivity minima and weak localization in its films [C-002], so an upturn in a poorly conducting STA film is not unusual.

**Alternatives.** A single outlying point or a measurement artefact at 2 K; no repeat is shown. The optimized films are shunted by a low-resistivity channel, which would hide an upturn of the film itself.

**Standard practice.** A claim of 'complete absence' over 'all' films needs every curve plotted down to the lowest temperature, with the upturn criterion stated (P-17, P-22).

**Strongest reading.** The optimized films show metallic resistivity down to 2 K; one of the films in the paper does not (3e-4 Torr), so 'all' is not supported.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(a), pO2 = 3e-4 Torr curve
- **Would settle it:** Report rho(T) of every film down to 2 K on a linear scale, and repeat the 3e-4 Torr film.

### B-02: RRR rises from 31 to 3897 as pO2 falls

**Check.** Recomputed from the plotted points: 3e-4 Torr, 0.105 / 3.3e-3 = 32; 3e-5 Torr, 2.6e-4 / 6.7e-8 = 3.9e3; the ratio 3897 / 31 = 126, 2.1 decades. The 3e-5 Torr curve in Fig. 3(a) matches the 8.3 nm film of Fig. 3(d) (rho300 2.65e-4 ohm cm, RRR 3.9e3), not the 41.2 nm film of Fig. 1(a) (RRR about 1.8e3); which film is plotted is not stated. The same paragraph calls the resistivity drop 'five orders' while the caption of Fig. 3 says four; the plotted 2 K values differ by 4.7 decades and the 300 K values by 2.6.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-03: RRR taken as a measure of crystalline defect concentration

**Claim (verbatim).** "which serves as a metric for crystalline defect concentration" (Sec. III.B, p. 4 (definition of RRR))

**Internal evidence.** Fig. 3(d) shows RRR rising as the film is made thinner (from about 1.8e3 at 41.2 nm to 3.9e3 at 8.3 nm), the opposite of what a defect metric would do for a metal film, and the paper itself says in the next paragraphs that this trend 'strongly suggests' transport is not carried by the STA layer alone. The RRR is then a property of the whole film-plus-substrate system and not of the film's defect density. No film on an insulating substrate or bare annealed STO is measured as a control.

**Literature.** [37] (=[28]) states that RRR is customarily used as a defect metric, then shows that STA grown on insulating GdScO3 has an RRR similar to SrVO3, and concludes that 'the single-slab-interpretation is not valid' for the STA/STO system [C-001]. Doped and reduced STO has RRR above 3000 on its own and mobility up to 22 000 cm2/Vs [C-009].

**Alternatives.** Conduction in the oxygen-deficient STO surface layer or interface (the paper's own parallel-channel conclusion); the RRR then reflects the substrate channel.

**Standard practice.** RRR as a film-quality metric needs a film that is the sole conductor (insulating substrate), or a demonstration that the substrate and interface do not conduct (P-6, P-7).

**Strongest reading.** RRR is a number that grows with growth-pressure reduction; it is not shown to measure STA defect concentration in this system.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3(d); Sec. III.B p. 5 (parallel channels); C-001
- **Would settle it:** rho(T) of the same STA films on an insulating substrate (as in [28]) or after removal of the substrate channel.

### B-04: RRR comparable to high-quality STA films [37]

**Check.** [37] (=[28]) reports RRR 'on the order of 10,000' for STA/STO, so 3897 (or 1.8e3 for the 41.2 nm film) is within a factor of 3-5 and 'comparable' is fair as a number [C-001]. [28] does not call these films 'high quality'; it argues that the RRR cannot be read that way (see B-03), so the comparison supports only that the numbers are similar.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High

### B-05: Nominal 2 K resistivity of about 1e-8 ohm cm matches [37]

**Claim (verbatim).** "Under optimal growth conditions, our STA/STO thin films achieve nominal low-temperature (2 K) resistivities four orders of magnitude smaller, reaching approximately 10−8 Ω · cm, which matches the same order of magnitude previously reported for STA thin films [37]." (Sec. III.B, p. 5)

**Internal evidence.** The plotted 2 K resistivities of the optimized series are between 3.2e-8 (11.4 nm) and about 2e-7 ohm cm (41.2 nm); the film with RRR 3897 has 6.7e-8 ohm cm. 'Approximately 1e-8' is a factor of 3 to 20 below these, and Table S1 gives rho0 = 3.5e-8 to 1.9e-7 ohm cm. 'Four orders smaller' is 3.6 decades for the 8.3 nm film (2.65e-4 to 6.7e-8). The word 'nominal' is correct: resistivity is computed as sheet resistance times film thickness.

**Literature.** [28] reports a 'nominal' 2 K resistivity of about 8e-9 ohm cm for STA/STO and explains it is not a film property; the reviewed values are 4 to 25 times larger [C-001].

**Alternatives.** Conduction in the substrate or interface carrying the current, so rho = R_s t does not give the film's resistivity (B-07, D-07).

**Standard practice.** A resistivity of 1e-8 ohm cm is far below any metal's usual residual value for a thin film and needs a statement of how it should be read (P-14).

**Strongest reading.** The sheet resistance corresponds to nominal resistivities of 3e-8 to 2e-7 ohm cm, similar to [28]; as a film resistivity it is not meaningful.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(c), Table S1; C-001
- **Would settle it:** State the nominal nature in the abstract-level discussion and give the sheet resistance.

### B-06: Resistivity falls with thinning to 8.3 nm; RRR rises

**Check.** Fig. 3(d): rho300 falls from 3.7e-4 (56.8 nm) to 1.05e-4 ohm cm (11.4 nm) but is 2.65e-4 ohm cm at 8.3 nm, higher than the 11.4-32.5 nm films, so the decrease does not continue 'down to 8.3 nm'. RRR rises with thinning (1.8e3 to 3.9e3) with a minimum at 22.3 nm. One film per thickness; no repeats.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High

### B-07: Transport requires parallel channels (interfacial 2DEG and O-deficient STO)

**Claim (verbatim).** "This anomaly strongly suggests that electrical transport cannot be fully accounted for by intrinsic conduction through the bulk STA layer alone. Instead, parallel conduction channels—specifically the STO/STA interfacial 2DEG and an oxygen-deficient bulk STO substrate—must be taken into account." (Sec. III.B, p. 5)

**Internal evidence.** The thickness trends (rho300 non-monotonic, RRR rising with thinning) and, more strongly, the magnitude of the 2 K sheet conductance (35.6 S for 11.4 nm, from 3.2e-8 ohm cm and 11.4 nm) show that a substrate or interface channel carries current. The data do not tell which of the two channels the paper names carries it: with the fitted channels in Fig. 6 the 2DEG and substrate together carry about 0.03 S, about 900-1400 times less (D-07). The choice of an interface 2DEG over a thick reduced-STO layer rests on the cited model, not on a measurement.

**Literature.** [37] (=[28]) reaches the same conclusion, that 'one must consider the entire interfacial SrTaO3/SrTiO3 system' and gives a three-channel Hall picture, and warns the numbers are 'semi-qualitative' [C-001]. Reduced STO can reach 22 000 cm2/Vs and carrier density 1e15-1e20 cm-3 [C-009].

**Alternatives.** Conduction by a reduced STO surface layer from the growth at 750 C and 3e-5 Torr (the paper itself mentions an oxygen-deficient substrate); a thickness-independent sheet carrier density (Hall n t is about 2.3-2.7e15 cm-2 for 11.4 and 32.5 nm films, Fig. S9c) points to a channel unrelated to the film thickness.

**Standard practice.** Separating film, interface and substrate normally uses a film on an insulating substrate and a bare STO sample treated alike (P-6).

**Strongest reading.** The substrate/interface carries a large part of the current at low temperature, so STA-only transport does not account for the data; the paper does not distinguish a 2DEG from a reduced STO layer.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(d), Fig. S9(c); C-001; C-009
- **Would settle it:** Bare STO annealed under the same conditions; STA on an insulating substrate; thickness-dependent Hall data at 2 K.

### B-08: Fermi-liquid relation holds from 2 to 200 K

**Claim (verbatim).** "The metallic temperature dependence of resistivity from T = 2 K to 200 K across all investigated thicknesses … follows the Fermi-liquid relation [38–40]:" (Sec. III.B, p. 6; Eq. 1; Fig. S7)

**Internal evidence.** The fitted form rho0 + A T^2 + B T^3 has three free parameters and describes any smooth, monotonic rho(T) rising by 3.6 decades. The main text says the fit runs from 2 to 200 K and Fig. S7 says 2 to 250 K. No residuals or log-log slopes are shown, and the main text calls it 'the Fermi-liquid relation' although the T^3 term is attributed to phonons, and above about 18 K the T^3 term exceeds the T^2 term for three films (B-10). Fit parameters are not given with uncertainties.

**Literature.** [42] shows T^2 resistivity in SrTaO3 and related perovskites up to 150-180 K can come from electron-phonon scattering, so a T^2 fit does not by itself establish a Fermi liquid [C-007].

**Alternatives.** Electron-phonon scattering with a T^2 law at moderate T [C-007]; shunting channels with their own temperature dependence.

**Standard practice.** A Fermi-liquid claim normally needs a T^2 window at low T with a log-log slope of two and the coefficient compared with the Kadowaki-Woods ratio (P-22).

**Strongest reading.** A polynomial rho0 + A T^2 + B T^3 describes the data from 2 K up to the fit limit; Fermi-liquid behaviour is not established.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S7, Table S1; C-007
- **Would settle it:** Residual plots and a log-log slope analysis below 20 K, with uncertainties on A.

### B-09: Fermi-liquid parameters in the text versus Table S1

**Check.** Table S1 gives rho0 = 0.035-0.185, A = 0.7e-4 to 2.1e-4 and B = 0.11e-6 to 7.7e-6 (units as in the text). The text's A is 13-38 times below every Table S1 value and its B (5.54e-8) lies below all of them; the A and B mantissas are identical (5.54), and rho0 = 0.102 matches no row. With the text values A T^2 + B T^3 is only 0.7 uohm cm at 200 K (0.22 + 0.44), about 1 % of the roughly 40-120 uohm cm plotted at 200 K in Fig. 3(c), whereas Table S1 values reproduce the plotted magnitude at 300 K (for 11.4 nm 6 + 108 = 114 against 105 uohm cm), so the text values cannot be the fit results. Which film or average the text values refer to is not stated.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High

### B-10: B much smaller than A gives dominant T^2 dependence

**Check.** A (units uohm cm K^-2) and B (uohm cm K^-3) have different units, so their sizes cannot be compared; the ratio of the terms is (B/A) T. From Table S1, BT^3 = AT^2 at T = A/B = 17.7 K (11.4 nm), 19.1 K (22.3 nm) and 17.0 K (32.5 nm), so the T^3 term dominates above about 18 K in the three films used for MR, WAL and Hall; for 8.3, 44.6 and 56.8 nm A/B is about 800-1500 K, so T^2 dominates throughout. With the main-text values A/B = 100 K. 'Dominant T^2 dependence' holds below about 10 K in all films, not over the 2-200 K window the paper states.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High

### B-11: Low-temperature transport governed by electron-electron interactions

**Claim (verbatim).** "This confirms that low-temperature transport is primarily governed by electron-electron interactions" (Sec. III.B, p. 6)

**Internal evidence.** The only evidence is that a T^2 term fits; no Kadowaki-Woods check, no coefficient discussion beyond the mismatch noted at B-09, and no measurement that separates electron-electron from electron-phonon, impurity or substrate contributions (the residual rho0 of 0.04-0.2 uohm cm is the dominant term below 10 K). Part of the T^2 range is also shown to be dominated by T^3 (B-10).

**Literature.** [42] attributes T^2 resistivity in SrTaO3 and related perovskites to electron-phonon scattering, 'highly unlikely' to be electron-electron at the high temperatures where T^2 persists [C-007]; its scope is T above about 100 K, so it does not exclude electron-electron terms at a few kelvin.

**Alternatives.** Electron-phonon T^2 scattering (C-007); a Fermi-liquid term of the substrate channel; interface roughness.

**Standard practice.** Identifying an e-e mechanism needs a T^2 window at low T, the A value compared with theory, and ideally Kohler or MR scaling (P-7).

**Strongest reading.** A T^2 term fits the low-temperature resistivity; its origin is not identified.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. 1, Table S1; C-007
- **Would settle it:** A log-log slope analysis below 20 K and a Kadowaki-Woods check, with a bare-STO control.

### B-12: 'Mirroring' e-e behaviour in SrMoO3, SrVO3 and SrNbO3 [42]

**Claim (verbatim).** "mirroring the established behavior of strongly correlated systems such as SrMoO3 , SrVO3 , and SrNbO3 [42]." (Sec. III.B, p. 6)

**Internal evidence.** The paper offers no data of these other materials; it relies entirely on [42].

**Literature.** [42] is a DFT+DMFT study of exactly these oxides (plus SrWO3 and SrTaO3). Its abstract states that 'in SrMoO3, SrWO3, SrTaO3, SrNbO3, and SrVO3 electron-phonon scattering results in quadratic-scaling resistivity', and the text adds that electron-electron scattering 'is highly unlikely to determine transport in moderately correlated metals at such high T' [C-007]. The cited work reports the opposite of what it is cited for. Its scope is the T^2 range up to about 150-180 K (up to room temperature in SrVO3); it does not say that no electron-electron term exists at a few kelvin.

**Alternatives.** Not applicable (a citation check).

**Standard practice.** A citation should be applied to the regime it covers (P-29).

**Strongest reading.** [42] shows the T^2 resistivity of these perovskites is explained by electron-phonon scattering; it does not support electron-electron dominance.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-007
- **Would settle it:** Cite an experiment that separates the two mechanisms at low temperature.

### B-13: Transport correlates with XPS: optimized films maximize Ta4+

**Check.** XPS is shown only for three pressures at 750 C (Fig. 2d), none for the Td series, so 'maximize' means the largest of three pressures. Ta4+ changes by a factor of 1.9 (5.6 to 10.7 %) over the pressure range where rho(2 K) changes by 4.7 decades, so the correlation is qualitative; the large change in resistivity is not explained by Ta4+ content alone.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium

## Group B summary

- Verdicts: 1 Supported, 7 Partially Supported, 2 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-07 (parallel channels) is used by D-08; B-03 (RRR as a defect metric) feeds E-08 and F-01; B-11 and B-12 are linked
- Registry changes made in this phase: none (B-11 and B-12 were separated from one sentence in the registry so that the mechanism and the citation could be judged apart)
