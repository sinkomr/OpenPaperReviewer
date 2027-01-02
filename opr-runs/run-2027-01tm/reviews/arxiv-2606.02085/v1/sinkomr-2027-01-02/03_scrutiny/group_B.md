# Phase 3: Group B, Drude-Lorentz analysis

### B-01: One Drude term

**Check.** The fits follow the data with one Drude term, as in the ambient study. Evidence: Figs. 3(b), 4(b).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The fits follow the data with one Drude term, as in the ambient study.

### B-02: TaIrTe4 plasma frequency at 1.5 GPa

**Claim (verbatim).** "For TaIrTe4 , our Drude-Lorentz analysis gives a plasma frequency of about 4500 cm−1 (≈0.55 eV) at 1.5 GPa and 300 K" (Sec. III A, p.4)

**Internal evidence.** The marker at 1.5 GPa in Fig. 4(c) is at about 4.26e3 cm-1. A Drude function fitted to the plotted 1.5 GPa Drude outline of Fig. 4(b) gives ωp = 4261 cm-1, γ = 110 cm-1. 4500 is 5.6% higher (11% in ωp²).

**Literature.** Not applicable.

**Alternatives.** Text taken from an earlier fit.

**Standard practice.** Values in text and figure should agree (P-6). (P-6)

**Strongest reading.** ωp is about 4260 cm-1 (0.53 eV).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4(c); Fig. 4(b)
- **Would settle it:** State which value is correct.
- **Summary:** Fig. 4(c) and the plotted Drude term give about 4260 cm-1.

### B-03: Drude weight 30 times the ambient low-temperature value

**Check.** (4261 / 807)² = 28 and (4500 / 807)² = 31; the comparison is 300 K against low temperature, as the paper says. Evidence: ωp values.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** (4261 / 807)² = 28 and (4500 / 807)² = 31; the comparison is 300 K against low temperature, as the paper says.

### B-04: Plasma frequency falls above Pc

**Claim (verbatim).** "the plasma frequency ωp exhibits a sharp decrease above Pc ." (Sec. III A, p.6)

**Internal evidence.** Fig. 3(c): 5.49 (6.8 GPa), 5.15 (7.8), 4.47 (9.0), ≈3.86 (13.5). Fig. 4(c): 5.40 (7.9), 4.63 (9.0), 4.02 (13.0). The drop at 9 GPa is several times the ±0.2e3 error bar. Below Pc, TaIrTe4 ωp rises from 4.26 to about 5.5e3 cm-1, so the 13 GPa value is only 6% below the 1.5 GPa value.

**Literature.** Not applicable.

**Alternatives.** Trade-off between the Drude term and the broad L1 oscillator (width about 1000-1300 cm-1, centre 420-630 cm-1); see B-05 and B-10.

**Standard practice.** Error bars are shown at one pressure only and their origin is not stated (P-2). (P-2, P-9)

**Strongest reading.** The fitted Drude plasma frequency decreases above about 8 GPa in this decomposition.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(c); Fig. 4(c)
- **Summary:** The fitted ωp falls from about 5500 to 3900-4000 cm-1 above 8 GPa in both compounds.

### B-05: Free-carrier concentration drops

**Claim (verbatim).** "A Drude-Lorentz analysis of the optical data indicates a sharp reduction in the free carrier concentration at Pc" (Abstract)

**Internal evidence.** The paper's own equation is ωp = sqrt(ne e²/(ε0 me*)), and p.6 says the reduction 'originates from either a decrease in ne or an increase in m*e'. No optical or Hall measurement here separates them, and no m* is computed. The Discussion then prefers a change of Fermi velocity (C-05), which is a change of effective mass, not of n.

**Literature.** Transport results cited by the paper do not settle it for these pressures (E-05) [C-002, C-003, C-005].

**Alternatives.** Lower Fermi velocity (higher m*); transfer of weight from the Drude term into the overlapping L1 oscillator.

**Standard practice.** n requires Hall data or an independent m* on the same crystals (P-9). (P-5, P-9)

**Strongest reading.** The Drude spectral weight ωp² of the fit falls by about 40-50% from its value near 7 GPa to the highest pressure.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. III A eq. for ωp; Fig. 3(c); Fig. 4(c)
- **Would settle it:** Hall density and quantum-oscillation masses under pressure on the same crystals, or a DFT intraband plasma frequency.
- **Summary:** The fit gives ωp², proportional to n/m*, so a fall in Drude weight is shown but not a fall in n.

### B-06: Slope change of L1 and L3

**Claim (verbatim).** "the center frequencies of the Lorentzian contributions L1 and L3 (L2 is excluded from further analysis, since it bridges the interpolated region of the multiphonon absorption of the diamond) exhibit a notable change in their pressure dependence at Pc" (Sec. III A, p.6)

**Internal evidence.** L1 of both compounds is flat up to 9 GPa (TaIrTe4 dips slightly at 7-8 GPa) and rises from there, above the quoted Pc. L3 of NbIrTe4 steepens gradually from about 7 GPa. L3 of TaIrTe4 reads 3.29, 3.33, 3.43, 3.52, 3.69, 3.77, 3.93, 4.18e3 cm-1 at 1.5, 3, 5, 6.2, 7.9, 9.0, 10.4, 13.0 GPa: steeper above about 3 GPa than below, with no break at 7-8 GPa larger than the ±0.1e3 error bar.

**Literature.** Not applicable.

**Alternatives.** Correlated fit parameters: L1, Drude and L3 overlap.

**Standard practice.** Piecewise fits with uncertainties (P-2). (P-2, P-9)

**Strongest reading.** L1 and L3 move to higher frequency faster above 7-9 GPa than below, except that TaIrTe4 L3 changes smoothly.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(d); Fig. 4(d)
- **Would settle it:** Piecewise-linear fits with uncertainties and the fitted break pressure.
- **Summary:** L1 turns up above 9 GPa; L3 of TaIrTe4 rises smoothly with no resolvable break at 7-8 GPa.

### B-07: Screening hides the phonon at low pressure

**Claim (verbatim).** "The pressure-induced reduction of the Drude contribution weakens this screening effect, allowing the previously obscured phonon to become a distinct and observable feature in the reflectivity spectrum." (Sec. III A, p.4; abstract)

**Internal evidence.** The paper offers screening, the cutoff and a large Drude weight as possible reasons ('can be', 'may be'); the abstract states screening as fact ('which was initially screened by free charge carriers'). The mode's peak (about 0.3e3) sits on a 1.2-1.8e3 background; no fit with the high-pressure oscillator added to the 1.5 GPa spectrum is shown. This is judged as an explanation within the abstract sentence, not as a headline claim of its own: no conclusion depends on it.

**Literature.** [C-001] sees the phonon at ambient pressure at low temperature, where the Drude term is narrow, which says nothing about 300 K screening.

**Alternatives.** Noise near the diffraction cutoff; pressure growth of the oscillator strength.

**Standard practice.** Show the predicted reflectivity change from the high-pressure oscillator on the 1.5 GPa fit. (P-8)

**Strongest reading.** Screening by free carriers is a plausible reason among several.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III A; Fig. 2; Fig. 3(b)
- **Would settle it:** Add the fitted 220 cm-1 oscillator to the 1.5 GPa model and compare with the noise.
- **Summary:** No estimate shows the mode would be invisible at 1.5 GPa; noise and the cutoff explain its absence equally.

### B-08: Interband conductivity changes signal a transition

**Claim (verbatim).** "This behavior signals a pressure-induced phase transition in both compounds, with a common underlying mechanism driving these changes." (Sec. III A, p.6)

**Internal evidence.** "This behavior" is the transfer of weight above Pc, the fall of the Drude term and the rise of σ1,inter at 250-2000 cm-1. The first two do change trend: σ1 integrated over 175-550 cm-1 (review, from Fig. 2(b,d)) peaks at 9 GPa (Nb) and 7.9 GPa (Ta) and then falls by about 19% and 36%, and ωp falls (Figs. 3(c), 4(c)). The interband rise itself starts at the lowest pressure: σ1 of NbIrTe4 at 800 cm-1 has made about half of its total rise by 6.1 GPa. The DFT interband spectra (Fig. 7(b,d)) change smoothly.

**Literature.** Not applicable.

**Alternatives.** A crossover from continuous band shifts, without a phase transition; Drude subtraction shapes σ1,inter near 250-500 cm-1.

**Standard practice.** A transition needs a break in a quantity that otherwise varies smoothly, tested against a smooth model (P-3, P-10). (P-3, P-10)

**Strongest reading.** In both compounds the low-frequency response changes trend at about 8-9 GPa.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(b,d); Fig. 3(c,e); Fig. 4(c,e)
- **Would settle it:** Integrated σ1 in fixed windows against pressure, with uncertainties and a test for a break.
- **Summary:** The low-frequency weight and ωp turn over near 8-9 GPa, but a phase transition is not distinguished from a crossover.

### B-09: Redistribution of spectral weight above Pc

**Claim (verbatim).** "Above Pc a significant redistribution of spectral weight occurs in the optical conductivity spectrum for both materials." (Abstract)

**Internal evidence.** From the vector curves of Fig. 2(b,d), comparing the top pressure with 7.8 / 7.9 GPa: ∫σ1 over 175-800 cm-1 changes by -8% (NbIrTe4) and -19% (TaIrTe4), over 800-2000 cm-1 by +12% and +17%, and over 175-8000 cm-1 by +8% and +9%. Weight therefore falls at low frequency and rises above it, beyond Pc. The total in the window is not conserved, and relative to 1.5 GPa the integral up to 800 cm-1 is larger at the top pressure (+16%, +19%), because weight also rises below Pc. No integral is reported in the paper.

**Literature.** Not applicable.

**Alternatives.** Part of the change is the continuing growth of interband weight under compression; weight may also move across the 170 cm-1 cutoff.

**Standard practice.** Quantify with partial sum rules (P-10). (P-10)

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2(b,d)
- **Summary:** Above Pc the measured weight below 800 cm-1 falls and that at 800-2000 cm-1 rises in both compounds.

### B-10: Reduced metallic character

**Claim (verbatim).** "These findings signal a pressure-induced reduction of the metallic character at Pc ." (Sec. V, p.10)

**Internal evidence.** Fitting the plotted Drude terms: NbIrTe4 ωp = 5090 cm-1, γ = 140 cm-1 at 1.5 GPa and ωp about 3800 cm-1, γ about 36 cm-1 at 13.5 GPa; TaIrTe4 4270 / 109 and about 3900 / 36. With σdc = ωp²/(60 γ) (cm-1, Ω-1cm-1) this is 3.1e3 to about 6.8e3 and 2.8e3 to about 7.3e3. The high-pressure γ is weakly constrained (values of 34-38 cm-1 fit equally well, giving σdc of 6-8e3). The Lorentzians vanish at zero frequency, so these are the models' dc values: they rise. The paper reports no γ. The widths at high pressure lie far below the 170 cm-1 cutoff, so the dc value is an extrapolation and is not established either way; measured σ1 at 180-200 cm-1 does fall, by about 40-55% from its value near Pc.

**Literature.** Transport cited by the paper shows resistance falling under pressure in TaIrTe4 [C-004] and metallic NbIrTe4 [C-005], which is the direction of the fitted Drude dc values, not of 'less metallic'.

**Alternatives.** Weaker carrier weight combined with weaker scattering gives a better dc conductor.

**Standard practice.** Report γ and compare with dc resistivity (P-9). (P-9)

**Strongest reading.** The Drude spectral weight and σ1 below about 550 cm-1 decrease above Pc. The paper (Sec. IV, p.9) uses "metallic character" for ωp; in that sense the sentence holds, but not in the sense of a poorer conductor.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(b); Fig. 4(b); C-004; C-005
- **Would settle it:** Report γ(P) and compare ωp²/(60γ) with dc resistivity of the same crystals under pressure.
- **Summary:** Drude weight and far-infrared σ1 fall, but the paper's own Drude terms extrapolate to a dc conductivity about twice or more as high at the top pressure.

## Group B summary

- Verdicts: 4 Supported, 4 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-04, B-08
- Registry changes made in this phase: none
