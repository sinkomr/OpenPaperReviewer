# Review of "Giant Rashba-type spin splitting and high-mobility transport at the SrTaO3/SrTiO3 heterointerface"

| | |
|---|---|
| Paper | arXiv:2612.16445, version 1 (10 December 2026); Arafath, Mohan, Santhosh, Muduli. The supplement (S1-S7, Figs. S1-S9, Table S1) is part of the PDF. |
| Notices on the paper | none found (arXiv abstract page checked on 2026-12-15; no ancillary files) |
| Review | standard; 2026-12-15 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0, modified: all technique and claim checklist cards removed for a controlled comparison; only the seven core cards were used (see prompt.md) |
| Model | Sonnet 5.5 (claude-sonnet-5-5); effort: xhigh |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. It was done by a single agent in one context; no person has checked it, and the numbers and quotations in it should be checked before anyone relies on them. Fourteen of the seventeen outside sources were opened (ten in full, four at abstract level); three could not be verified (Appendix B).

## 1. Summary

The paper grows SrTaO3 (STA) films 8-57 nm thick on SrTiO3 (STO) by pulsed laser deposition and reports x-ray, XPS and transport data. It claims "observation of giant Rashba spin splitting and ultra-high carrier mobility" at the STA/STO interface, resting on three inferences: a hole-like interfacial two-dimensional electron gas with mobility about 3000 cm2/Vs, obtained from a three-channel fit of a nonlinear Hall effect; a weak-antilocalization (WAL) analysis of the low-field magnetoresistance; and a Rashba parameter of 1.2e-12 eV m, which the paper ranks among the highest for oxide interfaces. The measurements themselves largely stand: the films are coherently c-axis oriented and smooth, metallic with a very large residual resistivity ratio (RRR 3897), show a magnetoresistance of 1230 % at 2 K and 9 T, and a clearly nonlinear Hall curve. The three headline inferences do not stand. The Hall fit holds the STA mobility at a value the paper's own supplement contradicts and its channels carry only about 0.1 % of the measured conductance; the WAL fit has an amplitude about 1e6 times e2/(pi h), 45 % of the conductance, which is a classical size and not a quantum correction, and its prefactor contradicts the paper's own statement; the Rashba value needs an effective mass the paper does not give; and the paper's own Fig. 5(d) puts STA below several other oxide interfaces. The single most important reason is that all three inferences come from fits that fail checks which can be made from the paper's own numbers, with a conducting substrate and parallel channels never separated from the film.

**In plain language.** The authors put a thin metal-oxide film on a crystal and measured how its electrical resistance responds to temperature and magnetic field. The films are well made and the resistance changes are real and large. But the authors read these changes as proof of a very fast two-dimensional layer of electrons at the interface and of an unusually strong spin-orbit effect, and the mathematical fits they use to say so do not pass simple consistency checks. The same data can be produced by ordinary conduction in the oxygen-deficient substrate, so the claimed discovery is not shown.

## 2. What the paper establishes

- **Film structure and surface (A-02, A-04, A-06, A-09).** The out-of-plane lattice parameter of six films lies between 4.025 and 4.04 A (A-02); one reciprocal space map shows the mapped film locked to the substrate in-plane (A-04); roughness is 0.3-0.7 nm (A-06); Ta4+ fractions of 5.6, 7.9 and 10.7 % are reported at three pressures (A-09), without uncertainties.
- **Resistivity (B-02).** RRR values from 31 to 3897 and the 126-fold ratio agree with Fig. 3. The paper labels the 2 K resistivity "nominal", and its trend with thickness is described correctly in part (B-06). That a low-resistance parallel path exists is shown in the paper's own thickness trends (B-07, in part).
- **Magnetoresistance (C-01).** The 11.4 nm film reaches 1230 % at 2 K and 9 T. This is smaller than the nearly 40,000 % reported for STA/STO by the work the paper cites [C-001].
- **Hall effect (D-05).** The Hall resistivity is clearly nonlinear and superlinear at 2-20 K (Fig. 6a). Taken classically this means carriers of opposite sign contribute (D-06, in part), but it does not by itself identify an interface layer or give a mobility.
- **Weak-antilocalization data (E-03, E-07).** The HLN curves follow the data in Figs. 5(a) and S8 and the phase-coherence length falls from 35 nm to about 10 nm between 10 and 50 K, as outputs of the fit (E-07); this describes the curve, not the physics behind it.
- **Methods done well.** The supplement is detailed enough (Table S1, Figs. S3-S9) that most of the cross-checks in this review could be made from the paper's own material; the 2 K resistivity is called nominal and the RRR is given for every film. These are descriptions of what the paper shows, not judgements of its authors.

## 3. Main problems

### 3.1 Critical

**3.1.1 The interfacial hole-like 2DEG and its mobility (D-07, D-08; leads to F-01).**
The three-channel fit (Eqs. 3-4, Fig. 6) fixes n_STA and mu_STA at their 300 K values (mu_STA about 25 cm2/Vs) and mu_STO at 1000 cm2/Vs. Fig. S9(b) of the paper itself shows mu_STA rising to about 740 cm2/Vs by 100 K, so the fixed value contradicts the paper's supplement (D-07, paper: Fig. S9(b)). The fitted channels carry 0.025-0.040 S in total; the measured 2 K sheet conductance of the 11.4 nm film (rho about 3.2e-8 ohm cm) is about 35.6 S, which is 900-1400 times larger (paper: Fig. 3; calculation in 07_verification.md). The Hall angle rho_xy/rho_xx is about 20 at 9 T, which needs a carrier of mobility at least 2.2e4 cm2/Vs; the fit returns at most 3000. The source that proposed this decomposition calls it "semi-qualitative", fits only below 30 K and warns that the numbers are order-of-magnitude [C-001]; the source on identifiability says Rxx(B) and Rxy(B) together must show four or more polynomial features to fix four parameters [C-004], and the paper fits Rxy(B), which shows one curved feature. Reduced STO has mobility up to 22,000 cm2/Vs [C-009], which could produce the same nonlinearity. The hole-like 2DEG and the 3000 cm2/Vs mobility are therefore not established (D-08, Unsupported; blocked by D-07). **What would resolve it:** a simultaneous Rxx(B) and Rxy(B) fit with intervals, with the sum rule reported, and a heat-treated bare STO control.

**3.1.2 The weak-antilocalization analysis (E-01, E-02).**
The HLN fit of the 22.3 nm film (Fig. 5a) has a magnetoconductance of about -5e2 S/um at 5 T, which is 11.2 S per square, about 9e5 times e2/(pi h) and 45 % of the zero-field conductance of 24.8 S (calculation in 07_verification.md). A quantum correction of that size is not possible; the fitted prefactor alpha is about 1e6 (E-02), against alpha = -1 stated by the paper for WAL, against prefactors near one in the opened LaAlO3/SrTiO3 studies [C-005, C-006], and against amplitudes of 0.1-0.3 in units of e2/(pi h) for STA films on an insulating substrate [C-002]. The diffusive regime is bounded by the transport field, a few mT for a mean free path of 0.3-0.5 um, while the fit runs to 5 T [C-008]. A classical orbital magnetoresistance of a high-mobility channel, which the paper's own 1230 % MR makes likely, is not excluded (E-01, Unsupported; E-02, Contradicted with Medium confidence).

**3.1.3 The Rashba parameter (E-10, E-11).**
alpha_R = hbar^2/(2 m l_so) is used without a stated effective mass. 1.2e-12 eV m needs m = 2.8 m0 and l_so = 11.3 nm; the fitted l_so ranges from 4 to 12 nm (Fig. 5f), so alpha_R ranges from 3.4e-12 to 1.1e-12 eV m (E-10). The method it follows states the mass, checks l_p against independent values and tests the mechanism [C-003]; none of this is done. Because the underlying fit is not a valid two-dimensional WAL fit (E-01, E-02), a Rashba splitting at the interface is not established (E-11, Unsupported, blocked by E-01, E-02, E-10).

**3.1.4 The ranking and the conclusion (F-01, F-02, F-03).**
In the paper's own Fig. 5(d) the STA value (about 1.2e-3 eV nm) lies below LaAlO3/STO (about 2e-3), AlOx/KTO (about 7e-3), EuO/KTO (about 8.5e-3) and CaZrO3/STO (about 1.2e-2), and above only SrNbO3/STO and SrIrO3/STO, so "among the highest for oxide heterointerfaces" is contradicted by the figure it cites (F-02, Contradicted). The title statement that giant Rashba splitting and ultra-high mobility are observed is not supported, because neither a spin splitting nor an interface mobility is measured (F-01, Unsupported), and "a high-mobility platform with exceptionally strong spin-orbit coupling" has nothing but F-01 and F-02 to rest on (F-03, Unsupported). **What would resolve 3.1.1-3.1.4 (smallest set):** a film on an insulating substrate, a heat-treated STO control, a simultaneous Hall and resistivity fit with the sum rule, a WAL fit within the diffusive window with a stated prefactor and mass, and one direct probe (ARPES, gate-dependent WAL or spin-to-charge conversion).

### 3.2 Major

- **RRR as a defect metric (B-03, Unsupported).** The sentence "a metric for crystalline defect concentration" is applied to a stack in which the substrate carries current. The cited prior work shows the same STA on insulating GdScO3 has an RRR like SrVO3 and calls the single-slab view invalid [C-001]; reduced STO alone has RRR above 3000 [C-009]. The paper's own thickness trend (resistivity falling and RRR rising as films get thinner) also runs against a film-quality reading.
- **Parallel conduction (B-07, Partially Supported).** The paper states that parallel channels exist; it attributes the extra conduction to an "interfacial 2DEG" and the substrate without a measurement that separates them. A film on an insulating substrate would.
- **High-temperature Hall analysis (D-04, Partially Supported).** Fig. S9(c) gives the same Hall sheet density (n times t = 2.3-2.7e15 cm-2) for the 11.4 and 32.5 nm films, which is not what a bulk conductor of fixed density gives; the statement that the interface and substrate play a "negligible role" at high temperature is not shown.
- **Hall curvature as "clear evidence" (D-06, Partially Supported).** A superlinear Rxy(B) implies carriers of opposite sign in the classical picture; one curve cannot fix four parameters and other causes (field-dependent density, conductivity inhomogeneity) are not excluded [C-004].
- **The mobility number (D-11, Unsupported; blocked by D-07).** The 3000 cm2/Vs is the output of the constrained fit, carries no uncertainty and is coupled to an n_2DEG that varies by a factor of 3-4.4 over 2-20 K (D-10).

## 4. Minor and cosmetic points

- **A-01** (Partially Supported, Minor): c-axis epitaxy is shown; 'without secondary phases' is established only to the sensitivity of one specular scan with a broad (002) peak.
- **A-03** (Unsupported, Minor): [30] studied STA on LSAT, found degradation above about 25 nm and gives no 80 nm relaxation thickness; the paper's own data show only constant c.
- **A-05** (Partially Supported, Minor): The narrow rocking curve is shown for all films; [30] reports widths about eight times larger, and the broad (002) theta-2theta peak is not reconciled with it.
- **A-07** (Unsupported, Minor): No SEM or EDS data appear anywhere in the paper or supplement; only 3 um AFM scans support smoothness.
- **A-08** (Partially Supported, Minor): Fig. S6 shows only Sr, Ta, O lines; no atomic ratio is given, so 'stoichiometric' and 'no secondary phases' are not shown.
- **A-10** (Partially Supported, Minor): Ta4+ falls with pO2 (three points); 'precise' control and modulation of carrier density are not demonstrated.
- **A-11** (Contradicted, Minor): Fig. S4(b) and its caption show c increasing as Td decreases, opposite to the text; the 'improved crystallinity' reading is internally inconsistent.
- **B-01** (Contradicted, Minor): Fig. 3(a): the 3e-4 Torr film's 2 K point lies about 25 % above its 4-6 K minimum, contrary to 'complete absence ... across all' films.
- **B-04** (Partially Supported, Minor): [28] reports RRR near 1e4, so the numbers are comparable, but [28] warns that this does not indicate high film quality.
- **B-05** (Partially Supported, Minor): Plotted 2 K values are 3e-8 to 2e-7 ohm cm, not about 1e-8; the value is similar in nature to [28]'s nominal figure, which [28] does not read as a film property.
- **B-06** (Partially Supported, Minor): rho300 falls to 11.4 nm then rises at 8.3 nm; the RRR upward trend is correctly described as non-monotonic.
- **B-08** (Partially Supported, Minor): A three-parameter polynomial fits the curves; the range differs between text (200 K) and Fig. S7 (250 K), and the fit cannot identify a Fermi liquid.
- **B-09** (Contradicted, Minor): The main-text A, B and rho0 match no row of Table S1; A is 13-38 times smaller, and A and B share the same mantissa.
- **B-10** (Partially Supported, Minor): A and B differ in units; from Table S1 the T^3 term exceeds the T^2 term above 17-19 K for the 11.4, 22.3 and 32.5 nm films.
- **B-11** (Unsupported, Minor): A T^2 fit does not identify electron-electron scattering; the paper offers no further test and [42] shows phonons can produce T^2.
- **B-12** (Contradicted, Minor): [42] (opened) attributes the T^2 resistivity of SrMoO3, SrTaO3, SrNbO3 and SrVO3 to electron-phonon scattering, the opposite of the use made of it.
- **B-13** (Partially Supported, Minor): Ta4+ is largest at the lowest pressure of three tested; its factor-1.9 change does not account for the 4.7-decade change in resistivity.
- **C-02** (Partially Supported, Minor): MR of the 11.4 nm film is 3.6 to 6.9 times that of the 22-41 nm films, not tenfold; the 8.3 nm film is thinner and its MR is not shown.
- **C-03** (Partially Supported, Minor): [43] reports 150 000 % for SrNbO3/STO and no STA; [28] about 40 000 % for STA/STO; the 1230 % is the same kind of effect at a much smaller size.
- **C-04** (Unsupported, Minor): MR above 50 K is not shown and no Kohler scaling is plotted, so the statement cannot be checked.
- **C-05** (Partially Supported, Minor): The 2 K MR is near-linear (11.4 nm) or sublinear (22.3, 32.5 nm) at high field, so 'remains parabolic' fits only part of the data.
- **D-01** (Partially Supported, Minor): [28] proposes an interfacial 2DEG from band alignment and a semi-qualitative three-channel fit; it states the single-slab view is invalid but does not demonstrate the 2DEG.
- **D-02** (Partially Supported, Minor): A linear, negative Hall slope shows electron-type dominance at 100-300 K; it cannot establish a single carrier species.
- **D-03** (Partially Supported, Minor): Hall n is 13 % and 4.5 % of the 5d1 limit (1.55e22), not in reasonable agreement; it matches the 10.7 % Ta4+ content and its n t is thickness-independent.
- **D-09** (Partially Supported, Minor): The curves follow Fig. 6(a), but n_STO depends on the imposed mu_STO, carries no uncertainty, and [64] concerns a surface sheet density, not a bulk range.
- **D-10** (Contradicted, Minor): Fig. 6(d): n_2DEG rises by a factor of 3 (11.4 nm) to 4.4 (32.5 nm) from 2 to 20 K, with a non-monotonic step, contrary to the text.
- **D-12** (Unsupported, Minor): [14] and [30] do not report LAO/STO mobilities; [28] says STO 2DEGs reach above 100 000 cm2/Vs; no comparison values are given.
- **D-13** (Partially Supported, Minor): [29] reports 430 cm2/Vs and [65] over 60 000 for a bulk crystal; only [28], with the same method, gives about 3700.
- **E-04** (Partially Supported, Minor): Low-temperature B_so and B_phi overlap with the LAO/STO values, but the 50 K B_phi (up to 3.8 T) is outside them and the comparison does not validate the model.
- **E-05** (Partially Supported, Minor): B_so exceeds B_phi at 2-30 K but not at 50 K (Fig. 5b,c); the interpretation rests on the model's validity.
- **E-06** (Partially Supported, Minor): B_so is flat for two films but rises four- to eight-fold near 10 K in the 11.4 and 32.5 nm films, changing l_so from 11 to 4-6 nm.
- **E-08** (Unsupported, Minor): l_phi reflects inelastic scattering, not defect density, and the paper itself attributes its temperature dependence to electron-electron scattering.
- **E-09** (Partially Supported, Minor): A T^-1/2 line describes l_phi over 10-50 K; assigning it to 2D e-e dephasing sits uneasily with the 3D justification used for alpha, and [58] was not opened.
- **F-04** (Partially Supported, Minor): The value exceeds SrIrO3 and manganite films but is comparable to SrNbO3 by the paper's own text and within the range already reported for STA by [30].
- **F-05** (Partially Supported, Minor): The geometry differs from LAO/STO, but the metallic overlayer carries nearly all the current in the paper's own data, so access to the interface channel is not demonstrated.

## 5. Concerns raised at intake

None (standard review).

## 6. References

Fourteen sources were opened and compared with the way the paper uses them (04_references/); the folder holds fifteen files, fourteen for opened sources and one for [45], which could not be opened.

- **[28]=[37] (C-001), full text, supports in part.** It proposes an interfacial channel and a three-channel decomposition, but calls it semi-qualitative and says the single-slab reading of RRR is not valid; the paper uses it as support for both (D-01, B-03, B-04, B-05, D-07). The paper lists the same work twice.
- **[30] (C-002), full text, supports in part.** The film is STA on LSAT, degradation begins above about 25 nm, and no critical thickness of 80 nm is given (A-03); the rocking-curve widths are about eight times wider than the paper's (A-05). Its alpha_R range (8.8e-13 to 1.7e-12 eV m) contains the paper's value.
- **[42] (C-007), full text, contradicts.** The calculation shows electron-phonon scattering gives a quadratic resistivity in SrMoO3, SrWO3, SrTaO3, SrNbO3 and SrVO3, opposite to its use for electron-electron scattering (B-12). Its range is up to about 150-180 K.
- **[59] (C-003), [61] (C-004), [55] (C-006), [56] (C-005), [57] (C-008), full text, support in part.** They support the methods but in regimes (kilo-ohm two-dimensional films, GaN with two carriers) and with checks the paper does not meet.
- **[63] (C-009), [29] (C-011), [43] (C-010), [65] (C-014), abstract only.** [63] gives mobility up to 22,000 cm2/Vs and RRR above 3000 for reduced STO; [29] is STA on KTaO3 with a highest mobility of 430 cm2/Vs; [43] is SrNbO3/STO with up to 150,000 % MR; [65] is a bulk CaIrO3 semimetal with more than 60,000 cm2/Vs.
- **[64] (C-013), [14] (C-012), full text, support in part.** [64] concerns a bare STO surface 2DEG (about 0.35 electrons per a2); [14] has no LaAlO3/STO mobility data.
- **[45] (C-015), [58] (C-016), [31] (C-017), not verified.** Only their bibliographic records were checked. No Critical or Contradicted verdict rests on any of them.
- **Reference list.** All 38 references with a DOI matched their records; the reference to [28] is duplicated as [37]. A correction record exists for [61] (doi:10.1063/5.0329983, 2026-06-25); it was not read.

Citation verification: partial.

## 7. Methods

Seven topics were examined (05_methods.md): growth and structure (largely sound for what is shown; the 80 nm and rocking-curve statements are not); resistivity and RRR (the data are consistent; the film is not separated from the interface and substrate); the Fermi-liquid fit (text, table and figure disagree, and the mechanism is unsupported); magnetoresistance (headline number sound; classical origin not excluded); the Hall fit (fails the sum rule, the Hall angle and its own supplement); the WAL fit and Rashba parameter (outside its regime, mass missing); and cross-technique consistency, replication and data availability (no uncertainties, no sample counts, data on request). Of the 30 checklist items, 27 are answered "departs" and three "not enough detail to tell". No verdict changed in Phase 5.

## 8. What would settle the open questions

In order of decisiveness; the first four are the smallest set that would resolve the Critical findings.

1. An STA film of comparable thickness on an insulating substrate, and a bare STO substrate given the same thermal history, each measured for rho(T), Hall effect and MR (B-03, B-07, D-08, E-01).
2. A simultaneous Rxx(B), Rxy(B) fit at several temperatures with the sum rule and the Hall angle reported, with confidence intervals (D-07, D-08, D-11).
3. WAL data analysed within the diffusive window (tens of mT at most), with the prefactor, effective mass, mean free path and fit residuals stated, plus a check of two-dimensionality from field-angle dependence (E-01, E-02, E-10).
4. One direct probe of the spin splitting or the interface layer: ARPES, gate-dependent WAL, Shubnikov-de Haas oscillations or spin-to-charge conversion (E-11, F-01, F-03).
5. Correcting Fig. 5(d)'s ranking text, the Table S1 and text values and the Fig. S4(b) statement; removing or re-sourcing the 80 nm and electron-electron statements (F-02, B-09, A-11, A-03, B-12).
6. Uncertainties for every fitted quantity, the number of films per condition and the raw data (Topic 7 of 05_methods.md).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: MR reaches about 1200 % at 2 K and 9 T (11.4 nm) | established |
| D-08: non-linear Hall effect reveals a high-mobility hole-like interfacial 2DEG, about 3000 cm2/Vs | not established |
| E-01: low-field MR shows a pronounced WAL effect | not established |
| E-11: HLN analysis gives a giant interfacial Rashba parameter of about 1.2e-12 eV m | not established |
| F-01: observation of giant Rashba spin splitting and ultra-high carrier mobility | not established |
| F-02: the Rashba parameter ranks among the highest for oxide heterointerfaces | contradicted |
| F-03: STA/STO is a high-mobility platform with exceptionally strong spin-orbit coupling | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | XRD shows only 00l reflections, no secondary phases | 1 | Partially Supported | Minor | Medium |
| A-02 | Out-of-plane c is 4.02-4.04 A at all thicknesses | 1 | Supported | none | High |
| A-03 | Films fully strained below about 80 nm, 'as demonstrated in [30]' | 1 | Unsupported | Minor | High |
| A-04 | RSM shows a coherently strained film | 1 | Supported | none | Medium |
| A-05 | Rocking-curve FWHM 0.08 deg, comparable to best literature values | 1 | Partially Supported | Minor | Medium |
| A-06 | AFM roughness below 1 nm | 1 | Supported | none | Medium |
| A-07 | SEM and EDS show defect-free, homogeneous films | 1 | Unsupported | Minor | High |
| A-08 | XPS survey shows stoichiometric Sr, Ta, O with no secondary phases | 1 | Partially Supported | Minor | Medium |
| A-09 | Ta4+ fraction is 10.7 % at 3e-5 Torr and falls with pO2 | 1 | Supported | none | Medium |
| A-10 | pO2 gives a 'precise' control of Ta4+/Ta5+ and carrier density | 2 | Partially Supported | Minor | Medium |
| A-11 | c versus Td and pO2 and what it reflects | 1 | Contradicted | Minor | High |
| B-01 | No low-temperature upturn in any film | 1 | Contradicted | Minor | Medium |
| B-02 | RRR rises from 31 to 3897 as pO2 falls | 1 | Supported | none | High |
| B-03 | RRR taken as a measure of crystalline defect concentration | 2 | Unsupported | Major | High |
| B-04 | RRR comparable to high-quality STA films [37] | 1 | Partially Supported | Minor | High |
| B-05 | Nominal 2 K resistivity of about 1e-8 ohm cm matches [37] | 2 | Partially Supported | Minor | Medium |
| B-06 | Resistivity falls with thinning to 8.3 nm; RRR rises | 1 | Partially Supported | Minor | High |
| B-07 | Transport requires parallel channels (interfacial 2DEG and O-deficient STO) | 2 | Partially Supported | Major | Medium |
| B-08 | Fermi-liquid relation holds from 2 to 200 K | 2 | Partially Supported | Minor | Medium |
| B-09 | Fermi-liquid parameters in the text versus Table S1 | 1 | Contradicted | Minor | High |
| B-10 | B much smaller than A gives dominant T^2 dependence | 1 | Partially Supported | Minor | High |
| B-11 | Low-temperature transport governed by electron-electron interactions | 2 | Unsupported | Minor | Medium |
| B-12 | 'Mirroring' e-e behaviour in SrMoO3, SrVO3 and SrNbO3 [42] | 1 | Contradicted | Minor | Medium |
| B-13 | Transport correlates with XPS: optimized films maximize Ta4+ | 1 | Partially Supported | Minor | Medium |
| C-01 | Giant positive MR approaching 1200 % at 2 K, 9 T | 2 | Supported | none | High |
| C-02 | Order-of-magnitude MR enhancement in the 'thinnest' 11.4 nm film | 1 | Partially Supported | Minor | High |
| C-03 | MR consistent with STA and SrNbO3 reports [43] | 1 | Partially Supported | Minor | Medium |
| C-04 | Parabolic, Kohler-type MR above 50 K | 1 | Unsupported | Minor | High |
| C-05 | Low-field linear, high-field parabolic MR below 20 K | 1 | Partially Supported | Minor | Medium |
| D-01 | STA on STO generates a high-mobility 2DEG by interfacial charge transfer [28] | 2 | Partially Supported | Minor | Medium |
| D-02 | Linear Hall at high T shows electron-type, single-species transport | 1 | Partially Supported | Minor | Medium |
| D-03 | n about 2e21 cm-3 'consistent' with earlier values and with the 5d1 limit | 1 | Partially Supported | Minor | Medium |
| D-04 | High-temperature conduction is overwhelmingly through bulk STA | 2 | Partially Supported | Major | Medium |
| D-05 | Rxy(B) is nonlinear at low temperature | 1 | Supported | none | High |
| D-06 | Nonlinear Hall is 'clear evidence' for coexisting holes and electrons | 3 | Partially Supported | Major | Medium |
| D-07 | Fixing n_STA, mu_STA and mu_STO gives a 'unique and physically meaningful' fit | 3 | Contradicted | Critical | High |
| D-08 | Hole-like interfacial 2DEG with mobility about 3000 cm2/Vs in parallel with STA and STO | 3 | Unsupported | Critical | High |
| D-09 | Fit reproduces Hall data with high accuracy; n_STO about 1e16 matches literature | 2 | Partially Supported | Minor | Medium |
| D-10 | n_2DEG nearly temperature-independent in 2-20 K | 1 | Contradicted | Minor | High |
| D-11 | mu_2DEG reaches about 3000 cm2/Vs at 2 K | 3 | Unsupported | Major | High |
| D-12 | mu_2DEG an order of magnitude above LAO/STO | 2 | Unsupported | Minor | Medium |
| D-13 | Mobility consistent with earlier STA reports and other 5d TMOs [29, 65] | 2 | Partially Supported | Minor | Medium |
| E-01 | Low-field MR shows a pronounced weak antilocalization effect | 2 | Unsupported | Critical | High |
| E-02 | HLN prefactor alpha about 1e6 is 'commonly observed in multi-channel 3D conductors' | 2 | Contradicted | Critical | Medium |
| E-03 | HLN fit accurately reproduces the MC below 50 K | 1 | Supported | none | Medium |
| E-04 | Fitted B_so and B_phi comparable to LAO/STO [55-57] | 1 | Partially Supported | Minor | Medium |
| E-05 | B_so exceeds B_phi below 50 K, so spin-orbit scattering dominates | 1 | Partially Supported | Minor | Medium |
| E-06 | B_so roughly temperature-independent, apart from a rise near 10 K | 1 | Partially Supported | Minor | High |
| E-07 | l_phi about 35 nm at 10 K, falling to about 10 nm at 50 K | 1 | Supported | none | Medium |
| E-08 | l_phi above film thickness confirms exceptional structural and electronic quality | 1 | Unsupported | Minor | High |
| E-09 | l_phi proportional to T^-1/2 indicates electron-electron dephasing [58] | 1 | Partially Supported | Minor | Low |
| E-10 | alpha_R = 1.2e-12 eV m from l_so | 3 | Unsupported | Critical | High |
| E-11 | HLN analysis yields a giant interfacial alpha_R of 1.2e-12 eV m | 3 | Unsupported | Critical | High |
| F-01 | Observation of giant Rashba spin splitting and ultra-high carrier mobility | 3 | Unsupported | Critical | High |
| F-02 | alpha_R among the highest reported for oxide heterointerfaces | 3 | Contradicted | Critical | High |
| F-03 | STA/STO established as a high-mobility platform with exceptionally strong spin-orbit coupling | 3 | Unsupported | Critical | High |
| F-04 | alpha_R exceeds values in other metallic oxide thin films | 2 | Partially Supported | Minor | Medium |
| F-05 | Metallic overlayer gives direct electrical access to the interfacial 2DEG | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | J. Zhang et al., Design and realization of ohmic and Schottky interfaces for oxide electronics, Small Science 2, 2100087 (2021) (cited as [28] and again as [37]) | full_text | confirmed |
| C-002 | H. Okuma, Y. Katayama, F. Kadowaki, Y. Tokumoto, K. Ueno, Large Rashba spin-orbit coupling in metallic SrTaO3 thin films, Applied Physics Express 17, 093001 (2024) (cited as [30]) | full_text | confirmed |
| C-003 | H. Okuma, Y. Katayama, K. Ueno, Large Rashba parameter for 4d strongly correlated perovskite oxide SrNbO3 ultrathin films, Physical Review Materials 8, 015001 (2024) (cited as [59]) | full_text | confirmed |
| C-004 | J. E. Dill, C. F. C. Chang, D. Jena, H. G. Xing, Two-carrier model-fitting of Hall effect in semiconductors with dual-band occupation: a case study in GaN two-dimensional hole gas, Journal of Applied Physics 137, 025702 (2025) (cited as [61]) | full_text | confirmed |
| C-005 | A. D. Caviglia, M. Gabay, S. Gariglio, N. Reyren, C. Cancellieri, J.-M. Triscone, Tunable Rashba spin-orbit interaction at oxide interfaces, Physical Review Letters 104, 126803 (2010) (cited as [56]) | full_text | confirmed |
| C-006 | S. Hurand et al., Field-effect control of superconductivity and Rashba spin-orbit coupling in top-gated LaAlO3/SrTiO3 devices, Scientific Reports 5, 12751 (2015) (cited as [55]) | full_text | confirmed |
| C-007 | J. Coulter, F. B. Kugler, H. LaBollita, A. Georges, C. E. Dreyer, Electron-phonon origins of unconventional resistivity in moderately correlated perovskite oxides, Physical Review Letters 136 (2026) (cited as [42]) | full_text | confirmed |
| C-008 | W. Lin et al., Interface-based tuning of Rashba spin-orbit interaction in asymmetric oxide heterostructures with 3d electrons, Nature Communications 10, 3052 (2019) (cited as [57]) | full_text | confirmed |
| C-009 | A. Spinelli, M. A. Torija, C. Liu, C. Jan, C. Leighton, Electronic transport in doped SrTiO3: conduction mechanisms and potential applications, Physical Review B 81, 155110 (2010) (cited as [63]) | abstract | confirmed |
| C-010 | J. Zhang et al., Extremely large magnetoresistance in high-mobility SrNbO3/SrTiO3 heterostructures, Physical Review B 104, L161404 (2021) (cited as [43]) | abstract | confirmed |
| C-011 | X. Zhang et al., Quasi-two-dimensional electron gas and weak antilocalization at the interface of SrTaO3/KTaO3 heterostructures, Physical Review B 108, 235114 (2023) (cited as [29]) | abstract | confirmed |
| C-012 | J. M. Ok et al., Correlated oxide Dirac semimetal in the extreme quantum limit, Science Advances 7, eabf9631 (2021) (cited as [14]) | full_text | confirmed |
| C-013 | A. F. Santander-Syro et al., Two-dimensional electron gas with universal subbands at the surface of SrTiO3, Nature 469, 189 (2011) (cited as [64]) | full_text | confirmed |
| C-014 | J. Fujioka et al., Strong-correlation induced high-mobility electrons in Dirac semimetal of perovskite oxide, Nature Communications 10, 362 (2019) (cited as [65]) | abstract | confirmed |
| C-015 | S. Hikami, A. I. Larkin, Y. Nagaoka, Spin-orbit interaction and magnetoresistance in the two-dimensional random system, Progress of Theoretical Physics 63, 707 (1980) (cited as [45]) | metadata | unverified |
| C-016 | P. A. Lee, T. V. Ramakrishnan, Disordered electronic systems, Reviews of Modern Physics 57, 287 (1985) (cited as [58]) | metadata | unverified |
| C-017 | A. Ohtomo, H. Y. Hwang, A high-mobility electron gas at the LaAlO3/SrTiO3 heterointerface, Nature 427, 423 (2004) (cited as [31]) | metadata | unverified |

Citation verification: partial. Ten sources were read in full, four at abstract level, and three (C-015, C-016, C-017) were not verified; the claims that mention them (E-01, E-02, E-09, D-12) do not depend on them for a Contradicted verdict or a Critical severity.

## Appendix C: Limits of this review

- Single agent, one context, no sub-agent and no human check; the quotations and numbers were verified by the same agent (07_verification.md).
- Three sources could not be verified: [45] (the HLN paper; the publisher host was refused by the agent's proxy), [58] and [31] (records only). The conclusions on the WAL regime rest on [55], [56], [57] and the paper's own numbers.
- Four sources were read at abstract level only ([29], [43], [63], [65]); the publisher hosts were not reachable. Statements about them are limited to what the abstract says. The correction record for [61] was not read.
- Values taken from plots (Fig. 3, Fig. 5d, Fig. 6, Fig. S9 and the opened sources' Figs. 2-3) are read by eye and approximate; the S/um axis of Fig. 5(a) is not defined in the paper and is read here as a conductivity in S per micrometre, so that multiplying by the 22.3 nm thickness gives a sheet conductance (11.2 S at 5 T). No raw data were available.
- No fit was redone: the raw field sweeps are not available, so the findings on the Hall and WAL fits come from consistency checks on the paper's own numbers (sum rule, Hall angle, amplitude, mean free path against transport field), not from alternative fits.
- The paper's text and tables were read from the arXiv PDF text; some figure-embedded text was read by viewing the figure.
- The technique and claim checklist cards were removed from this run by design; the Phase 1 checklist therefore uses the seven core cards and eight ad hoc items.
