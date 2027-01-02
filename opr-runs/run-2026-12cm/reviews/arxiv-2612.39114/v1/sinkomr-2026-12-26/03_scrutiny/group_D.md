# Group D: Polarization splitting and its origin

### D-01: Nine peak pairs alternate in sign up to about 5 GHz, reproduced from Fig. 5b.

**Claim (verbatim).** "we demonstrate an alternating frequency splitting between the cavity resonances of two orthogonal optical polarizations, with a maximum splitting of approximately 5 GHz" (Abstract; Fig. 5)

**Internal evidence.** Fig. 5c: nine values from -0.041 to +0.041 nm, that is -5.1 to +5.1 GHz. The reviewer's peak centroids of Fig. 5b agree with 5c within about 0.01 nm and give the same sign pattern (λ(E⊥M) − λ(E∥M)).

**Literature.** Polarization splitting in such cavities is known [C-004].

**Alternatives.** Etalons or polarization optics elsewhere in the beam path could shape apparent peak positions; no spectrum without the sample, on a second spot or a second sample is shown.

**Standard practice.** Uncertainties, peak-fit method, sample identity and repeat scans (P-2, P-5). These are missing; the splitting is below the 0.05 nm sampling step and rests on peak fitting. These are caveats to report, but the measured alternation is visible in the data.

**Strongest reading.** As written, for the one measurement shown.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5b, 5c
- **Summary:** Nine peak pairs alternate in sign up to about 5 GHz, reproduced from Fig. 5b.

### D-02: Data span 9 nm, under one fitted period, with no fit parameters or uncertainty.

**Claim (verbatim).** "the wavelength difference between the two polarization-dependent resonance peaks, ∆λ, follows a sinusoidal dependence on wavelength between +0.04 and -0.04 nm, with a wavelength period of approximately 12 nm" (Results, p.5; Fig. 5c)

**Internal evidence.** Nine points from 1545.3 to 1554.3 nm; the drawn curve's maxima near 1543.5 and 1554.8 nm give a period near 11.3 nm. Fit parameters and uncertainties are absent; the first point lies off the curve more than the others. The same limit applies to the statement that amplitudes vary "periodically" (Fig. 5b).

**Literature.** Not needed.

**Alternatives.** A triangle-like or beat pattern fits one period equally well.

**Standard practice.** Several periods, or a model that predicts the period.

**Strongest reading.** ∆λ varies smoothly between about ±0.04 nm and is consistent with a sinusoid over 9 nm; periodicity is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5c
- **Would settle it:** The same measurement over 30 nm or more.
- **Summary:** Data span 9 nm, under one fitted period, with no fit parameters or uncertainty.

### D-03: Values exist only at modes 1.13 nm apart, so tuning is stepwise, not continuous.

**Claim (verbatim).** "∆fOR can be tuned from approximately +5 to -5 GHz over a wavelength range of only 5 nm, corresponding to a tuning rate of approximately 2 GHz/nm." (Results, p.5)

**Internal evidence.** +5.1 GHz at 1554.3 nm and -5.1 GHz at 1549.75 nm: 10.2 GHz over 4.6 nm = 2.2 GHz/nm, as stated. A splitting is defined only at cavity modes, so only the discrete values of Fig. 5c are available (about +4.4, -1.7, -3.6, -4.6, -5.1, -3.6, +0.5, +3.1, +5.1 GHz), steps of 1-4 GHz.

**Literature.** Not needed.

**Alternatives.** Continuous tuning by angle or temperature is not shown.

**Standard practice.** State the available values.

**Strongest reading.** Choosing among adjacent modes gives splittings spread over ±5 GHz with a mean slope near 2 GHz/nm.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5c
- **Would settle it:** A demonstration of continuous tuning, or a statement of the discrete set.
- **Summary:** Values exist only at modes 1.13 nm apart, so tuning is stepwise, not continuous.

### D-04: Fit maxima differ by about 0.017 nm.

**Check.** Fit maxima read at 1545.316 and 1545.333 nm: 0.017 ± 0.003 nm. One resonance, one scan.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3c
- **Summary:** Fit maxima differ by about 0.017 nm.

### D-05: Page 6 states YIG birefringence is MHz-scale, far below the 2 GHz offset.

**Claim (verbatim).** "The results indicate that the OR and OD-FMR measurements probe different optical polarization components, which experience different resonance wavelengths because of birefringence in the YIG film." (Results, p.5)

**Internal evidence.** 0.017 nm at 1545 nm is 2.1 GHz. Page 6 says the YIG birefringence gives only a megahertz-order effect and is negligible. Both cannot hold.

**Literature.** [C-004] estimates about 900 MHz for its YIG-rich cavity; scaled to this cavity's YIG fill this is of order 0.1 GHz (reviewer estimate, D-07), still about 20 times too small.

**Alternatives.** The authors could say p.6 speaks of an FSR difference, not a mode splitting. But p.6 compares the film's effect with the observed gigahertz splitting and dismisses it, and the splitting estimate (about 0.1 GHz) also falls far short of 2 GHz. The cavity's overall birefringence, whatever its origin (D-01), can produce the offset.

**Standard practice.** One consistent mechanism.

**Strongest reading.** The two signals sample polarization components whose resonances differ; the source of the difference is not the YIG film alone. The conclusion's wording (the cavity's birefringence) is unaffected.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.6 (YIG birefringence negligible); Fig. 3c; C-004
- **Would settle it:** Removing "in the YIG film", or a calculation showing how the film gives 2 GHz.
- **Summary:** Page 6 states YIG birefringence is MHz-scale, far below the 2 GHz offset.

### D-06: Plausible and of the right size at one resonance, but not tested against polarization or wavelength.

**Claim (verbatim).** "the optical cavity shows polarization-dependent birefringence, which is responsible for the frequency drift between optical resonance and optical-driven ferromagnetic resonance signals" (Conclusion, p.6)

**Internal evidence.** The paper's check is that 0.017 nm lies within ±0.04 nm, which almost any small offset would. A sharper reviewer estimate: if the OD-FMR line is the product of the two polarization resonances it peaks near their mean, offset by ∆λ/2 = 0.018 nm at 1545.3 nm (∆λ = +0.036 nm, Fig. 5c), close to 0.017 nm. This assumes the same spot and sample as Fig. 5, not stated, and a sign convention.

**Literature.** Not needed.

**Alternatives.** Scan hysteresis, drift or heating between the two readouts.

**Standard practice.** Track the OD-OR offset over several modes: it should follow ∆λ(λ)/2 including its sign change.

**Strongest reading.** The offset is consistent with cavity birefringence; causation is not tested.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.5; Fig. 5c
- **Would settle it:** OD-FMR minus OR offset measured at all nine modes against Fig. 5c.
- **Summary:** Plausible and of the right size at one resonance, but not tested against polarization or wavelength.

### D-07: Negligible against GHz holds; the relevant mode splitting is about 0.1 GHz, the FSR difference far below 1 MHz.

**Claim (verbatim).** "the YIG film accounts for only approximately 2% of the total effective optical cavity thickness. Consequently, the resulting FSR difference associated with the YIG birefringence is expected to be in the order of megahertz and is therefore negligible" (Results, p.6)

**Internal evidence.** 24.1/994 = 2.4%. No calculation is shown.

**Literature.** [C-004] estimates about 900 MHz from magnetic linear birefringence (citing [52]) in a cavity with FSR 6.7 THz and 2 µm YIG. Reviewer scaling: optical length c/(2 FSR) = 22 µm, so ∆n ≈ (900 MHz/230 THz)×22/2 = 4×10⁻⁵; here ∆f = 194 THz × 4×10⁻⁵ × 11/994 ≈ 0.1 GHz. The FSR difference (150 GHz × the same fraction) is below 0.1 MHz, but the relevant quantity is the splitting of the two modes.

**Alternatives.** The wavelength dependence of ∆n is neglected in the scaling.

**Standard practice.** Show the estimate.

**Strongest reading.** The film's Cotton-Mouton splitting, of order 0.1 GHz, is too small to explain ±5 GHz.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.6; C-004
- **Would settle it:** The calculation with the ∆n used.
- **Summary:** Negligible against GHz holds; the relevant mode splitting is about 0.1 GHz, the FSR difference far below 1 MHz.

### D-08: A uniform, weakly dispersive birefringence cannot change sign within 6 nm.

**Check.** A uniform birefringence gives ∆λ/λ ≈ ∆n/n, nearly constant over 10 nm; it cannot alternate in sign as Fig. 5c does (reviewer argument). Strongly non-uniform or layered strain is not examined.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5c
- **Summary:** A uniform, weakly dispersive birefringence cannot change sign within 6 nm.

### D-09: No model; a YIG-layer etalon would have a period near 50 nm, not 12 nm.

**Claim (verbatim).** "Possible explanations include etalon effects due to multiple reflections at the YIG/GGG interface, or optical Vernier pattern due to small birefringence these two effects may also contribute to the relatively low finesse" (Results, p.6)

**Internal evidence.** No calculation. An etalon of the 11 µm YIG layer has period λ²/(2nt) = 50 nm, about four times the observed 11-12 nm (reviewer estimate). The paper offers these as possibilities and says the origin needs study.

**Literature.** Not needed.

**Alternatives.** Elements in the beam path; non-orthogonal or rotating eigen-polarizations.

**Standard practice.** A Jones-matrix transfer calculation.

**Strongest reading.** The origin is open.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.6
- **Would settle it:** Transfer-matrix model with polarization; spectra without the sample.
- **Summary:** No model; a YIG-layer etalon would have a period near 50 nm, not 12 nm.

## Group D summary

- Verdicts: 3 Supported, 4 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-03, D-04, D-07
- Registry changes made in this phase: none
