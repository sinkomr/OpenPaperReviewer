# Group E: Photoluminescence, absorption and band gap

### E-01: Ambient band gap, 2.52 eV

**Check.** The Tauc fit is in Fig. S6b (not supplied); Fig. 9 gives 2.51 eV at ambient (±0.02 eV reading), consistent with 2.52 eV. A gap of 2.52 eV corresponds to an edge near 492 nm; the ambient transmission onset in Fig. 8c is near 450 nm (2.76 eV), as expected for a Tauc extrapolation. No uncertainty is quoted; the fit window and the reference spectrum are not stated; and the indirect form is assumed from a calculation [31], not tested against a direct-gap fit. The introduction attributes 2.52 eV to [30] (p. 4), while Sec. III C lists the literature range as 2.56-2.66 eV (p. 13) and calls the measured value "close"; both statements cannot give the same literature value. [52] cautions that Tauc analysis gives erroneous gaps in some oxides (abstract, C-006).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 9, p. 4 vs p. 13; C-006
- **Would settle it:** the Tauc fit with window and uncertainty, and a direct-gap alternative
- **Summary:** The value is consistent between text and Fig. 9; no uncertainty, fit window or direct-gap test, and the literature value is quoted two ways.

### E-02: PL origin attributed to defects [31]

**Check.** [31] was reached at abstract level (C-002): it confirms indirect gaps and "visible light-emitting properties" in CaV2O6 and MgV2O6 but the abstract does not mention oxygen vacancies or donor-acceptor pairs. The statement cannot be confirmed or refuted from the material available.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-002 (abstract only)
- **Would settle it:** the full text of [31]
- **Summary:** The defect attribution could not be checked against [31].

### E-03: Complete PL quenching near 1 GPa

**Claim (verbatim).** "The optical measurements show complete PL quenching near 1 GPa" (Abstract; p. 14)

**Internal evidence.** Fig. 8a (300 dpi, peak height above the spectral floor, ±3 points): against the ambient peak, the 0.4 GPa spectrum has about 35% (the red curve, which has no clear legend entry), 0.6 GPa about 24% and 0.9 GPa about 19%; the spectra from 1.5 to 9.8 GPa show only weak features near 580 and 850 nm of about 5% of the ambient peak, and those from 14.2 GPa on are flat. Fig. 8b shows only four integrated points (0, ≈0.49, ≈0.65, ≈0.98 GPa), no units, no marked zero and no error bars; with the frame bottom as zero they fall to about 18%, 10% and 7%. The quenching is continuous from ambient, about 65% complete at 0.4 GPa and about 80% at 0.9 GPa, and about 95% from 1.5 GPa. "Complete near 1 GPa" is therefore loose: about a fifth of the signal remains at 0.9 GPa and a weak residual persists to ~10 GPa. (Phase 7: the Phase 3 values "30%, 20%, 8%" for 0.4, 0.6, 0.9 GPa were misread and are replaced.)

**Literature.** None needed.

**Alternatives.** Sample-to-sample and spot-to-spot intensity variation; focusing changes with pressure; changes in absorption (E-04).

**Standard practice.** Several loadings; same spot; intensity normalised to a reference (P-19, P-22).

**Strongest reading.** The 705 nm PL of CaV2O6 falls by about two thirds by 0.4 GPa, by about 80% at 0.9 GPa and to a ~5% residual from 1.5 GPa; the quenching is practically complete by 1.5 GPa. The verdict stays Supported because "near 1 GPa" can be read as up to 1.5 GPa and a ~5% residual is practically complete; read strictly ("complete" at 1 GPa) it would be Partially Supported and, as a headline claim, Major.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 8a-b
- **Summary:** PL falls ~65% by 0.4 GPa, ~80% at 0.9 GPa and to a ~5% residual from 1.5 GPa; "complete near 1 GPa" is loose but practically met; single run.

### E-04: Quenching "directly related" to the VO5 → VO6 change

**Claim (verbatim).** "One can immediately see that this optical quenching is directly related to VO5 to VO6 coordination change." (p. 14)

**Internal evidence.** The text says the sample is a single C2/m (VO5) phase up to 0.6 GPa and the first new reflections appear at ~1.0 GPa (B-01), while Fig. 8a-b show the PL already at ~35% at 0.4 GPa and ~24% at 0.6 GPa (E-03), so about two thirds of the quenching precedes the structural change, within the pressure-scale uncertainty (Ag against ruby) that the paper does not quantify. The authors' best reply is that Fig. 2c plots 79.5% C2/m at 0.6 GPa, so some C2 may already exist; but there is no XRD point at 0.4 GPa, where the PL is already down by two thirds, and the text states a single phase at 0.6 GPa (B-01). The coordination change itself is not demonstrated (B-06). The transmission drops sharply above 1 GPa (Fig. 8c) and the sample darkens, which reduces excitation and emission; the paper does not separate these effects, but they cannot explain the loss at 0.4-0.6 GPa, where transmission is unchanged. The sentence rests on timing alone.

**Alternatives.** Darkening; defect-level shifts within C2/m; laser heating or spot drift; no ruby line is seen in the PL spectra, so the pressure scale of this run is not visible.

**Strongest reading.** The PL falls to near zero over 0-1.5 GPa, a range that spans the onset of the structural transition; a causal link to the coordination change is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 8a-b, p. 7 (single C2/m phase to 0.6 GPa), Fig. 8c
- **Would settle it:** PL and XRD at matched pressures in one loading, plus PL excitation-power and absorption at 488 nm
- **Summary:** About two thirds of the PL is lost by 0.4 GPa and three quarters by 0.6 GPa, before the new phase is reported; the link is by timing only.

### E-05: Non-radiative pathways from local polyhedral distortions

**Claim (verbatim).** "complete PL quenching near 1 GPa due to non-radiative recombination pathways introduced by local polyhedral distortions" (Abstract; p. 14)

**Internal evidence.** Eq. 5 is the general definition of quantum efficiency. The stated cause is that "highly distorted coordination configurations drastically raises the localized defect-state density"; no defect density, lifetime, temperature or power dependence is measured. The only structural support is the VO5 distortion index rising to ~1 GPa (Fig. 4b, 0.0973 → 0.0997, +2.5%), which is a small change of a refined quantity. The PL is itself attributed to defects (E-02, unverified), so the explanation is that defects both create the emission and, with a rise in density, remove it, which is not tested.

**Literature.** [31] (C-002) not confirmed for the defect origin.

**Alternatives.** Absorption of excitation/emission by the darkening sample; defect-level shifts relative to band edges; quenching by pressure-dependent electron-phonon coupling; focus drift.

**Standard practice.** Time-resolved PL, temperature dependence, and absorption at the excitation wavelength (P-29, P-7).

**Strongest reading.** PL is largely quenched by ~1 GPa (E-03); the paper offers a mechanism consistent with this but does not test it.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. 5, Fig. 4b, Fig. 8; no lifetime or temperature data
- **Would settle it:** time-resolved PL under pressure and the absorption at 488 nm for the same samples
- **Summary:** The quenching is observed; the non-radiative mechanism is asserted with no test.

### E-06: Band gap rises to 2.67 eV near 1 GPa, then falls

**Claim (verbatim).** "the optical band gap increases to about 2.67 eV at about 1 GPa" (p. 14; Abstract "non-monotonic evolution of the indirect optical band gap")

**Internal evidence.** Fig. 9 readings (±0.02 eV; ±0.1 GPa): 2.51 (0), 2.62 (0.4), 2.66 (0.7), 2.50 (1.1), 2.47 (1.6). The maximum is at ~0.7 GPa, not 1 GPa (2.66, not 2.67; both within reading), and rests on one point; the rise is +0.15 eV in 0.7 GPa (0.21 eV/GPa) and the fall −0.19 eV in 0.9 GPa (recomputed), from five points, no error bars, one run. Over 0.4-0.7 GPa the sample is a single C2/m phase according to XRD, so the rise is not inside the mixed-phase region as the text says ("the system enters into the mixed phase"). The transmission spectra of Fig. 8c collapse between 0.7 and 1.1 GPa, so the 1.1 and 1.6 GPa edges are determined from weak signal (the legend colours of Fig. 8c cannot be matched unambiguously to pressures above 1 GPa: the blue curve labelled 3.4 GPa is stronger than those labelled 1.1-2.9 GPa). The spectra in Fig. 8c-d carry sharp lines near 825 and 885 nm in every curve, which look like source emission lines (my reading; not stated), suggesting the transmission was not divided by a reference spectrum; the methods give no reference, thickness or fit window (P-28). A gap coefficient of 0.2 eV/GPa is large for an oxide semiconductor (typically tens of meV/GPa; the other data in this paper, MgV2O6 (Fig. 10) up to ~0.09 eV/GPa; I recall this as typical and have not verified it against a source).

**Literature.** [52] shows that Tauc extraction can be erroneous for some oxides (C-006); not opened beyond the abstract.

**Alternatives.** Changes in sample thickness, scattering and the transmitted-light spectrum with pressure; a different linear region chosen for the Tauc fit.

**Standard practice.** Absorbance from a reference measurement through the medium, the known path length, a stated fit window and repeated loadings (P-28, P-3).

**Strongest reading.** The Tauc-derived indirect gap varies non-monotonically over 0-1.6 GPa by about ±0.1-0.2 eV, with a maximum near 0.7 GPa; the size is not shown to exceed the uncertainty of the method.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Low
- **Basis:** paper: Fig. 9, Fig. 8c-d, Sec. II p. 6
- **Would settle it:** gap values with uncertainties from reference-corrected absorbance in more than one loading, with the Tauc windows
- **Summary:** A rise then fall of 0.15-0.2 eV is plotted from five points without uncertainty; normalisation and thickness are not described.

### E-07: Transition as the origin of the gap anomaly

**Check.** The argument is timing and a general statement about V-3d conduction states (p. 15). The gap maximum (≈0.7 GPa) is below the XRD onset (≈1.0 GPa); no electronic-structure calculation is made, and the paper itself says that "Further calculations of electronic structure and optical conductivity measurements are needed to establish the microscopic origin" (p. 16). The sentence is hedged where it says "plausible explanation" and not where it says "natural microscopic origin".

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 15-16 (limitation stated), Fig. 9 vs Fig. 2c
- **Would settle it:** DFT band structure of the C2/m and C2 structures
- **Summary:** A plausible link by timing; no calculation, and the paper itself says one is needed.

### E-08: Colour change from O to V charge transfer [21]

**Check.** The source [21] was reached at metadata level only (C-008); the attribution cannot be checked. The colour sequence itself is shown (Fig. 9, 10).

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-008 (metadata only)
- **Would settle it:** the full text of [21]
- **Summary:** The charge-transfer attribution could not be checked against [21].

### E-09: Gap decreases above 17 GPa and stabilises at ~2.05 eV

**Claim (verbatim).** "Above 17 GPa, the optical band gap decreases and stabilizes to a value of about 2.05 eV around 22 GPa" (p. 16; Abstract "stabilization of the optical gap")

**Internal evidence.** Fig. 9: 2.17 (17.3), 2.16 (18.3), 2.10 (19.4), 2.12 (20.7), 2.05 (21.8), then 2.04-2.08 eV to 30.7 GPa (±0.02 eV reading). A decrease of ~0.12 eV from 17.3 to 21.8 GPa followed by a constant value within scatter is what the plot shows. There is no value between 2 and 16 GPa, where the sample is dark (Fig. 9 photographs), so the gap "decreases" only from the first measurable point at 17.3 GPa, and the stage at which it dropped from 2.47 eV (1.6 GPa) to 2.17 eV is not observed; the abstract's "non-monotonic evolution" and "stabilization" are consistent with this but the sentence does not say that. No error bars; the Tauc analysis of weak transmission (Fig. 8d) is subject to the same cautions as E-06.

**Literature.** None needed.

**Alternatives.** None for the plotted values; the interpretation is in E-10.

**Strongest reading.** The Tauc gap measured from 17.3 GPa decreases by about 0.1 eV to 21.8 GPa and is constant within ±0.03 eV to 30.7 GPa.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 9
- **Summary:** The plotted points show a drop then a plateau from 17 GPa; the 2-17 GPa range is unmeasured.

### E-10: Alignment "proves" a coupled structural-electronic transition

**Check.** The gap plateau begins at ~22 GPa (Fig. 9), the distortion-index rise at 20.8 GPa (Fig. 4b), the EOS split at 23.1 GPa (Fig. 3), the Raman broadening at 12-17 GPa (Fig. 7). These span 12-23 GPa, a band of several GPa, and each is itself a mild feature (C-06). A coincidence of two weak anomalies within 2-3 GPa does not prove coupling, and "plateau" means the gap stopped changing, which is the opposite of a transition feature in the gap. The paper says calculations are needed (p. 16) but then calls the result proof.

(Phase 7 defence pass: the sentence that follows on p. 16 states the limitation, "Further calculations of electronic structure and optical conductivity measurements are needed to establish the microscopic origin of these changes under pressure", and the Conclusions (p. 18) do not repeat "proves" or "coupled" but list the gap plateau as one manifestation of the isosymmetric transition. The overstatement is local, so by the rubric's rule on limitations the paper itself states, the severity is Minor; the verdict stays Unsupported.)

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, Fig. 4b, Fig. 7, Fig. 9, p. 16
- **Would settle it:** the same as C-06 plus a calculation of the gap from the refined structures
- **Summary:** Coincidence within a few GPa of weak features is called proof of coupling; the paper states that calculations are needed.

### E-11: Zhao et al. on LiVO3 [53]

**Check.** The abstract of [53] (C-007) states that a transition near 5 GPa converts "partial VO4 tetrahedrons" to VO6 and that the "coordination environment change results in an electron density rearrangement around Li and O atoms". The paper's sentence matches. [53] concerns ionic and electronic transport and tetrahedral-to-octahedral conversion; it does not report an optical gap.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-007
- **Summary:** The statement matches the abstract of [53]; the analogy to the gap is the paper's.

### E-12: InTaO4

**Check.** No reference is attached to the statement and no InTaO4 entry is in the list of 54 references (p. 15, 19-24). The claim cannot be checked from the paper.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 15 (no citation marker), reference list pp. 19-24
- **Would settle it:** the missing reference
- **Summary:** A literature claim without a reference.

### E-13: Urbach tail [52]

**Check.** The abstract of [52] (C-006) says that Tauc analysis gives erroneous gaps for niobates and that excitonic contributions matter; it does not mention Urbach tails. The use for "slight differences" of 0.04-0.14 eV cannot be confirmed from the abstract.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-006 (abstract only)
- **Would settle it:** the full text of [52]
- **Summary:** The Urbach-tail attribution could not be checked; the abstract stresses a different point.

## Group E summary

- Verdicts: 3 Supported, 3 Partially Supported, 4 Unsupported, 0 Contradicted, 3 Cannot Evaluate
- Claims that other groups depend on: E-03 (E-04, E-05), E-06 (E-07, F-03), E-09 (E-10, C-06)
- Registry changes made in this phase: none
- Phase 7: E-03 numbers corrected after re-reading Fig. 8a (verdict unchanged); E-10 severity lowered from Major to Minor (p. 16, p. 18); see 07_verification.md
