# Phase 0: Intake and extraction

## Intake

Mode: standard. The request states a standard review in an automated run; the intake question was not asked (intake: stated_in_request). No concerns were given.

## 1. Bibliographic header

- **Title:** High Characteristic Voltage YBCO Josephson Junctions Written With a Focused Helium Ion Beam
- **Authors (as printed):** Rochelle Y. Qu, Aravind R. Sreeja, Adhilsha Parachikunnumal, Alexander Brooks, Nicole Y. Chin, Jay C. LeFebvre, Roger K. Lake, Shane A. Cybart
- **Affiliation (as printed):** Department of Electrical and Computer Engineering, University of California, Riverside, CA 92521 USA
- **Venue:** arXiv preprint, cond-mat.supr-con; formatted in the style of IEEE Transactions on Applied Superconductivity (the running header). No journal reference is given on the arXiv page.
- **Identifier:** arXiv:2611.19718
- **Version reviewed:** v1, submitted 15 November 2026 (the only version listed on https://arxiv.org/abs/2611.19718, checked 2026-12-12).
- **Publicly available:** yes.
- **Notices:** none. The arXiv abstract page shows one version, comments "6 pages, 6 figures", no withdrawal notice and no ancillary files.

## 2. Abstract (verbatim)

"We report in-plane Josephson junctions written directly into YBa2Cu3O7−δ (YBCO) thin films with a focused helium ion beam (He FIB). The characteristic voltage ICR of these junctions, where IC is the Josephson critical current and R is the junction resistance, sets the operating frequency and the sensitivity of the circuits built from them. A single line irradiation with a dose of 500 ions/nm across a 4 µm wide electrode produced a junction with ICR of 929 µV at 1.6 K, which is higher than the 200 to 400 µV typical of junctions fabricated previously in our laboratory. Temperature dependent resistance, current-voltage characteristics, magnetic field modulation of the critical current, and Shapiro steps under 20.5 GHz microwave irradiation show Josephson behavior with an excess current below 5 percent of the critical current. The critical current falls steeply with temperature near the junction transition and saturates at low temperature. We attribute this behavior to a barrier at the metal insulator transition, where hopping conduction through localized states is active at finite temperature and freezes out on cooling. We describe the changes in surface preparation, sample selection, beam focusing, and sample storage that accompanied the improvement, although the present data do not separate their individual contributions. Larger characteristic voltages at these dimensions are an encouraging result for rapid single flux quantum and adiabatic quantum flux parametron logic and for superconducting quantum interference devices operating at elevated temperature."

(The extracted text shows an opening quotation mark before "higher" in the third sentence; it is a typesetting artefact and is omitted above.)

Abstract sentences are numbered 1 to 8 for the coverage table in the registry.

## 3. Structure

| Section | Location | Content |
|---|---|---|
| I. Introduction | pp. 1–2 | Motivation; definition of VC = ICR (Eq. 1); how IC (5 µV criterion), R (high-bias slope) and Iexc are defined; He-FIB junction background; outline. |
| II-A Film growth and patterning | p. 2 | 40 nm YBCO by reactive coevaporation on CeO2-buffered sapphire with in situ Au; cleaning, selection of clean samples; two lithography steps; Ar milling; KI Au etch; Fig. 1. |
| II-B Junction writing | pp. 2–3 | Zeiss Orion NanoFab, 35 kV, 0.30(5) pA, 5 µm aperture; focus and astigmatism checks (burned spot ~5 nm; edge-scan beam diameter ~0.5 nm); single line, 500 ions/nm across 4 µm; NPVE settings; storage; the four process changes. |
| II-C Electrical measurements | p. 3 | Four-probe in PPMS, 1.6 K to room temperature; R(T) and IV in a mu-metal shield; field and microwave runs without the shield; remanent field; field perpendicular to film; 5 µV criterion; 20.5 GHz via antenna. |
| III-A Temperature dependence of resistance | p. 3 | Film ρ(T), Tc = 87(2) K, RRR 2.62 (Fig. 2); junction R(T): electrode transition, ~3 Ω plateau, zero resistance near 52 K (Fig. 3). |
| III-B Current-voltage characteristics | pp. 3–4 | IVs 1.6–50 K (Fig. 4a); IC and R vs T (Fig. 4b); Iexc = 5 µA; ICR = 929 µV at 1.6 K (Fig. 4c); comparison with earlier lab junctions; two regimes of IC(T); AB formula (Eq. 2); AH parameter; barrier at the metal–insulator transition, variable-range hopping freeze-out. |
| III-C Magnetic field modulation and excess current | p. 5 | IC(B) at 35 K (Fig. 5); offset −0.3 mT; 90 µA vs 65 µA; excess-current bound. |
| III-D Microwave response | p. 5 | Shapiro steps at 20.5 GHz, 12 dBm, 20 K (Fig. 6); fc; f/fc. |
| III-E Comparison with previous work | p. 5 | Comparison with literature and earlier lab junctions; definitions of IC and R. |
| IV. Conclusion | pp. 5–6 | Summary; process changes; Josephson tests; 929 µV; mechanism; significance. |
| Acknowledgment, References [1]–[26] | p. 6 | |

## 4. Figures, tables and numbered equations

| Item | What it shows | What relies on it |
|---|---|---|
| Eq. (1) | VC = ICR | definition of the headline quantity |
| Fig. 1 | Optical micrographs of the 5 × 5 mm chip and of the device layout (4 µm electrodes, line and area irradiation test structures) | geometry |
| Fig. 2 | ρ(T) of unirradiated film to 300 K at 400 nA; transition near 87–89 K; ρ(300 K) ≈ 310 µΩ cm, ρ(100 K) ≈ 120 µΩ cm | film quality, Tc, RRR |
| Fig. 3a | R and dR/dT of an electrode with the 500 ions/nm barrier, 75–95 K; dR/dT peak near 89 K | electrode Tc 87(2) K |
| Fig. 3b | Same, 51–90 K: R ≈ 3.0–3.6 Ω between ~67 and ~85 K rising slowly with T; R falls from ~3 Ω at 66 K to zero near 52–53 K; dR/dT has a broad peak at ~61 K (half maximum at ~57 and ~66 K) and stays ≥ 0 throughout | barrier plateau; "52(1) K"; insulating-side argument |
| Fig. 4a | IVs at 1.6, 10, 15, 20, 25, 30, 35, 40, 45, 50 K in the shield; IC ≈ 186 µA at 1.6 K; curves cross near 1 mV, ~200 µA | IC, R, Iexc |
| Fig. 4b | IC(T) (≈186, 175, 157, 135, 108, 84, 64, 45, 29, 17 µA) and R(T) (≈5.0 Ω at 1.6–15 K to ≈4.3 Ω at 40–50 K) | two regimes; R increase on cooling |
| Fig. 4c | ICR(T): ≈930 µV at 1.6 K, ≈870 (10 K), ≈775 (15 K), ≈645 (20 K), ≈500 (25 K), ≈380 (30 K), ≈280 (35 K), ≈195 (40 K), ≈125 (45 K), ≈75 µV (50 K) | headline ICR; comparison with earlier junctions |
| Eq. (2) | Ambegaokar–Baratoff ICR(T) with BCS gap | comparison of IC(T) shape |
| Fig. 5 | IC(B) at 35 K, unshielded, both polarities; centre at −0.3 mT; peak ≈ 88–90 µA (+) and ≈ −85 µA (−); minima ≈ 10–15 µA; side lobes ≈ 35 µA | dc Josephson effect; excess-current bound; "conservative" ICR |
| Fig. 6 | IV at 20 K with and without 20.5 GHz; without RF IC ≈ 140 µA (unshielded); with RF no zero-voltage current, small steps in inset | ac Josephson effect |

No tables.

## 5. Methods summary

- **Samples:** 40 nm epitaxial YBCO on CeO2-buffered sapphire, by reactive coevaporation, in situ Au cap [17], [18]; diced along a/b axes; cleaned and optically inspected; "only the cleanest samples" used. Number of chips and junctions fabricated, and the number measured, are not stated. All junction data (Figs. 3–6) are from one junction irradiated at 500 ions/nm. Whether the electrode is along a or b is not stated.
- **Patterning:** two photolithography steps (AZ Mir 701, laser writer); Ar ion milling with longer shuttering; KI Au etch over the junction regions; post-etch cleaning; optical inspection.
- **Junction writing:** Zeiss Orion NanoFab He microscope, 35 kV, 0.30(5) pA, 5 µm aperture, spot control 4; source replaced within a month; focus and astigmatism corrected in each 100 × 100 µm write field; burned spot ~5 nm imaged; beam diameter ~0.5 nm by edge scan (data not shown); single line, 500 ions/nm, NPVE dwell 1 µs, 0.5 nm point spacing, nominal spot 2 nm. Stored in vacuum in the microscope until measured and in a dry box (desiccant, sealed container) between measurements. Time between writing and each measurement not stated.
- **Measurements:** four-probe in a PPMS, 1.6 K to 300 K. R(T) at 400 nA (dc or ac not stated). IV inside a mu-metal shield; IC(B) and microwave runs without the shield. IC by 5 µV criterion; R = slope of a linear fit over 1–2 mV; Iexc = zero-voltage intercept of that line. Field perpendicular to film; remanent field not measured. Microwaves 20.5 GHz at 12 dBm (source power) via antenna. Thermometry, sweep rates, voltage resolution and noise floor not stated. IC(B) and shielded IV at 35 K were measured in separate runs.
- **Transition temperatures:** defined as the peak of dR/dT, uncertainty = FWHM of that peak.
- **Statistics:** no uncertainties on IC, R, ICR or Iexc; no repeated measurements or device-to-device statistics.
- **Processing:** derivative dR/dT (smoothing not stated); linear fits for R, Iexc and the IC(T) extrapolation.

## 6. Supplementary material

None supplied, and the paper refers to none. The arXiv page lists no ancillary files.

## 7. Data and code availability

No statement on data or code availability.

## 8. Headline claims

| # | Claim (short) | Location | Tier |
|---|---|---|---|
| H1 | A single 500 ions/nm line produced a junction with ICR of 929 µV at 1.6 K | Abstract; Sec. III-B; Fig. 4c; Conclusion | 2 |
| H2 | This is higher than the 200–400 µV typical of earlier lab junctions | Abstract; Secs. III-B, III-E; Conclusion | 2 |
| H3 | R(T), IV, IC(B) and Shapiro steps show Josephson behaviour | Abstract; Secs. III-A to III-D | 1 |
| H4 | Excess current below 5 percent of the critical current | Abstract; Secs. III-B, III-C; Conclusion | 2 |
| H5 | IC falls steeply near the junction transition and saturates at low temperature | Abstract; Sec. III-B; Fig. 4b | 1 |
| H6 | Attributed to a barrier at the metal–insulator transition with hopping that freezes out on cooling | Abstract; Sec. III-B; Conclusion | 2 |
| H7 | Process changes accompanied the improvement | Abstract; Sec. II-B; Conclusion | 2 |
| H8 | The result is encouraging for RSFQ, AQFP and SQUIDs at elevated temperature | Abstract; Conclusion | 2 |
| H9 | Values comparable to He-FIB YBCO junctions in the literature, consistently higher than earlier lab junctions over 1.6–50 K | Sec. III-E; Conclusion | 2 |

## 9. Open questions

- Q-1. How many junctions were written and measured with the modified process, and is the 929 µV device typical or the best? Only one junction is shown.
- Q-2. Where do the "typical" earlier values of 200–400 µV come from? No data or reference is given for them.
- Q-3. Fig. 3(b): the dR/dT peak of the junction feature appears near 61 K with a width of several kelvin, not at 52(1) K as the text says "by the same peak and FWHM definition". Which is intended?
- Q-4. Fig. 3(a): the dR/dT peak appears near 89 K; the text gives 87(2) K.
- Q-5. The text says the plateau has "a weak upturn at low temperature", but in Fig. 3(b) R decreases slowly on cooling from 85 K to 66 K. Where is the upturn?
- Q-6. The plateau in Fig. 3(b) is ~3.3 Ω (65–85 K), while R in Fig. 4(b) is 4.3 Ω at 50 K. What accounts for the difference?
- Q-7. The excess-current bound in Sec. III-C divides the 10 µA floor by the 180 µA peak-to-peak value (both polarities), giving ~5%; relative to the 90 µA critical current it is ~11%. And Iexc = 5 µA at all temperatures gives Iexc/IC ≈ 0.08 at 35 K and ≈ 0.3 at 50 K. Is "below 5 percent of the critical current" meant only at 1.6 K?
- Q-8. The IC(B) maximum at 35 K (90 µA, unshielded) is ~40% above the shielded IV value (65 µA), but at 20 K the unshielded IV of Fig. 6 (IC ≈ 140 µA) agrees with the shielded value (≈135 µA). Was the field compensated in Fig. 6? Is the 35 K difference a run-to-run change?
- Q-9. The 1 nm barrier length used to convert 10 kΩ per square into "a few ohms" is not derived; the 10 kΩ per square criterion is attributed to [11], [13]. How does a two-dimensional sheet criterion apply to a 40 nm thick barrier?
- Q-10. Is there any direct test of variable-range hopping (for example R(T) of the barrier fitted to a hopping law) or is the mechanism inferred from the IC(T) shape and the 4.3→5 Ω rise alone?
- Q-11. At 40–50 K the present ICR values (≈195, 125, 75 µV) lie below the 200–400 µV range stated for earlier junctions over 1.6–50 K. How is "consistently higher ... over the same temperature range" (Sec. III-E) to be read?
- Q-12. No uncertainties are given for IC, R, ICR or Iexc, and the R fit window (1–2 mV) starts near ICR at low temperature. How sensitive is the 929 µV value to the window?
- Q-13. The power dependence of the Shapiro step widths is described but not shown.
- Q-14. No text addressed to reviewers or AI systems was found in the paper.

## 10. Summary

The paper reports a single Josephson junction written into a 40 nm YBCO film by one line of focused helium ions (500 ions/nm) across a 4 µm electrode, made with a modified process (extra cleaning, sample selection, careful beam focusing, dry storage). The junction has a resistance of a few ohms; its critical current is 186 µA at 1.6 K, giving ICR = 929 µV, which the authors say is higher than the 200–400 µV typical of their earlier junctions. Magnetic-field modulation of the critical current and Shapiro steps at 20.5 GHz show Josephson behaviour with small excess current. The critical current falls nearly linearly from 20 to 50 K and saturates below ~15 K; the authors attribute this to a barrier at the metal–insulator transition in which hopping conduction freezes out on cooling.
