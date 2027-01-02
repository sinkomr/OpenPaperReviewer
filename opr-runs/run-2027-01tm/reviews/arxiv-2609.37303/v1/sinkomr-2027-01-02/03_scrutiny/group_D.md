# Group D

### D-01: EDS measures the platelet composition

**Claim (verbatim).** "The local elemental compositions of BSTS platelets were determined by SEM–EDS and correlated with their AFM-measured thicknesses."

**Internal evidence.** The beam is 20 kV. The Kanaya–Okayama range, R = 0.0276·A·E^1.67/(Z^0.889·ρ) μm (formula from memory, not checked against a source), with A ≈ 128 g/mol, Z ≈ 53, ρ ≈ 7.0 g/cm³ (computed from the paper's lattice constants), E = 20 keV, gives R ≈ 2.2 μm, that is 9 to 90 times the platelet thicknesses. So a large and thickness-dependent part of the signal comes from the MoS2, and from the glass if the cleaved MoS2 is thin enough (its thickness is not given). The paper notes increased uncertainty for the thinnest platelets (p. 12); that covers the unquantified Bi, not the substrate, the formula or thicker platelets. Table S1 lists no Mo or S and every column sums to 100 at.%; how they were removed is not stated. Every column also violates the 40 at.% cation content of M2X3 (24.9–35.7 at.%). Errors quoted to 0.1–0.6 at.% cannot include these effects.

**Literature.** SEM-EDS can be quantitative with a k-ratio protocol; standardless analysis is subject to much broader errors and may not determine a compound's formula [C-011].

**Alternatives.** S Kα and Mo Lα lie near Bi Mα (about 2.3 and 2.4 keV; recalled values), so substrate lines can be traded against Bi in the deconvolution, most strongly for thin platelets. That would produce 'n.q.' Bi below 49 nm and a Bi/Sb ratio that rises with thickness. Sb L and Te L lines also overlap. Nothing in the paper excludes this.

**Standard practice.** Lower beam energy, thickness-aware (thin-film) quantification, standards, a bare-substrate spectrum, and spectra with fits (P-15, P-3, P-4). None of these is reported.

**Strongest reading.** The EDS detects Sb, Te and Se, and Bi in thicker platelets; the percentages are not validated compositions.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Sec. 2, p. 4; Table S1
- **Would settle it:** Cross-section TEM-EDS, or WDS/EDS at low kV with thin-film modelling, on platelets of several thicknesses.
- **Summary:** The 20 kV probe reaches far below the platelets and the tabulated values are inconsistent with the M2X3 formula.

### D-02: Thickness-dependent composition with a crossover at 49 nm

**Claim (verbatim).** "EDS analysis reveals a systematic thickness dependence of the platelet composition, with an apparent crossover around 49 nm"

**Internal evidence.** Table S1 does show Bi at.% rising and Te at.% falling with thickness in the tabulated numbers. The values are subject to D-01: a substrate contribution that falls with thickness can, through line overlaps and the quantification, give a thickness dependence even for uniform platelets. The 'crossover' coincides with where Bi stops being quantified (49 nm: 0.1±0.0 at.%). The figure and table disagree for the thinnest platelets (D-05), and a 73 nm platelet has Te/Se = 4.1, like the thin ones. One region of one growth was measured, one value per platelet.

**Reply from the paper (Phase 7).** Te/Se falls from about 9 to 1 (Table S1), and mere dilution by substrate elements would not change a ratio between two platelet elements, so this trend is the hardest to dismiss. It still comes from a quantification whose cation fractions contradict the formula, with unstated handling of substrate lines and overlaps, and no thickness control.

**Literature.** None specific.

**Alternatives.** Substrate and overlap artefact (D-01); real composition gradient; location-to-location variation.

**Standard practice.** Controls with a thickness-independent reference, such as exfoliated source flakes of known composition across the same thickness range (P-4, P-5).

**Strongest reading.** The EDS output, as processed, changes with platelet thickness.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** D-01
- **Basis:** paper: Table S1; Fig. 5c
- **Would settle it:** Apply the same EDS procedure to exfoliated BiSbTe1.5Se1.5 flakes of 25–250 nm on MoS2.
- **Summary:** The thickness dependence is not separable from substrate and quantification effects.

### D-03: Bi/Sb linear increase

**Claim (verbatim).** "Above this thickness, the Bi/Sb ratio increases approximately linearly with platelet thickness, reaching a value of 2.2 for a 246 nm plate."

**Internal evidence.** From Table S1 a straight line over 49–246 nm has slope 0.0107 /nm and R² = 0.91; 24.4/11.3 = 2.16 at 246 nm.

**Literature.** None.

**Alternatives.** As D-01.

**Standard practice.** As D-01.

**Strongest reading.** The tabulated ratio rises roughly linearly; whether the platelets do is not established.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-01
- **Basis:** paper: Table S1
- **Would settle it:** As D-02.
- **Summary:** The arithmetic holds for the table, but the ratios inherit the unvalidated quantification.

### D-04: Fit quality

**Claim (verbatim).** "R2=0.99 ... R2=0.99 ... R2=0.81"

**Internal evidence.** Unweighted least squares on Table S1: Bi/Sb, 49–246 nm, R² = 0.91; Te/Se, 25–49 nm, R² = 0.25; Te/Se, 54.5–246 nm, R² = 0.58. Fig. 5c carries error bars, and inverse-variance weighted fits to its plotted points (error bars read approximately, small ones floored at 0.05–0.2) give R² of about 0.95–0.99 for Bi/Sb and above 0.99 for thin-range Te/Se, so both 0.99 labels can be reproduced. The thick-range Te/Se fit without the 73 nm point, which is not visible in Fig. 5c, gives about 0.75–0.76, near but not equal to 0.81. The weighting is not stated, the error bars are undefined, and the thin-range Te/Se values plotted differ from Table S1 (D-05).

**Literature.** Not applicable.

**Alternatives.** Weighted fit (consistent with the plot) or excluded points, neither disclosed.

**Standard practice.** State the fit, weights and exclusions (P-6, P-10).

**Strongest reading.** The 0.99 labels are reproducible as weighted fits to the plotted points; they do not describe an unweighted fit to the tabulated data.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-01
- **Basis:** paper: Table S1; Fig. 5c
- **Would settle it:** Publish the fitted points, weights and fit ranges.
- **Summary:** The 0.99 values appear to rest on unstated weighting of the plotted points, not on the tabulated data alone.

### D-05: Te/Se two regimes

**Claim (verbatim).** "Te/Se ratio, which can be evaluated over the entire investigated thickness range, shows two distinct regimes: below 49 nm, it decreases steeply with thickness, while above 49 nm, the decrease continues but with a markedly reduced slope."

**Internal evidence.** Table S1 gives 4.95 (25 nm), 9.17 (32.5), 7.52 (35), 4.57 (46), 5.17 (48), 3.97 (49): it does not decrease steadily from 25 nm. Fig. 5c instead plots about 9.2, 7.5, 5.0 at 25, 32.5, 35 nm, that is, the table's values reassigned among the three thinnest platelets. The text's '104.7 cm-1 at a Te/Se ratio of 9.2' likewise pairs the 25 nm Raman value with the table's 32.5 nm ratio. At 73 nm the table gives 4.12, which is not visible in Fig. 5c.

**Reply from the paper (Phase 7).** Even in Table S1, Te/Se is higher below 49 nm than above it, falls from 9.17 at 32.5 nm to 3.97 at 49 nm, and an unweighted line has a slope of −0.10 /nm over 25–49 nm against −0.013 /nm over 49–246 nm. The two regimes survive; the steady fall from 25 nm does not.

**Literature.** None.

**Alternatives.** A transcription or sorting error in either the table or the figure.

**Standard practice.** One consistent set of values (P-9).

**Strongest reading.** In the EDS output Te/Se is 4–9 below 50 nm, mostly 1–3 above it, and falls much faster from 32.5 to 49 nm than at larger thickness.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-01
- **Basis:** paper: Table S1; Fig. 5c; Sec. 3, p. 13
- **Would settle it:** Correct the table or the figure from the raw spectra.
- **Summary:** Two regimes remain in Table S1, but the steady steep decrease from 25 nm appears only in Fig. 5c.

### D-06: Near-nominal window

**Check.** Table S1 Bi/Sb at 120.5, 126, 143, 157 nm: 1.19, 0.72, 1.06, 0.90; Te/Se 1.5–1.9. The description fits the table, which is itself unvalidated.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** D-01
- **Basis:** paper: Table S1
- **Would settle it:** As D-01.
- **Summary:** Correct as a reading of the table; the table is not validated.

## Group D summary

- Verdicts: 0 Supported, 4 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-02
- Registry changes made in this phase: none
