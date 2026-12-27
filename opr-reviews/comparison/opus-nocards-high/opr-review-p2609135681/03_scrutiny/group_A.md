# Group A: Growth method and samples

### A-01: Film thickness 200 nm

**Check.** A profilometer measurement is stated, but no values or spread are given (P-5). The SEM cross sections (Fig. 3a–c, 100 nm scale bars) show films of roughly this thickness, so the stated nominal value is credible. Confirming 200 nm to better than about 20 % is not possible from the images.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-02: Power-density range

**Claim (verbatim).** "Depositions were carried out at power densities ranging from 3.18 W cm−2 to 4.82 W cm−2." (Sec. II, p. 2)

**Internal evidence.** The range conflicts with the paper's other statements. Table I gives "2.41 W cm−2 to 4.82 W cm−2". The Fig. 7 legend lists films at 2.41 W/cm² (n = 5), below the stated lower bound, and at 3.29 and 4.82 W/cm². The Fig. 8 legend lists 2.41, 3.29 and 4.39 W/cm²; 4.39 appears nowhere else. No 3.18 W/cm² film appears in any figure. The highest-R□ and highest-Tc films in Figs. 7–8 are the 2.41 W/cm² films (circles), so the value outside the stated range is the one some of the strongest results come from (P-15).

**Literature.** Not applicable.

**Alternatives.** The text value may be a typo for 2.41, and 4.39 may be a typo for 4.82. Nothing in the paper says which is right.

**Standard practice.** Growth parameters should be stated once and should match the figure legends (P-15).

**Strongest reading.** Films were grown at three or four power densities between 2.41 and 4.82 W/cm². The exact set cannot be fixed from the paper.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II p. 2; Table I; Fig. 7 legend; Fig. 8 legend
- **Would settle it:** a table listing every film with its power density, N2 flow, substrate temperature and R□

### A-03: Deposition-temperature range

**Claim (verbatim).** "Deposition temperature 300 C to 500 C" (Table I, p. 2)

**Internal evidence.** The text and figures describe films grown at room temperature (Fig. 3 caption: "grown at room temperature"; Fig. 7: "room-temperature sputtered ZrN films"; p. 5: "room–temperature deposited films") and at 250 °C (p. 5), as well as at 500 °C. Neither room temperature nor 250 °C lies in 300–500 °C. The Methods say only that "the substrate temperature for some samples was varied" (P-15).

**Literature.** Not applicable.

**Alternatives.** Table I may list only the heated runs, but it does not say so, and it omits 250 °C in any case.

**Standard practice.** Same as A-02 (P-15).

**Strongest reading.** Most films were grown at room temperature, and a few at 250 °C and 500 °C.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table I; Fig. 3 caption; Fig. 7 caption; Sec. III p. 5
- **Would settle it:** a corrected Table I and a per-film growth table

### A-04: IBAS increases Tc of NbN and TiN at room temperature

**Check.** Both cited works were read in full. Ref. 4 reports "a 10% increase in nominal critical temperature" for IBAS TiN grown at ≤30 °C [C-005]. Ref. 18 reports a "remarkable increase in the superconducting critical temperature" for room-temperature IBAS NbN [C-006]. The citation is accurate.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-05: IBAS demonstrated to enhance texture in NbN and TiN

**Claim (verbatim).** "Ion-beam assisted sputtering (IBAS) has previously been demonstrated to enhance film texture in NbN and TiN,4,18 and thus was chosen as the deposition method for ZrN." (Sec. III, p. 2)

**Internal evidence.** The paper presents no IBAS/non-IBAS comparison of its own for ZrN.

**Literature.** Ref. 4, which uses the same ion settings as this paper (100 eV, 0.5 A), states that the IBAS gain in Tc came "without noticeable variation in the lattice structure". It also states that these ion-beam settings "do no sufficiently promote any predominant orientation outside of TiN (111)" [C-005]. Ref. 18 reports "textured films containing predominantly cubic δ-NbN phase", but in the passages read it does not compare texture with and without the beam, and it attributes ion-induced texture to earlier literature [C-006]. See 04_references/ref_4.md and ref_18.md.

**Alternatives.** Not applicable (a citation claim).

**Standard practice.** A citation should report what the source found. For TiN, the source reports the absence of the texture effect at these settings.

**Strongest reading.** IBAS raised Tc in room-temperature TiN and NbN. Textured (111) or δ-NbN films were obtained, but enhancement of texture by IBAS is not shown in these sources.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-005; C-006
- **Would settle it:** an XRD texture comparison (rocking curves or pole figures) of ZrN grown with and without the ion beam

### A-06: Sheet resistance as the measure of disorder

**Claim (verbatim).** "Because electronic disorder, reflected in sheet resistance, is more consistent at quantifying the resulting film state, samples are organized and compared using electrical transport metrics." (Sec. III, p. 2)

**Internal evidence.** The statement is asserted, not shown. No independent measure of disorder is reported: no residual-resistivity ratio, no Hall carrier density, no XRD peak widths or crystallite size, no composition. R□ (presumably at room temperature; unstated) is used as the abscissa of Figs. 2, 3 and 7. That makes the later "correlation between T0 and disorder" (E-01, E-07) a correlation between two quantities taken from the same R(T) curves (P-12). From the paper's numbers, R□ = 52.8–1300 Ω/□ at 200 nm gives ρ ≈ 1.1–26 mΩ cm. That is roughly 90–2200 times the 12.0 µΩ cm reported for epitaxial ZrN [C-013], so the films are strongly disordered, granular or off-stoichiometric. R□ does not say which.

**Literature.** Ref. 19 reports that raising the N2 fraction changes ZrNx from nearly stoichiometric ZrN to "mixed phases composited of ZrN and α-ZrNx" [C-010]. That is a change of composition and phase, which R□ would also register.

**Alternatives.** R□ responds to stoichiometry, second phases, oxygen, grain-boundary transmission, porosity and thickness, not only to "disorder". Nothing in the paper separates these (P-7, P-27).

**Standard practice.** Disorder is normally quantified independently of the transport it is meant to explain: by kFl from resistivity and Hall density, by RRR, or by structural measures. A composition measurement is needed when N2 flow is the control knob (P-27, benchmark C-010).

**Strongest reading.** R□ is a convenient ordering parameter for these films. Its identification with "electronic disorder" is an assumption.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. III p. 2; Figs. 2, 3, 7; C-010; C-013
- **Would settle it:** Hall carrier density with kFl, and composition (N/Zr and O by XPS or RBS), for the films in Figs. 7–8

## Group A summary

- Verdicts: 2 Supported, 1 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-06 (E-06, E-07)
- Registry changes made in this phase: none
