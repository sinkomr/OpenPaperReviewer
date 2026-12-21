# Group D: Comparison with the interlayer exciton of WSe2/MoSe2

### D-01: The 1.38 eV peak of the WSe2/MoSe2 region

**Claim (verbatim).** "in the WSe2/MoSe2 heterostructure region, an emission peak around 1.38 eV was observed, which is attributed to momentum-direct IXT/T according to the extensive previous studies24,25" (p. 4; Fig. 2d)

**Internal evidence.** Fig. 2d shows the peak, at 1.372 eV in the vector data, in the region where WSe2 and MoSe2 overlap. "Momentum-direct" presumes near-aligned layers; the paper states "precise long-edge alignment" (p. 4) and reports no twist angle.

**Literature.** The abstract of [25] confirms a direct-gap interlayer exciton in this pair, seen in absorption, with "an intrinsic radiative lifetime of 0.40 nanoseconds for the lowest direct-gap interlayer exciton in a tungsten diselenide/molybdenum diselenide heterostructure". The same abstract says of the emission: "Through comparison with photoluminescence spectra, this study identifies a momentum-indirect emission mechanism" [C-020]. So the reference cited for a momentum-direct emission peak reports, at least in its abstract, that the photoluminescence of this heterostructure involves a momentum-indirect process. The full text of [25] and reference [24] were not read.

**Alternatives.** The 1.37 eV band may be the direct interlayer exciton, a phonon- or defect-assisted indirect one, or a mixture; the paper shows nothing that separates them.

**Standard practice.** A measured twist angle, and a statement of which transition the emission is assigned to and why.

**Strongest reading.** The peak is the interlayer emission of WSe2/MoSe2, as in earlier work. That this emission is momentum-direct is not shown here and is not what the abstract of the cited reference says.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d; paper: p. 4; C-020
- **Would settle it:** the twist angle of the device, and the passage of ref. 25 on which the momentum-direct label for the emission rests.
- **Summary:** Fig. 2d shows the WSe2/MoSe2 interlayer peak at 1.37 eV, but no twist angle is given and the abstract of ref. 25 describes the emission mechanism as momentum-indirect.

### D-02: IX_T/P much stronger than IX_T/T in the same device

**Check.** In Fig. 2d, at 12.5 μW, the MoSe2/PEA band peaks at 2056 counts and the WSe2/MoSe2 band at 85 counts (it is plotted ×6). Integrating the plotted curves gives 268.7 against 8.5 counts·eV, a ratio of 32 (27 if integrated over wavelength). The two regions are different optical stacks, so this is a ratio of detected counts at equal incident power, which is what the sentence claims.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** In Fig. 2d the MoSe2/PEA band has about 30 times the integrated counts of the WSe2/MoSe2 interlayer band at 12.5 μW.

### D-03: IX emission said to dominate the WSe2/MoSe2 spectrum

**Claim (verbatim).** "strong IX emission dominates the PL spectra of the WSe2/MoSe2 region, suggesting efficient interlayer coupling and favorable momentum alignment between MoSe2 and WSe2 layers10" (p. 4; Fig. 2d)

**Internal evidence.** In the WSe2/MoSe2 spectrum of Fig. 2d the interlayer peak (85 counts at 1.372 eV) is about as high as the intralayer peaks at 1.61 eV (78 counts), 1.645 eV and 1.73 eV. Integrated, the band below 1.50 eV holds 8.5 counts·eV and the lines above 1.55 eV hold 7.9, so the interlayer band carries about half of the emission. It is the largest single feature and does not dominate. The intralayer lines are suppressed relative to a bare monolayer (795 counts for X0 at 4.47 μW in another device, Fig. 2a), so there is transfer; how complete it is cannot be read from one spectrum. Across all devices, 18 of 27 WSe2/MoSe2 heterostructures show no detectable interlayer emission (p. 5).

**Literature.** [10] was not opened.

**Alternatives.** Residual intralayer emission of comparable strength is what partial contact or imperfect coupling gives.

**Standard practice.** The quality of a reference heterobilayer is usually documented by the quenching ratio of the intralayer lines, the twist angle, and encapsulation (P-6). None is given.

**Strongest reading.** In this device the interlayer band is present and accounts for about half of the emission; coupling exists. That it is efficient, and the alignment favourable, is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2d; paper: p. 5
- **Would settle it:** the intralayer quenching ratio and twist angle of this device, and of the 27.
- **Summary:** In Fig. 2d the interlayer band carries about half of the WSe2/MoSe2 emission, with intralayer peaks of similar height, so "dominates" and "efficient coupling" overstate what is shown.

### D-04: Effective radiative-efficiency ratio of about 300

**Claim (verbatim).** "we find that the effective radiative efficiency ratio of IXT/P to IXT/T reaches a maximum of approximately 300" (p. 5; Fig. 2e)

**Internal evidence.** Fig. 2e plots nine values between 288 and 116; the maximum, 288 at 4.5 μW, matches "approximately 300". The quantity is the output of a model that corrects the measured intensities for "the reduced absorption of MoSe2 due to the top monolayer WSe2 and the competing charge transfer from MoSe2 to PEA and WSe2" (p. 4), and "detailed calculations are provided in Supplementary Note 3", which I do not have. The main text does not define "effective radiative efficiency", give the model's equations or assumptions, or attach an uncertainty. The measured input can be compared with the output: at 12.5 μW the integrated counts of the two bands in Fig. 2d differ by a factor of about 30, and Fig. 2e gives 250 at that power. The model therefore multiplies the measured ratio by about 8.

**Literature.** None cited for the method.

**Alternatives.** Not assessable without the model. The branching of carriers between two acceptor layers in the trilayer is inferred from intensities, which requires assumptions about the yields in each region that are themselves the unknowns.

**Standard practice.** A derived ratio is reported with its defining equation, inputs and propagated uncertainty (P-2, P-3, P-8). For a factor this large, the unprocessed ratio is normally given alongside (P-10).

**Strongest reading.** The detected-count ratio in the device shown is about 30. The value of 300 depends on a model that is not available.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2d, 2e; paper: pp. 4–5 (model only in Supplementary Note 3, not available)
- **Would settle it:** Supplementary Note 3, with the definition of the ratio, each correction factor and its uncertainty.
- **Summary:** Fig. 2e shows a maximum of 288, but the model that turns a measured count ratio of about 30 into 250–290 is only in Supplementary Note 3.

### D-05: Two orders of magnitude above momentum-direct interlayer excitons

**Claim (verbatim).** "the radiative recombination efficiency of this momentum-indirect IX exceeds that of momentum-direct IXs in monolayer TMD/TMD heterostructures by two orders of magnitude" (abstract; p. 3; p. 5)

**Internal evidence.** Three numbers in the paper bear on this. (1) Detected counts in one trilayer device at 12.5 μW: about 30 times more for IX_T/P than for IX_T/T (Fig. 2d, D-02). (2) Ratio of the mean reported PLQYs at ~1 μW: 35.2 / 0.49 = 72 (Fig. 2f), where the WSe2/MoSe2 mean is over the nine of 27 devices that emit at all and the PLQYs themselves cannot be evaluated (C-05); averaged over all 27 the ratio would exceed 200, which describes this reference set, not the class. (3) The model ratio of 116–288, and about 160 in a second device, which exceeds 100 and comes from Supplementary Note 3 (D-04, D-06). Only the third reaches two orders of magnitude, and it is the one that cannot be checked.

The wording goes beyond the measurements in two further ways. "Radiative recombination efficiency" reads as a statement about the radiative process, but no radiative rate is determined: that needs the yield divided by the lifetime for both excitons, and no lifetime is given for IX_T/T. The numbers that exist point the other way for the rate: with a yield of 0.35 and the decay constants of Fig. 1e (4.2 and 43 ns), the radiative lifetime of IX_T/P is between 12 and about 120 ns, while the paper's reference [25] reports an intrinsic radiative lifetime of 0.40 ns for the direct interlayer exciton of WSe2/MoSe2 [C-020]. An intrinsic and a thermally averaged lifetime are different quantities, so this compares scale only; it indicates that the brightness is a matter of yield, not of a faster radiative transition. And the comparison class is "momentum-direct IXs in monolayer TMD/TMD heterostructures" in general, while the reference is the authors' own WSe2/MoSe2 devices, made by dry transfer without hBN encapsulation or annealing (p. 8), of which two thirds show no interlayer emission and of which the one shown has intralayer lines as strong as the interlayer band (D-03). The introduction itself says that visible emission from such bilayers needs "h-BN encapsulation11, annealing13, and precise twist-angle alignment" (p. 2). No literature value for an optimised heterobilayer is compared.

**Literature.** None is cited for a quantum yield of the WSe2/MoSe2 interlayer exciton, and I did not find and open one in this run. For the radiative lifetime of the direct interlayer exciton, the abstract of [25] gives 0.40 ns [C-020].

**Alternatives.** A weakly coupled reference bilayer lowers the denominator and enlarges the ratio with no difference in the radiative process.

**Standard practice.** A comparison stated against a class of materials is made against the best reported members of the class or against references shown to be representative (P-6, P-13, P-19), with independent lines of evidence for a result that reverses the usual order of direct and indirect transitions (P-11).

**Strongest reading.** At 77 K the interlayer band of MoSe2/PEA is 30 to 70 times brighter, in detected counts and in reported PLQY, than the interlayer band of the emitting WSe2/MoSe2 devices made in this study.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-04
- **Basis:** paper: Fig. 1e, 2d, 2e, 2f; paper: p. 2, p. 5, p. 8; C-020
- **Would settle it:** Supplementary Note 3; lifetimes of both excitons at matched power so that radiative rates can be compared; and a reference WSe2/MoSe2 device with measured twist angle, hBN encapsulation and quenched intralayer emission.
- **Summary:** Directly shown ratios are about 30 (counts) and 72 (mean PLQY against the nine emitting of 27 unencapsulated devices); two orders of magnitude appears only through an unseen model, and no radiative rate is measured.

### D-06: A ratio of about 160 in a second device

**Claim (verbatim).** "For another device shown in Fig. S10, this ratio reaches a maximum of approximately 160." (p. 5)

**Internal evidence.** The evidence is Fig. S10, which I do not have. The text adds that in this device "no detectable emission was present from IXT/T" in the trilayer region, so the ratio there is built from emission in the separate regions through the same model as D-04.

**Literature.** None.

**Alternatives.** Not assessable.

**Standard practice.** As D-04.

**Strongest reading.** A second device is reported to give a model ratio about half that of the first; nothing more can be said.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** D-04
- **Basis:** paper: p. 5 (evidence only in Fig. S10 and Supplementary Note 3, not available)
- **Would settle it:** Fig. S10 and Supplementary Note 3.
- **Summary:** The second device's ratio is only in Fig. S10 and uses the unseen model of Supplementary Note 3.

### D-07: Blueshift and sublinear growth in all three regions

**Claim (verbatim).** "IX emission peaks in all three regions show a blueshift and a sublinear increase with increasing excitation power, agreeing well with the behavior of the IX emission6 (Fig. S8)" (p. 4)

**Internal evidence.** The evidence is Fig. S8, which I do not have. For the MoSe2/PEA band in another device, a blueshift (Fig. 2b) and sublinear growth (about P^0.71, from Fig. 2c) are visible in the main text and agree with the sentence.

**Literature.** [6] was not opened. Sublinear growth is also the behaviour expected of a finite set of emitting states [C-017], which is relevant to E-10 and not to this observation.

**Alternatives.** Not applicable to the observation.

**Standard practice.** Power-law exponents stated with their fits.

**Strongest reading.** Consistent with the main-text data for one of the three bands; the rest is in Fig. S8.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4 (evidence only in Fig. S8, not available); paper: Fig. 2b, 2c
- **Would settle it:** Fig. S8 with the fitted exponents.
- **Summary:** The power series for the three regions is only in Fig. S8; the main-text data for MoSe2/PEA agree with the description.

## Group D summary

- Verdicts: 1 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 3 Cannot Evaluate
- Claims that other groups depend on: D-05 (G-03, G-04)
- Registry changes made in this phase: none
