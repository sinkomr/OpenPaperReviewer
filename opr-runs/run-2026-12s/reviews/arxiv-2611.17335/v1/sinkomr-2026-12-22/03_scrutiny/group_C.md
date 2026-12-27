# Group C: time dependence

### C-01: pump-induced anti-Stokes two-magnon signal

**Claim (verbatim).** "A pump-induced two-magnon signal appears on the energy-gain (anti-Stokes) side of the spectrum." (Abstract)

**Internal evidence.** The −260 to −160 meV integral is positive at all delays from 0 to 25 ps (0.38–0.91, errors 0.11–0.17) against −0.18±0.13 at −10 ps (Fig. 3e). The increase is real at that level. It sits on a broad pump-induced increase: ΔI is positive from +0.75 eV through zero to about −0.3 eV (Figs. 3a, S2), with 1.5–2 at +0.4 eV against about 1 at −0.2 eV; Fig. 3d shows no clearly separated peak in the window above the noise.

**Size estimate** (P-18). Note 2 gives n_mag = 1.24×10⁻³ η magnons per Ni. From Fig. 1e, rescaled to Fig. 3a units by the elastic peak (×≈10), the equilibrium Stokes areas are 1M ≈ 1.3 and 2M ≈ 0.2 (arb·eV), i.e. ≈13 and ≈2 in the units of Fig. 3e (10×arb·eV). The anti-Stokes excess at 4 ps is 0.91 (2M window) and 0.72 (1M window), so anti-Stokes/Stokes ≈ 0.4 (2M) and ≈ 0.06 (1M). For a bosonic mode that ratio is of order n/(1+n). With n ≈ 10⁻³ per mode the excess is larger by roughly 50 (1M) to 300 (2M) times. Assumptions: η≤1; magnons spread over momentum; comparable matrix elements (an excited initial state can shift the resonance by ~0.2 eV and change the cross-section by a factor of order unity); readings good to tens of percent. Concentrating the magnons near Q0 by ≳50–400× would remove the discrepancy, which the paper does not argue.

**Literature.** Not needed.

**Alternatives.** Broad background from heating or another source; change of resolution tails as the elastic line grows (the pre-pump spectrum already has ≈1 at −0.2 eV at 25 K, where thermal magnons are absent); phonon or multi-phonon energy gain.

**Standard practice.** Background-subtracted fit of the gain side, fluence dependence and a density estimate (P-17–P-19).

**Strongest reading.** A pump-induced increase of intensity in the −260 to −160 meV window appears at time zero and persists for tens of ps.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 1e, 3a,d,e, S2; Note 2
- **Would settle it:** a decomposition of the gain side into elastic tail, background and magnetic terms, with an absolute-weight comparison to the deposited magnon density.
- **Summary:** The increase is measured; its identification as a two-magnon signal is not established.

### C-02: maximum at 4 ps

**Claim (verbatim).** "Its spectral weight peaks 4 ps after the pump, well beyond our 0.5 ps time resolution" (Abstract)

**Internal evidence.** Values read from Fig. 3e: 0 ps 0.50±0.14, 2 ps 0.48±0.11, 4 ps 0.91±0.14, 6 ps 0.64±0.13. The 4 ps point exceeds 2 ps by 2.4σ and 6 ps by 1.4σ, and was picked as the maximum out of nine delays. A refit of the digitised points from 0.3 to 200 ps without the 4 ps point, by a single decay with no rise, gives χ² = 2.5 for 6 degrees of freedom; with it, χ² = 8.8 for 7 (p ≈ 0.27). The data therefore do not require a delayed maximum, though they favour one mildly.

**Literature.** Not needed.

**Alternatives.** Statistical fluctuation of one point; slow within-run drift with the fixed delay order (P-7).

**Standard practice.** More delays between 0 and 10 ps or an independent repeat (P-15).

**Strongest reading.** The largest measured value is at 4 ps; a rise after time zero is suggested at about 2σ.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3e; Methods p12
- **Would settle it:** an independent delay scan with denser sampling from 0 to 10 ps.
- **Summary:** The delayed maximum rests on one point about 2σ above its neighbours.

### C-03: decay time 28±11 ps

**Claim (verbatim).** "This two-magnon signal decays with a time constant of 28 ± 11 ps" (Abstract)

**Internal evidence.** The fit is reproduced from digitised points (τ = 27.7 ps, 4–200 ps, zero offset). The same points give 17 ps with a free offset, 43 ps from 6 ps with zero offset, and 93 ps from 0 ps without the 4 ps point. The quoted error is the 1σ covariance of one model. The offset is fixed to zero although the 200 ps point is 0.12±0.11 and the 1M and Stokes-side signals persist at 200 ps.

**Alternatives.** Offset plus faster decay; decay of the broad background.

**Standard practice.** Report model dependence (P-4).

**Strongest reading.** The window intensity decays on a scale of order tens of ps (roughly 15–100 ps across reasonable fits).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3e; Methods p14
- **Would settle it:** better-sampled 10–200 ps data with the offset fitted.
- **Summary:** Order of magnitude holds; the value and error depend strongly on fit choices.

### C-04: more than two orders longer than dephasing

**Claim (verbatim).** "exceeding the previously reported two-magnon dephasing time by more than two orders of magnitude." (Abstract)

**Internal evidence.** 28 ps / 0.167 ps = 168. With 17 ps the ratio is 102; at 28−2×11 = 6 ps it is 36.

**Literature.** The source gives "τd = (167 ± 4) fs (damping of the coherent oscillations)" in KNiF3 and calls it decoherence of the 2M band [C-003]. It is a different material and a phase-coherence time, not a population lifetime. The paper states this (p3: a short dephasing time sets no upper limit; p8), and the abstract names a dephasing time, so this alone would be a Minor caveat. The Major rating rests on the size of the factor: it exceeds 100 at the central value and 1σ, but not at 2σ.

**Alternatives.** Not applicable.

**Standard practice.** Compare like quantities (P-11).

**Strongest reading.** The fitted population-type decay is much longer than the coherence time measured in KNiF3.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p8; C-003
- **Would settle it:** a population relaxation time, or a coherence time, measured for both on the same footing.
- **Summary:** The factor exceeds 100 only within 1σ; the comparison is also with a coherence time in another material, as the paper states.

### C-05: equilibrium linewidth times

**Claim (verbatim).** "The equilibrium two-magnon linewidth of NiO corresponds to about 270 fs in Raman scattering19 and to about 28 fs in RIXS." (p8)

**Internal evidence.** The paper gives no widths or formula. A secondary source quotes Betto's RIXS 2M peak as "a FWHM of ∼150 meV" [C-007]; h/Γ then gives 27.6 fs, matching 28 fs. The same convention makes 270 fs a width of ≈15 meV (≈123 cm⁻¹). The paper's room-temperature Raman band (Fig. S6a) is about 200 cm⁻¹ wide by eye (h/Γ ≈ 170 fs); a narrower low-temperature band is plausible.

**Literature.** Dietz [C-001] and Betto [C-006] were not opened, so the Raman width is unchecked.

**Alternatives.** A lifetime convention ħ/Γ would give times 2π shorter, which only widens the contrast with τ2M.

**Standard practice.** State widths and the conversion used.

**Strongest reading.** Equilibrium widths imply sub-picosecond times.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Fig. S6a; p8
- **Would settle it:** the Raman FWHM in [19] and the conversion used.
- **Summary:** The 28 fs matches a secondary-source width as h/Γ; the Raman width behind 270 fs was not read.

### C-06: Stokes background rise

**Claim (verbatim).** "rises within 2 ps, keeps growing until 25 ps and still holds about 60% of its maximum at 200 ps" (p8)

**Internal evidence.** Fig. 3c: 7.6 (2 ps), 7.6, 8.7, 7.5, 9.2, 9.5 (25 ps), errors ≈1. After 2 ps it is flat within errors. 5.5/9.5 = 58%.

**Alternatives.** Scatter. **Literature.** Not needed. **Standard practice.** P-15.

**Strongest reading.** It rises within 2 ps, stays near that level to 25–50 ps and is about 60% of maximum at 200 ps.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3c
- **Would settle it:** a trend test on the 2–25 ps points.
- **Summary:** Continued growth to 25 ps is within the error bars.

### C-07: background attributed to thermalization

**Claim (verbatim).** "likely due to thermalization of the system." (p8)

**Internal evidence.** No temperature estimate. From Note 2, 16 µJ/cm² in 120 nm is ≈1.3 J/cm³ ≈ 15 J/mol. A Debye estimate (assumed θD ≈ 600 K, two atoms per formula unit) takes the film from 25 K to ≈45 K. Whether that raises intensity between 0.25 and 0.75 eV, where no one-phonon or one-magnon gain of this size is expected, by tens of percent (Fig. 3a, +0.2 to +0.4 eV) is not shown.

**Alternatives.** Heating beyond the estimate (accumulation at 33 kHz would also affect the −15 ps reference), drift, overlap or normalisation effects, electronic states from multiphoton absorption.

**Standard practice.** Temperature-dependent static spectra for comparison (P-6, P-19).

**Strongest reading.** A broad, long-lived pump-induced change exists; its origin is open.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p8; Figs. 3a,c, S2; Note 2
- **Would settle it:** static RIXS at several temperatures on the same film, and fluence dependence of the background.
- **Summary:** No test of the thermal origin; the paper offers it only as likely, and its effect on the gain side is judged under C-01.

### C-08: no significant 1M broadening

**Claim (verbatim).** "we find no significant pump-induced broadening at any delay" (p8)

**Internal evidence.** Fig. 3c: widths 79–106 meV, each compatible with the pre-pump band (≈79–96 meV), bootstrap over runs. The resolution is 79 meV, so intrinsic broadening below roughly 15–30 meV would not be seen; the sentence claims only non-significance.

**Alternatives.** Insensitivity, acknowledged by the wording. **Literature.** Not needed. **Standard practice.** Met (P-3).

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Widths stay within the pre-pump range.

### C-09: 1M energy unchanged

**Claim (verbatim).** "Upon photoexcitation, the one-magnon linewidth and energy are essentially unchanged" (Abstract; this block judges the energy part, the linewidth being C-08)

**Internal evidence.** No figure, table or text gives a 1M energy at any delay after the pump. Methods (p13–14) fit each delay with one 1M energy and the reference "in the same way", but the fitted energies are not reported. The spectra in Fig. 3a show the 1M maximum at the same place before and at 4, 10 and 200 ps, to about one 20 meV grid step.

**Alternatives.** A shift of a few meV to tens of meV would be undetected. **Literature.** Not needed. **Standard practice.** Report fitted energies with errors (P-12).

**Strongest reading.** No shift larger than about 20 meV is visible in Fig. 3a; a smaller one is not excluded. Not marked headline: the abstract's conclusions turn on the linewidth; the energy half is supporting.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Abstract; Methods p13; Fig. 3a
- **Would settle it:** 1M energy against delay from separate pumped and reference fits.
- **Summary:** No fitted post-pump energy is reported; raw spectra exclude only shifts of roughly 20 meV or more.

### C-10: one-magnon peak at 6 ps

**Claim (verbatim).** "It peaks at 6 ps, after the 2M maximum, and between 4 and 6 ps the 1M weight still rises while the 2M weight already falls" (p8)

**Internal evidence.** 1M: 0.72±0.17 → 1.12±0.18 (1.6σ); 2M: 0.91±0.14 → 0.64±0.13 (1.4σ). Neither change is significant; 1M is otherwise 0.55–0.80 from 2 to 25 ps.

**Alternatives.** Noise. **Literature.** Not needed. **Standard practice.** P-15.

**Strongest reading.** The largest measured 1M value is at 6 ps.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3e
- **Would settle it:** repeat points at 4 and 6 ps.
- **Summary:** Both changes are about 1.5σ.

### C-11: 2M at noise level by 200 ps

**Check.** 0.12±0.11 at 200 ps, within the control band (≈±0.13).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Consistent with zero.

### C-12: time resolution

**Check.** Methods give four components with σ = 0.21–0.27 ps (0.50–0.64 ps FWHM); Fig. S4 shows the drift histograms. Time zero comes from a separate InGaAs calibration, not from the sample.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Described budget is coherent.

## Group C summary

- Verdicts: 3 Supported, 6 Partially Supported, 2 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-01, C-02, C-03, C-08
- Registry changes made in this phase: none
