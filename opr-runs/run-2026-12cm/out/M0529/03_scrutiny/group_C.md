# Phase 3: Group C

### C-01: Shear-modulus prediction

**Check.** Table S5: G∞ 1.62 to 1.88 GPa (+16 %), ρ 1150 to 1316 kg/m^3 (+14 %); sqrt((1.88/1316)/(1.62/1150)) = 1.007. The values match Eichler et al. Fig. 3 [C-001]. They are H2O moduli from a single-relaxation-time analysis, used here with D2O density; whether they apply to the LF mode is judged under C-02.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputes from the inputs, which match the source.

### C-02: Incompatible with a pure TA mode

**Claim (verbatim).** "The observed hardening of the LF mode is therefore incompatible with a purely transverse acoustic character." (p.3 (abstract sentence 4: 'much more than expected for a transverse acoustic mode'))

**Internal evidence.** Fig. 3a compares Ω_LF at Q ≥ 10 nm^-1 with sqrt(G∞/ρ), normalised at 1 kbar. Order of magnitude: v_T = sqrt(1.62×10^9 Pa / 1150 kg m^-3) = 1190 m/s; ħ v_T Q at Q = 4 nm^-1 = 6.58×10^-13 meV s × 4.75×10^12 s^-1 = 3.1 meV, against 5.4 meV measured.

**Literature.** Eichler et al. [C-001] derive G∞ from Brillouin sound attenuation, viscosity and IXS high-frequency velocities with a continuum visco-elastic model and one relaxation time, for H2O. It is a long-wavelength modulus. The source does not claim it sets frequencies at Q ≥ 10 nm^-1. Cimatoribus et al. [C-011] find the transverse-acoustic character of the liquid feature established up to about half the first structure-factor peak (Q_MAX ≈ 8–9 nm^-1) and no longer decidable above Q_MAX; this test is made above Q_MAX.

**Alternatives.** A transverse acoustic branch near the pseudo-zone boundary is set by short-range force constants and structure, which can change with pressure differently from the long-wavelength modulus. Mixing with other branches can also shift it. Neither is excluded.

**Standard practice.** P-15: the Q → 0 relation is applied where the dispersion is already flat. P-14: no transverse current from simulation. At low Q, where the relation is closer to valid, the measured hardening is smaller (15–40 %) and uncertain.

**Strongest reading.** The plateau frequency rises far more than the long-wavelength shear modulus would give if the whole branch scaled with it. This counts against that simple picture, not against every acoustic-derived transverse mode.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a, Fig. S10; C-001; C-011
- **Would settle it:** Compute transverse current spectra for liquid water at 1 and 7 kbar and follow the peak at Q ≥ 10 nm^-1.
- **Summary:** The test uses a long-wavelength modulus for a high-Q plateau; it disfavours only a simple rigidly scaled TA branch.

### C-03: Isotope frequency ratio

**Claim (verbatim).** "ratio of the frequencies ΩD LF /ΩH LF of the mode is 0.92 ± 0.06, i.e. it scales as √mH2O /mD2O" (p.3)

**Internal evidence.** Fig. S13: weighted mean ΩD/ΩH = 0.92±0.06 at 4 kbar; sqrt(18.02/20.03) = 0.948. The value is 0.5σ from mass scaling and 1.3σ from no isotope shift. The comparison shown is one pressure; H2O at 2 kbar (10.1±0.7 meV) against D2O interpolated to 2 kbar (about 8.3 meV) gives about 0.82.

**Literature.** None needed.

**Alternatives.** No shift at all is also compatible at this precision.

**Standard practice.** P-11, P-17.

**Strongest reading.** The ratio is consistent with molecular mass scaling and with no shift; it excludes the proton-only value 0.71.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S13, Fig. 3a
- **Would settle it:** A matched-pressure H2O/D2O comparison with about 2 % precision.
- **Summary:** Consistent with mass scaling but cannot distinguish it from no shift.

### C-04: Isotope ratio against an optic mode

**Claim (verbatim).** "This observation argues against a purely optic nature of the mode." (p.3)

**Internal evidence.** The inference rests only on C-03. The conclusion (p.4) restates it more narrowly, as ruling out a proton-dominated optic mode (C-05); but E-03 still concludes that the mode is not of purely optic character, and no other argument against a whole-molecule optic mode is offered. The paper's own assignment (p.4) is that ice VI has optic modes from the rigid out-of-phase vibration of two hydrogen-bonded sub-networks.

**Literature.** Not needed: in a harmonic crystal every rigid-molecule mode, acoustic or optic, scales as the inverse square root of molecular mass.

**Alternatives.** A whole-molecule optic mode gives the same ratio as an acoustic one.

**Standard practice.** P-17.

**Strongest reading.** The ratio argues against a mode carried by H/D motion alone, nothing more.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p.3–4
- **Would settle it:** No isotope mass ratio of this kind can; polarization-resolved simulation could.
- **Summary:** Molecular optic modes, including the paper's own ice VI ones, scale the same way.

### C-05: No proton-dominated optic mode

**Check.** A mode carried by protons alone would give ΩD/ΩH = 0.71; 0.92±0.06 is 3.5σ above that (Fig. S13). Oxygen dominates the X-ray signal in any case.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Proton-only scaling excluded at about 3.5σ.

### C-06: Mode-mode model and low Q

**Claim (verbatim).** "the data suggest that the mode-mode interaction interpretation proposed in references [22, 23] does not satisfactorily describe the low Q (Q<4 nm−1) behavior of liquid D2O as no indication for a low Q flattening of the high frequency mode is observed." (p.3)

**Internal evidence.** The argument rests on the INS data (Q = 2–4 nm^-1), but no energies of the high-frequency mode from them are plotted or tabulated. S3 says that at 4 nm^-1 the two descriptions show 'no significant difference' and at 2 nm^-1 a second peak does not seem necessary but the data do not allow strong conclusions; at 3 nm^-1 it says Sacchetti's model describes the data 'more poorly', with no goodness-of-fit numbers. No low-Q dispersion is plotted.

**Literature.** Sacchetti et al. [C-012] propose the two-branch interaction.

**Alternatives.** Empty-cell subtraction uncertainty in a sample signal that S3 calls very low.

**Standard practice.** P-5: fit statistics for the competing models.

**The paper's own limits.** The sentence says 'suggest' and opens with the limited sample intensity and dynamical range (p.3); S3 says no strong conclusion can be drawn at 2 nm^-1. The conclusions (p.4–5) do not use this result.

**Strongest reading.** The INS data do not discriminate clearly; one spectrum at 3 nm^-1 visually prefers a different second-peak energy.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: S3, Figs. S22–S24
- **Would settle it:** Quantitative fits of both models at Q = 2–3.5 nm^-1 with χ² or evidence values.
- **Summary:** No quantitative flattening test is shown, and the supplement finds the INS inconclusive at two of three Q; the paper hedges and draws no conclusion from it.

### C-07: Ishikawa rules out the mode-mode model

**Claim (verbatim).** "show no evidence for a second mode for Q < 4.2 nm−1, thereby ruling out Sacchetti’s mode-mode interaction model." (p.3)

**Internal evidence.** The text adds that these data cover a broader energy range than the paper's INS.

**Literature.** Ishikawa and Baron [C-002] show that spectra at 0.77–4.20 nm^-1, 301 K, can be described without an extra mode using a quasi-elastic–acoustic interaction. This shows an extra mode is not required; it is not an exclusion of the two-branch model, and it is at ambient pressure.

**Alternatives.** Models with different terms can fit the same spectra.

**Standard practice.** P-12.

**Strongest reading.** High-resolution IXS does not require a second mode below 4.2 nm^-1.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-002
- **Would settle it:** A direct model comparison on the same spectra.
- **Summary:** The source shows an extra mode is unnecessary, not that the model is ruled out.

### C-08: INS residual and Ishikawa model

**Check.** No fit with the Ishikawa interaction term is shown; the text itself says the data do not allow a quantitative test. A residual intensity is equally what the other models fit (Figs. S22–S23).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.3, Figs. S22–S23
- **Would settle it:** Fit the INS spectra with the interaction model.
- **Summary:** No comparison with that model is shown.

## Group C summary

- Verdicts: 2 Supported, 3 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-03, C-04
- Registry changes made in this phase: none
