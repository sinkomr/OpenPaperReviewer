# Group B: R(T) fluctuation fit and BKT analysis

Passages re-read for this group: pp. 2–4 and 6, Fig. 1d–f, Fig. 2h, Fig. S3, SI pp. 12–14, Table S3. Sources opened: [C-003] (the paper's ref. [24]) and [C-004] (its ref. [41]).

### B-01: Mean-field Tc of B18

**Claim (verbatim).** "The combined SF fit yields 𝑇𝑐 = 76.19 K" (p. 3)

**Internal evidence.** The red line in Fig. 1d follows the data from 78 to 100 K. The fit has six adjustable quantities (Tc, A_AL, A_MT, A_DOS, τ, τφ) and is said to be made over 78–88 K, where Fig. 1d has about ten data points. No uncertainty, covariance or fit-quality figure is given. Elsewhere the same sample has Tc0 = 79 K (Table S3), and the T/Tc labels of Fig. S2 imply 76.2–76.5 K. In Eq. (3) the AL term diverges at Tc, so the model puts R = 0 at 76.19 K, where the measured R is 35–40 Ω (read from Fig. 1d); that is expected of a mean-field temperature and is not an objection.

**Literature.** Not needed.

**Alternatives.** A different fit window or a different normal-state line would move Tc; the paper shows neither (P-11).

**Standard practice.** A fitted temperature is quoted with an uncertainty and to the digits that uncertainty allows (P-3).

**Strongest reading.** A paraconductivity-type fit places a mean-field Tc of B18 at about 76–79 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 3; Fig. 1d; Table S3; Fig. S2 labels
- **Would settle it:** the fit repeated over several windows, with the parameter uncertainties and correlations reported.
- **Summary:** A mean-field Tc near 76–79 K is shown; four-digit precision is not, and Table S3 gives 79 K for the same sample.

### B-02: τ and τφ from the R(T) fit

**Claim (verbatim).** "with extracted scattering time 𝜏 = 2.83 × 10−15 s and phase-coherence time 𝜏𝜙 = 2.06 × 10−9 s" (p. 3)

**Internal evidence.** In the paper's own model the two times cannot be extracted separately. Eq. (4) is A_MT·ln(kB·T·τφ/ħ) = A_MT·ln T + A_MT·ln(kB·τφ/ħ). Eq. (5) is A_DOS·ln|ln(T/Tc)| − A_DOS·ln|ln(kB·Tc·τ/ħ)|. So τφ and τ enter Eq. (6) only through one temperature-independent constant, K = A_MT·ln(kB·τφ/ħ) − A_DOS·ln|ln(kB·Tc·τ/ħ)|. Any change of τ can be undone by a change of τφ with an identical curve. The values returned are therefore set by the bounds and starting values, not by the data. The paper says the two "were constrained to physically reasonable ranges", 10⁻¹⁵–10⁻¹⁴ s and "∼ 10−11 to 10−9 s"; the quoted τφ = 2.06 × 10⁻⁹ s lies outside the second range. On p. 4 a different pair, "𝜏 ≈ 1.8 × 10−15 s" and "𝜏𝜙 ≈ 2.4 × 10−10 s", is also attributed to "the R(T) analysis" (see B-12).

**Literature.** The ranges are cited to [34], [4], [35], [36]; these were not opened and nothing here rests on them.

**Alternatives.** Not applicable: this is a property of the fit function.

**Standard practice.** Before quoting a fitted quantity, check that the model can identify it (P-26); quote it with an uncertainty (P-3).

**Strongest reading.** The R(T) fit constrains one combination of τ and τφ and neither separately.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eqs. 4–6, p. 3; p. 4
- **Would settle it:** the fit's covariance matrix, or a fit function in which τ and τφ enter with different temperature dependences.
- **Summary:** In Eqs. 4–6 the two times enter only through one additive constant, so the fit cannot determine either value.

### B-03: Amplitudes consistent with earlier analyses

**Claim (verbatim).** "The extracted amplitudes 𝐴AL, 𝐴MT, and 𝐴DOS are consistent with previously reported analyses of SF conductivity in disordered superconductors, where the AL, MT, and DOS contributions are found to be of comparable magnitude [37, 27, 38]." (p. 3)

**Internal evidence.** No value of A_AL, A_MT or A_DOS appears in the text, figures or SI, for either fitted sample. Without the Hall-bar geometry they could not be compared with a theoretical sheet-conductance prefactor in any case.

**Literature.** [27] and [38] exist as cited (record check); they were not opened, because there is no number of this paper's to compare them with.

**Alternatives.** Not applicable.

**Standard practice.** Report the fitted values with uncertainties (P-2, P-3).

**Strongest reading.** None beyond the statement that amplitudes were fitted.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 3 (no amplitudes reported anywhere)
- **Would settle it:** a table of the fitted amplitudes, as sheet conductances, beside the theoretical prefactors.
- **Summary:** The amplitudes said to agree with earlier work are not reported, so the comparison cannot be checked.

### B-04: Transport at 78–100 K governed by SF

**Claim (verbatim).** "The good agreement between experiment and the SF fit indicates that transport in the range 78–100 K is governed primarily by SF." (p. 3)

**Internal evidence.** In Fig. 1d the resistance of B18 falls below any straight normal-state line from about 100 K downward and the fitted curve follows it. The fit is stated to cover 78–88 K while the curve is drawn, and the claim made, to 100 K. With six adjustable quantities (five effective, see B-02) and a smooth monotonic curve, agreement is expected for many origins of the rounding. At 78 K the measured R ≈ 90 Ω against a normal-state value above 200 Ω, so the "correction" is larger than the normal conductance itself there.

**Literature.** [C-004] names "a marked rounding of the resistance, that cannot be explained with usual paraconductvity effects" as a signature of an inhomogeneous superconducting state. The paper's films are polycrystalline (p. 2).

**Alternatives.** A spread of local transition temperatures in a polycrystalline film gives the same rounding; so would a minority higher-Tc phase (A-01). Nothing in the paper separates these from fluctuation paraconductivity (P-8): the fit quality does not, because it would be good in each case.

**Standard practice.** A paraconductivity analysis normally uses the sheet conductance with the universal AL prefactor fixed, so that only Tc is free and the amplitude is a test (P-26). Here every amplitude is free and the geometry is not given.

**Strongest reading.** Between 78 and 100 K the resistance of B18 lies below its normal-state extrapolation, in a way a fluctuation formula with free amplitudes can reproduce. That superconductivity-related excess conductance is present is shown; that Gaussian fluctuations are its origin is not.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d, p. 3; C-004
- **Would settle it:** the excess sheet conductance compared with the parameter-free AL prefactor e²/(16ħ)/ln(T/Tc).
- **Summary:** Excess conductance over 78–100 K is shown; a free-amplitude fit cannot tell fluctuations from a spread of local Tc.

### B-05: T_BKT of B18 from the Halperin–Nelson fit

**Claim (verbatim).** "Applying this model over ≈ 68–78 K yields 𝑇BKT = 66.85 K." (pp. 3–4)

**Internal evidence.** The black line in Fig. 1d follows the foot of the transition. The same quantity is given as "𝑇𝐵𝐾𝑇 ~ 66.15 𝐾 using the HN fit" in the SI (p. 12) and as 67 K in Table S3, and the arrow labelled T_BKT in Fig. 1d points at 71.7 ± 0.5 K. No uncertainty is given. The fit window reaches 78 K, above the fitted mean-field Tc of 76.19 K; the paper's own account (SI p. 12) assigns the phase-fluctuation regime to temperatures below Tc.

**Literature.** [39] is the source of Eq. (7); its record matches. Not opened.

**Alternatives.** The three-parameter form of Eq. (7) fits the foot of many broadened transitions; see B-06.

**Standard practice.** One value, with an uncertainty and its sensitivity to the fit window (P-3, P-11, P-16).

**Strongest reading.** A Halperin–Nelson form fitted to the foot of the transition of B18 extrapolates to zero resistance at about 66–67 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: pp. 3–4; SI p. 12; Table S3; Fig. 1d
- **Would settle it:** one stated value with its uncertainty and the fit repeated for several windows below Tc.
- **Summary:** A fit gives T_BKT near 66–67 K, but the paper states 66.85 K, 66.15 K and 67 K and marks 71.7 K in the figure.

### B-06: The fit implies vortex–antivortex unbinding

**Claim (verbatim).** "An excellent fit to the model implies that the transition is because of vortex-antivortex pairing and unbinding [40]" (p. 4)

**Internal evidence.** The evidence is the agreement of Eq. (7), with three free parameters, with roughly a dozen points on the foot of one resistive transition (Fig. 1d). No residuals, no alternative form and no parameter values (A, b) are shown.

**Literature.** [40] is the original theory paper and cannot speak to these data. The paper's own ref. [24] [C-003] states that each BKT signature "is affected by experimental subtleties that need to be controlled", and its ref. [41] [C-004] shows that a resistive tail and nonlinear I–V curves "can be well reproduced theoretically by modelling the effect of mesoscopic inhomogeneity of the superconducting state".

**Alternatives.** (i) Inhomogeneous broadening: a distribution of local Tc in a polycrystalline film gives an exponential-looking foot. (ii) Thermally activated flux motion at grain boundaries. Neither is tested (P-8, P-28).

**Standard practice.** A fit to R(T) alone is the weakest of the BKT signatures; [C-003] establishes the transition by agreement between R(T), I–V exponents and the superfluid stiffness measured on the same device (P-13). A good fit shows compatibility, not mechanism.

**Strongest reading.** The foot of the resistive transition of B18 is compatible with the Halperin–Nelson form.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 4, Fig. 1d; C-003; C-004
- **Would settle it:** a measurement of the superfluid stiffness (two-coil or kinetic inductance) showing the jump at the fitted T_BKT.
- **Summary:** Fit quality of a three-parameter form cannot identify the mechanism; inhomogeneous broadening gives the same foot and is not excluded.

### B-07: Ohmic I–V above 77 K

**Claim (verbatim).** "In the high-current regime, Ohmic dissipation, dominated by Joule heating, results in a linear 𝐼–𝑉 response with finite resistance [right panel of Fig. 1(e)], corresponding to 𝛼 ≈ 1 for 𝑇 > 77 K [24]." (p. 4)

**Internal evidence.** Fig. 1f gives α = 1.08, 1.06, 1.04, 1.02 at 77, 78, 79, 80 K (read, ± 0.02), so α ≈ 1 above 77 K is shown. Three things do not fit together. The caption gives the panels as 65.5–69 K and 71–80 K, the colour bars as 65.0–68.5 K and 72–79 K, and Fig. 1f has points from 64.5 to 80 K. The top curve of the right panel gives V/I ≈ 50 Ω (V ≈ 5 × 10⁻² V at 1 mA, ± 15%), whereas Fig. 1d gives R = 116 Ω at 79 K and 137 Ω at 80 K. And the sentence attributes the linear response to Joule heating, which would make the response nonlinear.

**Literature.** [C-003], the cited [24], says the opposite of what it is cited for: heating renders V(I) "very complex", not linear.

**Alternatives.** The factor of two to three between V/I and R(T) could come from a different voltage-probe pair, a different cooldown or a thermometry offset of about 3 K; the paper does not say.

**Standard practice.** State the contacts, the current mode (pulsed or dc) and the temperature of each curve (P-16, P-18, P-27).

**Strongest reading.** The fitted exponent is within 0.1 of unity at and above 77 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d–f and caption, p. 4; C-003
- **Would settle it:** the temperature of each I–V curve and the contact pair used, with R(T) on the same contacts.
- **Summary:** α ≈ 1 above 77 K is shown; the temperatures labelled, the resistance implied and the role given to heating are mutually inconsistent.

### B-08: T_BKT from the I–V exponent

**Claim (verbatim).** "The intersection of the experimentally determined 𝛼(𝑇) curve with the universal line 𝛼 = 3 yields a BKT transition temperature of" … "≈ 66.06 K." (p. 4)

**Internal evidence.** Fig. 1f shows the fitted exponent passing through 3 between 66.0 and 66.5 K, so the number follows from the procedure. The procedure is the difficulty. In the left panel of Fig. 1e the curves are not straight on the log–log plot: their slope rises continuously with current. The fit lines cover only I ≈ 1.3–2.6 mA, about 0.3 decade, where the slope is largest, so α is the local slope at the highest current. α has no error bars and rises smoothly from 1 to 3 over 11 K.

**Literature.** [C-003], the paper's [24]: "Based on V(I)-characteristics alone, it is thus very hard to judge whether values for Js(T) and even TBKT are correct when extracted from α(T)", and exponents from the high-power regime above T_BKT "are unrelated to BKT-physics". [C-004], the paper's [41]: where nonlinearity "emerges mostly above the resistive transition temperature", inhomogeneity is indicated, and "one should not focus on the scale where a = 3". In B18 the exponent exceeds 1 from 77 K down, while R(T) is finite down to about 72 K.

**Alternatives.** At the top of the warmest left-panel curve (68.5 K, 2.6 mA, V ≈ 0.1 V) V/I ≈ 38 Ω, against ≈ 10 Ω at the low-current end of the same curve and 222 Ω in the normal state (Fig. 1d): the fit is made where the current itself has raised the resistance several-fold, not in a low-voltage power-law regime. Joule heating, or current exceeding the critical current of weak links in an inhomogeneous film [C-004], would do this with no vortex unbinding. Neither is excluded (P-27, P-28).

**Standard practice.** α is taken where V(I) is a power law over a decade or more at the lowest voltages, with heating excluded, and compared with an independent probe [C-003].

**Strongest reading.** The logarithmic slope of V(I) at the highest currents used passes through 3 near 66 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1e,f, p. 4; C-003; C-004
- **Would settle it:** pulsed low-current I–V curves showing a power law over at least a decade, with α(T) compared with a measured superfluid stiffness.
- **Summary:** The exponent is a local slope over 0.3 decade at the highest currents of curved I–V traces; the paper's own refs. [24] and [41] warn against reading this as BKT.

### B-09: Two analyses confirm a BKT transition

**Claim (verbatim).** "This value is in close agreement with 𝑇BKT = 66.85 K obtained independently from the resistive transition measurements, further confirming the occurrence of a BKT transition in the BSCCO thin films." (p. 4)

**Internal evidence.** Two numbers near 66–67 K are obtained for one sample, B18: a Halperin–Nelson extrapolation (B-05) and the α = 3 crossing (B-08). Neither carries an uncertainty, the first exists in three versions (66.85, 66.15, 67 K), and the second depends on the current window. The two are not independent tests of BKT physics: both mark the temperature at which this film's dissipation becomes very small, and any mechanism that takes R to zero near 66–70 K would bring both analyses to about the same temperature. No I–V data are shown for B08D or B06C, for which the BKT regime is also asserted (Fig. 2h, Fig. S4, Table S3).

**Literature.** [C-003] shows what confirmation looks like: T_BKT and Tc0 from R(T) and from the superfluid stiffness "match within 1% even though data were obtained in disjunct temperature intervals", and the stiffness drops "within 50 mK". It also uses the estimate T_BKT = Tc0(1 − 4Gi), with the Ginzburg–Levanyuk number Gi = 7e²ζ(3)R_N/(π³h). Inverting it for the paper's pairs: B18 (66.85/76.19 = 0.88) needs R_N ≈ 2.9 kΩ per square; B08D (39.9/66.5 = 0.60) needs ≈ 9.5 kΩ; B06C (78/82 = 0.95) needs ≈ 1.2 kΩ. The measured resistances are 222 Ω, 266 Ω and 7 Ω for Hall bars of unstated geometry. A film acting as one 2D sheet at a few hundred ohms per square would have T_BKT within about 2% of Tc0, far from the separations claimed. If instead every CuO2 bilayer conducted as an independent sheet (about 23 in 35 nm, which the paper's "layered VdW nature", p. 4, may intend), a square bar gives 5–6 kΩ per sheet and T_BKT/Tc0 ≈ 0.75–0.8, between the two values claimed. The estimate therefore cannot test the claim until the geometry and the interlayer coupling are stated; what it shows is that the spread from 0.60 to 0.95 in one material needs them. [C-003] applies it to a disordered NbN film.

**Alternatives.** Inhomogeneous broadening [C-004]; heating in the I–V curves [C-003]. See B-06 and B-08.

**Standard practice.** P-13, P-27, P-28: an independent probe of the stiffness; I–V in the right regime; a stated sheet resistance.

**Strongest reading.** In B18 a Halperin–Nelson fit and a high-current I–V exponent both point to about 66–67 K as the temperature below which dissipation vanishes. These are, in the abstract's own words, "signatures consistent with" BKT; they do not confirm it.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 4, Fig. 1d–f, SI p. 12, Table S3; C-003; C-004
- **Would settle it:** superfluid-stiffness data on the same film, and the sheet resistance, so that the size of the T_BKT–Tc0 separation can be tested.
- **Summary:** Two fits on one sample agree near 66–67 K; that is compatible with BKT but equally with a broadened transition, which is not excluded.

### B-10: Origin of the 0.8 K difference

**Claim (verbatim).** "This minor temperature discrepancy (≈ 0.8 K) between the two experimental approaches originates from fundamental differences in the vortex excitation mechanisms inherent to each measurement protocol" (p. 4)

**Internal evidence.** 66.85 − 66.06 = 0.79 K, as stated. With the SI's 66.15 K the difference is 0.09 K. Neither temperature has an uncertainty, and the α(T) points are 0.5 K apart, so the paper has not shown that the two values differ at all. The explanation offered (edge penetration against uniform nucleation) is asserted; no measurement bears on it.

**Literature.** None cited.

**Alternatives.** Fit-window and thermometry uncertainty of order 1 K (compare B-07) explain a 0.8 K difference without any physics.

**Standard practice.** A difference is interpreted only once it exceeds the combined uncertainty (P-3).

**Strongest reading.** The two fitted temperatures differ by 0.1–0.8 K, depending on which HN value is used.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4; SI p. 12; Fig. 1f
- **Would settle it:** uncertainties on both temperatures.
- **Summary:** No uncertainties are given, so no discrepancy is established; the mechanism proposed for it is asserted without a test.

### B-11: Quasi-two-dimensional superconductor

**Claim (verbatim).** "Since the phase coherence length extracted from the MC analysis at 68 K (𝓁𝜙 ≈ 277 nm) is much larger than the film thickness, and the 𝑅(𝑇) analysis together with the non-linear 𝐼–𝑉 characteristics exhibit BKT behavior, the BSCCO thin film can be treated as a quasi two-dimensional superconductor." (p. 4; Conclusion: "the results demonstrate a quasi two-dimensional transport as observed via the BKT transition")

**Internal evidence.** Two supports are offered. (i) lφ = 277.81 nm at 68 K (Fig. 2b) against 35 nm. This length is a parameter of the 2D fluctuation fit, so using it to justify the 2D fit is circular; and it is from B08D, while the BKT analysis is on B18. By the same criterion the condition fails at higher temperature: the fitted lφ is 28.0 nm at 78 K and 21.9–34.8 nm at 80–90 K, at or below the thickness (see C-02). (ii) BKT behaviour, which B-06, B-08 and B-09 find compatible with the data but not established. The SI extends the conclusion to B06C, a 100 nm film, from an HN fit alone (p. 14).

**Literature.** That Bi-2212 is electronically quasi-two-dimensional is the common background the paper cites ([19], [20], not opened). The claim here is that these measurements demonstrate it.

**Alternatives.** A three-dimensional, inhomogeneous film with a broadened transition gives the same R(T) foot and curved I–V traces.

**Standard practice.** Dimensionality of a superconducting film is normally shown by the angular dependence of the upper critical field or of the resistive transition in tilted fields, or by a stiffness jump (P-13). Only perpendicular fields were used.

**Strongest reading.** Two-dimensional models can be fitted to the data; that is consistent with, but does not demonstrate, quasi-two-dimensional superconductivity.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-09
- **Basis:** paper: p. 4, Fig. 2b–g labels, Fig. 1d–f, SI p. 14
- **Would settle it:** the angular dependence of the resistive transition or of Hc2 in tilted field (2D Tinkham cusp against 3D anisotropic behaviour).
- **Summary:** 2D models fit, but the supporting length comes from the 2D fit itself and the BKT evidence is not conclusive, so 2D is assumed, not demonstrated.

### B-12: τφ ≫ τ from the R(T) analysis

**Claim (verbatim).** "This is further supported by an electron scattering time of 𝜏 ≈ 1.8 × 10−15 s and a dephasing time of 𝜏𝜙 ≈ 2.4 × 10−10 s extracted from the 𝑅(𝑇) analysis, satisfying the condition 𝜏𝜙 ≫ 𝜏 [4, 44, 45] required for quantum interference effects." (p. 4)

**Internal evidence.** These values appear nowhere else: not in Fig. S3b, which carries the R(T) fit of B08D, and they differ from the pair given for B18 on p. 3 (2.83 × 10⁻¹⁵ s, 2.06 × 10⁻⁹ s). As shown under B-02, the R(T) model cannot determine τ and τφ separately, whichever sample they refer to. A dephasing time of 2.4 × 10⁻¹⁰ s at about 70–80 K is 2 × 10³ times ħ/(kB·T) ≈ 1 × 10⁻¹³ s; the paper does not comment on that scale, and the ranges it cites for τφ are not tied to this temperature in the text. This review did not open a source that fixes a limit, so the scale is noted, not used.

**Literature.** [4], [44], [45] are cited for the condition, which is standard; not opened.

**Alternatives.** Not applicable.

**Standard practice.** P-3, P-26; a value beyond the usual scale is acknowledged and accounted for (P-15).

**Strongest reading.** None: the two values are not determined by the analysis they are attributed to.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** B-02
- **Basis:** paper: Eqs. 4–6; p. 3; p. 4; Fig. S3b
- **Would settle it:** an independent estimate of τ (from the sheet resistance and Hall density) and of τφ (from a fit in which it is identifiable).
- **Summary:** The times are attributed to a fit that cannot separate them, appear in no figure and differ from the pair given on the previous page.

### B-13: T_BKT of B08D

**Claim (verbatim).** "The BKT analysis of the 𝑅(𝑇) data yields a transition temperature of 𝑇BKT ≈ 39.9 K (see SI)." (p. 6)

**Internal evidence.** Fig. S3c shows the Halperin–Nelson curve over 55–65 K with the label "T_BKT = 39.9 K". The returned temperature is 15 K below the bottom of the fitted window, so it is an extrapolation controlled by the curvature of ten or so points. Table S3 gives 33 K for the same sample. The measured R reaches the axis (< 0.3 Ω on a 25 Ω scale) near 45 K. No uncertainty.

**Literature.** None needed.

**Alternatives.** A different window would return a different T_BKT; the 33 K of Table S3 suggests it did.

**Standard practice.** P-3, P-11, P-16.

**Strongest reading.** A Halperin–Nelson form fitted to 55–65 K extrapolates to zero resistance somewhere between about 33 and 40 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S3c; p. 6; Table S3
- **Would settle it:** the fit repeated over several windows with uncertainties, and the resistance on a logarithmic scale down to the noise floor.
- **Summary:** The value is an extrapolation 15 K below the fit window and Table S3 gives 33 K for the same sample.

### B-14: A BKT regime from 39.9 K to 66.5 K

**Claim (verbatim).** "The temperature range between 𝑇BKT and 𝑇𝑐 corresponds to the BKT regime." (p. 6; Fig. 2h)

**Internal evidence.** For B08D the regime is 26 K wide, T_BKT/Tc = 0.60 (0.45 with the Table S3 values 33 K and 74 K). Its lower edge is the extrapolated value of B-13; its upper edge is the Tc of a six-quantity fit made over 72–80 K (Fig. S3b). No I–V data, and no other probe, exist for this sample. In Fig. 2h the resistance in this range falls from about 35 Ω to zero.

**Literature.** By the estimate used in [C-003] (see B-09), T_BKT/Tc0 = 0.60 requires about 9.5 kΩ per square per independent 2D sheet. The bar measures 266 Ω at 100 K, which is about 6 kΩ per sheet only if each of the 23 or so bilayers of a square bar conducts independently; the paper states neither the geometry nor the coupling. [C-004] names a marked rounding of R(T) as a typical signature of mesoscopic inhomogeneity, and its inhomogeneous model gives R(T) "a marked tail above Tc".

**Alternatives.** A broad distribution of local Tc in a polycrystalline, mixed-orientation film; grain-boundary weak links with thermally activated phase slips. Either gives a long resistive tail. Nothing in the paper excludes them (P-8, P-28).

**Standard practice.** P-13, P-28.

**Strongest reading.** Between about 45 and 66 K the resistance of B08D is small but finite. Why is not established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-13
- **Basis:** paper: Fig. 2h, Fig. S3b,c, Table S3; C-003; C-004
- **Would settle it:** I–V exponents and a stiffness measurement on B08D, with its sheet resistance.
- **Summary:** A 26 K wide BKT regime rests on an extrapolated fit with no second probe; its width is not compared with a sheet resistance, and a broadened transition is not excluded.

## Group B summary

- Verdicts: 0 Supported, 8 Partially Supported, 6 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01 (Tc used in the MC analysis), B-09 and B-11 (dimensionality, used by C-02), B-12 (used by C-02)
- Registry changes made in this phase: B-06 changed from headline to not headline. The abstract's BKT sentence ("signatures consistent with") is carried by B-09 and B-11; B-06 is the stronger inference from fit quality alone, which the abstract does not repeat.
