# Group B: Resistivity and thickness dependence

### B-01: Resistivity drop with lower pO2

**Claim (verbatim).** "reducing pO2 drives a massive five-order-of-magnitude reduction in overall resistivity" (Sec. III.B, p. 4; Fig. 3a)

**Internal evidence.** Fig. 3a (Td = 750 C) shows rho(2 K) about 3e-3 Ohm cm for pO2 = 3e-4 torr and about 6e-8 Ohm cm for 3e-5 torr, a ratio of about 5e4 (4.7 decades); at 300 K the curves differ by about 2.6 decades. The text says five orders, the Fig. 3 caption says four orders ('massive four-order-of-magnitude reduction'). Only two pressures are shown.

**Literature.** [29] is cited for oxygen-rich growth giving high-resistivity STA; its abstract (C-006) does not contain that statement, and the full text was not reached.

**Alternatives.** A change in substrate conduction with pO2 (STO reduces more at lower pressure) also lowers the low-temperature resistivity.

**Standard practice.** Two pressures show a trend; a series would show how it varies (P-20, P-22).

**Strongest reading.** The resistivity falls by roughly 4.7 orders of magnitude at 2 K between the two pressures shown; neither 'five' nor 'four' is exact and text and caption disagree.

- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 3a and caption

### B-02: RRR from 31 to 3897

**Check.** Fig. 3a labels RRR = 31 for pO2 = 3e-4 torr and RRR = 3897 for 3e-5 torr; 3897/31 = 126, two orders of magnitude, as stated. RRR of the 11.4 nm film from Fig. 3d (about 2.9e3) with rho(300 K) of 1.0e-4 gives rho(2 K) = 3.4e-8 Ohm cm, matching Table S1 (3.53e-8). The values are consistent.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-03: RRR as a defect metric

**Claim (verbatim).** "The residual resistivity ratio (RRR = ρ300 K /ρ2 K ), which serves as a metric for crystalline defect concentration" (Sec. III.B, p. 4)

**Internal evidence.** Asserted. In the paper's own account the film does not carry all of the current at low temperature: Sec. III.B states that parallel channels in the substrate and at the interface must be taken into account, and the Hall fit (Fig. 6) has three channels. RRR of the film plus substrate then reflects the substrate and interface at 2 K as much as film defects.

**Literature.** [28]/[37] (C-001, full text) report that STA grown on insulating GdScO3 is nearly temperature-independent at about 1e-4 Ohm cm while STA on STO has RRR near 10,000, and conclude the high RRR arises from the STO side parallel channels, not film quality.

**Alternatives.** Parallel conduction in the oxygen-reduced STO substrate (C-001). The paper does not test it with an insulating-substrate or bare-substrate control.

**Standard practice.** A defect-concentration metric requires a single conduction path; here it needs the substrate contribution excluded (P-6, P-36).

**Strongest reading.** RRR is a sensitive indicator of low-temperature conduction, but not shown to be a measure of defect concentration in the film.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-05
- **Basis:** paper: Sec. III.B (parallel channels), Fig. 6; C-001
- **Would settle it:** Same growth on an insulating substrate, and a bare STO substrate taken through the growth cycle.

### B-04: Nominal 2 K resistivity near 1e-8 Ohm cm

**Claim (verbatim).** "Under optimal growth conditions, our STA/STO thin films achieve nominal low-temperature (2 K) resistivities four orders of magnitude smaller, reaching approximately 10−8 Ω · cm, which matches the same order of magnitude previously reported for STA thin films [37]." (Sec. III.B, p. 5; Fig. 3a, 3c, Table S1)

**Internal evidence.** Fig. 3a shows rho(2 K) about 6e-8 Ohm cm for the optimal film; Table S1 gives rho0 = 3.5e-8 to 1.85e-7 Ohm cm for the six films; rho(300 K) is 1.0-3.7e-4 (Fig. 3d), so 'four orders smaller' holds for the best films. The resistivity is rho = R_sheet x film thickness, i.e. nominal, since conduction below about 50 K includes the substrate and interface (B-05).

**Literature.** [28]/[37] (C-001) call the same effect a 'nominal' low-temperature resistivity of order 1e-8 to 1e-9 Ohm cm and explain it as the sum of parallel channels in STO. The quantity matches the earlier report.

**Alternatives.** The nominal resistivity is a thickness-normalised sheet resistance of a film-plus-substrate system, not a property of the STA film alone.

**Standard practice.** A four-terminal sheet resistance with geometry and thickness uncertainty carried through (P-25).

**Strongest reading.** The nominal film-normalised 2 K resistivity is about 1e-8 to 1e-7 Ohm cm, matching [28]; it is not the intrinsic resistivity of STA.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a, Table S1; C-001

### B-05: Thickness trend needs parallel channels

**Claim (verbatim).** "This anomaly strongly suggests that electrical transport cannot be fully accounted for by intrinsic conduction through the bulk STA layer alone. Instead, parallel conduction channels—specifically the STO/STA interfacial 2DEG and an oxygen-deficient bulk STO substrate—must be taken into account." (Sec. III.B, p. 5; Fig. 3d)

**Internal evidence.** Fig. 3d shows rho(300 K) of 1.0-3.7e-4 Ohm cm rising with thickness (11.4 nm: 1.0e-4; 56.8 nm: 3.7e-4) and a non-monotonic RRR. The paper reads this as parallel conduction in the 2DEG and the substrate. Tension: Sec. III.B later states the Hall data at 100-300 K show conduction 'overwhelmingly dominated by the intrinsic bulk STA layer' with parallel channels negligible (E-03); the resistivity trend that is called anomalous is at 300 K. Fig. 3c shows the low-temperature curves for the thinner films lying lower than the thicker ones.

**Literature.** [28]/[37] (C-001) show STA on STO has conductance from film, interface and the oxygen-reduced STO, and that thicker films give more reduced STO from longer time at temperature. That supports parallel conduction in STO; the separate assignment to a 'hole-like 2DEG' is the authors' fit choice.

**Alternatives.** (i) Thickness-dependent oxygen content or Ta4+ fraction in the film (growth time at 750 C in 3e-5 torr changes with thickness); (ii) oxygen vacancy diffusion from the substrate into the film; (iii) different amount of reduced STO for each film. The paper shows XPS for one thickness only and no bare-substrate control.

**Standard practice.** A thickness series needs the composition per film (P-33) and a substrate control (P-36).

**Strongest reading.** Parallel conduction in the oxygen-reduced STO substrate at low temperature is supported by [28] and the trend; assigning it to a separate interfacial 2DEG, and explaining the 300 K trend this way, are not shown.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c-d, Sec. III.B (E-03 tension); C-001
- **Would settle it:** Bare STO control and XPS per thickness.

### B-06: Fermi-liquid fit values

**Claim (verbatim).** "The extracted values for residual resistivity ρ0 (0.102 µΩ · cm) and the coefficients A (5.54 × 10−6 µΩ · cm · K−2 ) and B (5.54×10−8 µΩ · cm · K−3 ) are consistent with prior findings for related correlated oxides such as SrNbO3 [41]." (Sec. III.B, p. 6; Table S1)

**Internal evidence.** The main text gives rho0 = 0.102 µOhm cm, A = 5.54e-6 and B = 5.54e-8, said to be 'the extracted values' for the fits in Sec. S5. Table S1 gives rho0 = 0.035-0.185 µOhm cm, A = 0.71-2.11e-4 µOhm cm K^-2 and B = 0.11-7.7e-6 µOhm cm K^-3. The main-text A is 13-38 times smaller than any entry in Table S1; the main-text B is 2 to 140 times smaller; rho0 = 0.102 is not in Table S1. A and B in the main text have identical mantissa (5.54), which looks like a transcription error.

**Literature.** [41] (C-008, abstract) reports a T-squared law below 180 K in SrNbO3 films; the abstract gives no A coefficient, so 'consistent with prior findings' cannot be checked.

**Alternatives.** The main text may give the values for a different fit or a different sample; none is identified.

**Standard practice.** Not applicable (internal consistency, P-20, P-21).

**Strongest reading.** The fit exists and Table S1 lists its parameters; the numbers quoted in the main text are not those of the table.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III.B p. 6 versus Table S1
- **Would settle it:** State which values are correct.

### B-07: T-squared resistivity from e-e scattering

**Claim (verbatim).** "This confirms that low-temperature transport is primarily governed by electron-electron interactions, mirroring the established behavior of strongly correlated systems such as SrMoO3 , SrVO3 , and SrNbO3 [42]." (Sec. III.B, p. 6)

**Internal evidence.** Eq. 1 fits rho = rho0 + A T^2 + B T^3 over 2-200 K (Sec. III.B) or 2-250 K (Fig. S7); Table S1 lists A and B. The paper reasons that B 'orders of magnitude smaller' than A means e-e scattering dominates, but A and B have different units (K^-2, K^-3), so their sizes cannot be compared that way; over 200 K the T^3 term is not small (Table S1 B up to 7.7e-6). A T^2 term is not specific to e-e scattering, and the fit is applied to a nominal resistivity of a system with parallel channels.

**Literature.** [42] (C-007, abstract) shows in SrMoO3, SrWO3, SrTaO3, SrNbO3 and SrVO3 that T^2 resistivity up to high temperatures arises from electron-phonon scattering. The paper cites [42] for the reverse, e-e scattering.

**Alternatives.** Electron-phonon scattering (C-007); parallel conduction in STO (whose resistivity is also quadratic in T at low T).

**Standard practice.** A claim of e-e dominance needs the T-square range limited to T << Debye temperature or an independent test (P-47, P-52).

**Strongest reading.** rho(T) fits a T^2 + T^3 form; the e-e assignment is not established and [42] argues against it.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** B-06
- **Basis:** C-007; paper: Sec. III.B p. 6, Table S1
- **Would settle it:** Resistivity T-dependence against a phonon model, or a field-dependent Kohler test.

### B-08: No low-temperature upturn

**Check.** Fig. 3a-c plot rho against T on log-log axes down to 2 K, and the curves flatten at low T with no rise. The claim is a direct reading of the figure.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-09: Room-temperature resistivity compared with Pt

**Claim (verbatim).** "Room-temperature resistivities ranged between 100 and 400 µΩ · cm, comparable to conventional spin Hall metals like Pt" (Sec. III.B, p. 5; Fig. 3d)

**Internal evidence.** Fig. 3d gives rho(300 K) of 1.0-3.7e-4 Ohm cm, i.e. 100-370 µOhm cm, matching 'between 100 and 400'. The statement 'comparable to ... Pt' is not shown: bulk Pt at 300 K is about 10 µOhm cm (textbook value; not a source opened in this run), a factor 10-40 lower.

**Literature.** [18, 20] not opened.

**Alternatives.** Not applicable.

**Standard practice.** Not needed.

**Strongest reading.** The range is right; 'comparable to Pt' is loose.

- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** Low
- **Basis:** paper: Fig. 3d

## Group B summary

- Verdicts: 2 Supported, 4 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-05, B-06
- Registry changes made in this phase: none
