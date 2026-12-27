# Group D: Optical simulation and the heating interpretation

### D-01: GdFeCo permittivity fitted to reflectance

**Check.** SI S2B fits a two-parameter Drude model (f_p = 1 x 10¹⁵ Hz, γ_p = 1 x 10¹⁴ Hz) to the FTIR reflectance of reference stacks on MgO and Al2O3 and uses the same pair for all substrates. The claim, "qualitative agreement", is what Fig. S8 shows: the position of the MgO Reststrahlen peak and the Al2O3 structure are reproduced. The simulated reflectance is higher than measured throughout: MgO ≈ 0.92 against ≈ 0.75 at the peak and ≈ 0.57 against ≈ 0.37 at 20 µm; Al2O3 ≈ 0.88 against ≈ 0.72 at both peaks (±0.03). The SI says the parameters reproduced "the main features and overall magnitude"; the offset is 0.15-0.2 in R, so the absorbed fraction 1 − R at the MgO peak is ≈ 0.08 simulated against ≈ 0.25 measured (substrate opaque in the band; calculation from the readings). The consequences for the energy-deposition results are taken up under D-02 and D-06. The substrate permittivity files are not supplied.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: SI S2B, Fig. S8
- **Summary:** The fit is qualitative, as stated; the simulated reflectance is 0.15-0.2 above the measurement.

### D-02: Absorption concentrates energy near the interface

**Claim (verbatim).** "Transfer-matrix calculations show that strong absorption concentrates energy deposition near the substrate interface" (Abstract; pp. 3-4)

**Internal evidence.** Fig. 2c and the Fig. 3 lower panels show P_loss in the substrate confined to a thin layer beneath the interface near each absorption maximum; the text gives "the first 200 nanometers" for MgO. Recomputation: the intensity absorption length is 1/α. For MgO, α = 11.4 µm⁻¹ gives 1/α = 88 nm, and 200 nm is 2.3/α, enclosing 1 − e^(−2.3) ≈ 90% of the energy that enters. Other substrates, from the Table II peak coefficients: TiO2 4.2 µm⁻¹ gives 238 nm; α-SiO2 4.6 gives 217 nm; ZnO 5.1 gives 196 nm; Al2O3 11 gives 91 nm. The localisation follows from Beer-Lambert absorption and does not depend on the film permittivity; the film offset noted in D-01 changes the energy entering, not where it is absorbed.

**Literature.** Standard electromagnetic result; the same near-surface heating was stated in Ref. [11] [C-001].

**Alternatives.** None is needed for a calculation result.

**Standard practice.** Validation of the model against measured reflectance (P-27): partially done (D-01).

**Strongest reading.** For each substrate, power absorbed in the substrate near a TO resonance is deposited within about 100-250 nm of the interface.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2c, Fig. 3, Table II; C-001
- **Summary:** The absorption length 1/α is 88-240 nm at the peak coefficients, matching the near-interface localisation in Figs. 2c and 3.

### D-03: A possible source of local heating

**Claim (verbatim).** "providing a possible source of local heating that could suppress magnetization reversal." (Abstract; p. 4; p. 7)

**Internal evidence.** Fig. 2c shows high P_loss near the interface in the substrate. The same figure shows the loss in the GdFeCo layer at the top of the colour scale (10³ W m⁻³), which is saturated, so the film's own absorption cannot be compared with the substrate's. The substrate maximum near 25 µm is read at roughly 10²-10³ W m⁻³ over 0.1-0.3 µm (Fig. 2c), against the film's ≥ 10³ over 20 nm; the integrated powers are therefore of the same order (film ≥ 2 x 10⁻⁵ W m⁻², substrate 10⁻⁵ to 3 x 10⁻⁴ W m⁻² in the figure's normalisation; reading uncertainty about a factor of 3), and the figure cannot say which dominates. The field in the film also falls toward 25 µm (Fig. 2b), so direct film heating decreases while the substrate's near-interface loss rises. No heat-flow calculation or temperature measurement is given.

**Literature.** Heating lowers the efficiency (Ref. [12], 400 K data; 50 versus 25 MHz) [C-002]; Ref. [11] states the substrate surface "generates a significant amount of heat" [C-001].

**Alternatives.** Heating of the film by its own absorption; a reduced phonon-active layer thickness (skin depth); a polarisation or reflectance effect. None is excluded.

**Standard practice.** A thermal model or a spacer or temperature series at a TO wavelength (P-28). Absent.

**Strongest reading.** The calculation identifies concentrated near-interface absorption as a candidate heat source, consistent with earlier findings that heating reduces efficiency; its size relative to the film's own heating is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b, 2c; C-001; C-002
- **Would settle it:** A heat-diffusion calculation using the P_loss profiles, or the switching spectrum near a TO mode at two spacer thicknesses.
- **Summary:** The candidate heat source is shown qualitatively; the paper hedges it, but its size against the film's own absorption is not given.

### D-04: The internal field alone does not give the non-monotonic spectrum

**Claim (verbatim).** "The wavelength dependence of the internal field alone, however, does not reproduce the non-monotonic switching spectrum." (p. 3)

**Check.** Fig. 2b shows |E| in the substrate rising to ≈ 14 µm and then falling toward 25.5 µm, so a switching spectrum proportional to |E| could not rise toward 23 µm and then drop. The statement is right for |E|. |E| is not the driven phonon amplitude, however. At a vacuum-substrate interface at normal incidence with a lossless single-oscillator ε < 0 (n = iκ), |t| = 2/√(1+κ²) falls toward the TO edge, while the polarisation at the surface, P = ε0(ε − 1) t E0, has |P| = 2ε0√(1+κ²) E0, which rises (derivation; assumptions as stated). The paper's later argument that a driven phonon amplitude should "simply increase toward the resonance" (p. 6) is consistent with this, so D-04 is a valid exclusion of an |E|-proportional model, not a test of phonon-amplitude models.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** |E| in the substrate cannot give the rise and fall; |E| is not the phonon amplitude, so this excludes only a field-proportional model.

### D-05: Spectral optimum as a balance

**Claim (verbatim).** "The observed spectral optimum may therefore reflect a balance between efficient phonon excitation and excessive interface-localized energy deposition that suppresses switching." (p. 7)

**Internal evidence.** The only evidence is the visual coincidence of the efficiency fall-off with bright near-interface P_loss in Figs. 2c and 3. No efficiency is compared with a computed quantity. The efficiency also falls where no localised deposition is expected, i.e. in transparent windows between bands (Al2O3 ≈ 18-20 µm: ≈ 5-25%; KTaO3 19-24 µm: ≈ 2-30%; LiNbO3 19-21 µm: ≈ 0-6%; Figs. 3), where the substrate cannot supply interface heat. These are the regions the authors take to lack phonon drive, so they are not counter-examples to a "balance", but the model is not tested there either.

**Literature.** Ref. [11]: the Si3N4 spacer protects the film from persistent demagnetisation [C-001]; Ref. [12]: heating lowers the efficiency [C-002]. Both are earlier, same-group results.

**Alternatives.** (a) Heating of the film by its own absorption. (b) A phonon-active layer thinner than the range of the phonon-induced field (the 1/α length of 88 nm at the MgO peak is comparable to the spacer scale of tens of nm in Ref. [11]). (c) Excitation conditions (A-05). (d) A fall-off set by the high reflectance (≈ 0.75) reducing the transmitted dose. None is tested.

**Standard practice.** A spacer-thickness series at one wavelength inside the fall-off, a fluence series, and a heat-flow estimate (P-28). None shown.

**Strongest reading.** The heating balance is one hypothesis consistent with the data; it is not tested.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Figs. 2c, 3; C-001; C-002
- **Would settle it:** The spectrum near one TO mode at three spacer thicknesses (e.g. 5, 25, 50 nm) and at two fluences.
- **Summary:** The balance explanation is hedged and consistent with Figs. 2c and 3, but rests on a visual correspondence only.

### D-06: Governed by the full optical response

**Claim (verbatim).** "its efficiency is governed by the full optical response of the heterostructure rather than substrate absorption alone." (Abstract; p. 7)

**Internal evidence.** The negative half, "rather than substrate absorption alone", is supported (C-03). The positive half, "governed by the full optical response", would need a computed optical quantity to be shown to determine the efficiency. The paper plots P_loss next to the efficiency (Fig. 3) and compares them by eye; it offers no fit, scatter plot or correlation. The simulation also differs from the measurement (reflectance too high by 0.15-0.2, D-01), uses one fixed Drude film for all substrates, normal incidence and s polarisation for a crossed-beam grating, and substrate permittivities that are not supplied. The paper itself lists unexplained features: out-of-band recovery (F-08), "mode- and material-specific properties" (p. 1), and a possible role of LO-TO splitting (E-02), and describes local heating as "one possible factor" (p. 7, Sec. IV). The abstract's "is governed by" is therefore stronger than the text.

**Literature.** Ref. [11] and [12] relate efficiency to absorption and heating [C-001], [C-002]; neither tests an optical-response model.

**Alternatives.** Phonon-specific properties (mode strength, anharmonicity, damping), sample-to-sample film differences, and excitation conditions (A-05).

**Standard practice.** A quantitative model-data comparison (P-13, P-14). Absent.

**Strongest reading.** The efficiency is not set by the bulk absorption coefficient alone, and the heterostructure's near-interface energy deposition is a candidate additional factor; "governed by" is not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-05
- **Basis:** paper: Figs. 2-3, p. 7, SI S2B, Fig. S8
- **Would settle it:** Plot efficiency against a computed per-wavelength quantity (absorbed power in the first 100-200 nm, or film temperature rise) for all substrates, or show that the spectrum near a TO mode changes with spacer thickness as the model predicts.
- **Summary:** The negative half holds; no computed quantity is shown to determine the efficiency, and the text calls heating only one possible factor.

## Group D summary

- Verdicts: 3 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02 (D-03, D-05, D-06), D-05 (D-06)
- Registry changes made in this phase: none
