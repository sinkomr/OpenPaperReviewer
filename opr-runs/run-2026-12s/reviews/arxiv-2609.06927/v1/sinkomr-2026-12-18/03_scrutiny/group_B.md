# Group B: Photoluminescence quantum yield

The PLQY procedure is in Supplementary Note 2, which was not supplied, and the main text states no absorption, collection efficiency or uncertainty. The only evidence a reviewer has is the plotted PLQY values and the plotted spectra, which allows one cross-check (below). For the same-device comparison in Fig. 2a, integrated counts were taken as peak × FWHM × 1.064 from the 400 dpi crop: IX ≈ 1.87k counts × 150 meV ≈ 298 count·eV; X0 ≈ 0.80k × 22 meV ≈ 18.7 and X− ≈ 0.33k × 30 meV ≈ 10.5 count·eV, so X_A ≈ 29 count·eV; ratio ≈ 10 (range 7 to 15 from ±20% on each factor). Direct integration of the vector curves of Fig. 2a gives 284 and 25 count·eV, a ratio of ≈ 11. Fig. 2c at the same power (4.47 µW) gives IX ≈ 23.1% and X_A ≈ 0.64% (marker positions read from the vector figure, ±0.5 and ±0.03 points), a PLQY ratio of ≈ 36 (range 30 to 40), so the PLQY ratio is about 3 times (3.1 to 3.6) the raw ratio.

### B-01: Monolayer MoSe2 PLQY below 1%

**Claim (verbatim).** "The PLQY of monolayer MoSe2 is below 1%, consistent with the previous reports" (p. 4, Fig. 2c)

**Internal evidence.** Fig. 2c shows X_A at 0.5 to 0.75% over the whole power range, and Fig. 2f a mean of 0.6% with a spread from about 0.06 to 1.6% (one point above 1%). The text's "below 1%" holds for the mean and for most devices.

**Literature.** [21] (C-006) reports about 1% for as-prepared monolayer MoS2 at room temperature (an earlier maximum quoted as 0.6%) and over 95% after treatment, and shows that the value depends on defects and treatment; it is a different material and temperature. [22] (C-013) could be reached at record level only; by its title it concerns radiative lifetimes. No source opened gives a PLQY for monolayer MoSe2 at 77 K.

**Alternatives.** The monolayer reference is MoSe2 on SiO2 in the same device (Fig. 1b); doping by the substrate, trion formation (the X− peak is visible in Fig. 2a) and defects set that value, as [21] (C-006) and the doping dependence in C-010 indicate.

**Standard practice.** The reference is measured in the same optical environment as the sample and with the same procedure (P-23, P-24); the paper uses the same device but not the same stack.

**Strongest reading.** The monolayer MoSe2 in these devices has a PLQY of about 0.6% at 77 K by the paper's own procedure; the cited works support the order of magnitude for another material at room temperature.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c, 2f; C-006
- **Would settle it:** A cited 77 K PLQY measurement for MoSe2 monolayers on SiO2.
- **Summary:** The 0.6% is the paper's own value; the cited support is for MoS2 at room temperature and a source not read.

### B-02: IX PLQY of about 38% at low power

**Claim (verbatim).** "the PLQY of IX emission is much higher, reaching ~38% at low excitation power" (p. 4, Fig. 2c)

**Internal evidence.** Fig. 2c gives ≈ 38% at 0.6 µW, ≈ 31% at 1 µW and ≈ 8% at 140 µW (read). The absolute value rests on Note 2 (not supplied): absorption of MoSe2 in the stack, collection efficiency (measured, value not given), emission pattern and the treatment of the substrate. The raw count ratio of IX to X_A in Fig. 2a is about 10 to 11 whereas the PLQY ratio is about 36 (above); the factor of about 3 (3.1 to 3.6) between them is not explained in the main text.

**Literature.** None gives a PLQY for IX in this system; the PLQY of the monolayer in [21] (C-006) is not transferable.

**Alternatives.** An error in the stack-specific absorption or in the angular collection of an emitter with an out-of-plane dipole component would move the absolute PLQY by factors of a few (an order-of-magnitude estimate, not a computation).

**Standard practice.** Absolute PLQY is reported with its uncertainty and a check on a reference emitter (P-3, P-5, P-23); none is given in the main text.

**Strongest reading.** IX emission is much brighter in counts than intralayer emission in the same device and its PLQY is of the order of 10 to 40%; the absolute value cannot be judged.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a, 2c; Supp. Note 2 not supplied
- **Would settle it:** Note 2 with absorption, collection efficiency, emission pattern and an uncertainty budget, ideally with a check against a reference emitter of known PLQY.
- **Summary:** Absolute PLQY rests on a calibration that is not in the main text; the PLQY ratio is about 3 times the raw count ratio.

### B-03: Faster PLQY fall with power, from annihilation

**Claim (verbatim).** "the PLQY of IX emission decreases faster than that of intralayer exciton with increasing excitation power, which can be readily understood by considering the much longer lifetime of IXs, making them more susceptible to high-density accumulation that induces nonradiative processes such as exciton–exciton annihilation" (p. 4)

**Check.** Fig. 2c: IX PLQY falls from ≈ 38 to ≈ 8% over 0.6 to 140 µW (a log–log slope of about −0.27 in PLQY against power from 1 µW to 140 µW: ln(31/8)/ln(140) = 0.27), X_A from ≈ 0.7 to ≈ 0.5%. The observation is shown. The explanation is the common one for long-lived excitons but is not tested (no lifetime against power, no fit of an annihilation rate). Local heating at 1 to 100 µW in a 1.2 µm spot (≈ 90 W cm⁻² per µW) and saturation of a finite number of radiative or trapping sites would also lower PLQY with power; a finite site density is the natural consequence of the self-trapping picture the paper proposes.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c
- **Would settle it:** TRPL against power showing a density-dependent decay, with a fitted annihilation coefficient.
- **Summary:** The faster fall is shown; annihilation is the usual explanation and untested here.

### B-04: Average IX PLQY of 35.2%

**Claim (verbatim).** "The quantum yield of IX emission reaches 35.2% on average" (Abstract; p. 5, Fig. 2f)

**Internal evidence.** Fig. 2f shows 34 MoSe2/PEA devices under "~1 µW", a labelled mean of 35.2%, a box of about 27 to 45%, whiskers from about 10 to 65% (read ±2 points), and 13 devices above 40% (text). The numbers are self-consistent. What is missing from the main text: the PLQY definition and each correction (absorption of the particular stack, collection efficiency and its wavelength dependence, emission pattern), an uncertainty on any single device, how the "average" was formed (a linear mean is implied), how devices were chosen (stated: "all fabricated devices"), and the excitation density, which matters because PLQY falls from ≈ 38 to ≈ 8% across 0.6 to 140 µW (Fig. 2c), so a nominal "~1 µW" with a power error of ±30% changes PLQY by about ±8% (relative) near 1 µW. The cross-check in the preamble shows that the PLQY ratio exceeds the raw count ratio by a factor of about 3, and the same direction recurs in Fig. 4 (vector curves of Fig. 4a, ±30%: for WSe2/PEA the raw ratio is ≈ 16 to 26 and the PLQY ratio ≈ 87; for WS2/PEA ≈ 5 to 8 and ≈ 34), so in three heterostructures the PLQY ratio is 3 to 6 times the raw count ratio.

**Literature.** [21] and [22] (C-006, C-013) do not give an IX PLQY. Within the paper, the WSe2/MoSe2 IX PLQY of about 0.5% (Fig. 2f) is the only comparison value; no cited source is given for IX PLQY in TMD/TMD heterostructures.

**Alternatives.** A systematic error in absolute calibration, equal for all heterostructures, would move all PLQYs together and would leave the ratios between heterostructures unchanged; Fig. 2f's ratios (70, 59) are therefore as uncertain as the correction itself.

**Standard practice.** For a tier-3 claim (a PLQY far above any published IX value) the evidence should exceed the routine: a stated calibration with an uncertainty budget and a cross-check with a reference emitter (P-3, P-5, P-11, P-23).

**Strongest reading.** In 34 as-made devices IX emission is spectrally integrated about 10 times brighter than the intralayer emission of the monolayer region, and the authors' calibration gives a mean PLQY of 35.2%; the calibration itself was not available.

- **Headline:** yes
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a, 2c, 2f; Fig. 4a, 4b; Supp. Note 2 not supplied
- **Would settle it:** Supplementary Note 2 with all corrections and an uncertainty budget, plus a calibration check on a known emitter measured in the same setup.
- **Summary:** The absolute PLQY depends on a calibration absent from the main text; a factor of about 3 to 6 separates raw-count ratios from PLQY ratios in three heterostructures.

### B-05: More than 50 times the monolayer

**Claim (verbatim).** "over 50 times higher than that of the corresponding constituent TMD monolayer" (Abstract; p. 3, p. 5)

**Internal evidence.** From Fig. 2f, 35.2 / 0.6 = 59, which exceeds 50 by the stated means. Within one device (Figs. 2a, 2c) the PLQY ratio is ≈ 36 at 4.47 µW, ≈ 43 at 1.07 µW and ≈ 52 at the lowest power of 0.63 µW (marker positions in Fig. 2c), below 50 except at the lowest power, and the same-device raw count ratio is ≈ 10 to 11 (7 to 15). The mean of 59 and the same-device values of 36 to 52 differ by 12 to 40%, within the spread of the devices. The headline factor therefore rests on a correction of about 3 relative to the raw spectra (see B-04) in a calibration not shown. The reference "monolayer MoSe2" lies on SiO2 and the heterostructure on a 65 nm PEA flake (Fig. 1b), so absorption and emission pattern differ between the two regions.

**Literature.** [21] (C-006) shows that a monolayer's PLQY depends strongly on its treatment and environment (from about 1% to over 95%); the "monolayer" denominator is a property of this device (0.6%), not a fixed benchmark. Doping state is visible in the X− peak of Fig. 2a (C-010 is the standard reference for the doping dependence).

**Alternatives.** A lower PLQY of the monolayer in this particular environment would inflate the ratio without changing the IX PLQY; the other direction does not apply.

**Standard practice.** The ratio is reported from the same stack or the same correction for both regions (P-23, P-24); not shown.

**Strongest reading.** In the same devices IX emission is about 10 times more intense in integrated counts than the intralayer emission, and the authors' calibration raises the PLQY ratio to 36 to 59; "over 50" is the mean of that calibration.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-04
- **Basis:** paper: Fig. 2a, 2c, 2f; C-006; C-010
- **Would settle it:** The same-region ratio of integrated counts together with the absorption and collection factors for each region.
- **Summary:** A tenfold count ratio is shown; the ">50" depends on an unexplained correction of about 3.

### B-06: Maximum PLQY above 60%

**Claim (verbatim).** "13 devices exhibit PLQYs exceeding 40%, with the highest value reaching 65.3%" (p. 5; Abstract: "the highest value exceeding 60%")

**Check.** Fig. 2f shows a top point at ≈ 65% (read ±3), in agreement with the text. The count of 13 above 40% cannot be checked in the plot to the unit (about 12 to 14 points lie above 40%). The spectrum is in Fig. S11 (not supplied). The claim restates B-04's calibration at its extreme; the same missing note applies.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** B-04
- **Basis:** paper: Fig. 2f; Fig. S11 not supplied
- **Would settle it:** Fig. S11 with the calibration for that device.
- **Summary:** The maximum matches Fig. 2f; the device spectrum and calibration are in the missing supplement.

### B-07: Narrower spread than the monolayer

**Check.** Fig. 2f: MoSe2/PEA IX spans about 10 to 65% (a factor 6.5), monolayer MoSe2 about 0.06 to 1.6% (a factor 27), WSe2/MoSe2 about 0.09 to 1.2% (a factor 13). On a log scale the IX distribution is therefore narrower, as stated. A PLQY is bounded by 100%, which compresses the spread on a log scale as the value approaches unity, so the narrowness partly reflects the bound; the paper's inference ("robust and reproducible") is hedged ("suggests") and fits 34 devices from one laboratory.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 2f shows a factor-6.5 spread for IX against a factor 27 for the monolayer; the bound at 100% partly explains it.

### B-08: Nine of 27 WSe2/MoSe2 devices detectable

**Check.** The text discloses the selection: the 0.5% is an average over the nine detectable devices out of 27 (Fig. 2f shows about nine points). The selection raises the average, so the stated ratio of about 70 between IX in MoSe2/PEA and in WSe2/MoSe2 is a lower bound on the ratio across all devices. No detection limit is given. The statement is consistent with the figure.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The selection of nine detectable WSe2/MoSe2 devices is disclosed and consistent with Fig. 2f.

## Group B summary

- Verdicts: 2 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 3 Cannot Evaluate
- Claims that other groups depend on: B-04, B-05
- Registry changes made in this phase: none
