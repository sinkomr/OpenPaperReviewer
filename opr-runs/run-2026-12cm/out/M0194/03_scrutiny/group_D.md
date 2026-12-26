# Group D: Dielectric and conductivity

### D-01: Permittivity magnitude

**Claim (verbatim).** "the relative permittivity εr rises sharply (≥6000), signalling a colossal dielectric response" (Sec. 3.5, Fig. 4c)

The largest εr in Fig. 4 is 5480 ± 100 (1 kHz, 500 °C). At 25 °C and 1 kHz, Fig. 4a gives about 1200 and Fig. 4c about 480; Fig. 4b and 4d agree with each other there (tanδ 1.32), and Fig. 5d and 6.2 agree with the value of Fig. 4a. A strong rise at high temperature and low frequency is established; with tanδ near 3.6 there it reflects conduction-related polarisation.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4a; paper: Fig. 4c
- **Would settle it:** Replot both panels from one data set.
- **Summary:** The plotted maximum is about 5500, not ≥6000, and panels a and c disagree at low temperature.

### D-02: Maxwell-Wagner description

**Claim (verbatim).** "Maxwell interprets the observed decline in εr and tanδ–Wagner two-layer models and Koop’s theory" (Sec. 3.5)

A fall of εr and tanδ with frequency in a sintered conducting ceramic is what a grain/grain-boundary model gives. It was not tested against electrode polarisation (no thickness or electrode variation), so it stands as the usual reading only.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; paper: Fig. 6e
- **Summary:** The dispersion is of the form a Maxwell-Wagner description predicts; offered as interpretation.

### D-03: Low-temperature loss

**Claim (verbatim).** "tanδ jumps at low temperatures due to oxygen vacancies" (Sec. 3.5, Fig. 4d)

In Fig. 4d the 1 kHz tanδ peaks near 40 °C and has collapsed by 80 °C, and Z′ and σ fall on heating from 50 to 200 °C. Speculation: adsorbed water in a porous pellet leaving on heating would give this; the paper reports no cooling run or dry atmosphere. Oxygen-vacancy relaxation would be expected to grow with temperature.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Fig. 4d
- **Would settle it:** A second heating run or a measurement in dry gas.
- **Summary:** The loss peak that disappears on first heating is not shown to come from oxygen vacancies.

### D-04: Relaxor-like behaviour

**Claim (verbatim).** "the relaxation peaks shift to higher frequencies, attributed to ion hopping between sites and a shortened relaxation time, indicative of relaxor-like behaviour" (Sec. 3.5, Fig. 4b)

Loss peaks moving up with temperature occur in any thermally activated relaxation. Fig. 4c shows a monotonic rise with no εmax(T) whose position shifts with frequency.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b; paper: Fig. 4c
- **Would settle it:** εr(T) showing a dispersive maximum, with a Vogel-Fulcher analysis.
- **Summary:** No frequency-dependent permittivity maximum, the signature of a relaxor, is shown.

### D-05: Three conduction mechanisms

**Claim (verbatim).** "Fig. 5(c) indicates that 3 conduction mechanisms occur in the material." (Sec. 3.6; Sec. 4)

**Internal.** n rises from 0.22 to 0.92 between 50 and 150 °C, stays 0.90–0.95 to 300 °C, then falls to 0.13. No model is fitted to n(T) or σ(ω,T).

**Literature.** In the standard summary of these models, the OLPT exponent decreases with temperature to a minimum and then rises, the small-polaron (NSPT) exponent rises, and the CBH exponent decreases [C-004]. A steep rise from 0.2 to 0.9 labelled OLPT is not that signature.

**Alternatives.** The low-temperature points coincide with the loss that vanishes on first heating (D-03), and there is an unexplained step near 245 °C (Figs. 4c,d, 5d). Either can move a fitted n. The text also cites "Long-range ionic ordering" and polar nano-regions for which no measurement is shown.

**Reply from the paper.** Above 150 °C, Fig. 5c is roughly constant to 300 °C and then falls. The same summary [C-004] gives a temperature-independent n for QMT (about 0.81) and a decreasing n for CBH, so two of the three assignments agree with the model trends qualitatively.

**Strongest reading.** n(T) is compatible with QMT-like behaviour at 150–300 °C and CBH-like behaviour above about 350 °C; the low-temperature OLPT assignment is not supported, and no model is fitted.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5c; paper: Fig. 5a; C-004
- **Would settle it:** Fit σ(ω,T) to each model with physical parameters, after a heating-cooling check of reproducibility.
- **Summary:** The upper two ranges agree only qualitatively with QMT and CBH trends; the low-temperature OLPT assignment does not, and no model is fitted.

### D-06: DC activation energy

**Claim (verbatim).** "The Ea (0.644 eV) is calculated from the temperature range between (473 K - 673K)." (Sec. 3.6, Fig. 5b)

The slope of Fig. 5b gives about 0.63 eV, matching 0.644 eV. The five σdc values come from fits that are not tabulated; at 473 K, Fig. 5a shows no low-frequency plateau, and the data at 450 and 500 °C are excluded without a reason. No uncertainty is given. Established: an apparent activation energy near 0.6 eV over this range.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5b; paper: Fig. 5a
- **Would settle it:** Tabulate the fit parameters; extend or justify the range.
- **Summary:** Arrhenius slope is consistent with the plot; five extracted points and a chosen range.

### D-07: Electrical band gap values

**Claim (verbatim).** "The bandgap decreases from 0. 612 eV to 0.232 eV" (Sec. 3.6, Fig. 5d,e)

**Internal.** The panel states slope = −Eg/2kB, which applies to ln σ. Reading the drawn fit lines: 1 kHz, Δlog10σ = 1.10 over Δ(1000/T) = 0.314 K⁻¹, so d(log10σ)/d(1/T) = −3.5×10³ K and d(ln σ)/d(1/T) = −8.1×10³ K. Eg = 2 × 8.617×10⁻⁵ eV/K × 8.1×10³ K = 1.39 eV. Using log10 gives 0.604 eV, the paper's 0.612 eV. At 1 MHz: 0.53 eV with ln, 0.232 eV with log10, again the paper's value. Reading uncertainty is a few per cent, far below the factor 2.30.

**Further.** A band gap cannot depend on the probe frequency; the 1 MHz conductivity contains dielectric loss, so only a DC or low-frequency activation could be read this way, and only if the region is intrinsic, which is not shown.

**Strongest reading.** Apparent activation energies of σac: about 0.70 eV (1 kHz) and 0.27 eV (1 MHz).

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 5d; paper: Sec. 3.6
- **Would settle it:** Refit ln σdc and report activation energies, not a gap, unless intrinsic conduction is demonstrated.
- **Summary:** The quoted gaps equal 2kB times the log10 slope; the factor ln 10 is missing.

### D-08: Gap narrows with temperature

**Claim (verbatim).** "Over the same range, the electrical band gap narrows from 0.612 to 0.232 eV, which we attribute to thermally activated charge carriers in the lattice." (Sec. 4)

The conclusion reads "Over the same range", that is, over the temperature range of the preceding sentence. Sec. 3.6 and Fig. 5e give 0.612 eV for 1 kHz and 0.232 eV for 1 MHz, each from one straight-line fit over one high-temperature window. No gap was determined as a function of temperature.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** D-07
- **Basis:** paper: Sec. 3.6; paper: Fig. 5e
- **Would settle it:** Temperature-dependent optical measurements if a thermal narrowing is to be claimed.
- **Summary:** The two numbers are for two frequencies, not two temperatures.

### D-09: TF and NF

**Claim (verbatim).** "From Fig. 5.1(a), the TF value is calculated as 4.5 × 109 K. ... The calculated value of NF is nearly equal to 7.75 × 1017 eV-1 cm-3." (Sec. 3.6)

From the Fig. 5b points, ln σ against T^-1/4 gives TF of about 4×10⁹ K, and Eq. 8 with χ = 2.94 Å returns NF = 7.75×10¹⁷ eV⁻¹cm⁻³. "Fig. 5.1(a)" is not in the paper. NF scales as χ⁻³, and χ is a chosen ionic distance. The same five points fit an Arrhenius law with R² = 0.996, so variable-range hopping is not distinguished.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.6, Eqs. 7, 8
- **Would settle it:** Show the T^-1/4 fit against the Arrhenius fit over a wider range.
- **Summary:** Numbers are self-consistent; the fit figure is missing and χ is assumed.

### D-10: Values at each temperature

**Claim (verbatim).** "the activation energy (Ea), the density of localized states at the Fermi level (NF) and the characteristic temperature (TF) were extracted at each temperature" (Abstract; Table 2; Sec. 4)

Table 2 reproduces from Ea = 0.25 kB TF^1/4 T^3/4 (for example 0.400 eV at 298 K). Its rise with temperature is therefore built into the assumed VRH law and is not a measurement. It extends to 298–773 K although σdc was fitted only over 473–673 K. Only one TF and one NF are given. Sec. 3.6 does say that Table 2 comes from Eqs. 9 and 10, but the Abstract and Sec. 4 present the values as extracted and the rise as a result. Established: under a VRH model fitted over 473–673 K, the model's local activation energy follows T^3/4.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table 2; paper: Sec. 3.6, Eq. 9
- **Would settle it:** State Table 2 as model values within the fitted range.
- **Summary:** Ea(T) is a formula evaluated from one TF; NF and TF are single numbers, not per temperature.

### D-11: Hopping distance

**Claim (verbatim).** "the polaron hopping distance (RH) decreases from 35.34 to 27.71 Å" (Sec. 4; Table 2)

Eq. 10 with χ = 2.94×10⁻⁸ cm, NF = 7.75×10¹⁷ eV⁻¹cm⁻³, kB = 8.617×10⁻⁵ eV/K gives 49 Å at 298 K and 39 Å at 773 K, against 35.34 and 27.71 Å. Mott's most probable hop usually carries an extra factor (9χ/8πNkBT)^1/4, which would give 85 Å, or (3/8)χ(TF/T)^1/4 = 69 Å. The T^-1/4 decrease stands; the lengths do not.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. 10; paper: Table 2
- **Would settle it:** Recompute with the stated formula and state it.
- **Summary:** Eq. 10 with the stated χ and NF does not give the tabulated values.

## Group D summary

- Verdicts: 1 Supported, 4 Partially Supported, 2 Unsupported, 4 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
