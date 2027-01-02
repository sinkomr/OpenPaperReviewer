# Group C: Selective area epitaxy and stoichiometric shift

### C-01: selective growth

**Claim (verbatim).** "By employing selective area epitaxy (SAE), we realize laterally confined Bi4Te3 nanostructures" (Abstract, p. 1)

**Internal evidence.** Fig. 8c-f and Fig. S3 show confined ribbons of 50-500 nm; Fig. S3e shows the Bi4Te3 (000l) series from a 100 nm array.

**Literature.** Selective growth of Bi4Te3 nanostructures has been used before in the same group's junction work [C-006].

**Alternatives.** Deposits on the mask below SEM contrast are not excluded; the claim does not need that.

**Standard practice.** SEM plus diffraction is usual.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 8; paper: Fig. S3; C-006
- **Summary:** SEM shows growth confined to trenches down to 50 nm and XRD shows c-axis Bi4Te3 in an array.

### C-02: composition depends on width

**Claim (verbatim).** "nanostructures that exhibit a feature-dependent stoichiometric deviation." (Abstract, p. 1)

**Internal evidence.** Sec. 4 says TEM and XRD of arrays showed deviations that grow as dimensions shrink. No TEM data on this are shown. Fig. S4 plots (0009) profiles for many samples but labels none by width, length, growth condition, composition or planar/nanostructure. Fig. S3 shows one width (100 nm) with c = 41.89 ± 0.02 Å, the planar value.

**Literature.** Composition depending on selective-area geometry is known in III-V growth [C-004], and Jalil et al. stated that the Bi/Sb diffusion difference shifts composition in trenches [C-001]. The effect is therefore expected; that does not measure it here.

**Alternatives.** Fig. S4's spread could come from different flux settings, from different thicknesses, or from sample-height offsets in θ/2θ scans; the Si(111) reference is not shown for those traces.

**Standard practice.** A width series grown under one set of fluxes, each with composition and a planar reference on the same chip (P-5).

**Strongest reading.** The paper reports that it observed such a deviation; the data that would show it are not in it.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Sec. 4, pp. 13-15; paper: Fig. S4
- **Would settle it:** Peak positions (referenced to Si) or compositions versus width for arrays grown at identical fluxes, with a planar reference.
- **Summary:** No figure or table relates composition or peak position to feature width.

### C-03: diffusion mechanism

**Claim (verbatim).** "This phenomenon, which we term the selective stoichiometric shift, arises from the unequal lateral diffusion of Bi and Te adatoms" (Abstract, p. 1)

**Internal evidence.** The argument is that Bi4Te3 growth uses both fluxes, so unequal L_D in Eq. (1) changes the arrival ratio. Calculation (assuming L >> W, L_D-Bi = 12 nm, L_D-Te = 15 nm, each element following Eq. (1)): the Te:Bi arrival ratio is multiplied by (1 + 30/W)/(1 + 24/W) = 1.011, 1.027, 1.048, 1.081 for W = 500, 200, 100, 50 nm. From Fig. 3b this is about 0.4 percentage points less Bi at 100 nm and 0.8 at 50 nm.

**Literature.** The same physics is given for Bi and Sb in [C-001].

**Alternatives.** Width-dependent Te desorption or incorporation (Fig. 5b shows composition is sensitive to surface temperature), or mask-dependent local temperature, would also shift composition; none is tested.

**Standard practice.** Width series at fixed flux, with a flux-ratio control (P-14).

**Strongest reading.** A reasonable hypothesis consistent with the sign of a Te-rich shift, if such a shift is measured.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** C-02, C-04
- **Basis:** paper: Sec. 4; C-001
- **Would settle it:** The width series of C-02 fitted with the two-element model, compared with alternatives.
- **Summary:** The mechanism is plausible but the observation and the Te diffusion length it needs are not shown.

### C-04: Te diffusion length

**Claim (verbatim).** "The analysis revealed an intrinsic imbalance in the lateral diffusion lengths of Bi and Te adatoms (LD−Te = 15 ± 0.5 nm, slightly exceeding LD−Bi)" (Conclusion, p. 19)

**Internal evidence.** p. 15 says L_D-Te came from thicknesses of ribbons 500, 200 and 50 nm wide compared with Eq. (1), with TEM and XRD compositions. None of these numbers is given. Fig. S4, cited for it, holds unlabelled peak profiles. Calculation: at W = 50 nm, d ln(R_eff)/dL_D = (2/W)/(1 + 2 L_D/W) = 0.04/1.6 = 2.5 % per nm, so ±0.5 nm needs thickness or rate to about ±1.3 %; at 500 nm to about ±0.2 %. Eq. (1) gives one growth rate, and how it splits between Bi and Te when both limit growth is not written out.

**Literature.** L_D-Bi = 12 nm on Si3N4 comes from Bi2Te3 selective growth with Te in excess, where L_D-Te could not be measured. The same source says L_D-Te had been extracted from stoichiometric alloys, Bi4Te3 among them, and refers to a 2022 thesis [C-001]. The thesis (the paper's ref. [14], C-008) was not opened. The paper presents the extraction as part of this analysis and does not cite the thesis for the value, so its data are not offered here.

**Alternatives.** A thickness excess set by Bi alone, or a temperature or mask effect, could give a different fitted value.

**Standard practice.** Measured thickness versus width with the fit and its uncertainty (P-14).

**Strongest reading.** None beyond the authors' report that the fit gave 15 nm.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: p. 15; paper: Fig. S4
- **Would settle it:** The thickness-versus-width table, compositions, the two-element model and the fit with uncertainty.
- **Summary:** No thicknesses, widths, compositions or fit behind 15 ± 0.5 nm are given.

### C-05: flux compensation

**Claim (verbatim).** "By compensating the Te flux according to the SAE analytical model, stoichiometrically stable Bi4Te3 nanostructures were realized across a wide range of feature sizes." (Conclusion, p. 19)

**Internal evidence.** Fig. 8 shows morphology only. No composition, peak position or Te flux value is given for corrected growths. Sec. 4 says each size was grown in a separate run, and p. 27 says array structures were grown under conditions identical to the planar films. Calculation: the model in C-03 implies a Te flux reduction of about 7.5 % at 50 nm.

**Literature.** No outside source bears on it.

**Alternatives.** Nanostructures may look identical in SEM with or without correction.

**Standard practice.** Composition of corrected and uncorrected structures at each width (P-5).

**Strongest reading.** Selective growth was carried out at several widths.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** C-04
- **Basis:** paper: pp. 15-16; paper: Fig. 8
- **Would settle it:** Composition of corrected and uncorrected nanostructures at each width, with the fluxes used.
- **Summary:** No composition of any corrected nanostructure and no corrected flux values are shown.

### C-06: array keeps orientation

**Check.** Fig. S3e shows (0003) to (00036) and substrate peaks.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S3e
- **Summary:** The 100 nm array shows the (000l) series of Bi4Te3.

### C-07: (0009) peaks as evidence

**Claim (verbatim).** "This observed shift in the (0009) reflection for nanostructures compared to planar films provides direct structural evidence of the selective stoichiometric shift" (Supporting Information 2.3, p. 29)

**Internal evidence.** Fig. S4 stacks profiles whose (0009) peaks lie between about 18.55° and 19.2°, with a dashed line at 19.05°. Calculation: the largest displacement (about 0.5°) is several times the about 0.07° expected from C-03 at 50 nm, using the move of this reflection between BiTe (d = c/5, c = 24.0 Å, 18.47°) and Bi4Te3 (19.05°), about 0.08° per percentage point of Bi [C-003].

**Literature.** [C-003] supports that peaks move with composition.

**Alternatives.** Flux series in planar films, sample displacement or zero offset.

**Standard practice.** Label every trace, include the Si peak, and give independent compositions (P-13).

**Strongest reading.** Some samples have (0009) away from 19.05°.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. S4
- **Would settle it:** The same figure with each trace labelled by sample, width, fluxes and measured composition, aligned to Si(111).
- **Summary:** The traces do not say which are nanostructures, which are planar, or what widths they are.

### C-08: TEM thickness and composition

**Check.** No TEM cross-sections with thickness or composition versus width appear in the paper or Supporting Information. All supplementary material is in the PDF, so this is a statement offered without its evidence, not evidence that was withheld from the review.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 13
- **Would settle it:** The TEM thickness and composition data for each width.
- **Summary:** The TEM data referred to are not shown.

## Group C summary

- Verdicts: 2 Supported, 0 Partially Supported, 6 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-05
- Registry changes made in this phase: none
