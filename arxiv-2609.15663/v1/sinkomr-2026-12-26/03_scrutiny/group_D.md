# Group D

### D-01: Large gap

**Claim (verbatim).** "From a fit to the data above 5 K [Fig. 4(c)], we obtain a large gap of 1.95kB Tc" (p.4, Fig. 4c)

**Internal evidence.** Recomputed from the extracted data (5 < T < 8.8 K) with Eq. 1 and Table I weights: best Δ1 = 2.03 kBTc (rms 1.6 %); 1.95 gives rms 3.9 %. Fitting range dependence of a few per cent.

**Literature.** Connolly and Mendelssohn 2Δ = 3.5 ± 0.2 kBTc [C-012]; Wasim and Zebouni 3.96 [C-011]; Almond et al. 3.52 [C-004].

**Alternatives.** Phonon conduction neglected above 5 K; its effect on Δ1 is small compared with the literature spread.

**Standard practice.** An uncertainty and fit-range test (P-9).

**Strongest reading.** Δ1 ≈ 2.0 ± 0.1 kBTc.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c; C-004; C-011; C-012
- **Summary:** Refit of the plotted data and literature agree.

### D-02: Second gap of 0.22 kBTc

**Claim (verbatim).** "Fitting our data to a two-gap Bardeen-Rickayzen-Tewordt (BRT) model yields a second energy gap of approximately 0.22 kB Tc, only 11% of the dominant gap." (Abstract; p.4, Fig. 4b)

**Internal evidence.** Reproduced from the ten Fig. 4b points: with κne = 0.0613 κn and κp = αT³, best Δ2 = 0.22 (rms 1.0 %). With a free exponent: n = 3.05, Δ2 = 0.22. Phonon-only laws with no electronic term: a pure T^2.05 law gives rms 2.6 %; dislocation and boundary scattering in series, 1/κ = 1/(aT²) + 1/(bT³), gives 2.4 % only with a boundary term that implies a mean free path of about 1 mm, larger than the 83 µm sheet. With the boundary path held at or below 83 µm the series law gives 13 %, and 3 % if a residual linear term γT is added (estimate with c = 8.6T³ J m⁻³ K⁻⁴, v = 2.4 km/s). At the 10 µm grain width phonons would carry only about 15 % of κ at 0.7 K. Halving or doubling the electron fraction raises rms to 6–8 %. So the alternatives tried that respect the sample size fit worse than the paper's model; without error bars the difference from a γT-plus-phonon law cannot be tested.

**Literature.** Nb single crystals deformed at low temperature show a dislocation phonon resistivity ∝ about T⁻³ after weak and T⁻² after strong deformation [C-008]; only the second departs from a T³ conductivity. The sample is cold rolled. Anderson et al. saw no second-gap transport or scattering to 0.04 K [C-003]. Carlson's excess implies about 1/25 of the main gap [C-001]; Hafstrom about 1/10 [C-002]. DFT–Eliashberg gaps do not fall below 1.09 meV [C-007], against 0.17 meV here.

**Alternatives.** Dislocation-limited phonons; residual normal or gapless regions; a gap distribution. The T³ law with boundary scattering is assumed, not tested; the 10 µm grains (Fig. S1) make it plausible if they scatter phonons. Δ(T) is given a single-band BCS form.

**Standard practice.** Low-T fit to lower temperature, a phonon-law test, uncertainties (P-9, P-10).

**Strongest reading.** If the low-temperature phonons go as T³ and the minority band carries 6 % of κn, the data give Δ2 ≈ 0.22 kBTc.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b; C-001; C-002; C-003; C-007; C-008
- **Would settle it:** κ(T) below 0.3 K, or the same sheet annealed to remove dislocations.
- **Summary:** A good fit, conditional on the assumed phonon law and two-band model, without uncertainties.

### D-03: Small gap explains earlier difficulty

**Claim (verbatim).** "This small gap size accounts for the difficulty in resolving the two-gap structure in earlier experiments." (Abstract; p.5, p.10)

**Internal evidence.** Fig. S6 and p.10 estimate H* ≈ 0.15 Hc2 (recomputed 0.16), below the field where vortex scattering of phonons ends.

**Literature.** Anderson's zero-field data reached 0.04 K and found no second-gap signature [C-003], well below a 2 K gap scale.

**Alternatives.** Sample-dependent disorder; absence of the gap.

**Standard practice.** Needs the gap itself (D-02).

**Strongest reading.** A gap of this size would be hard to resolve in field sweeps.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-02
- **Basis:** paper: Fig. S6; C-003
- **Would settle it:** A statement limited to field-sweep measurements.
- **Summary:** Plausible for field sweeps, not for millikelvin zero-field data.

### D-04: Field cannot penetrate below Hc1

**Claim (verbatim).** "For the conventional field-sweep method, the magnetic field cannot penetrate the sample at all because H ∗ < Hc1." (SM p.10)

**Internal evidence.** The sheet is 0.083 mm × 3.6 mm with H normal to it (t/w = 0.023).

**Literature.** For pin-free plates the entry field is Hc1 tanh√(c t/w) with c = 0.36 (strip) or 0.67 (disk) [C-009]: 0.09–0.12 Hc1.

**Alternatives.** Pinning delays flux but does not restore H_entry = Hc1.

**Standard practice.** Demagnetization must be considered (P-13).

**Strongest reading.** Full Meissner exclusion is not expected up to Hc1; as Hc1 < Hc2, entry (< 0.12 Hc2) lies below H* = 0.15 Hc2.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-009; paper: SM p.8, p.10
- **Would settle it:** Remove the statement or give a demagnetization-corrected estimate.
- **Summary:** Thin-plate flux entry is about a tenth of Hc1.

### D-05: Phonon mean free path saturates at 10 µm

**Claim (verbatim).** "the phonon mean free path ℓsp = 3κsp /(Cp vs ) … gradually increases with decreasing temperature and saturates at approximately 10 µm" (p.5, Fig. 4e)

**Internal evidence.** Estimate with cv = 8.6 T³ J m⁻³K⁻⁴, v ≈ 2.4 km/s: ℓ = 3κp/(C v) ≈ 13 µm at 1 K, consistent. Below 2 K κp was set to αT³ in the fit, so constant ℓ there follows by construction.

**Literature.** Specific-heat input is from [31], not opened.

**Alternatives.** Strong dislocation scattering would give ℓ ∝ 1/T.

**Standard practice.** An independent phonon determination (P-10).

**Strongest reading.** The assumed T³ term corresponds to ℓ ≈ 10 µm, near the grain width.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4b,e
- **Would settle it:** Fit with a free phonon law.
- **Summary:** Saturation is imposed by the fit; only the magnitude is informative.

### D-06: Zero-field crossover temperature

**Check.** Recomputed κh/κe = 1 at 2.85 K with Δ1 = 1.95, Δ2 = 0.22 and Table I weights; the model output is as stated. It inherits D-02.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Model arithmetic reproduces.

### D-07: Agreement with the downturn at 0.3 kOe

**Claim (verbatim).** "the temperature at which the electrons start to prevail is consistent with the temperature at which the thermal Hall coefficient begins to decrease upon cooling at 0.3 kOe in Fig. 3(b)" (p.5)

**Internal evidence.** Fig. 3b: the 0.3 kOe coefficient peaks at 4.2 K, is 0.20 at 3 K and 0.13 at 2.3 K; the arrow is at about 2.8 K. So it has begun to fall by 3 K and falls steeply below it. All fields peak near 4.2 K. With fixed mobilities the two-band Hall sign would change where fh/fe = neµe²/(nhµh²), at 3.7 K, not at 2.85 K, which is the κxx condition.

**Literature.** Not needed.

**Alternatives.** Coincidence of a broad downturn with a model temperature.

**Standard practice.** A defined criterion for 'begins to decrease' (P-9).

**Strongest reading.** The steep fall at 0.3 kOe sets in near 3 K, close to the model crossover.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3b; Table I
- **Would settle it:** A stated criterion for the onset and its uncertainty.
- **Summary:** The steep fall, not the onset, lies near 2.9 K.

### D-08: Both probes share one physical origin

**Claim (verbatim).** "This crossover confirms that both methods probe the same physical origin—the dominant electron quasiparticle contribution at low temperatures" (p.5)

**Internal evidence.** Rests on D-07 only. The zero-field ratio κh/κe and the in-field Hall ratio have different weightings (see D-07).

**Literature.** Not needed.

**Alternatives.** Accidental agreement.

**Standard practice.** A κxy calculation (P-7).

**Strongest reading.** Two temperatures are close.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 3b, 4d
- **Would settle it:** A κxy model with the same parameters.
- **Summary:** Closeness of two temperatures does not establish a common origin.

## Group D summary

- Verdicts: 2 Supported, 4 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: see the registry Depends on lines
- Registry changes made in this phase: none
