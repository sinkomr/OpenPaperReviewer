# Reference [5]: Yadav et al., Nanoscale 16, 20319 (2024)

**Why it is on the reading list.** High priority in Phase 1; the paper names it as the source of the extra coefficient C (p. 6) and as a source of the AL and MT expressions (p. 5); main outside support for the fit behind C-04, C-07, F-05 and D-06; also cited for the claim G-02 (p. 2).

## 1. Record

Record check: matches (Phase 1 Crossref check, first author, year and title agree). In this run the Crossref lookup was refused for rate (HTTP 429) and was not repeated successfully, so volume, issue and pages (16, 43, 20319-20330) were not re-read; the arXiv preprint (arXiv:2410.05950v1, 8 October 2024) carries the same title and the same four authors and gives "Nanoscale, 2024" as its journal reference.
Notices on the source: none found (the publisher page was not opened).

## 2. Access

Level reached: full text, of the arXiv preprint arXiv:2410.05950v1 (45 pages: main text pp. 1-29 and supplementary information including Figs. S1-S7 and Table S1). The published Nanoscale version was not opened, so differences between the preprint and the journal text are not checked. Read at: https://arxiv.org/pdf/2410.05950 (opened 2026-12-18; Fig. 5 viewed as an image; equations read from the extracted text).

## 3. What the source reports

- System, material or population: disordered 2D TiN films, about 2 to 8 nm thick (main sample SS1, 7 +/- 1 nm, Tc = 2.45 K from the QCC fit, 3 K scale), grown by substrate-mediated nitridation on Si3N4/Si. Not a cuprate.
- Method: R(T) fitted by quantum corrections (WL + interaction + AL + MT + DOS). R(B) isotherms in a dilution refrigerator, field up to 14 T; the magnetoconductance for Tc < T < 1.5 Tc is fitted with G(B) = Gn + dG_SF(B,T) + dG_WL(B,T) (its Eqs. 8-13), where dG_SF = dG_AL + dG_MT, the WL term is the HLN form with a free number of channels N, and the MT amplitude is G1 = C beta_LdS(T/Tc, delta) with C free.
- Conditions or regime: T/Tc = 1.02 to 1.5 (2.5 to 3.75 K); resistance peak and magnetoresistance of about 0.4 to 0.5% of R_N; 2D justified because xi(0) (about 9 nm), the thermal length L_T (about 18 nm at 10 K) and L_phi (223 nm) all exceed the thickness (7 nm). beta_LdS is stated to hold "at the limit epsilon << 1 and for higher magnetic field up to B < kB T/(4 e D)". The AL term is said to dominate near Tc and MT to "contribute significantly up to a temperature far from Tc".
- Main results: just above Tc the magnetoconductance shows a positive-MR (SF) part and a negative-MR (WL) part in different field ranges; with rising temperature the net MR crosses from positive to negative at T_max (3.45 K, about 1.4 Tc). Relative fitted coefficients (Fig. 5a): MT about 0.77 against WL about 0.23 at 2.5 K, equal at about 3.0 to 3.25 K, WL alone from 3.45 K. At 2.75 K a full-range fit with free MT and WL coefficients returned a WL coefficient of about 1e-9 (SF only), but did not follow the data beyond the first field segment. Values: tau_phi = 19.1 +/- 7.7 ns (R(T) MT fit); tau_phi about 0.74 ns at 3.25 K; D about 0.673 cm^2/s in the text (6.7e-5 m^2/s), 0.245 to 0.81 cm^2/s across samples in Table S1 (2.5e-5 to 8.1e-5 m^2/s; SS1 is 0.810 in the table, so text and table differ); L_phi about 223 nm at 3.25 K. Bc2(0) is not stated as a number; D is "calculated from the Bc2(0) using Equation (10a)". The values of C are not tabulated; only the relative strengths are plotted.
- Limitations its authors state: at 2.5 K "at the higher field at about 0.5 T and above, ... both the fits deviate from the experimental points" (a hump the fit cannot explain); "the characteristic field restricting the validity of MT"; the interaction between MT and WL needs "further study"; the background positive MR at T >= 3.45 K cannot be quantified; the role of sample parameters (thickness, annealing pressure) is open.

Supporting quotation: "We have introduced here an extra term/coefficient C in MT contribution ... the product of C and beta_LdS(T/Tc, delta), i.e., G1 acts as the effective coefficient measuring the strength of the MT contribution." (p. 20, after Eq. 13)

Justification for C, as the source gives it: "by using an extra coefficient, we actually obtain the amount of deviation from the conventional procedure and also at the same time a better fitting"; a comparison at 3.0 K without C fails even at low field (Fig. S6a-b), while another, more resistive sample (TN8, R_max about 139 ohm) is fitted "satisfactorily" with C = 1 and N = 1 for B < kB T/(4 e D) (Fig. S6c). Fitting G1 directly gives the same values as fitting C. The source also cites earlier use of beta_L as a free parameter (its refs 10, 33).

## 4. How the paper uses it

| Passage in the paper (location) | What the paper says the source shows | Claim ids |
|---|---|---|
| p. 5, "AL and MT contributions [1, 2, 47, 5, 6]" with Eqs. 10-13 | the AL form, B_SF, tau_GL and D (Eq. 13 with gamma = 1.78) | C-04, C-07, F-05 |
| p. 6, Eqs. 14-16: "C is an additional fitting coefficient introduced to improve the agreement between the theoretical model and the experimental data [5]" | the MT form with G1 = C beta_LdS and the use of C | C-04, C-07, F-05, D-06 |
| p. 1 and p. 2 (G-02): a crossover from WAL/WL-like to growing SF "reported in ... TiN [5]" | a WL-to-SF crossover in TiN | G-02, D-06 |

## 5. Alignment

Comparison of the paper's Eqs. 10-16 with the source's Eqs. 10a-13.

- AL (paper Eq. 10, source Eq. 11): identical, including the prefactor G00 pi^2/(8 ln(T/Tc)) and the brace {8 (B_SF/B)^2 [psi(1/2 + B_SF/B) - psi(1 + B_SF/B) + B/(2 B_SF)] - 1}, with G00 = e^2/(2 pi^2 hbar). The source takes this form from Redi (Phys. Rev. B 16, 2027 (1977)).
- B_SF and tau_GL (paper Eqs. 11-12): identical (B_SF = hbar/(4 e D tau_GL), tau_GL = pi hbar/(8 kB T ln(T/Tc))).
- D (paper Eq. 13, source Eq. 10a): identical, D = (pi/(2 gamma)) kB Tc/(e Bc2(0)), gamma = 1.78. The source writes it with the same symbols and the same layout.
- MT (paper Eq. 14, source Eq. 12): identical, G1 (e^2/(2 pi^2 hbar)) [psi(1/2 + B_phi/B) - psi(1/2 + B_SF/B) + ln(B_SF/B_phi)] with the overall minus sign.
- G1, beta_LdS, epsilon, delta (paper Eqs. 15-16, source Eq. 13): identical, G1 = C beta_LdS(T/Tc, delta), beta_LdS = pi^2/(4 (epsilon - delta)), epsilon = ln(T/Tc), delta = pi hbar/(8 kB T tau_phi).
- B_phi: the source defines B_x = hbar/(4 e D tau_x), so B_phi = hbar/(4 e D tau_phi); the paper does not define B_phi. The paper also drops the stated validity limit on beta_LdS ("B < kB T/(4 e D)").
- The set of formulas is the source's, not an independent derivation; the paper's wording for C ("introduced to improve the agreement") restates the source.

Same system, material or population? No. Disordered 2D TiN, Tc = 2.45 K, about 7 nm, not BSCCO.
Same regime (temperature, scale, geometry, dose, population)? Partly. The source uses T/Tc = 1.02 to 1.5, as the paper does (1.02 to 1.2 for the SF fit); the film thickness is smaller than xi(0) and L_T, a criterion the source checks and the paper does not state in these terms (the paper says "quasi two-dimensional" for a 35 nm film). The source's field range reaches the field where the MT validity condition fails; the paper's field range for the SF fit is not stated.
Same quantity? Yes: magnetoconductance of AL and MT type with the same functions.
Experiment or theory, and does the paper treat it as the right one? An experimental paper that quotes the theory (from [Redi], [Lopes dos Santos and Abrahams], [Giannouri et al.]); the paper treats it as a precedent for the fit, which fits what it says.
Does the source report the opposite, or a null result? Not for the formulas. But three findings of the source cut against the way the paper uses them:
 1. The source fits SF and WL together (Eq. 8-9) with free coefficients for both, and decides which dominates by comparing the fitted coefficients (G1 against N). The paper fits SF alone over 68-80 K (Eq. 17), has no WL coefficient in that fit, and concludes SF "dominate" from the SF-only fit quality (C-07). The source shows that the SF-only fit fails beyond low field once WL is present, even at T/Tc = 1.02 to 1.33.
 2. The source needs C as a free parameter (and N free for WL) and treats them as interpretable only in relation to each other. The paper has a free C with no WL coefficient. In the source, MT and WL have "similar magnetic field dependence but with opposite sign", so a freely scaled MT term can absorb a WL contribution of opposite sign (inference).
 3. The source says C is needed for the TiN sample SS1 but not for a more resistive sample (Fig. S6c), so C is sample-dependent; no value of C is reported, so the paper's C cannot be compared (the paper does not report its C either).

Scale comparison (question e). Source: D = 2.5e-5 to 8.1e-5 m^2/s (6.7e-5 in the text for SS1); tau_phi = 0.74 ns at 3.25 K (1.33 Tc) and 19 ns from R(T); L_phi = 223 nm; implied Bc2(0) = (pi/(2 gamma)) kB Tc/(e D) about 2.8 T for Tc = 2.45 K, D = 6.7e-5 m^2/s (my calculation, not stated in the source). Paper: D in 1e-6 to 1e-4 m^2/s, tau_phi 4e-11 to 4e-10 s, L_phi 22 to 278 nm. The orders of magnitude overlap (D is in the paper's upper range; tau_phi is below the source's value at a temperature about 20 times lower; L_phi is the same order), but the comparison says little because the materials, temperatures and Bc2 differ by factors of 20 to 50.

Validity conditions (question c). Gaussian regime and T/Tc: epsilon << 1 for beta_LdS, data limited to T <= 1.5 Tc; field B < kB T/(4 e D) for beta_LdS; 2D by the length criterion above; WL needs tau << tau_phi (tau about 2 fs here). The ratio of the fluctuation conductance to the normal-state conductance is not stated; the effects are small (0.4 to 0.5% of R_N).

Relevance to a cuprate (question f). The source does not treat a cuprate. It shows that where a WL term of the same functional form and opposite sign is present, the SF and WL parts have to be separated by fitting both; and that the AL/MT description is limited to small epsilon and bounded field. Nothing in it addresses how well Gaussian AL/MT theory applies to a layered cuprate close to its resistive transition, or to the 80-90 K range (T/Tc of 1.2 to 1.35) where the paper assigns the cusp to WAL.

On G-02: the source does report that near Tc the positive MR from SF dominates (MT about 77% against WL about 23% at 1.02 Tc) and that WL dominates at 1.4 Tc, which is consistent with a WL-to-SF crossover on cooling.

## 6. Citation verdict

Supports in part. The source contains the paper's Eqs. 10-16 in identical form and introduces the extra coefficient C for the same reason the paper gives (these two cited statements are supported). The source does this for a TiN film at 2 to 8 nm and 2.5 to 3.75 K, in a joint SF + WL fit with free coefficients for both, with a stated validity limit on the field and no reported C values; the paper uses the formulas for a 35 nm BSCCO film with SF alone, so the source supports the equations but not the use made of them in C-07, F-05 and D-06.

## 7. Consequence

Not applied to the Phase 3 files, because those were outside the files this step may read. Proposed for the Phase 3 entries: (a) C-04: the equation-level support is confirmed (the equations are those of [5], and the coefficient C is [5]'s device); the review should add that this makes [5] and [47] one precedent for the form, not independent confirmation, and that [5] reports a joint WL + SF fit. (b) C-07, F-05, D-06: the source's way of deciding between SF and WL dominance (relative fitted coefficients from a joint fit) is not done in the paper; a good SF-only fit with a free C is weaker than what [5] itself relies on. Where the verdict rests on the comparison with [5], it should note this. (c) G-02: confirmed for TiN as a statement about the source (Supports). No verdict changes on the basis of [5] alone; severities are unchanged.

Citation id in the citations table: C-011
