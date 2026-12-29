# Phase 3: group E, Beam and X-ray stability

### E-01: Stability below 5e-5 routinely

**Claim (verbatim).** "An exceptional linac electron beam energy stability (< 5 × 10−5 at 3.75 GeV) at high repetition rate has been routinely achieved" (Abstract)

**Internal evidence.** Two records support the number: 6 h at 66 kHz sampled at 1 Hz, one user shift, σ = 4.5×10^-5 (Fig. 5a), and 0.6 s at 33 kHz, σ = 3.5×10^-5 (Fig. 6a). The visible core of Fig. 5a agrees with the quoted σ. The margin of the 6 h value under 5×10^-5 is 10%. No statistics over days, shifts or months are given, and no cut rule for trip shots.

**Literature.** The 1×10^-4 design figure is cited to [48], not opened [C-002]. A linac-exit value need not equal the value at the undulator: the paper estimates about twice (p.9, E-11).

**Alternatives.** Favourable record selection; BPM noise only raises σ; a BPM dispersion scale error would change σ in proportion (see E-07).

**Standard practice.** P-14, P-15, P-16: 'routinely' needs a distribution over many records, with feedback state and cuts.

**Strongest reading.** Linac-exit r.m.s. energy stability of 4.5×10^-5 over one 6 h shift and 3.5×10^-5 over one 0.6 s record, with slow feedback on in the former.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a; Fig. 6a; p.6-7
- **Would settle it:** A histogram of σ over all user shifts in 2025, with cuts, and the BPM dispersion calibration.
- **Summary:** The number is shown twice; 'routinely achieved' is not.

### E-02: 6 h record at 4.5e-5

**Claim (verbatim).** "the r.m.s. energy deviation measured at the end of the linac was 4.5 × 10−5 (at 3.75 GeV) over 6 hours with no observable linear drift" (p.6; Fig. 5a)

**Internal evidence.** Fig. 5a shows a stationary band over 6 h with σ = 4.5×10^-5 and no visible ramp. Feedback was active.

**Literature.** None needed.

**Alternatives.** Feedback removes slow drift by design; large excursions coincide with rate trips and may or may not enter σ.

**Standard practice.** P-9: the trip-shot treatment would be good to state.

**Strongest reading.** The claim as written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5a
- **Summary:** Visible in the figure.

### E-03: Comparison with other linacs

**Claim (verbatim).** "the typical energy jitter in the LCLS-NC linac is ∼4 × 10−4 at 14 GeV [49], and the EuXFEL SC linac reports ∼1 × 10−4 at ∼14 GeV" (p.6)

**Internal evidence.** Citations only; values at different energies, windows and feedback states.

**Literature.** [49] and [48] could not be opened [C-002, C-003]. [7] could be read only as its abstract, which gives no jitter value [C-007].

**Alternatives.** Different sampling and bandwidth between facilities (P-16).

**Standard practice.** Like-for-like definitions.

**Strongest reading.** Cannot be judged from what was reachable.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p.6; C-007; C-002; C-003
- **Would settle it:** The quoted passages of [7], [48], [49] with their measurement definitions.
- **Summary:** None of the three comparison values could be checked.

### E-04: Pulse energy jitter 11.2%

**Check.** Fig. 5b prints σ/µ = 11.2%. It pools two photon energies (440 and 380 eV) and includes a visible early period of larger spread.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Statistic shown in the figure.

### E-05: Jitter primarily from SASE

**Claim (verbatim).** "which was primarily from SASE noise fluctuations combined with fast variations in charge, current, and energy" (p.6)

**Internal evidence.** No decomposition of pulse energy variance against SASE, charge, current or energy is shown; the record also spans a photon energy change.

**Literature.** SASE intensity fluctuation follows from the start-up from noise [C-008].

**Alternatives.** Charge jitter of 3%, rate trips, tuning drift and detector noise.

**Standard practice.** A correlation with charge and an estimate of the mode number.

**Strongest reading.** SASE statistics are expected to contribute; their share is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5b; p.6; C-008
- **Would settle it:** Regression of pulse energy on charge and energy, shot by shot, at one photon energy.
- **Summary:** Attribution is asserted without a decomposition.

### E-06: Stable photon energy for users

**Claim (verbatim).** "enabling stable X-ray photon energies for user experiments" (Abstract)

**Internal evidence.** Centroid σ = 3.1×10^-4 of 534 eV is about 0.17 eV. Twice the electron energy jitter, even at the undulator (about 7–9×10^-5), is 1.4–1.8×10^-4, below the SASE-dominated total.

**Literature.** Resonance condition: wavelength scales as 1/γ² [C-008].

**Alternatives.** Slow photon-energy drift, not examined over hours.

**Standard practice.** P-10: one 0.6 s record with spectra.

**Strongest reading.** Electron energy jitter is not the leading source of photon energy jitter in the record analysed.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6; p.9; C-008
- **Summary:** The spectra and resonance scaling show energy jitter is secondary.

### E-07: Fig. 6 statistics

**Claim (verbatim).** "the correlation coefficient R between the X-ray spectral centroid and the linac energy was 0.44" (p.7; Fig. 6a)

**Internal evidence.** R = 0.44 and both σ values are printed. The fitted line has slope about 3.8 (read), equal to R·σc/σE = 0.44×3.1/0.35 = 3.9.

**Literature.** λ ∝ 1/γ² gives a fractional photon energy change of 2 × ΔE/E [C-008].

**Alternatives.** A slope near 4 can come from charge correlated with linac energy plus downstream wake loss, or from a BPM dispersion scale or spectrometer scale error. The paper does not discuss it.

**Standard practice.** P-17: the slope should be compared with 2.

**Strongest reading.** The correlation coefficient as measured.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 6a; C-008
- **Summary:** The value is as plotted; the slope is discussed under E-08.

### E-08: Variance shares 19% and 14%

**Claim (verbatim).** "the linac energy jitter accounted for only 19% of the X-ray spectral centroid jitter variance" (p.7; Methods)

**Internal evidence.** R² = 0.19. For a direct effect with coefficient 2 the linac energy would give (2×3.5×10^-5 / 3.1×10^-4)² = 5%. So 19% is association, including anything that varies with linac energy. With 76 keV/pC and 3% of 75 pC, the downstream term is 4.6×10^-5 and the final σ is at most 3.5 + 4.6 = 8.1×10^-5 (full correlation), giving at most (1.6×10^-4/3.1×10^-4)² = 27%, short of the stated 33% unless a coefficient above 2 was fitted. Shares of correlated variables do not add.

**Literature.** Resonance scaling [C-008]; the loss factor is cited to [64], not opened [C-004].

**Alternatives.** Charge as a common cause; calibration scale factor.

**Standard practice.** P-4, P-17: a joint regression on linac energy and charge.

**Strongest reading.** Linac energy is statistically associated with about 19% of centroid variance; most of the variance is not explained by it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6a; p.7; p.9; C-008
- **Would settle it:** Joint regression of centroid on linac energy and charge, and a deliberate energy step to check the slope is 2.
- **Summary:** R² is not a causal share and the slope is twice the resonance value.

### E-09: Photon jitter dominated by SASE and noise

**Claim (verbatim).** "X-ray photon energy stability has a weak correlation to the electron beam energy and charge, but is primarily dominated by the SASE FEL fluctuations and measurement noises" (p.7)

**Internal evidence.** Even the stated shares leave two thirds of the variance unrelated to energy. Fig. 6b shows single-shot spectra with random spike structure.

**Literature.** SASE spectra are spiky by origin [C-008].

**Alternatives.** Spectrometer noise is not separated from SASE; the claim names both.

**Standard practice.** A spectrometer noise floor would separate them.

**Strongest reading.** The claim as written, for this record.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6; C-008
- **Summary:** Most variance is unexplained by energy, and spectra show SASE structure.

### E-10: Charge jitter from gun laser

**Claim (verbatim).** "These components originate in the gun laser system" (p.9)

**Internal evidence.** Narrow-band lines at 1690 Hz and harmonics are described; removing them lowers jitter from 3% to 1.8%. No spectrum and no laser-side measurement is shown.

**Literature.** [63] is a 2026 conference paper that could not be opened [C-021].

**Alternatives.** RF or vacuum-mechanical sources can also give narrow lines.

**Standard practice.** A laser intensity spectrum showing the same lines.

**Strongest reading.** Cannot be judged.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p.9; C-021
- **Would settle it:** The laser diode or UV intensity spectrum.
- **Summary:** The source attribution is in an unavailable paper.

### E-11: Charge jitter doubles final energy jitter

**Claim (verbatim).** "the final r.m.s. energy jitter at the undulator entrance will be about twice the linac exit value with the 3% charge jitter" (p.9)

**Internal evidence.** 0.03 × 75 pC × 76 keV/pC = 171 keV = 4.6×10^-5 of 3.75 GeV. Against 3.5×10^-5 linac jitter this gives 1.6 times (uncorrelated) to 2.3 times (fully correlated).

**Literature.** Loss factor from [64], not opened [C-004].

**Alternatives.** Charge of this record is unstated; 50 pC would give a smaller factor.

**Standard practice.** Direct energy measurement downstream.

**Strongest reading.** About a factor of two, for 75 pC and correlated terms.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p.9
- **Summary:** The arithmetic gives about twice from the paper's inputs.

## Group E summary

- Verdicts: 6 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
