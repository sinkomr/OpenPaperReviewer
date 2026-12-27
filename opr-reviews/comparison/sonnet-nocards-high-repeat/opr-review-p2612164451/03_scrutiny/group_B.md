# Group B: Resistivity and parallel conduction

Resistivity, thickness dependence and the case for parallel conduction through the STO side. Outside controls [C-002], [C-001] matter most here.

### B-01: Resistivity falls monotonically on cooling: metallic

**Check.** All curves in Fig. 3 decrease on cooling over most of the range and flatten at the lowest temperatures (residual resistivity). One film, pO2 = 3e-4 Torr (Fig. 3a), shows a small rise below about 4 K; this is dealt with in B-02, and does not alter the metallic character.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a-c

### B-02: No low-temperature resistivity upturn in any film

**Claim (verbatim).** "plotting the resistivity curves on a log-log scale [Figs. 3(a), (b), and (c)] confirms the complete absence of any low-temperature resistivity upturns across all the investigated STA thin films." (Sec. III.B, p. 6; Fig. 3a-c)

**Internal evidence.** In Fig. 3a the pO2 = 3e-4 Torr film has rho of about 3.3e-3 Ohm cm at 2 K and about 2.6e-3 at 4 K, a rise of about 25% on cooling; Fig. 3b (Td = 600 C) shows a flat or slightly rising point near 2-4 K. In Fig. 3c several thicker films flatten near 2-5 K with at most a small rise. The "complete absence of any upturns" is not what the figure shows for the pO2 = 3e-4 Torr film.

**Literature.** No literature bears on this claim beyond what is cited; no source was needed.

**Alternatives.** A rise near 2 K in a more resistive film is the usual signature of weak localization or Kondo-like scattering, which is relevant to the WAL analysis.

**Standard practice.** A statement of this strength needs resistivity plotted on a linear temperature axis at low T for every film.

**Strongest reading.** The optimal-growth films show no clear upturn on a log-log plot; one film grown at higher pO2 does.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a
- **Would settle it:** Low-temperature rho(T) on a linear scale for each film.

### B-03: Five-order-of-magnitude resistivity reduction with pO2

**Check.** From Fig. 3a, rho(2 K) goes from about 3.3e-3 to about 6.5e-8 Ohm cm, a factor of about 5e4, i.e. 4.7 orders; rho(300 K) goes from about 7e-2 to about 2.5e-4, 2.4 orders. The Fig. 3 caption says "four-order-of-magnitude". The text, caption and figure give three different values; the 2 K reduction is closest to "five" in rounding, the room-temperature reduction is not.

- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 3a and its caption

### B-04: 2 K resistivity about 1e-8 Ohm cm, four orders below room temperature

**Check.** Table S1 gives rho0 = 3.5e-8 to 1.9e-7 Ohm cm for the six films (0.035-0.19 uOhm cm); Fig. 3c shows low-T points at about 3e-8 to 2e-7. Room-temperature values are 1.05-3.7e-4 Ohm cm (Fig. 3d), so the ratio is at most 3.6 orders (RRR up to 3897 for the 8.3 nm film; 1e4 is never reached). "Approximately 1e-8" holds only for the lowest value; four orders is rounded up even for the best film. The paper calls the value "nominal", which is the right word: it is rho = R_sheet x thickness for a system with parallel channels, as [28] states in the same words [C-002].

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table S1, Fig. 3c, 3d; C-002

### B-05: Resistivity decreases with decreasing thickness; RRR rises

**Claim (verbatim).** "the overall film resistivity decreases as the STA layer thickness is reduced from 56.8 nm down to 8.3 nm, while the RRR demonstrates a non-monotonic upward trend with decreasing thickness." (Sec. III.B, p. 5; Fig. 3d)

**Internal evidence.** Fig. 3d: rho(300 K) is 3.7, 3.6, 2.05, 1.4, 1.05 and 2.65 (x1e-4 Ohm cm) for 56.8, 41.2, 32.5, 22.3, 11.4 and 8.3 nm. It falls with decreasing thickness down to 11.4 nm but rises again at 8.3 nm. RRR is about 2.45, 1.8, 2.3, 1.65, 3.25 and 3.9 (x1e3), a non-monotonic rise toward thin films. One film per thickness is shown.

**Literature.** Ref. [30], on an insulating substrate, finds the opposite for thick films (resistivity rising above 25 nm) and a metal-insulator transition below 8.6 nm [C-001], so the behaviour here is specific to the STO substrate, as the paper suggests.

**Alternatives.** Sample-to-sample variation (one film per thickness) can produce non-monotonic trends of this size.

**Standard practice.** Routine; the checklist items listed in the registry apply (P-18, P-20).

**Strongest reading.** Resistivity and RRR vary with thickness in the way described, with an exception at 8.3 nm for resistivity, from single films.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3d
- **Would settle it:** Repeat films at each thickness to show the spread.

### B-06: Parallel interfacial and substrate channels carry low-temperature transport

**Claim (verbatim).** "parallel conduction channels—specifically the STO/STA interfacial 2DEG and an oxygen-deficient bulk STO substrate—must be taken into account." (Sec. III.B, p. 5)

**Internal evidence.** The paper offers the thickness trend (B-05) and, later, the nonlinear Hall effect. The trend is weak and non-monotonic. No control on an insulating substrate is made.

**Literature.** Ref. [28] (full text read): STA grown on STO has RRR of about 1e4 and nominal 2 K resistivity of 8e-9 Ohm cm, whereas the same STA on insulating GdScO3 has resistivity near 1e-4 Ohm cm, nearly temperature independent and a low RRR; the authors of [28] conclude that "the single-slab-interpretation is not valid" [C-002]. Ref. [30] on insulating LSAT finds no such low residual resistivity [C-001]. Ref. [41] says that SrNbO3 on STO may have low-temperature conduction in the substrate [C-007]. These support the claim strongly.

**Alternatives.** Intrinsically very clean STA with long mean free path; excluded by [28] and [30].

**Standard practice.** An insulating-substrate control, as in [28], is the standard test; none is made here.

**Strongest reading.** Low-temperature transport in STA/STO films includes substantial conduction outside the STA film, in STO and at the interface. The split between the interface and the substrate is not established here.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-002; C-001; paper: Fig. 3d

### B-07: T^2 law shows electron-electron scattering dominates STA transport

**Claim (verbatim).** "This confirms that low-temperature transport is primarily governed by electron-electron interactions, mirroring the established behavior of strongly correlated systems such as SrMoO3, SrVO3, and SrNbO3 [42]." (Sec. III.B, p. 6; Eq. 1; Fig. S7; Table S1)

**Internal evidence.** (1) A three-parameter fit to smooth monotonic data over 2-250 K does not identify a mechanism. (2) Table S1 gives A of 0.71-2.11e-4 uOhm cm K^-2 and B of 0.11-7.7e-6 uOhm cm K^-3; for the 11.4, 22.3 and 32.5 nm films BT^3 equals AT^2 at A/B of 17.7, 19.1 and 17.0 K, so above about 20 K the "electron-phonon" term exceeds the T^2 term in the three films used for the WAL analysis, contradicting "dominant T^2". (3) The text says B is "orders of magnitude smaller" than A, but A and B have different units (K^-2, K^-3), so they cannot be compared as numbers. (4) By B-06 the low-temperature resistivity includes conduction outside the STA film; the T^2 term then belongs to the parallel system and not to the film.

**Literature.** Ref. [41] reports a T^2 term in SrNbO3 on KTaO3 and warns that SrNbO3 on STO can have its low-temperature conduction in the substrate [C-007]. The comparison to correlated oxides on that basis is made with samples where the substrate does not conduct. Ref. [42] was not opened.

**Alternatives.** Conduction through doped STO or the interface; phonon or other scattering with a T^2-like regime; a polynomial with no physical meaning.

**Standard practice.** Low-temperature fits with uncertainties on films whose conduction is in the STA layer; a Kadowaki-Woods or specific-heat check.

**Strongest reading.** The resistivity of the parallel system follows a smooth T^2-like law at low T. That this reflects electron-electron scattering in the STA film is not shown.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table S1; paper: Eq. 1, Fig. S7; C-007
- **Would settle it:** A film on an insulating substrate (as in [30]) fitted over a defined low-T window with uncertainties.

### B-08: Fitted rho0, A and B values quoted in the main text

**Check.** The main-text A and B have the same digits (5.54) and do not appear in Table S1, where A is 0.71-2.11e-4 and B is 0.11-7.7e-6 for the six films; rho0 of 0.102 is close to the mean of the six table values (0.101) and is not a value for any one film. The film or window the main-text values refer to is not stated, so the comparison with [41] cannot be checked. Table S1 also gives the same rho0 (8.98e-2) for the 22.3 and 32.5 nm films.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table S1

### B-09: Resistivity correlates with Ta4+ XPS; optimal condition maximizes Ta4+

**Claim (verbatim).** "This metallic transport behavior correlates directly with our XPS results, confirming that films deposited at pO2 = 3 × 10−5 torr and Td = 750 ◦C maximize the concentration of the metallic Ta4+ state." (Sec. III.B, p. 4)

**Internal evidence.** XPS is shown for three pO2 at Td = 750 C only (Fig. 2). There is no XPS on the Td series (Fig. 3b), so "maximize" over the (pO2, Td) grid is not tested. Between 3e-4 and 3e-5 Torr Ta4+ changes by 1.4 times and 2 K resistivity by 4.7 orders of magnitude (Fig. 2d, 3a). The correlation is qualitative.

**Literature.** No literature bears on this claim beyond what is cited; no source was needed.

**Alternatives.** Substrate reduction, as under A-06.

**Standard practice.** Routine; the checklist items listed in the registry apply (P-8, P-13).

**Strongest reading.** Lower pO2 at 750 C gives both more Ta4+ and lower resistivity. That the optimum of both coincides at the stated conditions over the explored grid is not shown.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d, 3a, 3b
- **Would settle it:** XPS across the Td series.

## Group B summary

- Verdicts: 2 Supported, 4 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-06
- Registry changes made in this phase: none
