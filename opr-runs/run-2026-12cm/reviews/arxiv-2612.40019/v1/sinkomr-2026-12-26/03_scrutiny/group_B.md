# Phase 3: Group B

### B-01: Natural-abundance agreement

**Check.** Fig. 1 shows the same bright single-quantum branches and several weaker lines in simulation and data. The agreement is visual, on log colour scales with different ranges; 'quite well' claims no more.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1
- **Summary:** Main lines coincide in Fig. 1.

### B-02: Cause of broadening

**Check.** The simulation keeps only P000 and P001 (86 % of sites). Lekavicius et al. report that natural-abundance ensembles were limited to T2* of a few hundred ns by the nuclear bath [C-005], so hyperfine broadening is the expected cause. The natural sample also differs in dose and anneal; that does not change the direction of this statement.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-005
- **Summary:** Consistent with known nuclear-bath broadening.

### B-03: New features are seen in the data

**Claim (verbatim).** "these novel spectral features are also clearly observed in the experimental data" (Sec. III A 2, p. 6 (features: vertical lines and anticrossings))

**Internal evidence.** Fig. 2b shows the vertical lines near 1.25 and 2.5 mT, the avoided crossing near (70 MHz, 2.5 mT), a kink near (23 MHz, 0.85 mT) and a disturbance near (35 MHz, 1.25 mT), at the positions of Fig. 2a. The vertical lines appear largely as dips, which the paper states. The crossing near (17.5 MHz, 0.63 mT) is hard to see at the printed scale.

**Literature.** Multiphoton and ∆ms = 2 lines of silicon vacancies in cw ODMR are established in 6H-SiC [C-004], and double-slope lines in V2 4H-SiC [C-003].

**Alternatives.** Harmonics of the drive and a second ensemble add lines (B-06, B-07), but do not produce frequency-independent lines or gaps at the predicted crossings.

**Standard practice.** P-9. Line-by-line positions against prediction would strengthen it.

**Strongest reading.** The purified sample shows the predicted rich spectrum, including frequency-independent features and avoided crossings.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2; C-004
- **Summary:** Fig. 2b shows the features at the predicted places.

### B-04: Isotopic purification as the cause

**Claim (verbatim).** "it is evident that the isotopic purification both sharpens the ODMR spectral lines and reveals new spectral features" (Sec. III A 2, p. 6)

**Internal evidence.** Figs. 1b and 2b differ visibly. The two samples also differ in irradiation dose (1×10^19 against 3×10^18 cm^-2), anneal (600 °C against none), material (HPSI substrate against epilayer on n+), RF structure, RF power and excitation laser (Sec. II).

**Literature.** Lekavicius et al. report an order-of-magnitude longer T2* from isotopic purification [C-005], which supports narrowing.

**Alternatives.** Lower defect density, different strain and different RF homogeneity can each change linewidth and which weak lines are visible; nothing in the paper separates them.

**Standard practice.** P-4: one isotope-only comparison is missing.

**Strongest reading.** The purified sample used here shows sharper lines and more features than the natural-abundance sample used here; isotopes are a likely main cause.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II A; C-005
- **Would settle it:** Natural and purified samples with matched dose, anneal and RF structure.
- **Summary:** The two samples differ in more than isotopic content.

### B-05: Explanation of the dips

**Check.** Sosnovsky and Ivanov analyse level-crossing features of V2 with both a field misalignment and hyperfine coupling, and find that such features can be peaks or dips depending on rates [C-007]. The paper reports this as an earlier explanation, not as its own test.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-007
- **Summary:** The cited theory treats both mechanisms.

### B-06: Harmonics enhance lines and add spurious ones

**Claim (verbatim).** "the PL contrast of some of the multi-photon spectral features, such as f−1,2 and f−1,3, appears to be enhanced in the experimental data due to harmonics in the RF drive. This is also the cause of some spurious spectral lines" (Sec. III A 2, p. 6)

**Internal evidence.** Lines with 1/4 and 1/5 of the f1,1 slope appear in Fig. 2b. A 2f or 3f harmonic driving a single-photon transition falls exactly on the f1,2 or f1,3 line, so the explanation is possible. No map with the filter is shown, and f1,2 and f1,3 remain visible in the filtered scans (Fig. 8).

**Literature.** None needed.

**Alternatives.** Genuine four- and five-photon transitions give the same slopes; so does mixing in the amplifier or the excitation of harmonics, which the paper does favour. Nothing shown decides.

**Standard practice.** P-4, P-5: compare the same region with and without the filter.

**Strongest reading.** Harmonics are a plausible cause.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b, Fig. 8
- **Would settle it:** Fig. 2b repeated with a low-pass filter, or the amplifier harmonic spectrum.
- **Summary:** No with/without-filter comparison is shown.

### B-07: Second ensemble with D ≃ 33 MHz

**Claim (verbatim).** "we attribute the faint spectral lines parallel to f−2,1 … to a small ensemble of silicon vacancies with ZFS D ≃ 33 MHz, which could arise from a tilted quantization of ≈ 11° … or a stray longitudinal electric field" (Sec. III A 2, p. 6)

**Internal evidence.** Faint lines meet the axis near 1.17 mT, consistent with D/γ for D = 33 MHz (33/28.0 = 1.18 mT). The cause offered is a quantization axis tilted by about 11° or a stray longitudinal field.

**Literature.** Falk et al. measure d∥ of 1.6-2.7 Hz cm/V for c-axis divacancies [C-001]; no value for V_Si is given in the paper. At that size a 2 MHz change in D would need hundreds of kV/cm.

**Alternatives.** The V2 symmetry axis is fixed by the lattice along c, so a tilted axis needs a different defect or environment that the paper does not identify. Another defect, strain, or substrate emission are not excluded (A-02).

**Standard practice.** P-5, P-15: no power, polarization or field-angle dependence of these lines is shown.

**Strongest reading.** A weak family of lines consistent with D ≈ 33 MHz exists.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III A 2; C-001
- **Would settle it:** Field-angle dependence and depth or position dependence of the faint lines.
- **Summary:** The lines fit D ≈ 33 MHz; neither proposed origin is tested.

### B-08: Anticrossings not reported before

**Check.** A priority statement. The searches in this review found no earlier report for these particular crossings, which does not establish that there is none; the related study [95] is unpublished and was not opened.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: ref. [95]
- **Would settle it:** A systematic literature search by a specialist.
- **Summary:** Priority cannot be established from the material available.

### B-09: Crossings lie on the dark-transition line

**Check.** From Eq. (40), the pairs of lines named in Sec. III F meet at hf = gµB B0 with B0 = D/2, 2D/3, D and 2D (in energy units). Checked for all four.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. (40)
- **Summary:** Recomputed from the resonance conditions.

### B-10: Which state crosses for B1,0 and B2,0

**Check.** The sentence has the labels exchanged. |−3/2⟩ meets |+1/2⟩ at gµB B0 = D, which is B2,0 (∆ms = 2), and meets |−1/2⟩ at 2D, which is B1,0. The caption of Fig. 5 and the following subsections state it correctly.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 5 caption; Sec. III C 1
- **Would settle it:** Exchange the two labels.
- **Summary:** Labels are swapped relative to Fig. 5.

### B-11: Intercepts of the line families

**Check.** With D = 35 MHz, 2D/∆N gives 70, 35 and 23.3 MHz (Eqs. 40-42), and the lines of Figs. 2 and 3 extrapolate there.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. (40), Figs. 2-3
- **Summary:** Arithmetic and figures agree.

## Group B summary

- Verdicts: 6 Supported, 1 Partially Supported, 2 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-03, B-07
- Registry changes made in this phase: none
