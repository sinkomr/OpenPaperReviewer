# Group C: Spectral position of the maximum relative to absorption

### C-01: MgO maximum below the TO resonance

**Claim (verbatim).** "the switching-efficiency maximum is shifted to shorter wavelengths than the doubly-degenerate TO phonon resonance." (Sec. III, p. 3)

**Internal evidence.** Fig. 2a, read from the 300 dpi panel: the plateau of ≈ 95-98% spans ≈ 20.8-23.5 µm with its highest point at 23 ± 0.5 µm; the efficiency is ≈ 80% at 24.5 µm and ≈ 10% at 25.0 µm. The absorption peak and the TO position (Table I) are both 25.2 µm. Shift ≈ 2.2 ± 0.5 µm, against an FEL relative bandwidth of 0.5-2% (0.13-0.50 µm at 25 µm) and a point spacing of ≈ 0.5 µm near the maximum.

**Literature.** Not applicable beyond the TO position taken from Table I.

**Alternatives.** Wavelength-dependent excitation conditions (A-05) could move the position of the maximum; this is untested.

**Standard practice.** Fluence dependence (P-24). Not shown.

**Strongest reading.** In MgO the highest efficiency lies ≈ 2 µm on the short-wavelength side of the TO/absorption peak, by more than the laser bandwidth.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A shift of ≈ 2 µm between the MgO maximum and the TO position is clear in Fig. 2a.

### C-02: Systematic shift of the maxima

**Claim (verbatim).** "their maxima are systematically shifted to wavelengths shorter than the corresponding transverse-optical phonon resonances." (Abstract; p. 4; p. 7)

**Internal evidence.** The paper gives no table of maximum positions. Reading Fig. 3 at 300 dpi (wavelength reading ±0.3 µm), shift = λ_TO − λ_max within the relevant TO window:

| Substrate | λ_TO (µm) | Highest point in window (µm) | Shift (µm) | Comment |
|---|---|---|---|---|
| MgO (Fig. 2a) | 25.2 | 23 | ≈ 2.2 | resolved |
| TiO2 | 20.0 | 18.0 (plateau 17.7-19.7 within error bars) | 0.3-2.3 | paper: not fully resolved |
| ZnO | 24.3 | 22.9 | ≈ 1.4 | resolved |
| Al2O3 | 22.8 | 21.9 | ≈ 0.9 | resolved; the ≈ 16 µm peak lies between the 15.8 and 17.6 µm modes: shift ≈ 0 against the 15.8 µm mode, ≈ 1.6 against the 17.6 µm mode (Table II assigns 59 and 63 to the two modes) |
| LiNbO3 | 17.1 | 16.0 | ≈ 1.1 | single values, no errors; the 82% point is at ≈ 14.0 µm, ≈ 0.9 µm below the 14.9 µm mode (the plotted absorption shoulder is at ≈ 14.4 µm); the 23.2 µm mode is not resolved (the data end at 22.5 µm, 68% and still rising) |
| KTaO3 | 18.3 | ≈ 17-18 | 0.3-1.3 | below resolution (ambiguous maximum) |
| α-SiO2 | 22.2 | 21.9 | ≈ 0.3 | within bandwidth (0.11-0.44 µm) |

So the shift is clear for four substrates (MgO, ZnO, Al2O3, and TiO2 at the upper end), is about one point spacing (≈ 1 µm, single values without errors) for LiNbO3 on its 14.9 and 17.1 µm modes and unresolved on its 23.2 µm mode, and is not resolved for KTaO3 and α-SiO2. The global maxima of KTaO3 (≈ 29 µm) and Al2O3 (≈ 22 µm and ≈ 29 µm) are not on the short side of a TO position at all (see F-01, F-08). Mode assignment in the multi-mode crystals is not stated (Table II lists two values, 59 and 63, for what Fig. 3 shows as one ≈ 16 µm peak between the 15.8 and 17.6 µm modes, so that peak's shift is ≈ 0 or ≈ 1.6 µm depending on the mode it is assigned to).

**Literature.** Ref. [11] reported efficiency correlated with the absorption of sapphire and a negative efficiency at 19.2 µm [C-001]; it did not report a shift.

**Alternatives.** Excitation conditions that change with wavelength (A-05). The authors' own explanation, overheating at the TO peak, makes the position of the fall-off depend on the dose, so the shift is a property of the dose and sample as much as of the mode; no fluence series is shown.

**Standard practice.** A table of λ_max and λ_TO with uncertainties and a stated criterion for the maximum (P-4, P-17, P-22). Absent.

**Strongest reading.** In MgO, ZnO, Al2O3 and (within its error bars) TiO2 the highest efficiency in the TO window lies 1-2 µm below the TO position; in LiNbO3 about 1 µm (one point spacing) for two modes; for KTaO3 and α-SiO2 any shift is within the laser bandwidth or the point spacing.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** A-05
- **Basis:** paper: Figs. 2a, 3, Table I; C-002
- **Would settle it:** A table of fitted λ_max and λ_TO (with uncertainty) for every mode, and the same spectra at a second, lower fluence.
- **Summary:** The shift is clear for four of seven substrates, unresolved for KTaO3 and α-SiO2, and unquantified; excitation conditions are unreported.

### C-03: Absorption alone does not determine the efficiency

**Claim (verbatim).** "This spectral mismatch shows that substrate absorption alone does not determine the switching efficiency." (Abstract; p. 6)

**Internal evidence.** Several independent observations bear on it, not only the shift: (i) in MgO the efficiency falls from ≈ 80% to ≈ 1% between 24.5 and 25.6 µm while the bulk absorption coefficient rises to its peak (Fig. 2a); (ii) the maximum efficiency does not follow the peak absorption coefficient across substrates: TiO2 4.2 µm⁻¹ gives 95%, MgO 11.4 gives 98%, α-SiO2 4.6 gives 30%, ZnO 5.1 gives 76% (Table II; rank correlation ρ = 0.41, n = 11, not significant at 5% for n = 11, where |ρ| > 0.62 is needed, computed from Table II); (iii) high efficiencies at wavelengths where α is zero or small (Al2O3 > 28 µm, α ≈ 0; KTaO3 ≈ 29 µm, α ≈ 1.2 µm⁻¹, about a tenth of the MgO peak; Fig. 3). "Absorption alone" is read here as the bulk absorption coefficient spectrum of the substrate, which is what Figs. 2a and 3 compare. Under that reading the claim holds. It is weaker if "absorption" means the absorbed power in the substrate including reflectance: the paper's own mechanism (heating by absorbed power near the interface) is an absorption mechanism, so the mismatch refutes a monotonic dependence on α, not every absorption-based model.

**Literature.** Ref. [11] found efficiency correlated with absorption for sapphire and glass-ceramic [C-001]; the present data refine that.

**Alternatives.** Variable excitation conditions (A-05) could produce non-monotonic spectra; points (ii) and (iii) are less exposed to that than the shift.

**Standard practice.** A fit of efficiency against a computed absorbed-power quantity (P-8). Not done, but not needed for the negative statement.

**Strongest reading.** The efficiency is not a monotonic function of the substrate's bulk absorption coefficient, within or across substrates.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2a, 3, Table II
- **Summary:** Efficiency falls at the absorption peak and is high where α is near zero or small, so it is not set by the bulk absorption coefficient alone.

### C-04: α-SiO2 versus TiO2

**Claim (verbatim).** "In contrast, the α-SiO2 based sample exhibits only weak switching despite having comparable peak absorption coefficients. The strong contrast between these two substrates further demonstrates that optical absorption alone does not determine the efficiency of helicity-dependent switching." (p. 4)

**Internal evidence.** Table II lists peak absorption 4.2 µm⁻¹ (TiO2) and 4.6 µm⁻¹ (α-SiO2) and maximum efficiency 95% and 30%. The α-SiO2 sample was measured at 10 µm/s and "is not directly comparable" (p. 2). The 22.2 µm α-SiO2 absorption line in Fig. 3 is narrow (full width ≈ 0.3-0.5 µm read from the plot), comparable to the FEL bandwidth (0.11-0.44 µm at 22 µm), so the absorption averaged over a pulse is lower than the peak coefficient; the TiO2 band is several µm wide. Equal peak coefficients therefore do not mean equal absorbed energy.

**Literature.** Not applicable.

**Alternatives.** Differences in the GdFeCo film on the two surfaces; sweep speed; sample-to-sample variation (one sample each).

**Standard practice.** Compare at equal conditions and in terms of absorbed power (P-24).

**Strongest reading.** α-SiO2 gives weaker switching than TiO2 at a similar peak absorption coefficient, under different conditions and with one sample each.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** A-05
- **Basis:** paper: Table II, Fig. 3, p. 2
- **Would settle it:** Both samples measured at the same sweep speed, with the substrates' pulse-averaged absorption.
- **Summary:** The α-SiO2 versus TiO2 contrast is real in the data but is not a controlled comparison; other results carry the conclusion.

## Group C summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01 (C-02), C-02 (C-03, D-05), C-03 (D-06)
- Registry changes made in this phase: none
