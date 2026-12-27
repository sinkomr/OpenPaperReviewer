# Phase 3, Group D: Hall effect and the interfacial 2DEG

Re-read for this group: Sec. III.B (pp. 8-10), Fig. 6 and Fig. S9 (zoomed), Eqs. (3) and (4), and the texts of references [28] (C-001), [61] (C-011), [31] (C-004) and the abstracts of [29], [63], [65], [14]. Quantities recomputed: sheet carrier density n·t, the conductance budget and magnetoresistance of the fitted three-channel model, the film mobility implied by ρ(T) and n, the single-band density from R_xy.

### D-01: High-temperature Hall effect, linear and electron-like

**Check.** Fig. 6(b) (11.4 nm film at 100, 200 and 300 K) and Fig. S9(a) show R_xy linear in B with a negative slope (-2.05 ohm at 9 T and 300 K), so electron-like carriers dominate. A linear Hall curve shows the dominance of one sign of carrier, which is weaker than "a single carrier species", and only one film is shown as raw data (the 32.5 nm film appears only as n(T) and µ(T) in Fig. S9(b,c)).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-02: Carrier density of 2e21 and its agreement with other work and with one electron per cell

**Check.** For the 11.4 nm film Fig. S9(c) gives n = 1.95 to 2.4e21 cm-3, but the 32.5 nm film gives 0.7 to 0.85e21, three times lower, while the sheet density n·t is the same for both (2.2 to 2.8e15 cm-2). The quoted roughly 2e21 is therefore the value of one film, and the volume density follows the nominal thickness (see B-06). It is 13 % of n_theory = 1.55e22 cm-3 (one electron per cell of 4.007 Å, A-02), and it equals the XPS Ta4+ fraction times n_theory (10.7 % gives 1.7e21) within 20 % for the one film where both are available. [28] takes 1.7e22 cm-3 for the film as an assumption, not a measurement [C-001]; [29] concerns STA on KTaO3 [C-014]. "Reasonable agreement" with a limit is then a statement that the density is below one electron per cell.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S9(c), p. 24; Sec. III.B, p. 8; C-001; C-014
- **Would settle it:** Hall density for every film beside the XPS Ta4+ fraction of the same film.

### D-03: Bulk film dominates conduction at high temperature

**Check.** At 100 to 300 K the Hall curve of the 11.4 nm film is linear with a negative slope (Fig. 6(b)), the single-band density stays near 2e21 cm-3 and the mobility rises on cooling from 25 cm² V-1 s-1 at 300 K (Fig. S9(b), (c)), the behaviour of one electron-like metallic channel. What is established is that electron-like carriers dominate the Hall response at these temperatures. "Overwhelmingly" and "negligible" are not tested: the paper gives no estimate of the substrate or 2DEG share, a second electron-like channel would not bend R_xy, and the substrate mobility of 1000 cm² V-1 s-1 used in D-06 is a low-temperature parameter, whereas the mobility of reduced SrTiO3 is strongly temperature dependent (up to 22 000 cm² V-1 s-1 at 4.2 K) [C-016]. Because n·t is thickness independent (D-02), "bulk STA layer" should be read as the film or a fixed-thickness part of it.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6(b), p. 11; Fig. S9, p. 24; Fig. 3(d), p. 6; C-016
- **Would settle it:** An estimate of the substrate and 2DEG conductances at 100 to 300 K from their own parameters, or a bare substrate measured with the same thermal history.

### D-04: Non-linear Hall effect shows several channels with holes and electrons

**Claim (verbatim).** "The emergence of this non-linear Hall response provides clear evidence for multi-channel conduction involving coexisting hole- and electron-like charge carriers." (Sec. III.B, p. 9; Fig. 6(a); Abstract)

**Internal evidence.** Fig. 6(a) shows R_xy(B) of the 11.4 nm film from 2 to 20 K bending below a straight line: at 9 T and 2 K R_xy is about -7.5 ohm, an apparent single-band density of 7.5e14 cm-2 against 2.2 to 2.7e15 cm-2 at 100 to 300 K (Fig. 6(b)). Two carrier types of the same sign cannot give a low-field Hall slope smaller in magnitude than the high-field slope (by the Cauchy-Schwarz inequality), so at least one component of opposite sign, or a band of negative curvature, is indicated. The non-linearity appears for the one film shown (P-19) and is not tested against thickness or field angle.

**Literature.** [28] sees the same kind of non-linear Hall response in STA/STO and describes a hole-like component as arising "despite no physical hole-like pockets" from parts of the Fermi surface with negative curvature [C-001]. [61] treats multi-carrier Hall analysis with R_xx and R_xy together [C-011].

**Alternatives.** Multiband conduction in the film itself (a Fermi surface with negative-curvature regions), conducting STO below the film, a conducting layer inside the film, field-dependent scattering, and inhomogeneity. The paper does not separate them.

**Standard practice.** Fit R_xx(B) and R_xy(B) together, test with thickness, gate or angle dependence, and show the spatial origin of a channel (P-7, P-12, P-28).

**Strongest reading.** At low temperature the film's Hall response needs carriers of both signs (effective bands); that they are separate spatial channels, and which channels, is not shown.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 6(a), p. 11; C-001; C-011
- **Would settle it:** Angle and thickness dependence of the Hall non-linearity, and a mobility-spectrum analysis of R_xx and R_xy together.

### D-05: A 2DEG forms at STA/STO by charge transfer [28]

**Check.** [28] (read in full, C-001) predicts a 2DEG at STA/STO from band alignment and infers it from a three-carrier fit that the authors themselves call semi-qualitative, noting that two parameter sets fit equally well. It does not measure the 2DEG's location or dimensionality. The sentence turns a proposal into a fact, and the present paper's own data (D-06, D-09) do not add independent proof (P-7).

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001
- **Would settle it:** A measurement in [28] or here that fixes the 2DEG's thickness or location.

### D-06: Three fixed parameters said to give a unique, physically meaningful fit

**Claim (verbatim).** "Because this three-carrier formulation (Eq. 4) contains six independent fitting parameters, we constrained three variables—nSTA , µSTA , and µSTO —to ensure a unique and physically meaningful convergence." (Sec. III.B, p. 10; Eq. (3)-(4); Fig. 6(a))

**Internal evidence.** (1) Only R_xy(B) is fitted: three parameters (n_2DEG, µ_2DEG, n_STO) are free for one curve, without residuals or uncertainties. (2) n_STA and µ_STA are fixed at their 300 K values (about 2e21 cm-3 and 25 cm² V-1 s-1, Fig. S9) and applied from 2 to 20 K, although the film's resistivity falls 3250-fold from 300 K to 2 K (Fig. 3(d)); at constant n its mobility rises by the same factor, to about 8e4 cm² V-1 s-1, so the fixed value is 3250 times too low. (3) The three channels give a zero-field sheet conductance of 0.10 S (film 8.9e-3, 2DEG 1.6e-2, STO 0.08 for 1e16 cm-3 across an assumed 0.5 mm) against about 32 S from Table S1 (a factor 310) and a 9 T magnetoresistance of 35 % against 1220 % measured.

**Literature.** [61] states that four free parameters need R_xx(B) and R_xy(B) to show four or more polynomial features together, and that an unconstrained term signals over-fitting [C-011]. [28] reduces six parameters to three with independent measurements of STA on insulating GdScO3 and reports that "two models with different parameters" fit equally well [C-001]; this paper has no such control.

**Alternatives.** Other parameter sets, another sign assignment or an extra film band may fit R_xy equally well.

**Standard practice.** Joint R_xx/R_xy fit, bounded parameters, parameter scans, uncertainties and an insulating-substrate control (P-3, P-4, P-10, P-28, P-29).

**Strongest reading.** A three-channel expression with three fixed inputs follows R_xy(B); uniqueness and consistency with R_xx are not shown.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 6(a), 6(c), 6(d), p. 11; Fig. 3(c), p. 6; Sec. III.B, p. 10; C-011; C-001
- **Would settle it:** A joint fit of R_xx(B) and R_xy(B) with the fixed values varied, parameter uncertainties and an alternative-model comparison.

### D-07: Substrate density of 1e16 matches prior values

**Check.** The quoted range 1e16 to 1e20 cm-3 covers four orders of magnitude, so a value at its bottom "matches" with little content. [63] (abstract) reports doped SrTiO3 with metallic behaviour down to 8.5e15 cm-3 and mobilities up to 22 000 cm² V-1 s-1 at 4.2 K [C-016], so the fixed µ_STO = 1000 cm² V-1 s-1 is not tied to that source and the fitted n_STO scales with the chosen value; the abstracts of [62] and [64], the only parts read, give no density or mobility to compare (C-025, C-026). The value is also tied to an assumed 0.5 mm substrate that the paper does not state.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III.B, p. 10; C-016; C-001
- **Would settle it:** n_STO from a bare substrate measured in the same conditions.

### D-08: 2DEG density nearly independent of temperature

**Check.** Fig. 6(d) shows n_2DEG for the 11.4 nm film as 0.32, 0.43, 0.53, 0.78, 1.02, 0.58 and 0.96 (x1e14 cm-2) at 2, 5, 7, 10, 12, 15 and 20 K, and for the 32.5 nm film 0.26, 0.24, 0.22, 0.30, 0.43, 0.68 and 1.14. The density at 20 K is 3.0 (11.4 nm) and 4.4 (32.5 nm) times that at 2 K, not a "slight decrease with cooling"; it is non-monotonic for the 11.4 nm film, and the 2 K values are 3e13 cm-2, below the order of 1e14 cm-2 that the caption of Fig. 6 states. Panels (c) and (d) are also swapped in the text (P-15, P-17).

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6(d), p. 11
- **Would settle it:** The n2DEG(T) values with fit uncertainties from a joint fit of R_xx and R_xy.

### D-09: A high-mobility hole-like interfacial 2DEG with mobility of about 3000

**Claim (verbatim).** "uncovering the presence of a high-mobility hole-like interfacial two-dimensional gas (2DEG) with an exceptionally high carrier mobility of ∼ 3000 cm2 V−1 s−1 , conducting in parallel with the electron-like STA bulk and oxygen-deficient STO substrate." (Abstract; Sec. III.B, pp. 9-10; Fig. 6; Conclusions)

**Internal evidence.** What the data show: R_xy(B) of one film (11.4 nm) is non-linear below 20 K, which needs a component of opposite sign (D-04). What is not shown: (i) the "hole-like" sign is an input (s_2DEG = +1 is set by hand in Eq. 4), not an output; (ii) the location and two-dimensionality of the channel are not measured (no angle dependence, no oscillations, no bare-substrate control); the two films shown, 11.4 and 32.5 nm, give similar parameters (µ of 3050 and 2920 cm² V-1 s-1 at 2 K), which fits a thickness-independent channel at the interface, inside the film or in the substrate alike; (iii) the fit is the one of D-06, whose inputs contradict the film's own ρ(T) and whose channels carry 0.1 S of a measured 32 S, so the 2DEG (1.6e-2 S in the fit) carries about 0.05 % of the measured conductance and cannot be what sets the resistivity or the 1220 % magnetoresistance; (iv) the mobility of about 3000 is a fit output with no uncertainty, and the 32.5 nm film's R_xy data are not shown.

**Literature.** [28] makes the same assignment from DFT and a three-carrier fit, with the hole-like band "chosen to be the 2DEG" [C-001]; it is the source of the idea, not an independent confirmation. [61] sets the conditions for such fits [C-011]. [60] (abstract only) describes a mobility-spectrum procedure that finds densities and mobilities without assuming how many carriers there are [C-022]; the paper cites it for the model but does not apply it. [41] cautions that STO substrates under reductive conditions may conduct [C-009].

**Alternatives.** (a) A multiband film (negative-curvature Fermi-surface regions, as [28] concedes); (b) a conducting reduced layer in STO or at the interface that is not two-dimensional or not hole-like; (c) a conducting layer of fixed thickness inside the film (B-06, D-02); (d) compensation of electron and hole-like pieces, which itself gives large MR; (e) contact geometry, since Al wires are bonded ultrasonically to the film surface and may reach the interface. None is excluded.

**Standard practice.** A bare STO substrate or an insulating-substrate film measured the same way; angle-dependent MR and Hall data; a thickness series of the extracted parameters; a joint R_xx and R_xy fit with uncertainties (P-6, P-7, P-12, P-28, P-29, P-30).

**Strongest reading.** The 11.4 nm film has at low temperature a carrier component with a sign opposite to the film electrons; a fit assigns it a mobility of about 3000 cm² V-1 s-1 and a density of about 3e13 cm-2 under assumptions, but that it is a hole-like, interfacial, two-dimensional gas is not established.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 6, Eq. (3)-(4), pp. 10-11; Fig. 3(c), p. 6; C-001; C-011
- **Would settle it:** Show that the hole-like component is at the interface and two-dimensional (thickness and angle dependence; bare-substrate control) and fit R_xx and R_xy together.

### D-10: Mobility of 3000 at 2 K for the 32.5 nm film

**Check.** Fig. 6(c) gives 2920 cm² V-1 s-1 at 2 K for the 32.5 nm film and 3050 for the 11.4 nm film, so the text's "maximum value of µ2DEG ≈ 3000 cm2 V−1 s−1 at 2 K for the 32.5-nm STA film" is not the larger one. The raw R_xy(B) of the 32.5 nm film is not shown, there is no uncertainty (P-3, P-9), and 2 K is the end of the series, not a maximum reached. The number is a fit output under the constraints of D-06.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6(a), 6(c), p. 11
- **Would settle it:** R_xy(B) for the 32.5 nm film and parameter uncertainties.

### D-11: Mobility an order of magnitude above LAO/STO

**Claim (verbatim).** "this interfacial mobility is an order of magnitude higher than that of conventional oxide 2DEGs such as the LaAlO3 /SrTiO3 (LAO/STO) heterointerface [14, 30, 31]." (Sec. III.B, p. 10; Conclusions)

**Internal evidence.** The paper's own value is 3050 cm² V-1 s-1 (Fig. 6(c)) for a fitted component; no LAO/STO data are measured or tabulated.

**Literature.** [31], cited here for LAO/STO, states that "the electron-doped interface is conducting, with extremely high carrier mobility exceeding 10,000 cm2 V-1 s-1" [C-004] (abstract read; its corrigendum, C-005, concerns axis units and changes no conclusion). That is more than three times the value the paper calls an order of magnitude higher. [14] (abstract) reports 100 000 cm² V-1 s-1 for strained SrNbO3 films [C-018], 30 times the present value, so "similar to isostructural SrNbO3" does not hold either, and [30] (read in full) reports no LAO/STO mobilities.

**Alternatives.** Typical LAO/STO mobilities depend on growth and density, and range from the hundreds to several thousands at low temperature, so a different benchmark might support a smaller ratio; the cited sources do not.

**Standard practice.** Compare mobilities at equal temperature and carrier density, with the sources and conditions listed (P-14, P-16).

**Strongest reading.** The fitted 3050 cm² V-1 s-1 is of the same order as reported LAO/STO values; the claimed tenfold enhancement is not supported by the cited LAO/STO source.

- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-09
- **Basis:** C-004; paper: Fig. 6(c), p. 11
- **Would settle it:** A like-for-like mobility comparison at equal temperature and carrier density, with sources for LAO/STO.

### D-12: Mobility comparable to previous STA reports and other 5d oxides

**Check.** [28] reports mobilities of several thousand cm² V-1 s-1 from a similar fit for STA/STO [C-001] (the claim's "consistent with previous reports on epitaxial STA thin films", but [28] is not among the two references cited here). [29] (abstract) gives a highest mobility of 430 cm² V-1 s-1 for STA on KTaO3 [C-014], seven times lower, and [65] (abstract) gives more than 60 000 cm² V-1 s-1 for CaIrO3 [C-017], twenty times higher; neither is "comparable". Both sources were read at abstract level only. The claim rests on D-09 for the value.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-09
- **Basis:** C-014; C-017; C-001
- **Would settle it:** A like-for-like mobility comparison with the cited sources at equal carrier density and temperature.

## Group D summary

- Verdicts: 1 Supported, 7 Partially Supported, 2 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-09
- Registry changes made in this phase: none
