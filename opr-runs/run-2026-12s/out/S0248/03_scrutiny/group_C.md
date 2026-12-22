# Group C

### C-01: Two band sets per bilayer

**Check.** Fig. 3a shows two top-layer branches separated by about 0.4 eV at the K point; the bottom layer is faint. Reference 26 was not read; the observation rests on the figure.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a
- **Summary:** Visible in the raw data, mainly for the top layer.

### C-02: Positions of the two gaps

**Check.** From the fit curves of Fig. 3c the midpoints at 0 V are −0.44 and −0.65 eV, consistent with the quoted round values.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a,c
- **Summary:** Recomputed midpoints agree with the text.

### C-03: Bottom-layer neutrality point below E_F

**Check.** The second-derivative image shows faint intensity with the marked point about 0.11 eV below E_F at 12 V. The bottom layer is weak in the raw data, so the energy is approximate (P-14).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b
- **Summary:** Sign of the shift is visible; its size is read only roughly.

### C-04: Screening by the bottom bilayer

**Claim (verbatim).** "The top AB layer shifts very little, which indicates that most of the field-induced charge is screened by the bottom AB layer." (Sec. 2, p.8)

**Internal evidence.** Gap midpoints, which involve both layers, move down by about 65–85 meV from 0 to 12 V (Fig. 3c fit curves), and the top-layer apex moves by a few tens of meV. The bottom neutrality point moves about 0.1 eV. The top-layer shift is smaller, but not negligible.

**Literature.** No outside source is needed.

**Alternatives.** Surface potential or photovoltage changes that shift both layers together; no return-to-0 V measurement excludes them (P-5).

**Standard practice.** A screening fraction needs both layer potentials with uncertainties and a charge estimate from the gate capacitance. Neither is given.

**Strongest reading.** The bottom bilayer shifts more than the top bilayer.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a-c
- **Would settle it:** Layer band-edge positions versus gate with uncertainties and a capacitance estimate.
- **Summary:** Bottom layer shifts more; "very little" and "most of the charge" are not quantified.

### C-05: Band flattening at 6.0°

**Claim (verbatim).** "The band segments that intersect change slope and significantly flatten as seen via white arrows in Fig. 3(b)." (Sec. 2, p.8; abstract)

**Internal evidence.** The evidence is two arrows on second-derivative images (Fig. 3b). No slope, effective velocity or bandwidth is extracted from raw EDC or MDC positions at any gate voltage. In the raw cuts (Fig. 3a) a change at the arrows is hard to separate from the rigid downward shift and the change of relative layer intensity.

**Literature.** C-006 notes that second-derivative processing enhances features but is not guaranteed to retain quantitative spectral information.

**Alternatives.** (i) Second-derivative shaping of broad, overlapping features; (ii) a change in which momentum the hybridised segment sits at as the layers detune; (iii) residual stray-field distortion, which the paper says appears above 12 V. None is excluded by analysis.

**Standard practice.** P-14, P-16: peak positions from raw data across the segment, fitted slope with uncertainty, at 0 and 12 V.

**Strongest reading.** The second-derivative images suggest that the hybridised segments change shape between 0 and 12 V.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a,b; C-006
- **Would settle it:** Fitted dispersions of the two segments from raw data at each gate voltage.
- **Summary:** A change of shape is suggested in processed images; no slope or bandwidth quantifies flattening.

### C-06: Peak separation increases

**Check.** Maxima of the plotted fit curves give upper 182, 193, 219, 222 meV and lower 172, 182, 215, 205 meV, following Fig. 3d within about 10 meV. The claim is the fixed-momentum separation; its meaning is judged in C-07. Error bars of ±5 meV have no stated origin (P-3).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c,d
- **Summary:** The fixed-momentum peak separation rises from about 180 to about 210 meV.

### C-07: Field-tunable hybridisation gaps at 6.0°

**Claim (verbatim).** "electric field tunable hybridisation gaps and band flattening effects occur at higher binding energies." (Abstract)

**Internal evidence.** Δ is the separation of two peaks at one fixed momentum per gap (dashed lines, Fig. 3a), used at all gate voltages. The layers shift by different amounts with gate (C-03, C-04), which moves the avoided crossing in momentum. For two coupled bands, Δ(k) = sqrt(Δ0² + δ(k)²), where δ is the separation of the uncoupled bands at k (derivation: two-level eigenvalues). If δ = 0 at 0 V, going from 180 to 210–219 meV needs δ = sqrt(Δ²−180²) = 108–125 meV with Δ0 unchanged. The relative layer shift read from Fig. 3 is of order 50–100 meV or somewhat more, Detuning alone would give about 7 meV of rise for δ = 50 meV, 26 meV for 100 meV and all of it for 108–125 meV, so it can account for anywhere from a small part to most or all of the increase (calculation; sensitive to the relative shift, which is read only roughly). A nonzero δ at 0 V would change the estimate in either direction.

**Literature.** The paper’s own calculation (Fig. 1d) shows nearly constant gaps.

**Alternatives.** Fixed-momentum detuning as above; change of relative peak intensities on a broad background. Neither is excluded. The paper’s explanation (C-09) is not tested.

**Standard practice.** P-15: fit the separation as a function of momentum at each gate value and take its minimum, or fit a two-band avoided-crossing model.

**Strongest reading.** Gaps exist at both crossings, and the fixed-momentum peak separation depends on gate voltage.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3; Fig. 1d; p.8
- **Would settle it:** Minimum peak separation versus momentum at each gate voltage.
- **Summary:** Gaps are seen, but their increase is measured at fixed momentum while the layers shift against each other.

### C-08: Gaps similar in size

**Check.** Fig. 3d values agree within 5 meV at each voltage.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3d
- **Summary:** Plotted values agree within their bars.

### C-09: Flattening explains the gap increase

**Check.** Stated as "may"; no model or fit connects a slope change to a peak-centroid shift, and the detuning explanation in C-07 is not considered.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.8
- **Would settle it:** A two-band fit that separates coupling from detuning.
- **Summary:** Offered without a test; a simpler geometric cause is open.

### C-10: Agreement with calculation

**Check.** Band topology and the downward shift resemble Fig. 1d. Calculated gaps are about 0.11–0.14 eV against measured 0.18–0.22 eV, which the text does not mention; it names only slope and field-dependence differences.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d; Fig. 3d; p.8
- **Would settle it:** Calculated and measured gaps listed side by side.
- **Summary:** Qualitative shape agrees; measured gaps are about 1.3 to 2 times the calculated ones.

### C-11: Extrema unchanged from separate bilayers (6.0°)

**Claim (verbatim).** "the dispersion around the valence and conduction band extrema is unchanged compared to separate graphene bilayers" (Abstract)

**Internal evidence.** No separate bilayer is measured, and no quantitative comparison of the extrema (curvature, mass, edge position) is made. In the paper's favour, the 6.0° calculation (Fig. 1d) has its hybridisation gaps only well below E_F, and p.6 finds the 0.4 eV sub-band splitting in line with pristine bilayer ARPES (ref 26, not read here); neither compares the measured shape at both extrema. The conduction-band extrema are above E_F at 0 V and not shown. At 12 V the bottom-layer neutrality point shifts below E_F and the bottom layer is faint.

**Literature.** Moiré anticrossings at 6° lie near −0.4 eV in the data, so weak modification near the extrema is physically expected (C-001 describes bands near the Dirac points being distorted at small angles).

**Alternatives.** Modification below the 300 K broadening would not be seen.

**Standard practice.** P-5: a reference bilayer region or a fitted bilayer model.

**Strongest reading.** At 0 V the top-layer valence-band apex shows no visible moiré distortion.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a,b; C-001
- **Would settle it:** Fit of both extrema to a bilayer-graphene model, or a measured reference bilayer.
- **Summary:** Only the top-layer valence apex is seen to look bilayer-like; conduction extrema and a comparison are absent.

## Group C summary

- Verdicts: 5 Supported, 5 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03, C-06
- Registry changes made in this phase: none
