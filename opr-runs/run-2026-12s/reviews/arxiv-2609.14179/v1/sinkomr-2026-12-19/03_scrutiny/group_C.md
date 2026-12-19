# Group C: Faraday rotation and the magnetization (Fig. 3)

Citation ids: C-001 (Zalewski et al., arXiv:2607.08519), C-002 (ref 8, arXiv:2306.03852), C-003 (ref 53, arXiv:2103.09817), C-004 (Merlin, arXiv:2404.19593), C-010 (centrifuge with zero acceleration, abstract).

Readings from Fig. 3 (300 dpi crop, ±1.5 µrad; 3B error bars as drawn):

| Delay (ps) | 300 | 350 | 400 | 450 | 500 | 550 | 600 |
|---|---|---|---|---|---|---|---|
| LP, 2.35 THz (µrad) | +32.7 | +28.9 | +25.2 | +18.2 | +17.0 | +14.7 | +11.9 |
| RP, 2.35 THz (µrad) | −33.8 | −29.2 | −23.2 | −16.7 | −16.4 | −11.7 | −9.4 |

### C-01: Rotation vanishes off resonance

**Claim (verbatim).** "When the excitation frequency is shifted from a phonon resonance at 2.35 THz (blue and red dots) to a non-resonant frequency of 1.96 THz (orange and green squares), the Faraday rotation vanishes" (p. 7; Fig. 3A caption)

**Internal evidence.** At 1.96 THz the points (4 delays, 2 helicities) lie between −3 and +3 µrad, scatter ≈2 µrad r.m.s., against ≈25–35 µrad at resonance. No error bars; temperature and pump energy are not stated for this panel. So the off-resonance signal is below ≈10% of the resonant one and consistent with zero.

**Literature.** None needed.

**Alternatives.** A single detuning of 0.39 THz is the only off-resonance frequency shown, so the frequency dependence of the Faraday response is two points, not a resonance curve.

**Standard practice.** A detuning series would show the line shape (P-6).

**Strongest reading.** At one frequency 0.39 THz below the resonance the rotation is zero within ≈±3 µrad.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3A
- **Summary:** eight points at 1.96 THz scatter within ±3 µrad against ≈30 µrad on resonance.

### C-02: Sign of the rotation follows the helicity

**Claim (verbatim).** "We also confirmed that the magnetization switches sign for centrifuges with opposite centrifuge helicities" (pp. 6–7; Fig. 3A)

**Internal evidence.** In Fig. 3A the LP and RP traces are mirror images (+32.7 against −33.8 µrad at 300 ps, +11.9 against −9.4 at 600 ps), so the helicity-odd part is the whole signal and the helicity-even part is ≈ −0.5 µrad. The measurement is modulated in helicity at 26 Hz with lock-in detection (Fig. 2A), which rejects helicity-even effects by construction. What is measured is polarization rotation in µrad; "magnetization" is an interpretation (C-03) and Fig. 3 is not converted to a unit (the paper converts the rotation to an effective field of order 10 µT only on p. 10, through an extrapolated Verdet constant; E-02).

**Literature.** None needed.

**Alternatives.** See C-03.

**Standard practice.** Helicity reversal is the standard check.

**Strongest reading.** The probe rotation is odd in the centrifuge helicity.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3A
- **Summary:** LP and RP rotations are equal and opposite within ±3 µrad at all seven delays.

### C-03: The rotation is phonon-mediated spin dynamics

**Claim (verbatim).** "clearly demonstrating the role of phonon-mediated spin dynamics" (p. 7; Fig. 3A caption)

**Internal evidence.** The evidence is: (i) the helicity-odd rotation exists at the 2.35 THz resonance and is absent at 1.96 THz (C-01, two frequencies); (ii) it scales as pump energy squared or steeper (C-05); (iii) after ≥300 ps the pump tail cannot produce it (C-06); (iv) it decays like the phonon population (B-03, my fits 295 and 238 ps against 281 ps); (v) its temperature dependence resembles a PIFE picture only with extra assumptions (D-04). Together these make a helicity-odd response proportional to the resonantly driven E(1)g population. They do not show that the response is spin magnetization. A phonon population with angular momentum has a time-reversal-odd antisymmetric Raman and dielectric response of its own (a gyrotropy proportional to the same n(t)); it would give the same signs, resonance, power law and decay. The paper tests one such lattice-gyrotropy mechanism (polarization drag, estimated at 10^-8 rad in a supplement not supplied, C-07), and the temperature dependence is its only other handle. No sample without 4f spins (LaF3 is used only for a Raman line, p. 3) and no calibration of the rotation against a known applied field is shown, although the Verdet constant of the actual sample at low temperature would give the spin magnetization directly (E-02 says it is extrapolated). The paper does convert the rotation to an effective field of order 10 µT (p. 10) with a Verdet constant that it says was extrapolated, but gives neither that constant, the thickness nor a magnetization in units, and the conversion is not checked against an applied field (E-02). C-002 (ref 8) used a Kerr ellipticity and the Verdet constant of the same crystal type. C-001, in the same material, finds a helicity-dependent magnetization driven through crystal-field transitions at ≈4.2 and ≈8.8 THz that does not follow the IR phonons, and notes hybridization of the 8.8 THz transition with E1g Raman phonons (and, in its supplement, of a Raman phonon near 3.2 THz with the crystal-field excitation): it shows that crystal-field and phonon routes in CeF3 can mix, but not that the 2.35 THz mode is mixed, which lies farther from the lowest transition (1.9 THz below 4.2 THz). The paper acknowledges that the phonon-like resonance "always contains a small CEF component" (p. 8).

**Defence pass (Phase 7).** The authors’ best reply from the paper: (i) three competing mechanisms are excluded on p. 7 (probe delay of 2.5 τ = 350 ps for the Kerr effect, an estimate of 10^-8 rad for polarization drag, cancellation of the two circular components for OIFE, checked by the 1.96 THz null and the quadratic law); (ii) a helicity-odd Faraday rotation proportional to n(t) in a paramagnet whose Verdet constant is set by the 4f spins is a spin signal; (iii) p. 9–10: the quasi-static PIFE estimate gives "the correct order of magnitude" between 10 and 25 K, and the effective field of 10 µT is derived from the rotation with the sample’s Verdet constant; (iv) Fig. 4A shows that this phonon senses the spin polarization (splitting ∝ 1/T), so by reciprocity the spins sense the phonon population. The review already answers (i) (the estimate is not shown, and a lattice gyrotropy other than polarization drag is not covered by it) and (iii) (normalization in the supplement, extrapolated Verdet constant: D-02, E-02). Reply (iv) is answered here: the splitting shows that a spin-phonon coupling exists for this mode (D-01), not that the Faraday rotation at 350 ps is its inverse effect rather than a gyrotropy that follows the same n(t). Reply (ii) assumes what is to be shown. The finding stands: Partially Supported, Major (headline rule), unchanged.

**Literature.** C-001; C-004 (Merlin) argues that phonon-induced magnetic response originates in electron-phonon coupling and depends on |Q|², which is the structure assumed here and is compatible with this paper; it does not distinguish spin from lattice gyrotropy.

**Alternatives.** (a) Direct phonon gyrotropy ∝ n(t): not excluded by measurement. (b) Optical inverse Faraday effect from residual imbalance of the two circular components: excluded only by the single off-resonance point and the energy scaling (C-08). (c) Crystal-field/vibronic route (C-001): addressed in D-07. (d) Mechanical Faraday: estimated, not shown (C-07).

**Standard practice.** A spin origin of a Faraday signal is normally tested against a spin-free crystal of the same structure, a measurement of the signal against an applied field, or a spectral dependence over the resonance (P-8, P-24, P-25).

**Strongest reading.** The paper establishes a helicity-odd Faraday rotation proportional to a resonantly driven E(1)g population and absent 0.39 THz away. That this rotation is caused by spin magnetization produced by the phonon population is the most likely reading and is supported by the temperature dependence in part (D-01), but the data do not separate it from a lattice gyrotropy proportional to the same population.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Fig. 3A, 3B; pp. 7–8; C-001
- **Would settle it:** the same experiment on LaF3 (or a diamagnetic isostructural crystal), or the rotation against an applied field with the sample's measured Verdet constant, plus Faraday rotation against centrifuge frequency across the resonance.
- **Summary:** a helicity-odd rotation tied to the driven population is shown; assigning it to spins rather than lattice gyrotropy rests on two frequencies and one estimate.

### C-04: Fitted spin lifetime of 74 ± 5 ps

**Claim (verbatim).** "The fitted spin lifetime is 74 ... ps at 1.4 K, likely limited by dipolar interactions at high density" (p. 6; Eq. 2, Fig. 3A)

**Internal evidence.** Eq. 2 gives dM/dt = −M/τs + drive ∝ n(t) with B0 free. The data of Fig. 3A start at 300 ps, 2.2 pump widths after the pump centre. In that window the solution is M(t) ≈ B0 τs/(1 − τs/τph) × n(t) plus a transient that has decayed by exp(−300/74) = 0.017. So the shape of M(t) is the shape of n(t), independent of τs; τs enters only as an amplitude factor that is degenerate with the free B0. I tested this with the readings above: a model with the 139 ps sech² pump, τph = 281 ps and a free amplitude gives χ² (7 points, σ = 1.5 µrad) of 3.3, 3.3 and 2.8 for τs = 10, 30 and 74 ps on the red trace (7.7, 7.7 and 11.2 on the blue), and 17.8 and 58.8 for τs = 150 and 250 ps. So the data exclude τs above ≈100 ps (given the model) but cannot choose between 10 and 74 ps; the quoted ±5 ps is not supported by the displayed points. Phase 7 re-read the points from the 300 dpi crop (agreement within 0.4 µrad) and repeated the fit for both helicities with free amplitudes: χ² (14 points, σ = 1.5 µrad) is 11.1 for every τs from 2 to 40 ps, 14.0 at 74 ps, 23.3 at 100 ps, 60.6 at 150 ps, 157 at 250 ps. The plateau at small τs does not depend on the drive shape (sech² or Gaussian envelope, drive ∝ I or I², amplitude-squared population): Δχ² ≤ 0.3 up to 40 ps in all variants. The upper end depends on the assumptions: Δχ² = 4 (about 2σ) is reached at ≈65–80 ps in the nominal variants, near 100 ps for τph = 250 ps, and at 25–50 ps if the pump centre is placed 100–200 ps after the delay origin, so the data give an upper bound of order 50–100 ps and no lower bound; 74 ps is neither singled out nor excluded. The paper says τ_s "prominently influences both the temporal evolution and the magnetization amplitude"; the amplitude is free and the time dependence in the shown window is that of n(t), so the sentence holds only with data before 300 ps, which are not shown. "Likely limited by dipolar interactions" is a guess without data.

**Literature.** C-002 reports τs = 39 ps at 10 K, so tens of ps is plausible; that agreement does not fix 74 ± 5 ps.

**Alternatives.** The fit may use data not shown (early delays); the main text says the rotation is "beyond the pump pulse duration".

**Standard practice.** A lifetime is quoted with the data that fix it and its uncertainty from the fit (P-3, P-11).

**Strongest reading.** The Faraday tail at 300–600 ps follows the phonon population, which bounds τs at roughly 100 ps or less.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3A (window 300–600 ps); Eq. 2
- **Would settle it:** Faraday rotation during and just after the pump (delays below 300 ps), or the Faraday decay after the population has decayed, together with a measured n(t).
- **Summary:** in the 300–600 ps window the signal follows n(t) and τs is degenerate with B0: the data bound τs from above only, so 74 ± 5 ps is not constrained.

**Severity re-rated in Phase 7 (Major to Minor).** The authors’ reply is that the fit may use data before 300 ps and the n(t) rise from Fig. 2C; the review already says so (Alternatives), and the paper shows nothing earlier than 300 ps (Fig. 3A, p. 7: "beyond the pump pulse duration"). The finding is therefore kept as Unsupported. Its severity on the rubric tests alone is Minor: every conclusion that uses τs stands as written once the number is replaced by an upper bound of order 100 ps, namely that the 281 ps phonon lifetime "surpasses the paramagnetic spin relaxation time" (p. 3) and that the lifetime "more closely matches the paramagnetic spin dynamics" than the 0.6 ps IR mode does (Abstract, p. 1). What changes is a number, its uncertainty and the remark that τs "prominently influences ... the temporal evolution" (p. 6), none of which a conclusion rests on; the speculation about dipolar interactions is already marked as a guess.

### C-05: Quadratic pump-energy dependence

**Claim (verbatim).** "scales quadratically with the incident pulse energy, as expected from stimulated Raman excitation" (p. 3; Fig. 3B)

**Internal evidence.** Fig. 3B (350 ps, 1.4 K): 0 ± 1 µrad at 0, 1.7 ± 1.3 at ≈20 µJ, 3.1 ± 1.2 at ≈24, 9.8 ± 1.7 at ≈41, 19.7 ± 2.3 at ≈49 µJ. My fits to these readings (re-read and refitted in Phase 7: 22.7, 4.3, 1.3 and 2.84 ± 0.55 with the same error bars; 21.5, 4.0, 1.2 and 2.85 ± 0.58 with error bars re-measured from the crop): a linear law gives χ² = 22.5 for 4 degrees of freedom (excluded); E² gives χ² = 4.2; E³ gives 1.3; a free power law gives an exponent of 2.8 ± 0.55. So the data exclude a linear law (the remnant OIFE case) and agree with a quadratic law, but they do not exclude cubic (for example three-photon absorption, since 3 × 1.558 eV = 4.67 eV exceeds the gap of "over 4.5 eV" quoted on p. 10). The range is a factor 2.5 in energy (20–49 µJ), with four non-zero points. The quadratic expectation is correct: Q ∝ drive ∝ pulse energy, and n = |Q|² ∝ energy².

**Literature.** Not needed.

**Alternatives.** Any second-order nonlinear response, including heating from two- or three-photon absorption, would also scale as E² or E³. A helicity-odd thermal effect is unlikely, because heating is helicity-even.

**Standard practice.** An exponent with its uncertainty over a wider range (P-26).

**Strongest reading.** The rotation grows faster than linearly with energy, consistent with E² (exponent 2.8 ± 0.55 from the plotted points).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3B
- **Summary:** a linear law is excluded and E² fits (χ² 4.2/4), though E³ fits as well over a factor 2.5 in energy.

### C-06: Pump-field Kerr effect is negligible at 350 ps

**Claim (verbatim).** "when the pump intensity falls below 0.06% of peak power (for either Gaussian or sech shaped pulses), thus the nonlinear effects become negligible" (p. 7)

**Internal evidence.** Recomputed: a sech² intensity pulse of 139 ps FWHM at t = 350 ps has 0.056% of its peak (Gaussian: 2 × 10^-8). The tail of a sech² pulse decays with a time constant of 39 ps, whereas the measured rotation decays with ≈240–300 ps (Fig. 3A), so a pump-tail artefact cannot account for the signal at 300–600 ps. The paper's number is right. The paper's criterion is met at 350 ps but not quite at 300 ps, the first point of Fig. 3A, where a sech² pulse is at 0.20% of its peak; the argument from the decay time of the tail (39 ps against ≈280 ps) covers that point.

**Literature.** Ref 51 is cited for the Kerr effect in liquids (not looked up; no verdict rests on it).

**Alternatives.** None for the Kerr effect at this delay.

**Standard practice.** Delaying the probe until the pump has gone is the standard way to exclude it.

**Strongest reading.** Instantaneous pump-induced rotation is absent at ≥300 ps.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 7, Fig. 3A (recomputed)
- **Summary:** 0.056% at 350 ps recomputed for sech²; the tail decays in 39 ps against ≈280 ps measured.

### C-07: Mechanical Faraday effect

**Check.** The estimate of 10^-8 rad is in Supplementary Sec. 6, not supplied. Ref 53 (C-003, full text) is a measurement in molecular gases and notes that polarization drag in solids was seen only in rotating bodies; it does not provide a formula for atoms oscillating in a crystal mode, so the main text and the cited work do not let a reader check the figure. The observed rotation is ≈3 × 10^-5 rad, so the stated estimate is three orders smaller, which would make the mechanism irrelevant if right.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Would settle it:** Supplementary Sec. 6.
- **Summary:** the 10^-8 rad estimate is in the supplement and ref 53 treats gases.

### C-08: Remnant OIFE below 1 µrad

**Claim (verbatim).** "the Faraday rotation due to the remnant spins induced by OIFE falls below 1 μrad at the probe delay much larger than the spin lifetime, as shown at non-resonant driving frequencies" (p. 7; Fig. 3A)

**Internal evidence.** The 1.96 THz points (Fig. 3A) scatter between −3 and +3 µrad (r.m.s. ≈2 µrad) with no error bars; they show consistency with zero at ±3 µrad, not "below 1 µrad". The paper's own estimate (p. 7) is that the OIFE of one circular component is 10^3 times larger than the PIFE signal, so the cancellation between the two components has to hold to better than 10^-3 and to depend little on the centrifuge frequency; the two components differ in optical frequency by about twice the Raman shift, so their Verdet constants differ slightly and the cancellation is not guaranteed to be the same at 1.96 and 2.35 THz. Energy scaling (C-05) separately disfavours a linear OIFE remnant.

**Literature.** C-004 and ref 72 (record only) describe OIFE as ∝ field intensity times helicity.

**Alternatives.** Residual OIFE from a polarization imbalance.

**Standard practice.** Error bars on the control and a frequency series.

**Strongest reading.** The off-resonance residual is within ±3 µrad (≤10% of the resonant signal); a quadratic energy dependence separately disfavours a linear OIFE remnant.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-01
- **Basis:** paper: Fig. 3A
- **Would settle it:** error bars on the off-resonance data and more detunings.
- **Summary:** the control shows ±3 µrad at one detuning, not "below 1 µrad".

## Group C summary

- Verdicts: 4 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-01, C-02, C-03, C-05
- Registry changes made in this phase: none (Phase 7 corrected the page locations of C-02 and C-05 in the registry and re-rated C-04 from Major to Minor)
