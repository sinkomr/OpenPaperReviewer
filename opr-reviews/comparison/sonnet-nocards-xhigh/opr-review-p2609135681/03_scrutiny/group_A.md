# Phase 3: Group A (growth, samples and the nitrogen trend)

Date written: 2026-12-15. Passages and figures re-read for this group: Introduction (p. 1), Methods and Table I (p. 1-2), Fig. 1 (p. 2), Fig. 7 colour scale (p. 5), Fig. 8 (p. 5). Sources opened for this group: ref. 4 and ref. 18 (full text, see `04_references/ref_4.md` and `ref_18.md`), ref. 19 (abstract), ref. 21 (abstract), ref. 29 (record only). Checklist items are cited by their Phase 1 number.

### A-01: IBAS raises Tc of NbN and TiN (citation)

**Check.** The two cited papers report room-temperature IBAS of TiN (ref. 4, "a 10% increase in nominal critical temperature") and NbN (ref. 18, "remarkable increase in the superconducting critical temperature") against conventional reactive sputtering, both read in full [C-001, C-002]. The statement is applied within the conditions of the sources (room-temperature deposition, same ion energy and current). Nothing in the paper depends on it beyond motivation.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-02: IBAS has been "demonstrated to enhance film texture" in NbN and TiN, hence the choice of method

**Claim (verbatim).** "Ion-beam assisted sputtering (IBAS) has previously been demonstrated to enhance film texture in NbN and TiN, … and thus was chosen as the deposition method for ZrN." (Results and Discussion, p. 2)

**Internal evidence.** Citations only. The paper's own XRD (Fig. 2) has no non-IBAS ZrN film for comparison, so the paper cannot show an IBAS texture effect for ZrN either.

**Literature.** Ref. 4 (TiN), whose ion settings (100 eV, 0.5 A) are the ones used here, says that at these settings the beam does "no sufficiently promote any predominant orientation outside of TiN (111)", attributes the (111) preference to the Ar-N2 gas composition, and reports the Tc gain "without noticeable variation in the lattice structure" [C-001]. Ref. 18 (NbN) reports X-ray patterns of IBAS films with predominantly cubic delta-NbN and mentions texture, but only as general background for ion bombardment and with no conventional film shown beside it [C-002]. Neither paper shows IBAS enhancing texture relative to conventional sputtering.

**Alternatives.** The motivation could equally be the Tc gain (A-01), which the sources do support, or simply the group's established IBAS process. The sentence itself, not the choice of method, is what fails.

**Standard practice.** A texture claim needs a conventional-sputtering control grown alongside (P-6). None is shown here or in ref. 4.

**Strongest reading.** IBAS has been reported to raise Tc of NbN and TiN at room temperature; ref. 18 describes textured NbN films; ref. 4 reports no orientation change at the same ion settings.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001; C-002
- **Would settle it:** A side-by-side XRD (rocking-curve or pole-figure) comparison of IBAS and conventionally sputtered films of one nitride at the same settings, or a citation that reports one.

### A-03: sheet resistance as the measure of electronic disorder

**Claim (verbatim).** "Because electronic disorder, reflected in sheet resistance, is more consistent at quantifying the resulting film state, samples are organized and compared using electrical transport metrics." (p. 2)

**Internal evidence.** Asserted. All films have the same thickness (200 nm, profilometer), so R□ is proportional to resistivity and is a legitimate ordering variable. The paper never says at what temperature R□ is quoted (Fig. 1 normalises to R at 90 K; Fig. 2, 3 and 7 give R□ without a temperature), and R□ of a film whose resistance rises on cooling depends strongly on that temperature. "More consistent" is not compared with any alternative measure (composition, linewidth, density).

**Literature.** No source is given.

**Alternatives.** Resistivity changes in nitride films also come from stoichiometry, oxygen, phase mixtures and voids, none of which is measured (P-7, P-29). R□ ranks films; it does not show which kind of disorder they carry.

**Standard practice.** Ordering by R□ at a stated temperature is routine. Calling it "electronic disorder" without composition or residual-resistivity data is an assumption (P-5, P-7).

**Strongest reading.** R□ (at an unstated temperature) is a convenient ordering variable for same-thickness films; that it measures disorder is assumed.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 2 (Methods: thickness 200 nm; Figs. 2, 3(d), 7 give R□ with no temperature)
- **Would settle it:** State the temperature at which R□ is quoted and add a composition measurement (N/Zr by XPS or RBS) for the same films.

### A-04: measurement range "300 K to 3 K"

**Check.** The paper's own figures show lower temperatures: the Fig. 1 caption gives a cryostat base of 1.68 K, the Fig. 4(a) data start near 1.8 K, Fig. 6 mentions 1.9 K, and about 12 of the 17 symbols in Fig. 8 have Tc below 3 K (values read from the plot, approximate), which cannot be found unless the film was measured below 3 K. The sentence is wrong for those films and incomplete for the rest.

- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 1 caption (base temperature 1.68 K); paper: Fig. 8 (Tc values 2.1 to 3.8 K); paper: Fig. 4(a)
- **Would settle it:** A table of films with the temperature range measured for each.

### A-05: power densities "3.18 W cm-2 to 4.82 W cm-2"

**Check.** Table I gives 2.41 to 4.82 W cm-2, the Fig. 7 legend lists 2.41, 3.29 and 4.82, and the Fig. 8 legend lists 2.41, 3.29 and 4.39. Dividing the powers 110, 145, 150, 200 and 220 W by the 3 in target area (45.6 cm2) gives 2.41, 3.18, 3.29, 4.39 and 4.82 W cm-2, so five values are in use and the text range omits 2.41 W cm-2, a value used for the most resistive films in Fig. 7. The Fig. 7 legend (4.82) and the Fig. 8 legend (4.39) also disagree for the same kind of symbol.

- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Table I; paper: Fig. 7 legend; paper: Fig. 8 legend
- **Would settle it:** A table of films with power, N2 flow, temperature and R□.

### A-06: Table I deposition temperature "300 C to 500 C"

**Check.** The Fig. 3 caption says the imaged films were grown at room temperature; the text (p. 4-5) describes room-temperature films, films at 250 C and films at 500 C, and Fig. 7 is for "room-temperature sputtered" films. A range of 300 to 500 C excludes all of them except the 500 C film.

- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Table I; paper: Fig. 3 caption; paper: p. 5 (room temperature, 250 C and 500 C films)
- **Would settle it:** Correct Table I to list the temperatures used.

### A-07: nitrogen flow raises R□, suppresses Tc and makes conduction non-metallic (H-2)

**Claim (verbatim).** "Increasing nitrogen flow drives an increase in sheet resistance, suppression of superconducting transition temperature, and non-metallic conduction." (Abstract; p. 2, Fig. 1)

**Internal evidence.** Fig. 1 shows one trace per flow. Read from it: Tc(midpoint) about 2.9, 2.8 and 2.6 K at 1.1, 1.5 and 2 sccm; no transition above 1.68 K at 3 sccm; a transition near 0.1 to 0.2 K at 4 sccm (resistance rising on cooling above 1.2 K); no transition and R rising to about 6 times R(90 K) at 6 sccm. R(5 K)/R(90 K) rises from about 1.1 to about 1.6. Fig. 7's colour scale shows that p(N2) and R□ rise together within the 4.82 W cm-2 set but not across power densities: the three 2.41 W cm-2 films have R□ of 600 to 770 Ω/sq at p(N2) of 0.03 to 0.07, while 4.82 W cm-2 films at p(N2) of 0.08 are near 130 Ω/sq. Only normalised resistance is plotted in Fig. 1, so the absolute R□ increase with flow is carried by Fig. 7 only. The caption's remark that the 3 sccm sample "shows the onset of a transition" is not visible in the plotted trace.

**Literature.** The trend is the usual one for reactively sputtered nitrides; ref. 19 (abstract) reports the ZrNx structure moving from stoichiometric ZrN to a mixed ZrN and glassy alpha-ZrNx as the N2 fraction rises [C-003]. Ref. 29 is titled as a superconducting dome against nitrogen concentration in ZrNx and could be opened only as a record, so a non-monotonic Tc at lower flows than studied here cannot be excluded [C-006].

**Alternatives.** Power density and substrate temperature also changed between films, and the traces' growth conditions are not stated, so flow may not be the only variable in Fig. 1. Nothing in the paper rules this out except the colour structure of Fig. 7.

**Standard practice.** A table of films with flow, power, temperature and R□ (P-19) would make this checkable. The qualitative trend does not need more.

**Strongest reading.** At fixed ion-source and deposition settings, higher N2 flow gives higher R(T)/R(90 K), lower Tc and non-metallic R(T); this is shown by single films, and the dependence on R□ is confounded with power density.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-08: controlled tuning from superconducting metal to insulator (H-1)

**Claim (verbatim).** "Variation of growth conditions enables controlled tuning from disordered metallic and superconducting behavior to insulating transport." (Abstract; Conclusion, p. 5)

**Internal evidence.** Fig. 1 (six single films) and Fig. 7 (25 room-temperature films) show that growth conditions move R□ over roughly 14 to 770 Ω/sq and Tc from about 3.8 K to below 0.1 K, and Fig. 6 (three films) shows a different T-dependence at 250 and 500 C. "Insulating" is not demonstrated: the 6 sccm film of Fig. 1 saturates at about 6 times R(90 K) below 0.1 K instead of diverging, no hopping analysis is applied to it, and the VRH analysis (D-04) is on weakly temperature-dependent films whose resistance changes by about 15 percent between 50 and 5 K (Fig. 5). "Controlled" is not shown either: the 4 and 6 sccm traces coincide within the line width from 1.3 to 5 K, one flow gives a superconductor and the other an upturn, no repeat films per condition are reported, and the colour structure of Fig. 7 shows R□ is not a single function of p(N2).

**Literature.** Refs. 19 and 28 report structural and Tc trends with nitrogen fraction and growth temperature [C-003, C-005]; neither shows a superconductor-insulator tuning.

**Alternatives.** The same data would arise from uncontrolled drift between runs (target nitridation state, ion-source condition). A reproducibility check would exclude this and none is reported (P-19).

**Standard practice.** A tuning claim needs the film list, repeats at fixed conditions and a stated criterion for insulating behaviour, such as divergent R(T) at the lowest temperature (P-6, P-19).

**Strongest reading.** Nitrogen flow, power and substrate temperature change the sheet resistance and Tc of 200 nm IBAS ZrN films from superconducting metals (Tc about 2 to 4 K) to films with resistance that rises on cooling; reproducibility and a true insulating state are not shown.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Fig. 1; paper: Fig. 7; paper: Fig. 5
- **Would settle it:** A table of all films (flow, power, temperature, R□ at fixed temperature, Tc, lowest temperature measured), with repeat films and R(T) to the lowest temperature for the most resistive film.

### A-09: agreement with "established reports" of disorder-driven transport (citation)

**Claim (verbatim).** "we identify the trend of increased nitrogen flow leading to more resistive, insulating behavior accompanied by a suppression of Tc, consistent with established reports of disorder-driven transport evolution in nitride films" (Section III, p. 2)

**Internal evidence.** Fig. 1 shows the trend; the claim of agreement with prior work is by citation.

**Literature.** Ref. 19 (abstract) reports structure, hardness, adhesion and corrosion against N2 fraction, with no electrical transport or Tc [C-003]. Ref. 21 (abstract) is a TiN ellipsometry study of resistivity and grain-boundary scattering against ion energy and substrate temperature, with no Tc or hopping [C-015]. Refs. 1 and 22 (the same paper, ZrN electrical characteristics) could be opened only as a record [C-014]. None of the opened abstracts reports a Tc or hopping trend in ZrN, so "established reports of disorder-driven transport evolution" in ZrN is not documented by what could be read; the full texts could not be opened.

**Alternatives.** Not applicable (a citation claim).

**Standard practice.** A citation for a comparison should report the compared quantity (P-6).

**Strongest reading.** Refs. 19 to 22 are on structure, resistivity and optical properties of Zr and Ti nitrides against nitrogen content and temperature; that they report Tc or hopping trends is unconfirmed.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-003
- **Would settle it:** The full texts of refs. 1/22 and 19/20, checked for resistivity and Tc against N2 fraction.

## Group A summary

- Verdicts: 2 Supported (A-01, A-07), 3 Partially Supported (A-03, A-08, A-09), 1 Unsupported (A-02), 3 Contradicted (A-04, A-05, A-06), 0 Cannot Evaluate (9 claims)
- Claims that other groups depend on: A-07 (D-08, A-08), A-08 (F-01, F-02, F-03).
- Registry changes made in this phase: none.
