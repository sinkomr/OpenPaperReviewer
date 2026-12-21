# Group D: Thermal conductivity

Fig. 7 values (W m⁻¹ K⁻¹, ±0.05) at 300 to 600 K in 50 K steps: 82 nm 2.1, 1.9, 1.5, 1.4, 1.3, 1.1, 1.0; 199 nm 2.5, 2.0, 1.8, 1.7, 1.5, 1.3, 1.2; 616 nm 2.8, 2.6, 2.2, 1.8, 1.6, 1.5, 1.3; 813 nm 2.9, 2.3, 2.1, 1.9, 1.6, 1.55, 1.4; comparison curve 3.3, about 2.75, 2.3, about 2.05, 1.7, about 1.55, 1.3. Error bars about ±0.1 to ±0.3 (7 to 10 %).

### D-01: Electronic thermal conductivity is small

**Check.** The Wiedemann-Franz estimate κ_e = LσT with L = 1.5 to 2.44×10⁻⁸ W Ω K⁻² gives 0.15 to 0.24 W m⁻¹ K⁻¹ at 300 K (σ = 3.3×10⁴ S/m), which is 5 to 11 % of the measured 2.1 to 2.9, and 0.11 to 0.22 at 600 K (σ = 1.2 to 1.5×10⁴ S/m), which is 8 to 22 % of 1.0 to 1.4. "Minimal" is fair at 300 K and generous at 600 K, but the conclusion drawn from it, that changes of κ with thickness are not electronic, holds: σ is nearly the same for all four films, so κ_e is too. The reference attached, [51], concerns Kapitza resistance in nanomaterials by its record title and is not needed for the point. The estimate uses in-plane σ for a κ measured through the film (E-01); that does not change the order of magnitude.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A Wiedemann-Franz estimate gives κ_e of 5-11 % of κ at 300 K (up to about 20 % at 600 K), nearly the same for all films.

### D-02: Film κ below bulk and decreasing with thickness

**Claim (verbatim).** "The results indicate that the thermal conductivity of the films is significantly lower than the bulk value and decreases markedly with reduced film thickness." (Sec. 3, p. 11; Fig. 7)

**Internal evidence.** The 82 nm film is below the comparison curve by 23 to 36 % at every temperature and the 199 nm film by 8 to 27 %, mostly beyond their error bars. The 616 and 813 nm films are not: at 400 K and above they lie within their error bars of the curve (for example 2.2 ± 0.2 and 2.1 ± 0.2 against 2.3 at 400 K; 1.6 against 1.7 at 500 K), and at 600 K the 813 nm film (1.4 ± 0.1) is above it (1.3). The paper itself later says these two films' "thermal conductivity approaches the limit of bulk materials" (p. 13). The ordering 82 < 199 < 616 ≈ 813 nm holds at every temperature.

**Literature.** The comparison is the crystal of [32] [C-001]. A film measured through its thickness by TDTR and a crystal measured along one axis are compared without the directions being stated (E-01); in SnS the two can differ by a factor of about two [C-004].

**Alternatives.** For the thickness dependence, see D-03.

**Standard practice.** Differences judged against the error bars shown (P-21).

**Strongest reading.** The fitted κ of the 82 and 199 nm films is below the comparison curve beyond the error bars, and fitted κ increases from 82 to 199 to about 600-800 nm; the two thick films are not significantly below the curve above 350 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 7; Sec. 3, p. 13
- **Would settle it:** restricting "significantly lower" to the two thinner films, as the paper's later text does.
- **Summary:** True for the 82 and 199 nm films; the 616 and 813 nm films are within error bars of the comparison curve from 400 K and the 813 nm film is above it at 600 K.

### D-03: The thickness dependence is a phonon size effect

**Claim (verbatim).** "This phenomenon is mainly attributed to the classical phonon size effect: as thickness decreases, boundary scattering of phonons is enhanced due to the polycrystalline nature of the films[52]." (Sec. 3, p. 11)

**Internal evidence.** Fig. 7 shows fitted κ rising with thickness. No measurement separates a change in the film's own conductivity from a thermal resistance in series with it.

**Literature.** In TDTR the signal depends on the film conductivity and the interface conductance G together [C-005]. A first-principles study of SnS finds that "at room temperature heat is mainly carried by phonons with MFPs ranging from 1 to 30 nm" [C-004]; boundaries 82 to 813 nm apart would scatter few of them. [52] was not opened.

**Alternatives.** (1) Series interface resistance. If every film had the same conductivity κ₀ and the fit absorbed a fixed resistance R, the apparent value would be κ_app = d/(d/κ₀ + R). A straight-line fit of d/κ_app against d at 300 K gives κ₀ = 3.0 W m⁻¹ K⁻¹ and R = 1.3×10⁻⁸ m² K W⁻¹ and returns 2.04, 2.52, 2.84 and 2.88 against the reported 2.1, 2.5, 2.8 and 2.9; the same holds at 400 to 600 K, less well at 350 K (within 0.22) (`05_methods.md`, Topic 3). R is an ordinary size for one interface (about 80 MW m⁻² K⁻¹). The paper says TDTR can determine "interfacial thermal conductance" (p. 5) and that its error analysis covers "each sample layer" (p. 6), so an interface term was probably in the model; but no conductance is reported, and where a film is thermally thin the fit has "low sensitivity to Kz" [C-005]; whether the 82 nm film is cannot be judged without the modulation frequency. From what is shown the two readings cannot be told apart (P-23, P-24). (2) Microstructure differing between films (granular thin films, columnar thick ones in Fig. 1): not examined; no grain sizes are given.

**Standard practice.** Thermal resistance against thickness, reported interface conductances, sensitivity analysis [C-005] (P-8, P-23).

**Strongest reading.** The apparent, fitted conductivity is lower for thinner films. Whether the films' own conductivity changes with thickness is not shown, and a constant conductivity with one series resistance fits the data equally well.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 7 and Sec. 2 (interface conductances not reported); C-005; C-004
- **Would settle it:** the fitted Al/SnS and SnS/substrate interface conductances for each film, and a plot of total thermal resistance d/κ against thickness.
- **Summary:** A thickness-independent κ of 3.0 W/m/K plus one series interface resistance of 1.3e-8 m²K/W reproduces all four 300 K values; interface conductances are not reported.

### D-04: κ falls with temperature because of phonon-phonon scattering

**Check.** Every film curve in Fig. 7 falls from 300 to 600 K by a factor of 2.0 to 2.2 while T doubles, that is close to κ ∝ 1/T, the textbook signature of phonon-phonon (Umklapp) scattering above the Debye temperature; the first-principles study of SnS reports the same qualitative behaviour [C-004]. The reference attached, [55], concerns two-dimensional silicon and germanium by its record title, so the support is the data and general theory, not the citation. The caveat that the TDTR-fitted values depend on unreported inputs that also vary with temperature (A-08) applies, but the 1/T trend also matches the comparison curve.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fitted κ of every film falls roughly as 1/T between 300 and 600 K, as expected for phonon-phonon scattering.

### D-05: Phonon mean free paths in SnS

**Claim (verbatim).** "the phonons contributing most to thermal conductivity in SnS have mean free paths primarily distributed in the 10—300 nm range, with peaks typically concentrated between 50 and 150 nm." (Sec. 3, p. 12)

**Internal evidence.** By citation of [56] only; the paper contains no phonon calculation.

**Literature.** [56] could not be opened in this run (publisher and preprint hosts blocked); only its record was confirmed, a comparative study of monolayer, bilayer and bulk SnS [C-006]. Whether it gives these numbers, and for which of the three systems, is unknown. The one first-principles study of bulk SnS that was opened reports much shorter paths: "at room temperature heat is mainly carried by phonons with MFPs ranging from 1 to 30 nm and the MFP values corresponding to 50% κL accumulation are only ~5 nm", and concludes that "nanostructuring would be difficult to further decrease κL" [C-004]. That is an order of magnitude below the range claimed.

**Alternatives.** The numbers may come from the monolayer or bilayer results of [56], where in-plane mean free paths can be longer than in the bulk; this cannot be checked here.

**Standard practice.** A number imported from a calculation should be applied to the same system (P-27).

**Strongest reading.** Cannot be stated without the source.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Low
- **Basis:** paper: Sec. 3, p. 12 (by citation of [56] only); C-006; C-004
- **Would settle it:** the cumulative-conductivity-against-mean-free-path result of [56] for bulk SnS, quoted with its figure number.
- **Summary:** The cited source [56] could not be opened; the one first-principles study read gives 1-30 nm for bulk SnS, ten times shorter than claimed.

### D-06: The 82 nm film truncates the dominant phonons

**Claim (verbatim).** "The 82 nm film thickness effectively truncates the portion of phonons that contribute most to thermal conductivity, leading to a significant drop in thermal conductivity." (Sec. 3, p. 13)

**Internal evidence.** The inference combines Fig. 7 with the mean-free-path numbers of D-05. No measurement in the paper bears on phonon mean free paths.

**Literature.** If heat in SnS is "mainly carried by phonons with MFPs ranging from 1 to 30 nm" [C-004], an 82 nm boundary spacing leaves most of those phonons untouched, and the 23 to 36 % reduction seen for the 82 nm film is larger than film-surface scattering would produce. The premise from [56] could not be checked [C-006].

**Size check.** A simple series estimate for boundary scattering, κ_film/κ_bulk ≈ 1/(1 + Λ/d), needs an effective mean free path Λ of about 0.57 × 82 nm ≈ 47 nm to give the observed ratio of 2.1/3.3 = 0.64 at 300 K. That is roughly ten times the ~5 nm median of [C-004]; with Λ = 5 nm the same estimate gives a reduction of about 6 %.

**Alternatives.** Series interface resistance (D-03) reproduces the 82 nm value without any truncation; microstructural differences between the films. Neither is excluded.

**Standard practice.** As D-03 (P-8, P-23, P-27).

**Strongest reading.** The fitted κ of the 82 nm film is lower than that of the thicker films. The explanation by truncation of dominant phonons depends on mean-free-path numbers that could not be verified and that the opened calculation contradicts.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 7; Sec. 3, pp. 12-13; C-004
- **Would settle it:** a mean-free-path accumulation curve for bulk SnS from a source the reader can check, with the interface contribution separated as in D-03.
- **Summary:** The inference needs dominant mean free paths near 50 nm; the first-principles study read gives about 5 nm median for SnS, and interface resistance explains the drop equally well.

### D-07: Power factor compromised less than thermal conductivity by thinning

**Claim (verbatim).** "although thickness modulation significantly reduces thermal conductivity, electrical performance is not compromised to the same extent, as evidenced by the power factor results (Figure 5)." (Sec. 3, p. 11; Figs. 5, 7)

**Internal evidence.** The two figures show the opposite for the thinnest film. Relative to the 813 nm film, going to 82 nm changes κ by −28 % at 300 K (2.1 against 2.9) and −29 % at 600 K (1.0 against 1.4), and PF by −32 % (23.3 against 34.5) and −34 % (13.8 against 21.0); over all seven temperatures κ changes by −17 to −29 % and PF by −32 to −46 %, PF more than κ every time. Equivalently, in Fig. 8 the 82 nm film's ZT is below the 813 nm film's at every temperature. Going to 199 nm changes κ by −14 % at 300 and 600 K and PF by −14 % and −27 %; from 500 K its PF falls more than its κ (−21 to −36 % against −6 to −16 %), but at 400 and 450 K it falls less (−8 % against −14 % and −11 %), and there the 199 nm film has the higher ZT (0.61 against 0.57; 0.69 against 0.67). The 82 nm film has the lowest ZT of the four at four of seven temperatures and never the highest, and from 500 K both thinner films lie below both thicker ones.

**Literature.** None needed.

**Alternatives.** A different comparator. The preceding sentence (p. 11) also sets the films against "the bulk value", and against the comparison curve the 82 nm film's κ is reduced more (ratios 0.64 to 0.77) than its PF (0.73 to 0.86), which is why its ZT sits 2 to 17 % above the curve. Read that way the sentence holds; but it says "thickness modulation", and the comparator is a hole-doped crystal (B-02). Within the series, the κ error bars (±7 to ±10 %) and the missing PF uncertainty leave the differences at 300, 350 and 600 K unresolved; those at 450 to 550 K (PF −39 to −46 % against κ −19 to −29 %) exceed the error bars.

**Standard practice.** Text that matches the figures (P-18); ratios recomputed (P-17).

**Strongest reading.** Between 813 and 82 nm thinning reduces PF by a third to a half and κ by a sixth to a third, so PF/κ falls at every temperature. Only the 199 nm film below 500 K matches or betters the thick films' PF/κ.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5 against Fig. 7; Fig. 8 (82 nm below 813 nm at every temperature); Sec. 3, p. 11
- **Would settle it:** a table of PF, κ and their ratio for each thickness with uncertainties.
- **Summary:** From 813 to 82 nm PF falls 32-46 % while κ falls 17-29 % (Figs. 5, 7), and ZT is lower at every temperature (Fig. 8); only the 199 nm film below 500 K holds its PF/κ.

## Group D summary

- Verdicts: 2 Supported, 1 Partially Supported, 2 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-02, D-03, D-05, D-06, D-07
- Registry changes made in this phase: none
