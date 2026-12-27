# Scrutiny, group C: Magnetoresistance, weak antilocalization and Rashba coupling

### C-01: 1200 percent magnetoresistance

**Claim (verbatim).** "We observe a giant positive magnetoresistance approaching 1200% at 2 K (9 T) in the coherently strained films deposited under optimized oxygen-deficient conditions." (Abstract; p. 7, Fig. 4a)

**Internal evidence.** Fig. 4a reaches about 1220 % at 9 T and 2 K for the 11.4 nm film. The other thicknesses give about 180, 185 and 340 %, so the plural 'films' applies to one film.

**Literature.** The same system reaches nearly 40,000 % in [28] [C-001].

**Alternatives.** The signal may belong to the substrate or interface; the sentence does not say which.

**Standard practice.** Symmetrisation is stated. Replicate films are not reported (P-9).

**Strongest reading.** One 11.4 nm stack shows about 1200 % at 2 K and 9 T.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4a
- **Summary:** Read directly from Fig. 4a.

### C-02: tenfold enhancement

**Check.** 1220/340 = 3.6 (41.2 nm), 1220/185 = 6.6 (32.5 nm), 1220/180 = 6.8 (22.3 nm). The thickness dependence is also not monotonic.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4
- **Would settle it:** State the measured ratios.
- **Summary:** The ratio is 3.6 to 7, not 10.

### C-03: MR above 100 percent

**Check.** All four films for which MR is shown exceed 100 % at 2 K; the 8.3 and 56.8 nm films are not shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4
- **Summary:** Holds for the four films shown.

### C-04: Kohler behaviour at high temperature

**Check.** No magnetoresistance above 50 K and no Kohler plot is shown in the paper or supplement.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4
- **Would settle it:** Show MR above 50 K with a Kohler plot.
- **Summary:** The data referred to are not shown.

### C-05: weak antilocalization

**Claim (verbatim).** "low-field magnetoresistance measurements exhibit a pronounced weak antilocalization (WAL) effect." (Abstract; p. 7, Figs. 4 and 5a)

**Internal evidence.** The magnetoconductance fitted in Fig. 5a reaches about -5×10^2 S/µm for the 22.3 nm film. Times the thickness this is a sheet change of 5×10^8 S/m × 22.3 nm ≈ 11 S. The weak-antilocalization scale is e²/(πh) = 1.2×10^-5 S, times a logarithm of order one. The observed change is about 10^6 times larger, and comparable to the total zero-field conductance. The paper's fitted prefactor α ∼ 10^6 says the same. The unit reading (S/µm) agrees with Fig. 3c and Fig. 4b (σ at zero field about 10^3 S/µm, halved by 5 T).

**Authors' best reply.** p. 8 adapts HLN to a 3D, many-channel conductor and removes orbital effects with DB². A reduced substrate could be such a conductor, but a 3D correction over an assumed 0.5 mm is only about 0.3 S (textbook high-field form, recalled), at least 30 times short of 11 S. Taking the fit model's own conductance (D-06, about 0.1 S) instead of Fig. 3 still leaves the change thousands of times e²/h.

**Literature.** In [59], a paper this one cites, an HLN fit was rejected because a fitted length was nearly two orders of magnitude off the transport value [C-007]. [28] reads the same kind of magnetoresistance in this system as orbital [C-001].

**Alternatives.** Classical multichannel orbital magnetoresistance from high-mobility carriers (μB of order 1 at a few tesla for μ ≈ 3000 cm²/Vs) gives a low-field rise and near-linear high-field behaviour of this size. Nothing excludes it; the added DB² term cannot represent a non-saturating or saturating multiband background.

**Standard practice.** A WAL claim needs a correction of order e²/h, its temperature and field-angle dependence, and subtraction of the classical background (P-2, P-5).

**Strongest reading.** A positive magnetoresistance with a steep low-field part is observed. A quantum-interference origin is not shown, and interference in channels within the film's thickness cannot account for more than about one part in 10^4 of it (a few percent even if the whole substrate took part).

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 5a; paper: p. 8 (α ∼ 10^6); C-007
- **Would settle it:** Show that a low-field correction of order e²/h survives after the classical background is measured or modelled, for example from parallel-field MR.
- **Summary:** The signal is about a million times the quantum-correction scale.

### C-06: HLN fit and prefactor

**Claim (verbatim).** "We estimated α (∼ 106 ) to be a large magnitude commonly observed in multi-channel 3D conductors due to the contributions of numerous parallel conduction channels." (p. 8, Eq. 2)

**Internal evidence.** A 22 nm film has about 55 unit cells, so even one independent 2D channel per unit cell gives α of order 50, not 10^6. Counting coherent sheets through an assumed 0.5 mm substrate (0.5 mm / 30 nm ≈ 2×10^4) also falls short. No α, D or fit uncertainty is tabulated, so the fits cannot be reproduced. With the stated sign convention (leading minus sign and α = -1 for WAL), expanding the digamma terms at small B gives a positive magnetoconductance, the opposite of the data.

**Literature.** No source is given for α ∼ 10^6 being common. The fits in [30] use σ in units of e²/πh with no such factor [C-002].

**Alternatives.** A free prefactor of this size turns Eq. 2 into an empirical curve with four parameters (α, Bφ, Bso, D), which fits any smooth low-field shape.

**Standard practice.** Physical α of order unity per channel, stated covariances and a fit-range test (P-5).

**Strongest reading.** Eq. 2 with a free prefactor and quadratic term reproduces the curves. The explanation of α is not possible.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 8; paper: Fig. 5a
- **Would settle it:** Publish fit parameters and repeat with α bounded near unity.
- **Summary:** Channel counting cannot produce α of a million.

### C-07: phase-coherence length law

**Claim (verbatim).** "the phase coherence length (lϕ ) exhibits a powerlaw temperature dependence, lϕ ∝ T −p , with an extracted exponent of p = 1/2" (p. 8, Fig. 5e)

**Internal evidence.** From Fig. 5b, lφ = (ħ/4eBφ)^1/2. For 22.3 nm, Bφ ≈ 0.16 T at 10 K and 3.8 T at 50 K give lφ ≈ 32 and 6.6 nm, p = ln(32/6.6)/ln 5 ≈ 1.0. The other films give p ≈ 0.8 (±0.1 reading). Fig. 5e shows 50 K points below T^-0.5 behaviour, and the drawn curves fall faster than T^-0.5.

**Literature.** T^-1/2 is the 2D electron-electron expectation [recalled, not used for the verdict].

**Alternatives.** The lengths come from a fit that is not shown to describe weak antilocalization (C-05).

**Standard practice.** State the fit range and exponent uncertainty (P-16).

**Strongest reading.** lφ extracted by this fit falls with temperature above 10 K; the exponent is near 1, not 1/2.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-05
- **Basis:** paper: Fig. 5b; paper: Fig. 5e
- **Would settle it:** A free-exponent fit with uncertainty.
- **Summary:** The plotted lengths give p of 0.8 to 1.0.

### C-08: spin-orbit field behaviour

**Check.** Flat for 22.3 and 41.2 nm (the latter with a smaller bump), but the 'anomalous rise' is from about 1.2 to 10 T for 11.4 nm and to 5 T for 32.5 nm, unexplained. Such thickness-dependent excursions suggest parameter trade-off in the fit.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-05
- **Basis:** paper: Fig. 5c
- **Would settle it:** Fit correlations and error bars.
- **Summary:** Holds for some films; the others change several-fold.

### C-09: Rashba coefficient

**Claim (verbatim).** "Analysis of the WAL data using the Hikami-Larkin-Nagaoka model yields a giant interfacial Rashba spin-orbit coupling parameter of αR ≈ 1.2×10−12 eV·m" (Abstract; p. 8)

**Internal evidence.** The effective mass is not given. With lso ≈ 11.4 nm (2 K): m = m0 gives ħ²/(2m lso) = 3.3×10^-12 eV m; m = 2.8 m0 gives 1.2×10^-12, so the latter appears to be assumed. The lso used is not stated; the plotted 4-12 nm span gives a factor of 3. No uncertainty is given. The length comes from the fit rejected in C-05.

**Literature.** [30] used m = 2.8 m0, taken from SrNbO3, and obtained 8.8×10^-13 to 1.7×10^-12 eV m (preprint; up to 9.9×10^-13 in the published abstract) [C-002].

**Alternatives.** Spin relaxation by Elliott-Yafet rather than Rashba/D'yakonov-Perel would make the formula inapplicable; no test against momentum scattering time is made, as [59] does [C-007].

**Standard practice.** State m, lso, temperature, uncertainty; verify the relaxation mechanism (P-6).

**Strongest reading.** No value of αR is established. The number follows from an unvalidated lso and an unstated mass.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** C-05
- **Basis:** paper: Fig. 5; C-002; C-007
- **Would settle it:** A valid measurement of spin splitting or spin relaxation, with the mass stated.
- **Summary:** Built on a fit that cannot be describing quantum interference, with mass unstated.

### C-10: ranking of the Rashba value

**Claim (verbatim).** "establishing that STA thin films host one of the largest αR values observed among oxide interfaces to date." (p. 8; Fig. 5d; Abstract)

**Internal evidence.** In the paper's own Fig. 5d, CaZrO3/STO is about 1.2×10^-2 eV nm, EuO/KTO about 9×10^-3, Al/KTO about 7×10^-3 and LaAlO3/STO about 2×10^-3, against 1.2×10^-3 for this work. Of the seven oxide systems plotted, four have larger values and two smaller (SrNbO3, SrIrO3).

**Literature.** The CaZrO3/SrTiO3 paper reports 12-15×10^-12 eV m, ten times this value [C-004].

**Alternatives.** The values in the figure come from different methods; that would not place this value among the largest.

**Standard practice.** A comparison table with methods and masses (P-7).

**Strongest reading.** If the number were right it would be typical of oxide systems, comparable to SrTaO3 films and near LaAlO3/SrTiO3.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 5d; C-004
- **Would settle it:** Restate the ranking from the figure's own data.
- **Summary:** The paper's own benchmark plot shows values up to ten times larger.

### C-11: giant Rashba splitting observed

**Claim (verbatim).** "we report the observation of giant Rashba spin splitting" (Abstract; title)

**Internal evidence.** No splitting is measured: no spectroscopy, no beating of quantum oscillations, no magnetotransport anisotropy. Even taking αR = 1.2×10^-12 eV m and the fitted 2D density 3×10^13 cm^-2: kF = (2πn)^1/2 = 1.4×10^9 m^-1 and Δ = 2αR kF ≈ 3 meV.

**Literature.** [30] obtains 26-120 meV only by using the much larger density of the whole film [C-002].

**Alternatives.** As C-05.

**Standard practice.** A claim to have observed splitting needs a direct probe (P-6).

**Strongest reading.** No splitting is observed; a model-dependent estimate would be a few meV for the carriers this paper assigns to the interface.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** C-09
- **Basis:** paper: Abstract; paper: Fig. 6d
- **Would settle it:** ARPES, quantum oscillation beating, or a validated spin-relaxation measurement.
- **Summary:** Nothing measures a splitting.

### C-12: coupling is interfacial

**Claim (verbatim).** "Rashba spin-orbit coupling parameter (αR ) at the STA/STO interface via comprehensive magnetotransport measurements" (p. 2; Abstract)

**Internal evidence.** The fit is applied to the total conductivity of the stack, which the paper says has three channels. No gate, thickness-subtraction or insulating-substrate control isolates the interface.

**Literature.** SrTaO3 films on LSAT, grown to exclude interface conduction, gave the same range of αR [C-002].

**Alternatives.** Spin-orbit scattering in the STA film, in the reduced substrate or at the surface are not excluded.

**Standard practice.** Compare against films on an insulating substrate (P-1).

**Strongest reading.** Inversion symmetry is broken at the interface; nothing measured is localised there.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Sec. III B; C-002
- **Would settle it:** The same analysis on STA grown on an insulating substrate, and gating.
- **Summary:** Films without this interface gave similar values.

### C-13: comparison with SrNbO3

**Check.** [59] reports values of order 1×10^-12 eV m for SrNbO3 [C-007]. [30] is about SrTaO3, not SrNbO3, and gives the closer precedent for this material, which the sentence does not mention [C-002].

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-002; C-007
- **Would settle it:** Cite [30] for SrTaO3.
- **Summary:** One of the two references is about SrTaO3.

## Group C summary

- Verdicts: 2 Supported, 2 Partially Supported, 4 Unsupported, 4 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-09, C-11
- Registry changes made in this phase: none
