# Phase 3: Group E: Transport

### E-01: Nearly temperature-independent resistivity

**Claim (verbatim).** "Temperature-dependent resistivity (ρ) measurements on three strained Ni₃InN thin films (Fig. 4C) reveal nearly constant ρ across the full temperature range" (Results p. 6; Conclusions; Fig. 4C)

**Internal evidence.** Fig. 4C: 155→161, 163→168, 213→222 µΩ·cm. One film per substrate; no uncertainty on absolute ρ.

**Literature.** A related preprint reports similarly flat ρ(T) for a film on LSAT, about 104–109 µΩ·cm [C-003].

**Alternatives.** Disorder-dominated scattering explains the flatness; that bears on its interpretation, not on the observation.

**Standard practice.** Adequate.

**Strongest reading.** As written, for these films.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4C
- **Summary:** Resistivity changes by 3–4 % from 2 to 300 K.

### E-02: Upturn below 20 K indicates Fermi-liquid transport

**Claim (verbatim).** "with only a slight upturn below 20 K, indicating Ferm-liquid transport character." (Results p. 6)

**Internal evidence.** A Fermi liquid gives ρ falling as T² on cooling. An upturn points to another term.

**Literature.** None needed.

**Alternatives.** Weak localization or electron–electron interaction corrections in a metal with mean free path near 0.5 nm; not examined.

**Standard practice.** P-10.

**Strongest reading.** A small low-temperature upturn is present (fig. S11).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4C, fig. S11
- **Would settle it:** Magnetoconductance analysis of the upturn for localization or interaction corrections.
- **Summary:** An upturn on cooling is not a Fermi-liquid signature.

### E-03: Fermi-liquid fit values

**Claim (verbatim).** "At low temperatures (20–65 K), ρ(T) fits well to ρ(T) = ρ₀ + AT², with ρ₀ ≈ 1.55×10⁻⁴ Ω·cm and A ≈ 2.27×10⁻¹⁰ Ω·cm/K², consistent with Fermi liquid behavior." (Results p. 6)

**Internal evidence.** A T² reaches 0.96 µΩ·cm at 65 K on a 155 µΩ·cm background, comparable to what the high-temperature linear slope alone would give (1.3 µΩ·cm). No plot, uncertainty or residual is given; the sample is unnamed, though ρ₀ matches the LaAlO3 film. Extrapolated to 300 K it would be 20 µΩ·cm against about 6 observed, so the law is confined to the window if it holds at all.

**Literature.** T² behaviour below 70 K was reported for bulk InNNi3 [C-002].

**Alternatives.** A linear or Bloch–Grüneisen form over 20–65 K; not compared.

**Standard practice.** P-10.

**Strongest reading.** Some film's data are compatible with a small quadratic term in 20–65 K.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4C
- **Would settle it:** ρ against T² for each film with fit window, residuals and comparison with a linear fit.
- **Summary:** No fit is shown; the T² term is about 1 µΩ·cm at 65 K and the sample is only inferable from ρ₀.

### E-04: Strain-controlled Fermi-liquid behaviour

**Claim (verbatim).** "Transport measurements highlight a strain-controlled Fermi-liquid behavior" (Abstract; Results p. 6)

**Internal evidence.** Only one ρ0 and A are quoted. "More pronounced Fermi liquid signatures" on DyScO3 have no numbers. The films have the same spacing and c/a ≈ 1 (figs. S5, 3G), so elastic strain does not differ between them.

**Literature.** None.

**Alternatives.** The three films differ in orientation (DyScO3), interface structure, defect density and possibly composition, each of which changes ρ0.

**Standard practice.** P-10; replicate films (P-7).

**Strongest reading.** Residual resistivity differs between films grown on different substrates.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** E-03, A-05
- **Basis:** paper: Fig. 4C, Fig. 3G, fig. S5
- **Would settle it:** Fits of A for each film, replicated films, and films that hold different measured strain at the same orientation and composition.
- **Summary:** No per-film Fermi-liquid analysis, and the films are not held at different strains.

### E-05: Link to Ni-3d bandwidth and hybridization

**Claim (verbatim).** "correlated with variations in the Ni-3d bandwidth and hybridization." (Abstract; Results p. 6)

**Internal evidence.** Figs. 4A, 4B and S10 show one unstrained structure. The optical spectra (Fig. 4D) are not analysed into bandwidths. "Under tensile strain, reduced Ni-d bandwidth" is asserted.

**Literature.** None.

**Alternatives.** Disorder and orientation differences.

**Standard practice.** A correlation needs both quantities per sample (P-3).

**Strongest reading.** Nothing beyond a conjecture.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** E-04
- **Basis:** paper: Figs. 4, S10; Methods p. 7
- **Would settle it:** Calculated or measured Ni-3d bandwidth and Ni–N hybridization at each film's measured lattice, set against fitted A.
- **Summary:** No strain-dependent bandwidth or hybridization is calculated or measured.

### E-06: High-temperature slope value

**Check.** 2.02×10⁻⁸ × 300 K = 6.1 µΩ·cm, matching the LaAlO3 film in Fig. 4C (the sample is not named). As a coefficient this is 1.3×10⁻⁴ K⁻¹.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** About 6 µΩ·cm rise over 300 K, as plotted.

### E-07: Slope outperforms most antiperovskite nitrides

**Claim (verbatim).** "outperforming most reported antiperovskite nitrides (25,54-56)." (Results p. 6)

**Internal evidence.** The film value is about 130 ppm/K.

**Literature.** Mn3Ag1−xCuxN reaches 10⁻⁶ K⁻¹ [C-004] (ref. 56); Cu3PdN films have 1.5×10⁻⁴ K⁻¹ [C-006] (ref. 25); Cu3NPdx is below 3×10⁻⁶ K⁻¹ [C-005]. Ref. 54 reports nearly zero coefficient by its title [C-010]; ref. 55 was not read [C-011].

**Alternatives.** "Most" could hold across the many antiperovskite nitrides with large coefficients, but no tally or range is given.

**Standard practice.** P-6.

**Strongest reading.** A low coefficient, similar to Cu3PdN films and well above that of the best antiperovskite nitrides.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4C; C-004; C-006; C-005
- **Would settle it:** A table of temperature coefficients with ranges for the compared compounds.
- **Summary:** No comparison is shown for "most"; cited works include coefficients about 100 times smaller, or a similar one.

### E-08: Transport calculation agrees with experiment

**Claim (verbatim).** "Our transport calculations (fig. S11) align well with experimental trends and low-temperature behavior." (Results p. 6, fig. S11)

**Internal evidence.** Theory 40→46 µΩ·cm, experiment 104→109 µΩ·cm; theory saturates above 150 K, experiment stays linear. The measured curve is none of those in Fig. 4C (lowest 155 µΩ·cm). No method is described.

**Literature.** A curve with the same values and shape (about 104→109 µΩ·cm) appears in a related preprint as a film on LSAT [C-003], a substrate this paper does not list.

**Alternatives.** Disorder added as a fitted parameter would move the theory curve; not stated.

**Standard practice.** Method and sample stated (P-4, P-6).

**Strongest reading.** Both curves rise weakly with T and show a low-temperature upturn.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: fig. S11, Fig. 4C; C-003
- **Would settle it:** The calculation method and comparison with each film of Fig. 4C.
- **Summary:** Only the sign and upturn agree; magnitude differs 2.5-fold and the measured curve matches none of the paper's films.

### E-09: Structural stability from 10 to 300 K

**Claim (verbatim).** "θ–2θ scans (fig. S12) confirm structural stability from 10 to 300 K, showing only minor thermal expansion along the c-axis." (Results p. 6, fig. S12)

**Internal evidence.** c = 3.761→3.783 Å, no new peaks. The substrate trace is labelled LSAT, which appears nowhere else in the paper.

**Literature.** Not needed.

**Alternatives.** None.

**Standard practice.** P-6.

**Strongest reading.** A Ni3InN film on LSAT keeps its structure on cooling.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: fig. S12, Methods p. 7
- **Would settle it:** Stating the sample, or repeating on the three films of the paper.
- **Summary:** Shown for a film on LSAT, not for the three films studied.

### E-10: Carrier density on LaAlO3

**Claim (verbatim).** "Hall measurements (fig. S13) indicate that carrier density (n) in films on LaAlO₃ remains stable at (5.69–6.49)×10²² cm⁻³" (Results p. 6, figs. S13, S14)

**Internal evidence.** Fig. S14 matches the quoted range. Using n = B/(e t |Rxy|) with t = 30 nm, the main panel of fig. S13b (0.0077 Ω at 3 K, 0.011 Ω at 300 K, at 5 T) gives 1.35×10²³ and 9.5×10²² cm⁻³; the 10 K inset (about 0.033 Ω) gives about 3×10²² cm⁻³. The main panel and inset differ by a factor of about four. The main panel's sample is not named. Fig. S14's n and µ do reproduce the Fig. 4C resistivities (ρ = 1/neµ), so the S13 scale may be the faulty one; the paper does not settle it.

**Literature.** A related preprint gives (7.81–8.81)×10²² cm⁻³ for a film on LSAT [C-003].

**Alternatives.** Different thickness or geometry per panel, or a mislabelled axis; none is stated.

**Standard practice.** Raw data and densities reconcile (P-11).

**Strongest reading.** Electron-like carriers at a metallic density of order 10²² to 10²³ cm⁻³.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: figs. S13b, S14a
- **Would settle it:** Raw Rxy for each film with its thickness and the conversion used.
- **Summary:** S14 values do not follow from the R_xy traces of S13 at 30 nm thickness.

### E-11: Strain trend of n and mobility

**Claim (verbatim).** "Under compressive strain, n peaks while μ is minimized; tensile strain reduces n and enhances μ." (Results p. 6, fig. S14)

**Internal evidence.** n orders LAO > STO > DSO at all temperatures. µ orders DSO > STO > LAO at 100–300 K but DSO is lowest at 10 K. "Strain" here is the substrate label (A-05).

**Literature.** None.

**Alternatives.** Orientation, defects, thickness or composition differences between single films.

**Standard practice.** P-7.

**Strongest reading.** n differs between the three films; µ is 0.6–1.0 cm²/Vs in all.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: fig. S14
- **Would settle it:** Replicate films and a measured strain per film.
- **Summary:** Holds for n, and for µ only at higher temperature.

### E-12: Temperature dependence attributed to correlation

**Claim (verbatim).** "On SrTiO₃ and DyScO₃ substrates, n decreases and μ increases with temperature due to stronger correlation in Ni-3d." (Results p. 6, fig. S14)

**Internal evidence.** The trends appear in fig. S14, also weakly on LaAlO3.

**Literature.** None.

**Alternatives.** Multiband Hall effect, localization at low T; not examined.

**Standard practice.** P-3.

**Strongest reading.** n and µ vary with T.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: fig. S14
- **Would settle it:** A multiband fit of Hall and magnetoresistance data and a correlation-strength measure per film.
- **Summary:** The trend is shown; its attribution to correlation is not tested.

### E-13: Strange-metal transport

**Claim (verbatim).** "a Ni-3d manifold that drives strange-metal transport with a reduced slope compared to oxide perovskites." (Abstract; Results p. 7; Fig. 4C)

**Internal evidence.** ρ rises by 6 µΩ·cm on 155 µΩ·cm. The mean free path is about 0.5 nm (D-03), so elastic disorder dominates. No scattering rate is analysed and no feature separates Ni-3d conduction from other bands. The comparison curves (LSCO, SrRuO3, Sr2RuO4; the first and last are layered, not ABO3) have no stated source.

**Literature.** None cited for the comparison.

**Alternatives.** Weak electron–phonon scattering on top of disorder, with resistivity saturation (Mooij-type behaviour of high-resistivity metals, recalled, not checked), gives small linear slopes. Not excluded.

**Standard practice.** Strange-metal claims rest on large T-linear scattering, usually near the Planckian rate, down to low T (P-5).

**Strongest reading.** ρ is weakly and roughly linearly temperature dependent.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 4C, fig. S14
- **Would settle it:** A lower-disorder film showing a large T-linear scattering rate, with the transport scattering time compared with ħ/(k_B T).
- **Summary:** A 3–4 % linear rise on a large residual resistivity is what a disordered ordinary metal does.

### E-14: Two-channel explanation with edge states

**Claim (verbatim).** "The coexistence of these two channels explains Ni₃InN’s unique transport: robust, high-mobility conduction from boundary states and tunable, strain-sensitive behavior from bulk bands." (Results p. 7)

**Internal evidence.** Film sheet conductance t/ρ = 3×10⁻⁶ cm / 1.55×10⁻⁴ Ω·cm ≈ 0.019 S, about 500 e²/h; a few quantized edge channels, as a QSH-like phase would give, cannot control it. µ ≤ 1 cm²/Vs (fig. S14). No experiment separates surface from bulk.

**Literature.** None.

**Alternatives.** Single-channel disordered bulk conduction accounts for the data.

**Standard practice.** Thickness or non-local tests (P-3).

**Strongest reading.** Conduction is bulk-like; surface states may exist in calculation.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-04
- **Basis:** paper: fig. S14, Fig. 4C
- **Would settle it:** Thickness-dependent and non-local transport.
- **Summary:** QSH-like edge channels are hundreds of times too small to matter, and measured mobility is low.

### E-15: Exceptional conductivity

**Claim (verbatim).** "Electrically, the Ni3InN thin films exhibit exceptional conductivity" (Conclusions p. 7)

**Internal evidence.** Fig. 4C: at 300 K the Sr2RuO4 curve (about 130 µΩ·cm) lies below all three films; at low T all three comparison oxides are more than ten times more conductive. At 300 K the films do conduct better than the La2−xSrxCuO4 curve.

**Literature.** Not needed.

**Alternatives.** None.

**Standard practice.** P-6.

**Strongest reading.** The films are metallic with resistivity stable in temperature.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4C
- **Would settle it:** A stated benchmark.
- **Summary:** "Exceptional" has no benchmark; 155–222 µΩ·cm is a high resistivity for a metal.

## Group E summary

- Verdicts: 2 Supported, 4 Partially Supported, 8 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01, E-06
- Registry changes made in this phase: none
