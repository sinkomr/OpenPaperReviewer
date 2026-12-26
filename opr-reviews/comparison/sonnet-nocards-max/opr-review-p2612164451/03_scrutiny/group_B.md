# Phase 3, Group B: Resistivity and the metallic state

Re-read for this group: Sec. III.B up to the magnetoresistance paragraph (pp. 4-6), Fig. 3 (zoomed), Supplementary Section S5 with Table S1 and Fig. S7 (pp. 21-22), and the text of references [28] (C-001), [41] (C-009) and [42] (C-010). Quantities recomputed: sheet resistance from ρ and nominal thickness, orders of magnitude, the T²/T³ crossover and ρ(250 K) from Table S1.

### B-01: Low-temperature resistivity of about 1e-8 ohm cm

**Check.** Fig. 3(a), 3(c) and 3(d) give ρ(2 K) = 3.2e-8 ohm cm (11.4 nm) to about 7e-8 (8.3 nm) and 1.5e-7 to 2e-7 for the thickest films, i.e. "approximately 10-8" within a factor of a few, and about 3.2 to 3.6 orders below ρ(300 K) = 1e-4 to 4e-4 ohm cm (the text says four). [28] reports 8e-9 ohm cm with RRR near 1e4 for STA/STO [C-001], so the order of magnitude agrees. The values are "nominal", computed with the nominal thickness (see B-05 and B-06), which the paper signals with that word.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-02: Five-order drop of resistivity with oxygen pressure

**Check.** Fig. 3(a) compares only two pressures (3e-4 and 3e-5 torr). Read from the plot, ρ(2 K) falls by 4.7 orders and ρ(300 K) by 2.6 orders; the text says five orders and the caption four orders (P-15). The trend with pressure, and that oxygen-rich growth gives high-resistivity STA, is shown and matches the cited [29] (abstract only, C-014). The size of the effect depends on which temperature is meant.

- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(a) and caption, p. 6; C-014
- **Would settle it:** The 2 K and 300 K resistivities for each oxygen pressure tabulated, with the same number of orders of magnitude in the text and the caption.

### B-03: RRR as a metric of defect concentration

**Check.** The two values (31 and 3897) are read correctly from Fig. 3(a). As a "metric for crystalline defect concentration" RRR is only a rough guide, because here the carrier density also changes by a large factor with oxygen pressure and RRR also contains the phonon resistivity at 300 K and the contribution of the parallel channels (P-7, P-16). A cleaner measure is the residual resistivity together with the Hall density.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(a), 3(d), p. 6
- **Would settle it:** ρ0 and mobility of the film channel alone, from a separated measurement.

### B-04: Optimum growth condition and comparison with [37]

**Check.** The condition pO2 = 3e-5 torr, Td = 750 °C gives the lowest resistivity of the conditions tried, but it is at the edge of the explored set: only two pressures (3e-4 and 3e-5 torr, Fig. 3(a)) and two temperatures (600 and 750 °C, Fig. 3(b)) are plotted, Sec. II gives the pressure range as 1e-5 to 1e-3 torr while the results use 3e-5 to 3e-3 torr, and Fig. S4(b) shows a third temperature (675 °C) not discussed. The optimum is therefore not bracketed (P-6, P-15). RRR 3897 against about 1e4 in [28] [C-001] is "comparable" only loosely.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(a), 3(b), p. 6; Sec. II (pressure range stated as 1e-5 to 1e-3 torr); C-001
- **Would settle it:** Films at lower pressure and higher temperature than the present limits.

### B-05: Trend of resistivity and RRR with thickness

**Check.** Fig. 3(d) gives ρ(300 K) = 2.65, 1.05, 1.4, 2.05, 3.6 and 3.7 (x1e-4 ohm cm) for 8.3, 11.4, 22.3, 32.5, 41.2 and 56.8 nm, so ρ falls from 56.8 to 11.4 nm but then rises at 8.3 nm; the stated trend "down to 8.3 nm" fails at its end. RRR (x1e3) is 3.85, 3.25, 1.65, 2.3, 1.85 and 2.45, non-monotonic as stated. Computing ρ/t from the same readings gives sheet resistances of 319, 92, 63, 63, 87 and 65 ohm: for t of 11.4 nm and more the sheet resistance does not depend on thickness (and the same holds at 2 K: 0.027 to 0.047 ohm), which is the plain meaning of the trend (P-15, P-17). Each thickness is a single sample (P-19).

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3(d), p. 6
- **Would settle it:** Resistivity of repeated films at each thickness.

### B-06: Parallel conduction channels must be included

**Claim (verbatim).** "This anomaly strongly suggests that electrical transport cannot be fully accounted for by intrinsic conduction through the bulk STA layer alone. Instead, parallel conduction channels—specifically the STO/STA interfacial 2DEG and an oxygen-deficient bulk STO substrate—must be taken into account." (Sec. III.B, p. 5)

**Internal evidence.** ρ at 300 K falls as the film is thinned (Fig. 3(d)). As B-05 shows, the sheet resistance does not scale with thickness, so the nominal thickness is not the conducting thickness. The Hall data agree: n·t (Fig. S9(c)) is 2.2e15 to 2.7e15 cm-2 for both the 11.4 nm film (n = 1.95 to 2.4e21 cm-3) and the 32.5 nm film (0.7 to 0.85e21 cm-3), so a uniform conductor is excluded. But the paper says the 2DEG and substrate are negligible at 100 to 300 K (D-03), so low-temperature channels cannot explain a trend plotted at 300 K.

**Literature.** [28] proposes an STA/STO 2DEG from band alignment and a three-carrier fit [C-001]. [30] chose insulating LSAT "to exclude interface conduction" [C-002]; [41] warns that STO substrates may become conductive under reductive growth [C-009]. No source shows it for these films.

**Alternatives.** (a) A thickness-independent conducting layer inside the film, such as a vertical oxygen gradient (XPS probes only the top few nanometres and shows 89 % Ta5+ even in the best film); (b) thickness-dependent film quality, as [30] found for STA on LSAT [C-002]; (c) a conducting STO surface layer; (d) growth-to-growth variation (one sample per thickness).

**Standard practice.** A bare STO substrate with the same thermal history, or the film on an insulating substrate, and several samples per thickness (P-6, P-7, P-19, P-30).

**Strongest reading.** The conduction is not uniform over the nominal thickness; its location (interface, substrate or an internal layer) is not shown.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(d), p. 6; Sec. III.B, p. 5; C-001; C-009
- **Would settle it:** A bare STO substrate with the same thermal history, or the same film on an insulating substrate.

### B-07: No low-temperature resistivity upturn in any film

**Check.** In Fig. 3(a) (read on zoomed log axes) the curve for the film grown at pO2 = 3e-4 torr (RRR 31) has ρ of about 2.6e-3 ohm cm between 4 and 10 K and about 3.2e-3 ohm cm at 2 K, a rise of about 25 % on cooling. The paper's statement "complete absence of any low-temperature resistivity upturns across all the investigated STA thin films" and "decreases monotonically ... down to 2 K" is therefore contradicted by its own figure for that film. The optimal films shown in Fig. 3(b), 3(c) have no upturn. The sentence matters little to the main results but it describes the data wrongly.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3(a), p. 6 (curve for pO2 = 3e-4 torr)
- **Would settle it:** The resistivity of the 3e-4 torr film below 10 K explained, or the statement restricted to the optimised films.

### B-08: Fermi-liquid parameters said to match SrNbO3

**Claim (verbatim).** "The extracted values for residual resistivity ρ0 (0.102 µΩ · cm) and the coefficients A (5.54 × 10−6 µΩ · cm · K−2 ) and B (5.54×10−8 µΩ · cm · K−3 ) are consistent with prior findings for related correlated oxides such as SrNbO3 [41]." (Sec. III.B, p. 6; Table S1)

**Internal evidence.** Table S1 (same units) lists ρ0 = 0.035 to 0.185, A = 0.7e-4 to 2.1e-4 and B = 0.11e-6 to 7.7e-6. The main-text values (ρ0 = 0.102, A = 5.54e-6, B = 5.54e-8) are not a row of it: A is 13 to 38 times below any row, B below every row. The table does not reproduce the data either: ρ0 + AT² + BT³ at 250 K gives 67, 88 and 129 µΩ cm for 11.4, 22.3 and 32.5 nm (matching the plots) but 8.9, 9.2 and 15.5 for 8.3, 44.6 and 56.8 nm, against about 170 to 235 plotted. The fit range is 2 to 200 K in the text but 2 to 250 K in Sec. S5. The fifth film is labelled 44.6 nm in Table S1 and Fig. S7 but 41.2 nm everywhere else.

**Literature.** [41] reports ρ(300 K) = 28 µΩ cm for SrNbO3 on KTaO3 with a dominant T² term and T* = 180 K [C-009]; implying A of order 3e-4 µΩ cm K-2 (28/300²), near the table's A and 56 times the main-text A.

**Alternatives.** A typing or unit error in one place; the claim cannot then be judged.

**Standard practice.** One set of fit values with uncertainties and fit range, the same in text and table (P-3, P-15, P-16).

**Strongest reading.** The table's A is of the order found for SrNbO3 [C-009]; the text's numbers are not the table's and do not match [41].

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table S1, p. 22; C-009
- **Would settle it:** The values of rho0, A and B actually fitted, listed for each film in Table S1 and in the text.

### B-09: T-squared term taken to prove electron-electron scattering

**Claim (verbatim).** "Because the electron-phonon coefficient B is found to be orders of magnitude smaller than the electron-electron coefficient A, the resistivity follows a dominant T 2 dependence. This confirms that low-temperature transport is primarily governed by electron-electron interactions, mirroring the established behavior of strongly correlated systems such as SrMoO3 , SrVO3 , and SrNbO3 [42]." (Sec. III.B, p. 6; Table S1; Fig. S7)

**Internal evidence.** A (µΩ cm K-2) and B (µΩ cm K-3) have different units, so "orders of magnitude smaller" has no meaning in itself; the test is the crossover temperature A/B. With the main-text values it is 100 K; with Table S1 it is 18, 19 and 17 K for the 11.4, 22.3 and 32.5 nm films (the T³ term exceeds the T² term above these) and 790 to 1500 K for the others. For those three films "dominant T²" is therefore false above about 18 K, and the supplement's statement that for T < 25 K "the electron-phonon contribution becomes negligible" fails too.

**Literature.** [42] (full text) shows that in SrMoO3, SrWO3, SrTaO3, SrNbO3 and SrVO3 "electron-phonon scattering results in quadratic-scaling resistivity", which extends the T² law to temperatures far above the Fermi-liquid regime [C-010]. A T² law in these oxides is therefore not evidence of electron-electron scattering, and [42] names SrTaO3 explicitly. [38] (abstract) concerns the e-e T² term and says nothing on a T³ term [C-020].

**Alternatives.** Electron-phonon T² scaling [C-010]; residual-resistivity and Matthiessen mixing across several channels (B-06); a T³ term from phonons or from the parallel channels.

**Standard practice.** Fit a limited low-temperature window, report uncertainties, and show the phonon contribution for the specific band structure (P-7, P-16, P-22).

**Strongest reading.** At the lowest temperatures the data are fitted by a T² law; the cause is not identified.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table S1, p. 22; C-010
- **Would settle it:** Full-range fits with uncertainties and a calculation of the phonon contribution for STA.

## Group B summary

- Verdicts: 1 Supported, 5 Partially Supported, 0 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
