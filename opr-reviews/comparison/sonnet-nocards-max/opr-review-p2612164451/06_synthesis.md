# Review of "Giant Rashba-type spin splitting and high-mobility transport at the SrTaO3/SrTiO3 heterointerface"

| | |
|---|---|
| Paper | arXiv:2612.16445, version v1 (submitted 10 December 2026); 24-page PDF, main text and references on pp. 1 to 14, supplementary material on pp. 15 to 24 |
| Notices on the paper | none found (the arXiv landing page was opened in this run: no correction, expression of concern or retraction, no ancillary files) |
| Review | standard; 2026-12-15 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 (commit e9d91da), skill entry, modified for a controlled comparison: the technique and claim checklist cards were removed and only the seven core cards were used (see Appendix C) |
| Model | Sonnet 5.5 (claude-sonnet-5-5); effort: max |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper grows SrTaO3 (STA) films of 8.3 to 56.8 nm on SrTiO3 (STO) by pulsed laser deposition and reports a very low low-temperature resistivity (about 1e-8 ohm cm, residual resistivity ratio 3897), a positive magnetoresistance of about 1200 % at 2 K and 9 T, a non-linear Hall effect that is fitted with three conducting channels and assigned to a "hole-like interfacial two-dimensional gas (2DEG)" of mobility about 3000 cm2 V-1 s-1, and a low-field magnetoconductance cusp that is fitted with the Hikami-Larkin-Nagaoka (HLN) weak-antilocalization expression and converted into a "giant interfacial Rashba spin-orbit coupling parameter" of 1.2e-12 eV m, said to be among the largest at oxide interfaces. What holds is the growth and structure of the films, the low resistivity, the large magnetoresistance of the thinnest film, the non-linear Hall response and the existence of a low-field cusp. What does not hold is the interpretation placed on them. The two fits that carry the headline results are used outside their conditions and fail the paper's own consistency checks; no control separates film, substrate and interface; no measurement resolves a spin splitting; and the paper's own Fig. 5(d) places the Rashba value fifth among seven oxide systems. The single most important reason is that the quantities attributed to the interface are not shown to belong to it: the fitted 2DEG carries about 0.05 % of the measured conductance, and the Rashba value is derived from a fit that needs a prefactor of about 1e6 and changes the conductance of the whole film by 45 to 90 %.

**In plain language.** The authors made very clean thin films of a metal oxide on a crystal base and measured how their electrical resistance changes with temperature and magnetic field. The films conduct very well and their resistance rises strongly in a magnetic field; those facts are shown. The paper goes on to say that a sheet of fast electrons sits at the boundary with the base crystal and that this sheet has an unusually strong spin-orbit effect. The measurements do not show that. The numbers come from curve fits that do not match the conditions of the experiment, the film itself and the base crystal also carry current, and no measurement looks at the spin directly. The strong claims are therefore not established, although the films are interesting and the data are a sound starting point.

## 2. What the paper establishes

The following stand on the evidence in the paper, with the limits stated in the Phase 3 files.

- **Growth and structure (A-01, A-05, A-07, A-08; in part A-03, A-06).** The films are c-axis oriented epitaxial SrTaO3 on SrTiO3 with no other reflections at the sensitivity of the scan (A-05); the film that was mapped has the in-plane lattice constant of the substrate (A-01, a = 3.908 angstrom against 3.905); the c-axis length falls as the growth pressure rises (A-07); the surface is smooth, with rms roughness below 1 nm (A-08); c is nearly constant across thickness (A-03) and the rocking-curve widths are narrow (A-06), though the comparison with the best values in [30] is loose.
- **Composition (A-10; in part A-11).** The Ta4+ fraction from the XPS fit rises from 5.7 to 10.7 % as the growth pressure falls from 3e-3 to 3e-5 torr (A-10), and for the one film with Hall data one electron per Ta4+ ion matches the Hall density within 20 % (D-02, in part).
- **Resistivity (B-01; in part B-03 to B-05).** The nominal low-temperature resistivity is of order 1e-8 ohm cm with a residual resistivity ratio of 3897 at the optimum, the same order as the earlier STA/STO report [C-001] (B-01); resistivity depends very strongly on the growth pressure (B-02, in part).
- **Hall effect at high temperature (D-01; D-03 in part).** From 100 to 300 K the Hall resistance of the 11.4 nm film is linear with a negative slope, so electron-like carriers dominate the Hall response; the share of the substrate and of a 2DEG at these temperatures is not estimated (D-03).
- **Magnetoresistance and Hall non-linearity (C-01, E-01; in part D-04, B-06).** The 11.4 nm film shows a positive magnetoresistance of about 1225 % at 2 K and 9 T, and the thicker films show 177 to 340 % (C-01); a sharp linear cusp appears near zero field in the low-temperature magnetoresistance of several films (E-01); the low-temperature Hall curve of the 11.4 nm film is non-linear and needs carriers or bands of both signs (D-04); and conduction is not uniform over the nominal thickness (B-06).
- **Order of magnitude of the Rashba comparison (F-03, in part).** A spin-orbit parameter of order 1e-12 eV m is the order that earlier work reports for STA on LSAT and SrNbO3 films [C-002, C-003].

Methods done well, described as what the paper shows: the reciprocal space map, the phi-scan and the sweep of growth conditions are standard and correctly read; the XPS fit constraints (equal widths, fixed 4:3 doublet ratio, C 1s energy scale) are stated; the symmetrisation of the magnetoresistance and the antisymmetrisation of the Hall resistance are stated; the supplement contains every item the text points to; and the paper itself acknowledges that an oxygen-deficient substrate conducts in parallel (Sec. III.B, p. 5). No claim was placed in tier 3: the values reported (a mobility near 3000 cm2 V-1 s-1, a Rashba parameter near 1e-12 eV m, a magnetoresistance near 1200 %) lie inside the ranges that the cited work already reports.

## 3. Main problems

### 3.1 Critical

**3.1.1 The three-channel Hall fit does not establish a high-mobility hole-like interfacial 2DEG (D-06, D-09; with D-04, D-07, D-08, D-10 to D-12 and G-04 depending on it).** The fit adjusts three free parameters (2DEG density and mobility, substrate density) to a single smooth curve, R_xy(B) of one film, with three other parameters fixed (film density and mobility at their 300 K values, substrate mobility at about 1000 cm2 V-1 s-1), and gives no residuals or uncertainties. The "hole-like" sign of the 2DEG is set by hand in Eq. (4), so it is an input and not a result. The fitted channels fail the paper's own data: their zero-field sheet conductance is 0.10 S against about 32 S measured (about 310 times too small), their 9 T magnetoresistance is 35 % against 1220 % measured, the fixed film mobility is about 3250 times lower than the film's own resistivity implies at 2 K (about 8e4 cm2 V-1 s-1 at constant density), and the fitted 2DEG would carry about 0.05 % of the measured conductance. The text also misdescribes Fig. 6(d): n_2DEG at 20 K is 3.0 (11.4 nm) and 4.4 (32.5 nm) times its value at 2 K, and does not show a "slight decrease with cooling" (D-08). Evidence: Fig. 6(a), 6(c), 6(d), Eqs. (3) and (4), Fig. 3(c), Fig. S9. A source for the method needs at least as many independent features in R_xx(B) and R_xy(B) as there are free parameters (four free parameters need four polynomial features) [C-011]; the earlier STA/STO study reduced six parameters to three with independent data from STA on insulating GdScO3 and called its own result semi-qualitative [C-001]. What would resolve it: a joint fit of R_xx(B) and R_xy(B) with bounded parameters and uncertainties, thickness and angle dependence, and films on an insulating substrate and on bare STO measured the same way.

**3.1.2 The weak-antilocalization analysis is applied outside the conditions of the HLN expression (E-02, E-03; with E-04 to E-11 depending on it).** The fit needs a prefactor of about 1e6 (9e5 for the 22.3 nm film, 2.5e6 for the 11.4 nm film) where the theory, written in units of e2/(pi h) = 1.2e-5 S, has a prefactor of order one [C-007, C-006]; the fitted change of conductance is 45 to 90 % of the whole film conductivity, the size of a classical magnetoconductance; the paper's own transport gives mean free paths of 250 nm to 23 micrometres against fitted coherence lengths of 30 to 35 nm and a characteristic field B_e of 2 to 3 mT or less, while the fit runs to 5 T, so it lies outside the diffusive regime that the benchmark studies required [C-007, C-008]; and l_phi falls below the film thickness above about 15 K, so the two-dimensional form is not shown to apply. Four free parameters describe smooth monotonic curves and the sub-0.5 T window in which weak antilocalization would sit is a few percent of the plotted axis (E-04). The justification of the prefactor as "commonly observed in multi-channel 3D conductors" has no source (E-03). Evidence: Fig. 5(a), Eq. (2), Fig. S8. What would resolve it: a fit of the sub-0.3 T window in units of e2/(pi h) with an order-one prefactor, residuals and uncertainties, field-angle dependence, and a comparison with a model without the quantum terms.

**3.1.3 The Rashba parameter and the "observation of giant Rashba spin splitting" are not established, and are not placed at the interface (F-02, F-06, F-07).** The conversion alpha_R = hbar^2/(2 m l_SO) is given without a mass; 1.2e-12 eV m needs about 2.8 m0 for l_SO = 11.5 nm (the mass used in [30] and [59] but never stated here), and over the plotted l_SO (4.0 to 12.1 nm) the relation gives 1.1 to 3.4e-12 eV m, a factor of three that one number hides (F-01, F-02). The input B_SO comes from the fit of 3.1.2, and the spin-relaxation mechanism is not tested against the scattering time as in [C-003]. No measurement in the paper resolves a spin splitting; the splitting 2 alpha k_F (about 3 meV for the 2DEG, 9 meV for the film) is never given (F-06). The fitted magnetoconductance is that of the whole film: a sheet change at 5 T of 31 S (11.4 nm film) and 19 S (32.5 nm film) against fitted 2DEG conductances of 0.016 S and 0.012 S, a ratio of 1500 to 2000 (the 22.3 nm film of Fig. 5(a) changes by 11 S, 45 % of its zero-field conductance); l_SO is 11.4 to 12.1 nm at 2 K in all four films, so thickness does not separate interface from film; and [30] obtained 0.88 to 1.7e-12 eV m on insulating LSAT, where no STO interface exists [C-002] (F-07). What would resolve it: a direct probe of the splitting (spin-resolved photoemission, quantum-oscillation beating, gate dependence) or a valid weak-antilocalization analysis with a second independent line of evidence, a stated mass and mechanism test, and films on an insulating substrate and on bare STO.

**3.1.4 The ranking among oxide interfaces is contradicted by the paper's own figure, and the platform conclusion follows from the unsupported results (F-05, G-04).** In Fig. 5(d) STA/STO (1.2e-3 eV nm) is the fifth of seven oxide systems, below CaZrO3/STO (1.2e-2), EuO/KTO (9e-3), Al/KTO (7e-3) and LaAlO3/STO (2e-3). No table of benchmark values, methods, temperatures or uncertainties is given. The sources that the paper cites place 1e-12 eV m among, not above, oxide-interface values: [49] reports 12 to 15e-12 eV m for CaZrO3/STO [C-015], [59] calls its own values "comparable to or smaller than" those of oxide heterointerfaces [C-003], and [30] calls its STA values comparable to LAO/STO [C-002]. The closing sentence of the abstract, that the results "establish STA/STO as a high-mobility platform with exceptionally strong spin-orbit coupling", rests on 3.1.1 to 3.1.3 and on no device-relevant measurement (G-03). What would resolve it: a benchmark table with sources and conditions and a corrected statement of rank, together with the resolution of 3.1.1 to 3.1.3.

### 3.2 Major

- **Parallel channels (B-06).** The sheet resistance is nearly independent of thickness from 11.4 nm upward (0.027 to 0.047 ohm at 2 K) and n times t is the same for the two films with Hall data (about 2.2 to 2.8e15 cm-2), so conduction is not uniform over the nominal thickness; the location of the extra channel (interface, substrate or a layer inside the film) is not shown. A bare-STO substrate or a film on an insulating substrate would show it.
- **Non-linear Hall response (D-04).** A response that bends below a straight line needs a component of opposite sign, but separate spatial channels are not shown, and the response is shown for one film; alternatives are multiband conduction in the film itself and inhomogeneity. Thickness and angle dependence would help.
- **Mobility comparison with LAO/STO (D-11).** The source cited for LAO/STO reports mobilities exceeding 10 000 cm2 V-1 s-1 [C-004], more than three times the value the paper calls an order of magnitude higher; [14] reports 100 000 for strained SrNbO3 [C-018]. A like-for-like comparison at equal temperature and density is needed.
- **Fit quality (E-04).** "Accurately fits" cannot be judged from smooth curves with four free parameters, no residuals and no uncertainties.
- **Conversion to a Rashba parameter (F-01).** The mass is unstated and the mechanism untested (see 3.1.3).

## 4. Minor and cosmetic points

- A-02: the strain of -2.5 % uses a calculated bulk lattice parameter (4.007 angstrom, [33], not verified here) and is the upper end of a range of -1.7 to -2.5 % that follows from other values [C-001, C-002].
- A-03: error bars in Fig. S4 are drawn but not defined; the mapped film's c = 4.046 angstrom lies outside the 4.02 to 4.04 angstrom range quoted; the caption gives the thickness range as 8.6 to 56.2 nm against 8.3 to 56.8 nm in the text.
- A-04: a critical thickness of about 80 nm is attributed to [30], which gives none for STA on STO (its films, on LSAT, degrade above 38 to 42 nm) [C-002].
- A-06: the rocking curve (0.08 degrees) is six times narrower than the best of [30], so "comparable" is loose; in Fig. 1(a) the STA peaks are about 2 to 3 degrees wide in 2theta.
- A-09 and A-11: the XPS survey of one film gives no atomic ratios and cannot show stoichiometry or phase purity; pressure is called a "precise" control of the carrier density although Hall data exist at one pressure only, and between 3e-4 and 3e-5 torr the Ta4+ fraction changes by 1.35 while the resistivity changes by 2.6 to 4.7 orders.
- A-12: the text has the direction of c against growth temperature the wrong way round (Fig. S4(b) shows c rising as Td falls); A-13: the reading of c as improved crystallinity has no measure behind it.
- B-02, B-03 and B-04: the pressure effect is five orders in the text, four orders in the caption and 4.7 (2 K) or 2.6 (300 K) orders in the figure; RRR is a rough guide to defects; the optimum is at the edge of the explored conditions, and the pressure range in Sec. II (1e-5 to 1e-3 torr) differs from the one used in the results (3e-5 to 3e-3 torr).
- B-05: the stated downward trend of resistivity with thickness fails at 8.3 nm.
- B-07: the film grown at 3e-4 torr rises by about 25 % on cooling, against "complete absence of any low-temperature resistivity upturns".
- B-08 and B-09: the main-text rho0, A and B are not a row of Table S1; the table reproduces the plotted 250 K resistivity for three of six films; the fit range is 2 to 200 K in the text and 2 to 250 K in Sec. S5; the fifth film is labelled 44.6 nm in Table S1 and Fig. S7 but 41.2 nm elsewhere; the crossover A/B is 17 to 19 K for three films, and the cited source assigns a T-squared law to electron-phonon scattering [C-010].
- C-02 to C-05: the "tenfold" increase is 3.6 to 6.9 from the paper's own panels; magnetoresistance is shown for four of six films; the earlier values cited are 30 to 800 times larger ([28] about 4e4 %, [43] up to 1.5e5 %); no data above 50 K and no Kohler plot support the parabolic-magnetoresistance statement.
- D-02, D-05, D-07, D-10 and D-12: the roughly 2e21 cm-3 is the value of one film (0.7e21 for the 32.5 nm film); [28] proposes the 2DEG from band alignment and a semi-qualitative fit and did not measure it; the substrate density is compared with a range of four orders of magnitude; the "maximum" mobility of the 32.5 nm film (2920) is below the 11.4 nm value (3050); [29] gives 430 and [65] more than 60 000 cm2 V-1 s-1, neither comparable.
- E-05 to E-11: the fitted fields extend above the LAO/STO values of [55]; B_SO has spikes of 10.1 and 5.1 T at 12 K; the l_phi(T) curves fall as T to the power -0.75 to -0.9 and not -0.5; a coherence length above the thickness does not demonstrate film quality; assignment to electron-electron dephasing is not shown.
- F-03 and F-04: the comparison with SrNbO3 is numerically fair, but "exceeds values reported in other metallic oxide thin films" fails against the SrNbO3 value and the STA range of [30]; the "SrNbO3/STO" point of Fig. 5(d) conflicts with [59] (films on LSAT) and [59] is not in the caption's source list.
- G-01, G-02, G-03 and G-05: [30] does not concern the substrates named; the direct metallic coupling shunts rather than gives access to the interface; no spin-charge conversion or non-linear transport is measured; the first sentence of the abstract gives no source for the "major experimental challenge".
- Presentation: [28] and [37] are the same record; "Structral" and "ALO/KTO" are typing errors; the scale bar of Fig. 1 (0.5 micrometre) differs from its caption (3 micrometres); panels (c) and (d) of Fig. 6 are swapped in the text.

## 5. Concerns raised at intake

Not applicable: this was a standard review and no concerns were given at intake.

## 6. References

All 65 references are cited in the text. The record check matched every reference that carries an identifier; [39] and [40] have none and were not checked, and [28] and [37] are the same record. Details are in `04_references/` and `01_checklist_and_references.md`.

- **Read in full:** [28]/[37] (C-001), [30] (C-002), [59] (C-003), [55] (C-006), [56] (C-007), [57] (C-008), [41] (C-009), [42] (C-010) and [61] (C-011). In each case except [42] the paper's use is supported only in part: [28] proposes the 2DEG and a semi-qualitative three-carrier fit, and reports a far larger magnetoresistance (about 4e4 %) and a larger RRR (near 1e4) than the paper; [30] and [59] give Rashba values of the same order but on insulating LSAT, and [30] has no 80 nm critical thickness; [55] to [57] describe the weak-antilocalization regime, fields and prefactor that the paper's fit does not meet; [41] gives A of the order of Table S1 and not of the main text and warns of conducting SrTiO3 substrates; [61] sets the condition on the number of fitted parameters. [42] contradicts the use for the T-squared term, because it assigns such a law to electron-phonon scattering (C-010).
- **Abstract level:** [31] (C-004, with its corrigendum C-005, which changes no number) contradicts the mobility comparison; [43], [29], [65] and [14] (C-013, C-014, C-017, C-018) give magnetoresistance and mobility values that are not "comparable" to the paper's; [63] (C-016) reports doped-STO mobilities up to 22 000 cm2 V-1 s-1, which are not tied to the fixed substrate mobility of 1000; [49] (C-015) places CaZrO3/STO above STA; [45] (C-019) could not be read beyond its abstract, so no verdict on the paper's use of it is given. [32], [38], [58], [60], [62] and [64] (C-023, C-020, C-021, C-022, C-025, C-026) were looked up at abstract level while scrutinising claims; the abstracts of [62] and [64] give no mobility or density and so neither support nor contradict the fixed substrate mobility attributed to [62].
- **Could not be verified:** [33] (C-024, bibliographic record only; the publisher page could not be opened) and the erratum to [61] (C-012, record only; the journal page refused the request).

Citation verification: partial. The two unverified sources are C-012 and C-024. The statements resting on them are the bulk lattice parameter behind the strain value (A-02, kept as Partially Supported, Minor; the one-electron-per-cell density of D-02 and A-10 uses the same value, and no conclusion there changes with the LDA value of 3.971 angstrom) and the possibility that the erratum to [61] changes the condition on the number of fitted parameters that D-06 and D-09 take from [61] (not known; the verdicts of D-06 and D-09 rest on the paper's own numbers as well). No verdict of Contradicted and no severity of Critical rests on an unverified source.

## 7. Methods

Nine topics were assessed in `05_methods.md`. Sound or mostly sound: growth and structural characterisation (Topic 1), XPS fitting constraints (Topic 2, with gaps in background and uncertainty), the measured resistivity and magnetoresistance of the films (Topics 3 and 4). Gaps: the interpretation of the resistivity fits (Topic 3), contact and geometry documentation (Topic 4), the weak-antilocalization analysis (Topic 5), the conversion to a Rashba parameter and the benchmark comparison (Topic 6), the multi-carrier Hall fit (Topic 7), the missing controls, replication and uncertainty (Topic 8), and data and code availability (Topic 9). Of the 30 checklist items, 27 depart from the card, two cannot be judged from the detail given (P-5, P-22) and one is met as far as page images show (P-18); one card item (randomisation or blinding) was dropped in Phase 1 as not applicable. No verdict changed in Phase 5.

## 8. What would settle the open questions

Most decisive first. Items 1 to 5 are the smallest set that would resolve the Critical findings.

1. A film of the same growth on an insulating substrate (for example LSAT or GdScO3) and a bare STO substrate with the same thermal history, measured in the same way (R_xx, R_xy and magnetoresistance from 2 to 300 K): it separates film, substrate and interface (D-09, F-07, G-04, B-06).
2. A joint fit of R_xx(B) and R_xy(B), or a mobility-spectrum analysis, with bounded parameters and uncertainties and with the film parameters measured rather than fixed, shown to reproduce the zero-field conductance and the magnetoresistance (D-06, D-09, D-04).
3. A weak-antilocalization analysis in the diffusive regime: the sub-0.3 T window in units of e2/(pi h) with an order-one prefactor, residuals, uncertainties and field-angle dependence (E-02, E-03, E-04, F-02).
4. A direct probe of the spin splitting, or at least a second independent line (gate dependence, quantum-oscillation beating, spin-resolved photoemission), together with a stated mass and a test of the spin-relaxation mechanism (F-01, F-02, F-06).
5. A benchmark table for Fig. 5(d) and for the mobility comparison with sources, methods and conditions, and a corrected statement of rank (F-05, D-11, F-03, F-04).
6. Disclosures and corrections: one set of fit values with uncertainties, the magnetoresistance of all films to 300 K, repeat samples, the raw data and the fitting scripts, and the corrected text of A-12, B-02, B-07, C-02, D-08 and E-10.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: giant positive magnetoresistance approaching 1200 % at 2 K and 9 T | established (for the 11.4 nm film; the other films show 177 to 340 %, and the value is far below earlier STA/STO values) |
| D-09: a high-mobility hole-like interfacial 2DEG of about 3000 cm2 V-1 s-1 | not established |
| E-02: a pronounced weak-antilocalization effect | not established (a low-field cusp is shown, E-01; its identification is not) |
| F-02: a giant interfacial Rashba parameter of 1.2e-12 eV m from the HLN analysis | not established |
| F-05: one of the largest Rashba values among oxide interfaces | contradicted (by Fig. 5(d) and the cited sources) |
| F-06: observation of giant Rashba spin splitting | not established |
| F-07: experimental determination of the Rashba parameter at the STA/STO interface | not established |
| G-04: STA/STO established as a high-mobility platform with exceptionally strong spin-orbit coupling | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Coherent strain from the reciprocal space map | 1 | Supported | none | Medium |
| A-02 | Compressive strain of about -2.5 % | 1 | Partially Supported | Minor | Medium |
| A-03 | Constant c across thickness taken as full strain | 1 | Partially Supported | Minor | Medium |
| A-04 | Critical thickness of about 80 nm attributed to [30] | 1 | Unsupported | Minor | High |
| A-05 | Phase-pure c-axis epitaxy from theta-2theta | 1 | Supported | none | Medium |
| A-06 | Rocking-curve width of 0.08 degrees compared with the best in [30] | 1 | Partially Supported | Minor | Medium |
| A-07 | c decreases with rising oxygen pressure | 1 | Supported | none | High |
| A-08 | Sub-nanometre roughness | 1 | Supported | none | Medium |
| A-09 | XPS survey taken to show stoichiometry and no secondary phases | 1 | Unsupported | Minor | High |
| A-10 | Ta4+ fraction of 10.7 % at the lowest pressure | 1 | Supported | none | Medium |
| A-11 | Pressure as a precise control of Ta4+ fraction and carrier density | 1 | Partially Supported | Minor | Medium |
| A-12 | c decreases as the growth temperature is lowered | 1 | Contradicted | Minor | High |
| A-13 | Lattice parameter read as improved crystallinity and stoichiometry | 1 | Unsupported | Minor | High |
| B-01 | Low-temperature resistivity of about 1e-8 ohm cm | 2 | Supported | none | Medium |
| B-02 | Five-order drop of resistivity with oxygen pressure | 1 | Partially Supported | Cosmetic | Medium |
| B-03 | RRR as a metric of defect concentration | 1 | Partially Supported | Minor | Medium |
| B-04 | Optimum growth condition and comparison with [37] | 1 | Partially Supported | Minor | Medium |
| B-05 | Trend of resistivity and RRR with thickness | 1 | Partially Supported | Minor | High |
| B-06 | Parallel conduction channels must be included | 2 | Partially Supported | Major | Medium |
| B-07 | No low-temperature resistivity upturn in any film | 1 | Contradicted | Minor | High |
| B-08 | Fermi-liquid parameters said to match SrNbO3 | 1 | Contradicted | Minor | High |
| B-09 | T-squared term taken to prove electron-electron scattering | 2 | Contradicted | Minor | High |
| C-01 | Magnetoresistance approaching 1200 % at 2 K and 9 T | 2 | Supported | none | High |
| C-02 | Tenfold enhancement over thicker films | 1 | Partially Supported | Minor | High |
| C-03 | MR above 100 % in all thicknesses | 1 | Partially Supported | Minor | High |
| C-04 | MR said to agree with earlier STA and SrNbO3 values | 1 | Partially Supported | Minor | Medium |
| C-05 | Parabolic MR above 50 K following Kohler's rule | 1 | Unsupported | Minor | Medium |
| D-01 | High-temperature Hall effect: linear, electron-like | 1 | Supported | none | Medium |
| D-02 | Carrier density of 2e21 and its agreement with other work and with one electron per cell | 1 | Partially Supported | Minor | Medium |
| D-03 | Bulk film dominates conduction at high temperature | 1 | Partially Supported | Minor | Medium |
| D-04 | Non-linear Hall effect shows several channels with holes and electrons | 2 | Partially Supported | Major | Medium |
| D-05 | A 2DEG forms at STA/STO by charge transfer [28] | 2 | Partially Supported | Minor | Medium |
| D-06 | Three fixed parameters said to give a unique, physical fit | 2 | Unsupported | Critical | High |
| D-07 | Substrate density of 1e16 matches prior values | 1 | Partially Supported | Minor | Medium |
| D-08 | 2DEG density nearly independent of temperature | 1 | Contradicted | Minor | High |
| D-09 | A high-mobility hole-like interfacial 2DEG with mobility of about 3000 | 2 | Unsupported | Critical | Medium |
| D-10 | Mobility of 3000 at 2 K for the 32.5 nm film | 1 | Partially Supported | Minor | Medium |
| D-11 | Mobility an order of magnitude above LAO/STO | 2 | Contradicted | Major | Medium |
| D-12 | Mobility comparable to previous STA reports and other 5d oxides | 1 | Partially Supported | Minor | Medium |
| E-01 | Sharp linear dip near zero field in low-temperature MR | 1 | Supported | none | Medium |
| E-02 | A pronounced weak antilocalization effect | 2 | Unsupported | Critical | High |
| E-03 | A prefactor of about 1e6 said to be common in 3D conductors | 2 | Unsupported | Critical | High |
| E-04 | The HLN expression fits all curves below 50 K | 2 | Partially Supported | Major | Medium |
| E-05 | Fitted fields said to match LAO/STO values | 1 | Partially Supported | Minor | Medium |
| E-06 | Spin-orbit field exceeds the dephasing field below 50 K | 1 | Partially Supported | Minor | Medium |
| E-07 | Spin-orbit field roughly temperature independent | 1 | Partially Supported | Minor | High |
| E-08 | Phase-coherence length of about 35 nm at 10 K | 1 | Partially Supported | Minor | Medium |
| E-09 | Coherence length above thickness taken as proof of quality | 1 | Unsupported | Minor | High |
| E-10 | Exponent p = 1/2 for the temperature dependence of l_phi | 1 | Contradicted | Minor | High |
| E-11 | Electron-electron scattering as the dephasing mechanism | 1 | Partially Supported | Minor | Medium |
| F-01 | Rashba parameter from the spin-orbit length | 2 | Partially Supported | Major | High |
| F-02 | Rashba parameter of 1.2e-12 eV m from the HLN analysis | 2 | Unsupported | Critical | High |
| F-03 | Value said to be comparable to SrNbO3 films | 1 | Partially Supported | Minor | High |
| F-04 | Value said to exceed other metallic oxide films | 2 | Partially Supported | Minor | Medium |
| F-05 | One of the largest Rashba parameters among oxide interfaces | 2 | Contradicted | Critical | High |
| F-06 | Observation of giant Rashba spin splitting | 2 | Unsupported | Critical | High |
| F-07 | Rashba parameter determined at the STA/STO interface | 2 | Unsupported | Critical | High |
| G-01 | Limited prior work on STA epitaxy on STO and KTO | 1 | Partially Supported | Cosmetic | Medium |
| G-02 | A metallic overlayer couples directly to the 2DEG, unlike capped LAO/STO | 1 | Partially Supported | Minor | Medium |
| G-03 | Promising platform for spin-charge interconversion and non-linear magnetotransport | 2 | Unsupported | Minor | High |
| G-04 | STA/STO established as a high-mobility, strong-SOC platform | 2 | Unsupported | Critical | High |
| G-05 | High mobility with giant spin-orbit coupling said to be a major challenge | 1 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | J. Zhang et al., Design and realization of Ohmic and Schottky interfaces for oxide electronics, Small Sci. 2 (2021), 2100087 | full text | confirmed |
| C-002 | H. Okuma et al., Large Rashba spin-orbit coupling in metallic SrTaO3 thin films, Appl. Phys. Express 17, 093001 (2024) | full text | confirmed |
| C-003 | H. Okuma, Y. Katayama, K. Ueno, Large Rashba parameter for 4d strongly correlated perovskite oxide SrNbO3 ultrathin films, Phys. Rev. Materials 8, 015001 (2024) | full text | confirmed |
| C-004 | A. Ohtomo, H. Y. Hwang, A high-mobility electron gas at the LaAlO3/SrTiO3 heterointerface, Nature 427, 423 (2004) | abstract | confirmed |
| C-005 | A. Ohtomo, H. Y. Hwang, Corrigendum: A high-mobility electron gas at the LaAlO3/SrTiO3 heterointerface, Nature 441, 120 (2006) | full text | confirmed |
| C-006 | S. Hurand et al., Field-effect control of superconductivity and Rashba spin-orbit coupling in top-gated LaAlO3/SrTiO3 devices, Sci. Rep. 5, 12751 (2015) | full text | confirmed |
| C-007 | A. D. Caviglia et al., Tunable Rashba spin-orbit interaction at oxide interfaces, Phys. Rev. Lett. 104, 126803 (2010) | full text | confirmed |
| C-008 | W. Lin et al., Interface-based tuning of Rashba spin-orbit interaction in asymmetric oxide heterostructures with 3d electrons, Nat. Commun. 10, 3052 (2019) | full text | confirmed |
| C-009 | D. Oka et al., Intrinsic high electrical conductivity of stoichiometric SrNbO3 epitaxial thin films, Phys. Rev. B 92, 205102 (2015) | full text | confirmed |
| C-010 | J. Coulter et al., Electron-phonon origins of unconventional resistivity in moderately correlated perovskite oxides, Phys. Rev. Lett. 136 (2026) | full text | confirmed |
| C-011 | J. E. Dill et al., Two-carrier model-fitting of Hall effect in semiconductors with dual-band occupation: A case study in GaN two-dimensional hole gas, J. Appl. Phys. 137, 025702 (2025) | full text | confirmed |
| C-012 | J. E. Dill et al., Erratum: Two-carrier model-fitting of Hall effect in semiconductors with dual-band occupation: A case study in GaN two-dimensional hole gas [J. Appl. Phys. 137, 025702 (2025)], J. Appl. Phys. 139 (2026) (erratum to C-011; paper's ref [61]) | metadata | unverified |
| C-013 | J. Zhang et al., Extremely large magnetoresistance in high-mobility SrNbO3/SrTiO3 heterostructures, Phys. Rev. B 104, L161404 (2021) | abstract | confirmed |
| C-014 | X. Zhang et al., Quasi-two-dimensional electron gas and weak antilocalization at the interface of SrTaO3/KTaO3 heterostructures, Phys. Rev. B 108, 235114 (2023) | abstract | confirmed |
| C-015 | D. Kwon et al., Strong Rashba parameter of two-dimensional electron gas at CaZrO3/SrTiO3 heterointerface, Sci. Rep. 13 (2023) | abstract | confirmed |
| C-016 | A. Spinelli et al., Electronic transport in doped SrTiO3: Conduction mechanisms and potential applications, Phys. Rev. B 81, 155110 (2010) | abstract | confirmed |
| C-017 | J. Fujioka et al., Strong-correlation induced high-mobility electrons in Dirac semimetal of perovskite oxide, Nat. Commun. 10 (2019) | abstract | confirmed |
| C-018 | J. M. Ok et al., Correlated oxide Dirac semimetal in the extreme quantum limit, Sci. Adv. 7 (2021) | abstract | confirmed |
| C-019 | S. Hikami, A. I. Larkin, Y. Nagaoka, Spin-orbit interaction and magnetoresistance in the two dimensional random system, Prog. Theor. Phys. 63, 707 (1980) | abstract | confirmed |
| C-020 | K. Behnia, On the origin and the amplitude of T-square resistivity in Fermi liquids, Ann. Phys. 534, 2100588 (2022) | abstract | confirmed |
| C-021 | P. A. Lee, T. V. Ramakrishnan, Disordered electronic systems, Rev. Mod. Phys. 57, 287 (1985) | abstract | confirmed |
| C-022 | I. Vurgaftman et al., Improved quantitative mobility spectrum analysis for Hall characterization, J. Appl. Phys. 84, 4966 (1998) | abstract | confirmed |
| C-023 | L. M. Vicente-Arche et al., Spin-charge interconversion in KTaO3 2D electron gases, Adv. Mater. 33, 2102102 (2021) | abstract | confirmed |
| C-024 | Z. Ali et al., Theoretical studies of the paramagnetic perovskites MTaO3 (M = Ca, Sr and Ba), Mater. Chem. Phys. 162, 308 (2015) | metadata | unverified |
| C-025 | D. W. Reagor, V. Y. Butko, Highly conductive nanolayers on strontium titanate produced by preferential ion-beam etching, Nat. Mater. 4, 593 (2005) | abstract | confirmed |
| C-026 | A. F. Santander-Syro et al., Two-dimensional electron gas with universal subbands at the surface of SrTiO3, Nature 469, 189 (2011) | abstract | confirmed |

## Appendix C: Limits of this review

- **Single agent.** The whole method ran in one agent with no sub-agent tool; Phase 7 was not done in a fresh context (see `07_verification.md`). The run was interrupted once by a usage limit and resumed from the files on disk; no result was carried over from memory alone.
- **Ablation copy of the method.** Only the seven core checklist cards were available; the techniques of the paper (pulsed laser deposition, X-ray diffraction, XPS, transport, Fermi-liquid fitting, HLN analysis, multi-carrier Hall fitting, Rashba benchmarking) had no card. Ad hoc items P-23 to P-30 stand in for the missing cards for the two techniques that carry the headline claims; the other techniques were judged from general practice, marked as unverified judgement where no source was read.
- **Access.** [28]/[37], [30], [59], [55], [56], [57], [41], [42] and [61] were read in full (from the arXiv preprints for [28], [30], [59], [56], [41], [42] and [61], not the journal versions; from the journal PDFs for [55] and [57]). [31], [43], [29], [49], [63], [65], [14], [45], [32], [38], [58], [60], [62] and [64] were read at abstract level only, so statements about their bodies (including the temperature behind the LAO/STO mobility of [31] and the theory in [45]) are limited. [33] and the erratum to [61] could not be read. The medium-priority references [32], [38], [60], [62] and [64] and the low-priority [58] have no deep-dive file.
- **Figure readings.** Values read from figures (Figs. 3, 4, 5(b) to (f), 6, S4, S9, and the benchmark values of Fig. 5(d) and of [56] Fig. 3(c) and [30] Fig. 1(f)) are approximate, taken from page images; the benchmark points of Fig. 5(d) that come from [46] to [48] and [50] to [54] were not individually checked against their sources. Whether panels were duplicated was checked by eye on page images only.
- **Data.** No raw data are available (on request only), so every recomputation (strain, sheet resistance and conductance, prefactor alpha, mean free paths, characteristic fields, Rashba conversion, conductance budget of the three-channel model) starts from values read from the text, tables and figures.
- **Supplementary material.** All supplementary material is inside the 24-page PDF. Missing from it: low-temperature Hall data of the 32.5 nm film (only n(T) and mu(T) are given), weak-antilocalization fits of the 8.3 and 56.8 nm films (those of the 22.3 nm film are in Fig. 5(a) and those of 11.4, 32.5 and 41.2 nm in Fig. S8), the magnetoresistance of the 8.3 and 56.8 nm films and above 50 K, tables of fit parameters or uncertainties for the HLN and Hall fits, and any bare-STO or insulating-substrate control.
- **Web access.** Used only for the paper and for the reference records and sources that the method calls for. Some publisher pages refused requests, and one record service limited the rate, which explains the unverified sources C-012 and C-024.
