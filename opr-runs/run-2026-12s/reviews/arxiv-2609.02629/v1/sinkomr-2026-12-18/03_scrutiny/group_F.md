# Group F: Transport and XPS

### F-01: Hall density and mobility

**Claim (verbatim).** "we obtain a carrier concentration of n = 1.24×1019 cm−3 and a Hall mobility of μH = 4.24 cm2⋅V-1⋅s-1." (p. 11-12)

**Internal evidence.** Recomputed: n = 1/(e |dR_xy/dB| t) = 1/(1.602×10⁻¹⁹ C × 1.01 Ω/T × 500×10⁻⁹ m) = 1.236×10²⁵ m⁻³ = 1.24×10¹⁹ cm⁻³, matching. Mobility μ = 1/(e n ρ) with the paper's ρ(300 K) = 9.90×10⁻⁴ Ω·m = 9.90×10⁻² Ω·cm gives 1/(1.602×10⁻¹⁹ × 1.236×10¹⁹ × 9.90×10⁻²) = 5.1 cm²/V·s, about 20 % above the stated 4.24 cm²/V·s; the stated value would need ρ = 1.19×10⁻³ Ω·m. Which resistivity or geometry was used is not stated. Fig. 4a shows R_xy from 0 to 3 T only (positive field), passing exactly through zero, so any offset removal or antisymmetrisation is not shown. No uncertainty on either value. Both numbers use the nominal thickness of 500 nm as the conducting thickness; if the conducting layer were thinner, n would be higher and μ unchanged.

**Literature.** None needed.

**Alternatives.** The mobility discrepancy is small relative to other uncertainties here, but unexplained (P-16).

**Standard practice.** Hall data in both field directions, with uncertainties (P-3, P-4).

**Strongest reading.** n ≈ 1.2×10¹⁹ cm⁻³ for a uniform 500 nm film, and μ ≈ 4-5 cm²/V·s.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4a, p. 11-12 (recomputation)
- **Would settle it:** the Hall data at ± fields and the geometry used for ρ and μ.
- **Summary:** n recomputes; μ recomputes to 5.1, not 4.24, with the paper's own ρ.

### F-02: Hall density "confirms" heavy doping by oxygen vacancies

**Claim (verbatim).** "The measured carrier concentration confirms that the oxygen vacancies introduced by plasma treatment inject a high density of electrons into the conduction band, driving the system into a heavily doped state." (p. 11-12)

**Internal evidence.** The Hall data show that the dominant carriers are electrons at about 1.2×10¹⁹ cm⁻³ (F-01), so that electron doping exists. They say nothing about the origin of the electrons. With μ = 4-5 cm²/V·s, the mean free path is l = ħ k_F μ / e ≈ 0.2 nm for n = 1.24×10¹⁹ cm⁻³ (k_F = (3π²n)^(1/3) = 0.072 Å⁻¹, independent of effective mass), so k_F l ≈ 0.14, far below the Ioffe-Regel limit of about 1 [C-014]. In that regime the Hall density of a single band is not a reliable count of carriers (the paper itself says that 99.9 % of the electrons are localised, F-07). Whether the doping is "heavy" is a relative term: 1.2×10¹⁹ cm⁻³ is 0.15 % of the W density (8.2×10²¹ cm⁻³).

**Literature.** C-014.

**Alternatives.** Hydrogen or nitrogen doping; metallic Bi; a surface layer (F-01).

**Standard practice.** A statement of origin needs a measurement of the dopant (P-7).

**Strongest reading.** The film is n-type with a Hall density of order 10¹⁹ cm⁻³; the source of the electrons is not identified.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Depends on:** F-01
- **Basis:** paper: Fig. 4a, p. 11-12; C-014 (recomputation of k_F l)
- **Would settle it:** a measurement of the oxygen (and hydrogen) content of the same film.
- **Summary:** An n-type Hall response is shown; vacancies as its source are not, and k_F l ≈ 0.14 limits what the density means.

### F-03: Resistance and resistivity values

**Check.** Fig. 4b endpoints agree with the text (≈ 0.79×10⁴ Ω at 300 K; ≈ 3.9×10⁴ Ω at the lowest T). The ratio of the two quoted resistivities, 4.91×10⁻³ / 9.90×10⁻⁴ = 4.96, equals the ratio of the two quoted resistances, 39261 / 7918 = 4.96. With t = 500 nm the geometry factor w/L is 0.25, which is plausible for a Hall bar.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The values are consistent with Fig. 4b and with each other.

### F-04: Empirical power law

**Claim (verbatim).** "Over a wide temperature range, the resistance is empirically described by power-law behavior R(T) ∝ T −0.30" (p. 12)

**Internal evidence.** The two endpoints (7918 Ω at 300 K, 39261 Ω at 1.8 K) give an exponent of ln(4.96)/ln(166.7) = 0.313. The red line in Fig. 4b is above the data over about 50-300 K (by ≈ 7 % at 300 K, read from the plot). The temperature range of the fit is not stated, nor an uncertainty on the exponent. A single power law holding over 2.2 decades of T with a factor 5 change in R is a weak constraint, since a slowly varying function resembles a power law over a wide range.

**Literature.** None.

**Alternatives.** Logarithmic, hopping or other forms; the data are not tested against them across the whole range.

**Standard practice.** State the fitting range and a measure of the goodness of fit; plot R on log axes (P-3, P-10).

**Strongest reading.** R(T) rises monotonically on cooling, by a factor of about 5 between 300 and 1.8 K, approximately as T^-0.3 with deviations of several percent.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4b
- **Would settle it:** the fit range and parameter uncertainty on a log-log plot of the raw R(T).
- **Summary:** The power law describes the data approximately; the range and the uncertainty are not given.

### F-05: Crossover to well-defined 2D Mott VRH below 20 K

**Claim (verbatim).** "at temperatures below 20 K, the system crosses over to a well-defined two-dimensional Mott variable-range hopping (2D VRH) behavior, as evidenced by the linear fit of lnR versus T−1/3 (Fig. 4c)" (p. 12)

**Internal evidence.** Fig. 4c covers T^-1/3 from 0.36 to 0.82 (T = 21 K to 1.8 K) and a range of ln R from 9.85 to 10.58, i.e. a factor 2.1 in R. (i) VRH requires T₀/T ≫ 1; with the fitted T₀ ≈ 4.1 K, T₀/T runs from 0.2 to 2.3 (the exponent (T₀/T)^(1/3) from 0.6 to 1.3), so the sample is not in the regime where a hopping distance larger than the localisation length is expected. (ii) The points curve systematically around the line (below it in the middle, above it at both ends, up to 0.04 in ln R). (iii) I digitised the 17 resolvable points of Fig. 4c at 600 dpi (reading ± 0.008 in ln R) and refitted them: the root-mean-square residual about a straight line is 0.017 for ln R against T^-1/3 (2D Mott), 0.011 for T^-1/4 (3D Mott), 0.029 for T^-1/2 (Efros-Shklovskii), and 0.008 for ln R against ln T, whose slope is −0.29, essentially the exponent of the power law in Fig. 4b. So the data in the "VRH window" are described at least as well by the same power law that the paper fits over the whole range, and the paper itself says that the transport across the broad range "may originate from a common underlying physics" (p. 12), which conflicts with a crossover. A weak dependence over one decade of T cannot discriminate between these forms. (iv) The Arrhenius plot (Fig. S7) excludes simple activation only.

**Literature.** P-33's benchmark (Rosenbaum) was not opened [C-021]; the T₀/T ≫ 1 condition is a property of the Mott law itself, derived from its exponent.

**Alternatives.** Power-law or logarithmic temperature dependence (weak localisation, Kondo-like or electron-interaction corrections, a granular network); 3D Mott; Efros-Shklovskii.

**Standard practice.** A hopping law is identified by the logarithmic derivative d ln R / d ln T over a wide range and by the condition T₀/T ≫ 1 (P-10, P-33).

**Strongest reading.** Below about 20 K the resistance continues to rise slowly on cooling, which can be fitted by a T^-1/3 hopping law with T₀ ≈ 4 K but equally or better by a power law; the dimensionality and mechanism are not determined.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Depends on:** F-04
- **Basis:** paper: Fig. 4b, 4c, S7, p. 12 (my digitised refit, reading ± 0.008 in ln R)
- **Would settle it:** R(T) to well below 1.8 K (dilution refrigerator) so that T₀/T spans more than a decade, with the logarithmic derivative analysis and a comparison of the Mott, Efros-Shklovskii and power-law forms.
- **Summary:** The data are fitted as well or better by the power law the paper already uses, and T₀/T ≤ 2.3, so a well-defined 2D VRH crossover is not shown.

### F-06: Localisation length 16.5 nm

**Claim (verbatim).** "This yields a localization length ξ ≈ 16.5 nm, corresponding to approximately 30 in-plane unit-cell lengths." (p. 12)

**Internal evidence.** The arithmetic reproduces from the paper's inputs: N₂D = 10.7 / 7.4 = 1.45 eV⁻¹ Å⁻²; k_B T₀ = 8.617×10⁻⁵ eV/K × 4.1 K = 3.53×10⁻⁴ eV; ξ² = 13.8 / (3.53×10⁻⁴ × 1.45) = 2.7×10⁴ Å², ξ = 164 Å, which matches. Three things limit its meaning. First, it depends on F-05 (the hopping law). Second, the normalisation of N(EF) is unclear: the text says "per formula unit" and divides by 7.4 Å² (= a·b/4, the cell area divided by Z = 4). In the 36-atom orthorhombic cell the four formula units sit in two W-O layers, so the area per formula unit *within one layer* is a·b/2 = 14.9 Å², not 7.4 Å². The magnitude of the PDOS in Fig. S6 (W ≈ 6.7 states/eV for the four W atoms of the cell, ≈ 1.7 per W) and the 8×8×3 k-mesh suggest the 10.7 states/eV belongs to the whole cell, not to one formula unit. If so, the per-layer areal density is 10.7 / (2 × 29.7 Å²) = 0.18 states eV⁻¹ Å⁻² and ξ ≈ 46 nm. So ξ is fixed only to within a factor of about 3 (16-46 nm) by the information given. Third, T₀ has no uncertainty (my digitised fit gives T₀ = 4.3 K, reading ± 10 %).

**Literature.** Ref. 42 was read at abstract level only [C-001]; the constant 13.8 could not be confirmed there.

**Alternatives.** n/a.

**Standard practice.** State the cell and the layer counting for N(EF); give T₀ with uncertainty (P-4, P-35).

**Strongest reading.** From the paper's stated inputs ξ = 16.5 nm; with the normalisation that I think the cell implies, 16-46 nm, assuming the VRH interpretation holds.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** F-05
- **Basis:** paper: p. 12, Fig. S6, Methods (recomputation); C-001
- **Would settle it:** the cell and normalisation used for N(EF), and T₀ with uncertainty from a fit over a stated range.
- **Summary:** The number reproduces from the stated inputs but depends on an unestablished VRH fit and on a density-of-states normalisation that may be off by a factor of ≈ 3.

### F-07: 99.9 % of the vacancy electrons are localised

**Claim (verbatim).** "the Hall carrier density of 1.24×10¹⁹ cm⁻³ is only ~0.1% of the nominal electron count (~10²² cm⁻³ expected from the vacancy concentration), indicating that 99.9% of the electrons introduced by the vacancies remain localized." (p. 12)

**Internal evidence.** The "nominal" 10²² cm⁻³ is the electron density of the DFT model, Bi₂WO₅.₅ (0.5 oxygen vacancy and so 1 electron per formula unit, 1/122 Å³ = 8.2×10²¹ cm⁻³). The real vacancy concentration is not measured anywhere. The paper's other numbers point to different values: the iDPC description (one of each flanking oxygen pair removed, pairs of columns become single columns) suggests more oxygen loss than 0.5 per formula unit; the XPS W⁵⁺ component (Fig. 4g) is about 5-15 % of the W⁶⁺ (read ± 3 %), which corresponds to 4-12×10²⁰ electrons cm⁻³ if each W⁵⁺ has one extra electron, between the Hall value and 10²² cm⁻³. So the fraction "localised" can be anything from about 0 to 99.9 % depending on which number one takes. The 0.1 % figure is a comparison with an assumed model concentration, not with a measured one.

**Literature.** C-014 for the limits of the Hall density when k_F l is small (F-02).

**Alternatives.** The vacancy (and electron) density is lower than the model's; or the electrons come from other sources (H, Bi⁰); or the Hall density is not a count of the carriers.

**Standard practice.** A comparison of mobile to total carriers uses a measured total (P-7, P-14).

**Strongest reading.** The Hall density is 0.15 % of the electron density that the DFT model would have; what fraction of the film's dopant electrons is mobile is not determined.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Depends on:** F-01, E-04
- **Basis:** paper: p. 12, Fig. 4g, Methods p. 18 (recomputation); C-014
- **Would settle it:** a measured oxygen (and hydrogen) concentration in the same film, for instance EELS or RBS/NRA.
- **Summary:** The 99.9 % localisation rests on an assumed model vacancy density that is not measured, and the paper's other numbers imply different values.

### F-08: Anderson localisation by fluctuations in vacancy order

**Claim (verbatim).** "Spatial fluctuations in the local degree of vacancy ordering, together with point defects, constitute a disorder potential that Anderson-localizes the vast majority of the vacancy-derived states." (p. 12)

**Internal evidence.** Asserted. No measurement or calculation of the disorder is offered, and it sits in tension with the paper's own statement that the order is "global" and "uniform" (C-07); "spatial fluctuations in the local degree of vacancy ordering" is not seen in the images. A model that is metallic in DFT and hopping in experiment can be reconciled by many other things (lower real doping, see F-07).

**Literature.** None.

**Alternatives.** Lower or different doping; granular or inhomogeneous conduction; hydrogen as the donor.

**Standard practice.** A disorder explanation is tested, for example with a calculation on a disordered supercell (P-7).

**Strongest reading.** None beyond a statement of an idea.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Depends on:** F-07
- **Basis:** paper: p. 12
- **Would settle it:** a DFT calculation on a supercell with realistic vacancy disorder at the measured density.
- **Summary:** The localisation by order fluctuations is asserted and conflicts with the claimed uniform order.

### F-09: W⁵⁺ component in W 4f

**Check.** Fig. 4g draws a small W⁵⁺ doublet at lower binding energy (4f₇/₂ ≈ 34.3 eV), with area about 5-15 % of the W⁶⁺ doublet (read ± 3 %; a pixel-area estimate in Phase 7 gave about 13 %). The spectra are shown as smooth filled components; raw data, background and fit residuals are not shown (P-8, P-9, P-32).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 4g shows a small W⁵⁺ component; the fit is not shown against raw data.

### F-10: W⁵⁺ as "direct evidence" for electron transfer from vacancies

**Claim (verbatim).** "which provides direct evidence for electron transfer from oxygen vacancies to neighboring W sites" (p. 11)

**Internal evidence.** A W⁵⁺ component shows that some W is reduced. It does not show that the electrons come from oxygen vacancies and not from hydrogen or other reducing species, which also give W⁵⁺ [C-012 for hydrogen in WO₃]. No oxygen or hydrogen quantification is given.

**Literature.** Ref. 41 was read at abstract level; it links oxygen vacancies in WO₃ with electron-trapping states [C-009] and does not mention an XPS W 4f shoulder, but the full text may.

**Alternatives.** Hydrogen insertion; N incorporation; Bi reduction competing for electrons.

**Standard practice.** P-7, P-25.

**Strongest reading.** Part of the W (about 5-15 %) is reduced from W⁶⁺ to W⁵⁺ after treatment.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Depends on:** F-09
- **Basis:** paper: Fig. 4g; C-009; C-012
- **Would settle it:** the same XPS together with a hydrogen and an oxygen measurement on the film.
- **Summary:** W reduction is shown; its origin in oxygen vacancies is not.

### F-11: New Bi 4f component

**Check.** Fig. 4f shows a second Bi 4f doublet at 156.7 (4f₇/₂) and 162.0 eV (4f₅/₂) beside the Bi³⁺ doublet at about 159.2 and 164.5 eV. The spin-orbit splitting of the new doublet is 5.3 eV, and the figure labels it "Bi⁰". Its area is about 0.3-0.5 of the Bi³⁺ area (read ± 0.15). Spectra are shown as filled components; raw data and fit details are absent.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 4f shows the new Bi 4f doublet that the figure itself labels Bi⁰.

### F-12: Electrons redistributed to the [Bi₂O₂]²⁺ layers

**Claim (verbatim).** "a fraction of the electrons released by oxygen vacancies are redistributed toward [Bi2O2]2+ layers, driven by the internal electric field inherent to the charged Aurivillius layers" (p. 11)

**Internal evidence.** The new doublet is at the binding energy usually given for metallic bismuth, is narrower than the Bi³⁺ doublet, and is labelled Bi⁰ in the paper's own Fig. 4f (a labelled assignment, not text). A distinct Bi⁰ doublet means a separate Bi chemical state, not a fractional charge shift within the layers; the text does not mention metallic bismuth. The area (≈ 0.3-0.5 of the Bi³⁺ area, so 25-35 % of Bi) would need 0.5-0.7 Bi⁰ per formula unit and so about 1.5-2.1 electrons per formula unit, more than the 1 electron per formula unit of the paper's own Bi₂WO₅.₅ model; XPS samples only the top few nm, so this is not a contradiction of the bulk model, but it would mean that the surface region is far more reduced than the model. If bismuth metal is present, it would bear on the black colour, on the conductivity, and on "phase-pure" and "isostructural" (XRD on the plotted scale would not show a few percent of a second phase, C-01, and Bi (00l) lines can coincide with the substrate peaks).

**Literature.** Binding energies of Bi 4f are not checked against a source I opened (I recall Bi⁰ 4f₇/₂ at about 157 eV; this is recall and is not used as a basis for the verdict). The interpretation offered is not tested by anything in the paper.

**Alternatives.** Metallic Bi segregation at the surface or in the film; a different oxidation state of Bi at vacancies.

**Standard practice.** Report the Bi⁰ assignment and its consequences, test for a second phase (grazing-incidence XRD, depth profiling XPS) (P-7, P-31).

**Strongest reading.** After treatment a Bi species with a binding energy lower than Bi³⁺ appears at the surface, which the paper's own figure labels Bi⁰; its origin and its role in the conductivity are not established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Depends on:** F-11
- **Basis:** paper: Fig. 4f (labels Bi⁰), p. 11
- **Would settle it:** depth-profiled XPS and grazing-incidence XRD or TEM on the treated film for metallic Bi, and the Bi⁰ fraction as a function of depth.
- **Summary:** A Bi⁰-labelled component is explained as layer-internal charge transfer without a test; metallic Bi is not discussed or excluded.

### F-13: 0.6 eV rigid shift to higher binding energy

**Check.** Read from 600 dpi crops against the printed axes: W 4f₇/₂ (W⁶⁺) at 34.84 eV in the pristine film (Fig. 4e) and 35.42 eV in the treated film (Fig. 4g), a shift of 0.58 eV (± 0.05); Bi 4f₇/₂ (Bi³⁺) at about 158.5 eV (Fig. 4d) and about 159.1-159.2 eV (Fig. 4f), a shift of 0.6-0.7 eV (± 0.1). This agrees with the stated 0.6 eV. The spectra are shown without raw points.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The core levels shift to higher binding energy by about 0.6 eV in the plotted spectra.

### F-14: The shift as band filling

**Claim (verbatim).** "This uniform shift is consistent with the Fermi level moving toward the conduction band, indicative of band-filling effects." (p. 12)

**Internal evidence.** The sign is right: core-level binding energies are measured from E_F, so raising E_F in the gap raises them. The same shift also results from charging of the insulating pristine film or the treated film, from a different amount or composition of adventitious carbon after plasma (the energy scale is calibrated on C 1s = 284.8 eV in Methods), and from band bending at the surface. The paper does not show valence-band-edge spectra, the C 1s positions, or the charge-neutraliser settings.

**Literature.** C-016 (abstract only): calibration to adventitious carbon "is highly arbitrary, which results in incorrect spectral interpretation".

**Alternatives.** Charging; C 1s referencing; band bending; chemical shifts.

**Standard practice.** Reference to the Fermi edge or a conducting contact on the conducting film, and measure the valence-band edge in both states (P-31).

**Strongest reading.** The core levels shift by ≈ 0.6 eV in the direction that an upward E_F shift would produce; other causes are not excluded.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Depends on:** F-13
- **Basis:** paper: Fig. 4d-g, Methods p. 18; C-016
- **Would settle it:** valence-band spectra and a Fermi-edge reference for both states, with the C 1s position reported.
- **Summary:** The direction matches band filling, but referencing and charging are not excluded.

## Group F summary

- Verdicts: 4 Supported (F-03, F-09, F-11, F-13), 6 Partially Supported (F-01, F-02, F-04, F-06, F-10, F-14), 4 Unsupported (F-05, F-07, F-08, F-12), 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-05 (F-06), F-07
- Registry changes made in this phase: none
