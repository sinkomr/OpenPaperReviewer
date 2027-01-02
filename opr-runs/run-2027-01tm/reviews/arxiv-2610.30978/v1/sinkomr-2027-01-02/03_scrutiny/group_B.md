# Phase 3: Group B, Free-carrier response

### B-01: Drude weight ratio

**Claim (verbatim).** "At low temperature, the Drude spectral weight of PtTe2 is an order of magnitude larger than that of PtSe2." (Abstract)

**Internal evidence.** Recomputed SW = π ωp²/120 (ωp, SW in wavenumber units): 8758 → 2.01e6; 27632 → 2.00e7; ratio 9.96. Fig. 6 keeps the ratio between 7 and 10 up to 300 K.

**Literature.** Not needed: own measurement.

**Alternatives.** A single Drude term may move weight between free carriers and low-lying interband terms. No fit uncertainties are given and the fit does not reproduce the dc values (B-05). The raw conductivity (Fig. 1b,e) already differs by about an order of magnitude at low frequency, so the ordering and rough size hold.

**Standard practice.** Fit uncertainties and a dc constraint (P-3, P-15) would fix the precision; "order of magnitude" does not need it. (P-3, P-7, P-15)

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 1, 6
- **Summary:** SW 2.0e6 vs 2.0e7 recomputes from the quoted plasma frequencies, and the low-frequency conductivity of PtTe2 is visibly far larger.

### B-02: Drude plasma frequencies

**Check.** The plotted Drude curve of PtSe2 (about 4.8e2 at 650 cm^-1) agrees with ωp and γ. Quoted to four or five digits without uncertainties.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c,f, Fig. 6
- **Summary:** Values are internally consistent with the quoted spectral weights and the plotted Drude curves; no uncertainties.

### B-03: Screened plasma frequency

**Check.** Conversions give 0.219 and 0.514 eV. Loss maxima at 1771 and 4050 cm^-1 agree within 0.4% and 2.4%.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 1, 4
- **Summary:** Zero crossings agree with the loss-function maxima and the plotted curves.

### B-04: Background dielectric constant

**Check.** Arithmetic recomputes. These are derived from the Drude fit, not measured independently (see E-07).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p.3
- **Summary:** (8758/1764)^2 = 24.7 and (27632/4148)^2 = 44.4.

### B-05: Origin of the lower resistivity

**Claim (verbatim).** "The lower resistivity of PtTe2 (Appendix B) is therefore due to its tenfold larger spectral weight." (Sec. III, p.3)

**Internal evidence.** ρ from the fits, ρ = 60γ/ωp² Ω cm: 10 K 132 (PtSe2) and 19 µΩ cm (PtTe2); Fig. 5 gives about 28 and 6. At 300 K, ρ = πγ/(2 SW): about 225 and 52 µΩ cm; Fig. 5 gives about 370 and 129. The fits rise 1.7 to 2.7 times with temperature; dc rises 13 to 20 times.

**Literature.** Fig. 5 PtTe2 (about 129 µΩ cm at 300 K) is about five times the 24.09 µΩ cm of [10] [C-005] and far above [5] [C-002]. For PtSe2, [8] reports 130 µΩ cm at room temperature against about 370 here [C-001].

**Alternatives.** A narrow Drude component below the 80 cm^-1 limit would explain low-temperature dc but not the 300 K mismatch. Different crystals for transport, or a geometric factor, would also explain it. The paper addresses none.

**Standard practice.** Optical extrapolation checked against dc on the same crystal (P-15). (P-11, P-15)

**Strongest reading.** Within the fits, PtTe2 conducts better mainly because its Drude weight is larger than PtSe2 by 7 to 10 while γ is larger by less than 2. It is not shown that these fits describe the measured dc resistivity.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 5, 6; C-005; C-002
- **Would settle it:** dc resistivity on the optical crystals with stated geometry uncertainty, and a fit constrained to it.
- **Summary:** The larger weight outweighs the larger scattering rate, but the Drude fits miss the measured dc resistivity by factors of about 1.6 to 4.7 (higher than dc at 10 K, lower at 300 K).

### B-06: Temperature stability of ωscr

**Check.** Enlarged Fig. 1d shows the PtTe2 300 K crossing about 3% above 10 K (±1%); "about 2%" is consistent within reading error.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1a,d
- **Summary:** Crossings in Fig. 1 move by at most about 3%.

### B-07: Drude ratios at all temperatures

**Check.** Read from Fig. 6 at seven temperatures.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 6
- **Summary:** Fig. 6 gives weight ratios 7 to 10 and scattering-rate ratios 1.5 to 1.9.

### B-08: Scattering rate doubling

**Check.** Ratios 1.95 and 2.19. These are fit parameters; their relation to transport is B-05.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 6
- **Summary:** Ratios 1.95 and 2.19 as fit parameters.

### B-09: Loss peak height

**Check.** 0.33/0.040 = 8 at 10 K (about 4 at 300 K). At 4148 cm^-1 the Drude term is about 0.18e3 of a total near 1.8e3, so damping is mainly interband.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4
- **Summary:** 10 K maxima 0.33 and 0.040; interband conductivity dominates at the PtTe2 plasma frequency.

## Group B summary

- Verdicts: 8 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-03, B-04, B-08, B-09
- Registry changes made in this phase: none
