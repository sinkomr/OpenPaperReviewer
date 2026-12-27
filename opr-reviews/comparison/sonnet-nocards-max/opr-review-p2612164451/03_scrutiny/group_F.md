# Phase 3, Group F: Rashba parameter and its interpretation

Re-read for this group: Sec. III.B (pp. 7-9) with Eq. (2), Fig. 5 (zoomed, panels (a) to (f)), Fig. 6(c),(d), Supplementary Fig. S8 and Table S1, and the texts of references [30] (C-002), [59] (C-003), [56] (C-007), [57] (C-008) and [41] (C-009), with the abstracts of [49] (C-015) and [31] (C-004). Quantities recomputed: the mass and length that reproduce 1.2e-12 eV m, the range of α_R over the plotted l_so, the sheet-conductance change in Fig. 5(a) and Fig. S8 against the conductance of the fitted 2DEG, the ranking of the points in Fig. 5(d), and the splitting 2α·k_F.

### F-01: Rashba parameter from the spin-orbit length

**Claim (verbatim).** "Using the extracted spin-orbit length, we estimated the Rashba coupling parameter … (αR ) via the relation: αR =" (Sec. III.B, p. 8 (relation after Eq. 2))

**Internal evidence.** The relation α_R = ħ²/(2 m l_SO) is given without a definition or value of m, and without the temperature and film it is applied to; no effective mass appears in the paper or supplement. It holds for a Rashba field acting through the Dyakonov-Perel mechanism, which the paper neither names nor tests. The reported 1.2e-12 eV m needs m·l_SO = 31.75 nm·m0 (ħ²/2m0 = 3.81e-20 eV m²): about 2.8 m0 for the 11.5 nm length of Fig. 5(f), whereas the free-electron mass gives 3.3e-12 eV m for that length.

**Literature.** [59] uses the Dyakonov-Perel rate 1/τ_so = ½(Δ_so/ħ)²τ_p with Δ_so = 2k_F α_R, which gives this relation for l_so = (Dτ_so)^½, takes m = 2.76 m0 and shows 1/τ_so proportional to τ_p [C-003]. [30] writes it as its Eq. (2) "assuming a parabolic band structure and a single spin winding", with m = 2.8 m0 [C-002]. [56] has a form that differs by a factor √2 [C-007].

**Alternatives.** Elliott-Yafet relaxation, which [59] notes for SrIrO3 films [C-003], gives no Rashba relation at all; a bulk spin-orbit mechanism in a 3D film is a further case. Nothing in the paper excludes them.

**Standard practice.** State m and its source, the temperature and the film, show that 1/τ_so scales with the scattering time, and give the uncertainty (P-3, P-4, P-25, P-26).

**Strongest reading.** A legitimate conversion for a Dyakonov-Perel-limited two-dimensional system. Here the mass is unstated, the mechanism untested and the length from an invalid fit (E-03), so the conversion is formal only.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** E-03
- **Basis:** paper: Sec. III.B, p. 8; Fig. 5(f), p. 9; C-003; C-007
- **Would settle it:** Stated effective mass and a test that 1/tau_so scales with the scattering time (the check in [56] and [59]).

### F-02: Rashba parameter of 1.2e-12 eV m from the HLN analysis

**Claim (verbatim).** "Analysis of the WAL data using the Hikami-Larkin-Nagaoka model yields a giant interfacial Rashba spin-orbit coupling parameter of αR ≈ 1.2×10−12 eV·m" (Abstract; Sec. III.B, p. 8; Conclusions)

**Internal evidence.** (1) Derivation. The text gives no mass, temperature, film or uncertainty for the value. Fig. 5(f) shows l_so of 11.4 to 12.1 nm at 2 K in all four films. The relation of F-01 returns 1.2e-12 eV m only for m of about 2.8 m0 (11.5 nm), the mass used in [30] and [59] but never stated here; the free-electron mass would give 3.3e-12 eV m. Over the whole plotted l_so range (4.0 nm for the 11.4 nm film at 12 K, to 12.1 nm) the relation gives 1.1 to 3.4e-12 eV m with m = 2.8 m0, a factor of three that a single number hides. (2) Input. l_so comes from B_SO of a fit that needs a prefactor of about 1e6, is run to 5 T, and has mean free paths of 250 nm or more against fitted l_φ of 30 to 35 nm (E-02, E-03), so B_SO is not shown to be a spin-orbit field. (3) Sample. What is fitted is a change of 45 to 90 % of the whole film's conductivity, so the value is a property of the film, not of an interface (F-07). (4) The splitting Δ = 2α·k_F, 3 meV for the 2DEG and about 9 meV for the film at this α_R, is never given or checked.

**Literature.** The order of magnitude agrees with [30] (0.88 to 1.7e-12 eV m for STA on LSAT) and [59] (about 1e-12 eV m for SrNbO3 on LSAT) [C-002, C-003]. Both fit the correction in units of e²/(πh) with an order-one prefactor in the diffusive range, as [56] and [57] require [C-007, C-008]. The agreement in size does not validate this analysis: an l_so near 10 nm with m near 2.8 m0 gives this order wherever it comes from.

**Alternatives.** The fitted B_SO may be classical orbital magnetoresistance absorbed by the large prefactor (E-03); the length may reflect the film's bulk spin-orbit scattering (F-01, F-07). Nothing in the paper separates these from a Rashba field.

**Standard practice.** Report α_R with the mass, temperature and uncertainty, from a fit in the diffusive range with an order-one prefactor and a mechanism test, preferably with a second line such as gate dependence or beating (P-3, P-4, P-21, P-23 to P-26).

**Strongest reading.** At 2 K the fitted l_so of 11.4 to 12.1 nm converts to about 1.2e-12 eV m for m near 2.8 m0. That is the arithmetic result of a fit that is not valid (E-02, E-03); it is not a measured Rashba parameter, and the paper does not say which temperature or mass it used.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** E-02, E-03
- **Basis:** paper: Fig. 5(c), 5(f), p. 9; Sec. III.B, p. 8; C-003; C-007; C-008
- **Would settle it:** A fit in the diffusive range with order-unity prefactor, with the mass, mechanism test and uncertainties stated.

### F-03: Value said to be comparable to SrNbO3 films

**Check.** [59] gives Rashba parameters "on the order of" 1e-12 eV m for SrNbO3 films, and [30] finds STA values "slightly larger" than those SrNbO3 values, so 1.2e-12 is numerically comparable [C-003, C-002]. Two points narrow the statement. [30] is a study of SrTaO3 on LSAT; the SrNbO3 value it quotes is the one from [59], so citing [30] for an SrNbO3 value is loose. Both are films on insulating LSAT, whereas Fig. 5(d) labels the SrNbO3 point "SrNbO3/STO" and plots it at 9e-4 eV nm, not 1.0e-3; the caption's source list ([30, 32, 46-54]) does not contain [59], so the origin of that point cannot be traced (P-14, P-16).

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** F-02
- **Basis:** C-002; C-003
- **Would settle it:** A page-level source for each value in [30] and [59], and the substrate and conditions of each.

### F-04: Value said to exceed other metallic oxide films

**Check.** [30] and [59] both report that their values exceed those of SrIrO3 and La2/3Sr1/3MnO3 films [C-002, C-003], so the statement holds against those. It does not hold against the neighbours that matter: 1.2e-12 eV m is about 20 % above the SrNbO3 value (1.0e-12) that the paper itself calls comparable (F-03), and it lies inside the 0.88 to 1.7e-12 eV m range of the STA films of [30], whose maximum is 40 % higher [C-002]. No uncertainty is given, so "exceeds" is not resolved for these two (P-3, P-14, P-15).

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** F-02
- **Basis:** C-002; C-003; paper: Sec. III.B, p. 8 (calls it 'comparable' to SrNbO3)
- **Would settle it:** The value with its uncertainty and a table of the metallic-oxide-film values it is compared with.

### F-05: One of the largest Rashba parameters among oxide interfaces

**Claim (verbatim).** "A comparison of Rashba parameters across various oxide heterostructures is presented in Fig. 5(d), establishing that STA thin films host one of the largest αR values observed among oxide interfaces to date." (Abstract; Sec. III.B, p. 8; Fig. 5(d) and caption)

**Internal evidence.** Fig. 5(d) plots α_R (eV nm, logarithmic axis) for twelve systems. Its seven oxide systems read: CaZrO3/STO 1.2e-2, EuO/KTO 9e-3, Al/KTO 7e-3, LaAlO3/STO 2e-3, SrTaO3/STO (this work) 1.2e-3, SrNbO3/STO 9e-4 and SrIrO3/STO 5e-5. STA is fifth of seven: four oxide-interface systems lie above it, by factors of 1.7 (LAO/STO) to 10 (CaZrO3/STO), and only the SrNbO3 and SrIrO3 films lie below. No benchmark value, temperature, mass or method is tabulated, no uncertainties are plotted, and no ranking criterion is stated. The "SrNbO3/STO" point conflicts with [59], whose films are on LSAT, and [59] is not in the caption's source list (F-03).

**Literature.** [49] reports 12 to 15e-12 eV m for CaZrO3/STO, 10 to 12.5 times the value here (abstract only, C-015). [56] plots α_R from about 1 to about 5e-12 eV m for gated LAO/STO in its Fig. 3(c) [C-007]. [59] describes its own values near 1e-12 eV m as "comparable to or smaller than the values reported for oxide heterointerfaces" [C-003], and [30] calls its STA values "comparable to" those of LAO/STO [C-002]. The sources the paper cites for this comparison therefore place a value of 1e-12 eV m among, not above, oxide-interface values.

**Alternatives.** "One of the largest" could be meant against metallic oxide films such as SrIrO3, but the sentence says oxide interfaces. The benchmarks also come from different methods (weak-antilocalization fits, gate-dependent analysis, photoemission), so a rank on one log axis is not like for like [C-007].

**Standard practice.** A ranking claim needs a table of benchmark values with source, method and conditions and with uncertainties, and a statement of rank (P-14, P-15, P-17).

**Strongest reading.** In the paper's own Fig. 5(d), STA/STO lies in the lower half of the seven oxide systems: above SrNbO3 and SrIrO3 films (which are not interfaces) and below the four oxide-interface systems. Both the figure and the cited sources contradict "one of the largest αR values observed among oxide interfaces to date".

- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 5(d), p. 9; C-015; C-007
- **Would settle it:** A table of the benchmark values with sources and conditions, and a statement of rank.

### F-06: Observation of giant Rashba spin splitting

**Claim (verbatim).** "we report the observation of giant Rashba spin splitting … in epitaxial SrTaO3 (STA) thin films grown on SrTiO3 (STO) substrate." (Abstract (first sentence); Introduction, p. 2; Title)

**Internal evidence.** The title and abstract name an observation of a spin splitting. No measurement in the paper resolves one: the methods are XRD, AFM, XPS and transport (Sec. II), and the supplement adds no spin-sensitive probe (no spin-resolved or angle-resolved photoemission, no quantum-oscillation beating, no gate dependence). The only route to a splitting is the chain magnetoconductance, fit, B_SO, l_so, α_R, with the splitting Δ = 2α·k_F, which the paper never calculates (3 to 9 meV for the carrier densities it reports). Each link fails or is unshown (E-02, E-03, F-01, F-02, F-07). "Giant" is relative to benchmarks, and the paper's own Fig. 5(d) places the value mid-table (F-05).

**Literature.** [56] and [57] show what a weak-antilocalization route to a Rashba coupling needs: the diffusive range, an order-one prefactor, a test of the Dyakonov-Perel mechanism and, in [56], gate tuning [C-007, C-008]. [59] tests the mechanism against the scattering time [C-003]. The paper supplies none of these.

**Alternatives.** A cusp-shaped magnetoconductance in a multi-channel metal can come from classical orbital effects, interaction corrections or inhomogeneity, none of which is separated (E-02, E-03).

**Standard practice.** Give a direct probe of the splitting (spin-resolved ARPES, Shubnikov-de Haas beating) or a validated weak-antilocalization analysis with a second independent line, and say which carriers are split (P-7, P-11, P-12, P-13, P-14).

**Strongest reading.** The paper reports a low-field magnetoconductance cusp and a Rashba parameter inferred from a fit of it. It does not report an observation of a spin splitting.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** E-02, F-02
- **Basis:** paper: Fig. 5, p. 9; Sec. II (methods list no spin-sensitive probe)
- **Would settle it:** A direct probe of the splitting (spin-resolved ARPES, Shubnikov-de Haas beating) or a valid WAL analysis with a second independent line of evidence.

### F-07: Rashba parameter determined at the STA/STO interface

**Claim (verbatim).** "we report the experimental determination of the Rashba spin-orbit coupling parameter (αR ) at the STA/STO interface via comprehensive magnetotransport measurements on high-quality epitaxial STA thin films" (Introduction, p. 2; Abstract ("interfacial"); Conclusions)

**Internal evidence.** The fitted quantity is the field dependence of the conductivity of the whole film, normalised by film thickness (S/µm, Fig. 5(a), Fig. S8). (1) Scale. At 5 T the fitted change is about 500 S/µm for the 22.3 nm film (a sheet change of 11 S, 45 % of its zero-field conductance), about 580 S/µm for 32.5 nm (19 S) and about 2.75e3 S/µm for 11.4 nm (31 S). The paper's Hall fit gives the interfacial 2DEG at 2 K a conductance of only 0.016 S (11.4 nm) and 0.012 S (32.5 nm), 0.05 % and 0.03 % of the 32 S and 36 S computed from ρ0 of Table S1. The fitted magnetoconductance is 1500 to 2000 times the whole conductance of that channel, so it cannot belong to it (D-09). (2) Thickness. l_so at 2 K is 11.4 to 12.1 nm for 11.4, 22.3, 32.5 and 41.2 nm (Fig. 5(f)); a thickness-independent value does not separate an interface from a film origin. (3) Substrate. The paper says transport includes "an oxygen-deficient bulk STO substrate" (p. 5), yet applies one fit to the total conductance. (4) No film on an insulator, no bare conducting STO and no field-angle dependence is shown.

**Literature.** [30] obtained 0.88 to 1.7e-12 eV m with l_so of 9 to 17 nm for STA on insulating LSAT, where no STO interface exists [C-002], so the order of magnitude does not require an interface. [59] used an insulating substrate because films on STO or KTO "could show parallel conduction between the SNO film and an oxide-deficient surface of the substrate" [C-003]; [41] says STO substrates in earlier SrNbO3 work "might have become conductive under reductive growth conditions" [C-009].

**Alternatives.** The signal can come from the film (the dominant channel), from reduced STO (grown in), from the interface, or from a mixture. The paper's data cannot assign it.

**Standard practice.** To place a Rashba parameter at an interface, compare the film on an insulating substrate and on bare conducting STO, vary the thickness down to the interface scale, and show the field-angle dependence (P-6, P-7, P-12, P-27, P-30).

**Strongest reading.** A Rashba-like parameter of order 1e-12 eV m is inferred from the total magnetoconductance of STA films on STO. Its placement at the interface is assumed, not shown, and the paper's own conductance numbers argue against it.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** F-02
- **Basis:** paper: Fig. 5(a)-(f), p. 9; Sec. III.B, p. 5 (substrate channel acknowledged); C-002; C-009
- **Would settle it:** Films on an insulating substrate and on bare conducting STO measured the same way, and a thickness series below the interface scale.

## Group F summary

- Verdicts: 0 Supported, 3 Partially Supported, 3 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-02, F-04, F-05
- Registry changes made in this phase: none
