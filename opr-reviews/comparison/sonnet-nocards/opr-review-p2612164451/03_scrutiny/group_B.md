# Phase 3: Group B: Electrical transport of the films

### B-01: Metallic temperature dependence

**Check.** Fig. 3 shows rho falling on cooling to a low-temperature plateau for the optimized films, and Fig. 3a shows the 3e-4 Torr film nearly flat below 100 K (RRR 31). As a statement about the measured sample (film plus substrate) it holds; what carries the current is dealt with in B-05.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-02: Orders of magnitude from pO2

**Claim (verbatim).** "reducing pO2 drives a massive five-order-of-magnitude reduction in overall resistivity, consistent with prior reports demonstrating that oxygen-rich growth leads to high-resistivity STA [29]." (Sec. III.B, p. 5; Fig. 3a)

**Internal evidence.** Fig. 3a: at 300 K the two curves differ by about 2.4 orders (about 7e-2 versus 3e-4 ohm cm); at 2 K by about 4.6 orders (3e-3 versus 7e-8). The text says five orders, the caption says four. The direction is clear. RRR 31 to 3897 is a factor of 126, as stated.

**Literature.** C-006 (abstract only) concerns SrTaO3/KTaO3 and reports thickness-dependent mobility up to 430 cm2/Vs; it does not state the oxygen-pressure result, so that part is unverified.

**Alternatives.** None needed.

**Standard practice.** One value of the factor, stated with the temperature at which it is taken.

**Strongest reading.** Lower pO2 lowers resistivity by 2-5 orders depending on temperature; the text, caption and figure disagree on the number.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3a; paper: Fig. 3 caption
- **Would settle it:** State the temperature at which the ratio is taken.

### B-03: Nominal 2 K resistivity of 1e-8 ohm cm

**Claim (verbatim).** "Under optimal growth conditions, our STA/STO thin films achieve nominal low-temperature (2 K) resistivities four orders of magnitude smaller, reaching approximately 10−8 Ω · cm, which matches the same order of magnitude previously reported for STA thin films [37]." (Sec. III.B, p. 5; Fig. 3a, 3c; Table S1)

**Internal evidence.** Fig. 3a gives about 7e-8 ohm cm at 2 K for the optimized film and Fig. 3c gives 3e-8 to 1e-7 ohm cm across the series; Table S1 gives rho0 = 3.5e-8 to 1.9e-7 ohm cm. All lie 3-10 times above 1e-8, and relative to 1e-4 ohm cm at room temperature the drop is 3-3.5 orders, not four. The word "nominal" is the authors' own.

**Literature.** C-001 (full text) reports about 8e-9 ohm cm "nominal" for STA/STO and states that identical STA on insulating GdScO3 shows about 1e-4 ohm cm independent of temperature, so "the single-slab-interpretation is not valid". The match with [37] is real; the earlier paper uses it to show the value is not a film property.

**Alternatives.** Substrate conduction (oxygen-reduced STO), interface 2DEG, contact or geometry error. Only the first two are treated.

**Standard practice.** Report sheet resistance and the control without the STO substrate contribution (P-6, P-29).

**Strongest reading.** The measured sample reaches about 3e-8 to 1e-7 ohm cm (nominal, thickness-normalized) at 2 K, similar to the nominal value in [37]; it is a parallel-conduction value, not an STA resistivity.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3a, 3c; paper: Table S1; C-001
- **Would settle it:** Bare STO substrate and STA on an insulating substrate (e.g. GdScO3) grown and measured the same way.

### B-04: RRR as a metric of crystalline defects

**Claim (verbatim).** "The residual resistivity ratio (RRR = ρ300 K /ρ2 K ), which serves as a metric for crystalline defect concentration, increases by two orders of magnitude—from 31 to 3897—as pO2 is lowered." (Sec. III.B, p. 5; Fig. 3a, 3d)

**Internal evidence.** The ratio is right (3897/31 = 126). RRR in Fig. 3d varies between 1.2e3 and 3.9e3 non-monotonically with thickness while XRD widths are constant (Fig. 1f), so RRR does not track the structural quality shown.

**Literature.** C-001: STA on STO has RRR near 1e4, whereas the same STA on insulating GdScO3 has an RRR similar to SrVO3 (of order 10), so RRR on STO reflects the substrate/interface conduction, not the film's defects.

**Alternatives.** Parallel conduction of oxygen-reduced STO and the interface (not excluded; see B-05).

**Standard practice.** RRR is a defect metric only for a single conducting slab (P-8).

**Strongest reading.** RRR of the whole sample rises from 31 to 3897 as pO2 falls; it is not a measure of the STA film's defect concentration.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3d; paper: Fig. 1f; C-001
- **Would settle it:** RRR of STA on a non-STO insulator grown under identical conditions.

### B-05: Transport cannot be bulk STA alone

**Check.** rho300K rises from 1.05e-4 (11.4 nm) to 3.7e-4 ohm cm (56.8 nm) while RRR stays in the thousands (Fig. 3d); C-001 independently shows the single-slab picture fails for STA on STO. The inference is sound, and it has consequences the paper does not follow through (B-04, B-07, E-03, E-05).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-06: Resistivity falls as thickness is reduced to 8.3 nm

**Claim (verbatim).** "the overall film resistivity decreases as the STA layer thickness is reduced from 56.8 nm down to 8.3 nm" (Sec. III.B, p. 5; Fig. 3d)

**Internal evidence.** In Fig. 3d rho300K is 3.7e-4 (56.8), 3.6e-4 (41.2), 2.05e-4 (32.5), 1.4e-4 (22.3), 1.05e-4 (11.4) and 2.65e-4 ohm cm (8.3 nm). The trend reverses at 8.3 nm, and RRR is non-monotonic as the text later says.

**Literature.** None needed.

**Alternatives.** None needed.

**Standard practice.** State the thickness range over which the trend holds.

**Strongest reading.** Resistivity decreases with thickness from 56.8 to 11.4 nm; the 8.3 nm film is higher.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3d
- **Would settle it:** None beyond rewording.

### B-07: Fermi-liquid T^2 dominates

**Claim (verbatim).** "Because the electron-phonon coefficient B is found to be orders of magnitude smaller than the electron-electron coefficient A, the resistivity follows a dominant T 2 dependence. This confirms that low-temperature transport is primarily governed by electron-electron interactions" (Sec. III.B, p. 6; Eq. 1; Table S1; Fig. S7)

**Internal evidence.** The text gives rho0 = 0.102 uohm cm, A = 5.54e-6 uohm cm K-2 and B = 5.54e-8 uohm cm K-3 (identical mantissas). Table S1 gives A = 0.71e-4 to 2.11e-4 and B = 0.11e-6 to 7.7e-6 per film; the mean A is 1.2e-4, twenty times the quoted value. At 20 K, A T^2 and B T^3 are 0.052 and 0.062 uohm cm for 32.5 nm, 0.028 and 0.032 for 11.4 nm, 0.040 and 0.042 for 22.3 nm: the T^3 term is as large as the T^2 term, not smaller. Table S1 also lists the same rho0 (8.98e-2) for 22.3 and 32.5 nm.

**Literature.** None opened for the cited SrNbO3 comparison [41]; record matches. C-001 shows the resistivity is dominated by substrate and interface channels, so the coefficients would not describe the film.

**Alternatives.** Parallel conduction in STO (high-mobility, its own T-dependence) and the fit's three free parameters trading off.

**Standard practice.** Fit window and uncertainties for A and B; compare B/A only in the same temperature units (P-3, P-22).

**Strongest reading.** rho(T) can be fitted below 250 K with rho0 + A T^2 + B T^3; Table S1 shows the T^3 term comparable to the T^2 term, so a dominant T^2 and a mechanism assignment are not shown.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** B-05
- **Basis:** paper: Table S1; paper: Sec. III.B, p. 6
- **Would settle it:** Low-temperature (below 15 K) T^2 fit with uncertainties on a sample whose conduction channel has been isolated.

## Group B summary

- Verdicts: 2 Supported, 4 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
