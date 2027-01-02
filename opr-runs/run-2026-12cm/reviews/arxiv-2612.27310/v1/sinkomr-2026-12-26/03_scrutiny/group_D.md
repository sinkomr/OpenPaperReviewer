# Group D: band gap and disorder

### D-01: gap of 3.12 eV for x=0.001

**Claim (verbatim).** "3.12 eV for ZnAl1.989Ho0.001Cr0.01O4" (3.4)

**Internal evidence.** Fig. 9 (Tauc): the extrapolation from the steep rise at about 3.15–3.37 eV reaches 3.12 eV. The x=0 curve has the same rise (D-02).

**Literature.** Polycrystalline ZnAl2O4 is reported at 3.8–3.9 eV [C-005].

**Alternatives.** A sub-gap edge from defects, Cr-related transitions or ZnO (gap near 3.3 eV, recalled, unverified) gives the same feature. Diffuse reflectance of powder needs a stated conversion to α; none is given (P-11).

**Standard practice.** Kubelka-Munk conversion, stated fit window, uncertainty (P-11, P-14).

**Strongest reading.** An absorption edge extrapolating to about 3.1 eV is present; that it is the host band gap is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 9; C-005
- **Would settle it:** Kubelka-Munk analysis to higher photon energy with undoped ZnAl2O4 as reference.
- **Summary:** An edge near 3.1 eV is seen, but its identification as the band gap is not established.

### D-02: gap of 3.70 eV for x=0

**Claim (verbatim).** "The estimated optical band gap for ZnAl1.99Cr0.01O4 is equal to 3.70 eV" (3.4)

**Internal evidence.** The two samples were not treated alike. For x=0.001 the line is fitted to the first steep rise (3.15–3.37 eV); for x=0 it is fitted at 4.0–4.15 eV, the end of the data, after a shoulder. The text states these different regions ("above 3.25 and 4 eV") without a reason. Tracing the x=0 curve in Fig. 9 and fitting over 3.10–3.35 eV gives Eg = 3.02–3.04 eV (slope about 145 per eV; reading uncertainty about ±0.05 eV). By the rule used for x=0.001, the x=0 gap is therefore slightly below 3.12 eV, not 0.58 eV above it. The absorbance spectra (Fig. 10) of both samples share the edge below 400 nm.

**Literature.** 3.70 eV is near the reported 3.8–3.9 eV [C-005], so a second, higher edge at 3.7 eV is possible; the data stop near 4.15 eV, too short to show it.

**Alternatives.** The 0.58 eV difference is produced by the choice of window.

**Standard practice.** One rule for both samples (P-17).

**Strongest reading.** x=0 has a low edge like x=0.001 and a further rise above 4 eV whose origin is not established. No Ho-induced gap change is shown.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 9, section 3.4
- **Would settle it:** Both spectra to at least 5 eV, fitted over the same windows.
- **Summary:** The 3.70 eV value comes from a different fit window; with the window used for x=0.001 the x=0 curve gives about 3.0 eV.

### D-03: gap falls with particle size

**Claim (verbatim).** "This variation suggests that the bandgap energy decreases as particle size increases, as depicted in Figure 4." (3.4)

**Check.** The gap difference is an analysis artefact (D-02), the mean particle sizes are equal (B-02), particles of hundreds of nm are far too large for quantum confinement, and there are two samples. The preceding sentence says the gap was estimated to increase, the opposite of the values.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 9, Fig. 4
- **Would settle it:** A size series with gaps extracted by one rule.
- **Summary:** Neither the gap difference nor a mean size difference is established.

### D-04: direct transition confirmed

**Claim (verbatim).** "the direct transition behavior was confirmed by Tauc's law" (abstract)

**Internal evidence.** (αhν)² is plotted, which assumes a direct transition. The ln(αhν) vs ln(hν−Eg) test (Fig. 10 first) takes Eg from that plot, then recovers n = 0.46 and 0.45, so it is not independent; n depends strongly on Eg and on the window (the x=0 window is the disputed one). No indirect plot is shown.

**Alternatives.** An indirect edge or an Urbach tail can give a short straight segment in (αhν)².

**Standard practice.** Fit n and Eg together over a stated window, or compare direct and indirect plots (P-11).

**Strongest reading.** The data are compatible with a direct-type analysis over a narrow window.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 9, 10
- **Would settle it:** Joint fit of n and Eg, or low-temperature and photoconductivity data with a calculation.
- **Summary:** The exponent test reuses the gap found by assuming a direct transition, so it shows compatibility only.

### D-05: Urbach energies 325 and 275 meV

**Claim (verbatim).** "Urbach energy values of Eu = 325 meV for ZnAl1.99Cr0.01O4 and Eu = 275 meV for ZnAl1.989Ho0.001Cr0.01O4" (3.5)

**Internal evidence.** Eu is the inverse slope of ln α. Read from the fit lines drawn in Fig. 9 (second), with each curve's own axes: x=0 runs from (3.03 eV, −0.33) to (3.20, 0.38): slope 4.1 eV⁻¹, Eu = 0.245 eV. x=0.001 runs from (2.99, 0.29) to (3.31, 1.15): slope 2.72 eV⁻¹, Eu = 0.37 eV. Reading uncertainty about ±0.01 eV. Even if each line were read on the other curve's energy axis, the values would be 0.26 and 0.34 eV. Neither quoted value matches, and the order is reversed. The quoted percentages (8.78, 8.81 %) follow only from the quoted numbers.

**Alternatives.** Labels swapped, or axes changed after fitting.

**Strongest reading.** Slopes of about 0.25 eV (x=0) and 0.37 eV (x=0.001).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 9 (second)
- **Would settle it:** The fit output and the α(E) data.
- **Summary:** The drawn fit lines give about 0.25 and 0.37 eV, reversing which sample has the larger value.

### D-06: significant disorder

**Claim (verbatim).** "This observation indicates a significant disorder in the compounds." (3.5)

**Check.** A broad sub-edge tail is visible (slopes 0.25–0.37 eV). In diffuse reflectance of powders, scattering, the overlapping Cr3+ bands and ZnO can broaden an apparent tail, and α was not derived by a stated method. The data show a broad tail; that it measures lattice disorder is one reading.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 9 (second), section 2
- **Would settle it:** Kubelka-Munk data with undoped ZnAl2O4 reference, or an independent disorder measure.
- **Summary:** A broad tail is seen, but powder reflectance effects are not excluded as its source.

### D-07: disorder caused by Cr3+ and Ho3+

**Claim (verbatim).** "The observed large disorder and defects concentration are attributed to the presence of Cr3+ and Ho3+ ions" (abstract)

**Internal evidence.** There is no undoped and no Cr-free sample, so neither ion's effect can be isolated. Defect concentration is not measured. The quoted Urbach values make the Ho sample less disordered; the drawn lines make it more (D-05). Dopant levels are 0.5 % Cr and 0.05 % Ho of the Al sites.

**Alternatives.** Cation inversion, oxygen vacancies from solid-state processing, the ZnO phase, 99 % precursor impurities, and scattering.

**Standard practice.** Undoped control and replicates (P-6, P-7).

**Strongest reading.** Doped samples show a broad tail; its cause is not identified.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: section 2, section 3.5
- **Would settle it:** Undoped, Cr-only and co-doped samples from the same process, measured alike.
- **Summary:** No control isolates either ion, and defect concentration is not measured.

## Group D summary

- Verdicts: 0 Supported, 3 Partially Supported, 3 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-02, D-05
- Registry changes made in this phase: none
