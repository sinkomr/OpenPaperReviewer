# Phase 3: group B

### B-01: Power-law suppression, not Mattis-Bardeen

**Claim (verbatim).** "the microwave response reveals a pronounced low-temperature power-law suppression of the superfluid stiffness, inconsistent with Mattis-Bardeen theory." (Abstract)

**Internal evidence.** Fig. 2b shows δf/f following a power law over more than three decades in signal between about 0.1 and 2 K, where an activated term with Δ ≈ 13.6 K is far too small (about 1e-5 at 1.2 K against a measured 3e-4). All modes in Figs. S7-S9 also show a slower-than-activated tail.

**Literature.** A power-law δΘ in disordered films is reported for InOx [C-001] and predicted from an inhomogeneous order parameter.

**Alternatives.** TLS dispersion: has the opposite sign above about 0.3 K (Fig. S14), so it cannot create the negative shift; correcting for it enlarges the intrinsic shift at low T (see B-02). Heating or stray quasiparticles: would not give a smooth reproducible T dependence across modes. A proximity layer or low-gap regions would also be non-Mattis-Bardeen and are not excluded, which concerns the mechanism (B-05) and not this claim.

**Standard practice.** Frequency-shift data with TLS accounted for (P-8).

**Strongest reading.** δf/f of the 2.8 nm film is far from single-gap Mattis-Bardeen at low T and is approximately a power law; the exponent is a separate question.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2b, S7-S9, S14
- **Summary:** The departure from Mattis-Bardeen is large and survives a TLS correction; the exponent does not (B-02).

### B-02: Exponent b ≈ 2.8 and T0

**Claim (verbatim).** "with b ≈ 2.8 and T0 ≈ 20.9 K, as evidenced by the extended linear regime in the log–log representation" (p.3, Eq. (3))

**Internal evidence.** b and T0 are fitted to the raw shift, with no fit range or uncertainty. The SM's own Fig. S14 shows a TLS dispersive shift of the opposite sign: about +0.02e-3 at 0.5 K and +0.05e-3 at 1 K against data of -0.03e-3 and -0.21e-3. Subtracting the plotted curve (reproduced with [C-005]) from Eq. (3), the exponent over 0.5-2 K is about 2.4-2.5. With the same expression at the 5.4 or 3.7 GHz mode frequencies it is 2.3 or 2.1; the frequency of the Fig. 2b mode is not stated. Against this, the dip of about -0.01e-3 that the curve predicts at 0.1-0.2 K is absent from the data, so the full correction may overstate the effect and b could lie nearer 2.8. Sister 2.8 nm modes give b = 2.43-2.46.

**Literature.** [C-005] gives the TLS frequency shift used here.

**Alternatives.** If the loss fitted as TLS is instead from collective modes, as the End Matter allows [C-008], the dispersive correction would differ; the paper does not decide.

**Standard practice.** Joint fit of TLS dispersion (with F δ fixed by Qi) and the condensate term, with fit window and errors (P-8, P-4, P-2).

**Strongest reading.** The raw shift is described by an exponent near 2.8 in one mode; the condensate exponent is uncertain between about 2.1 and 2.8. T0 moves with b.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S14; C-005
- **Would settle it:** Refit δf/f with the TLS term included, at two or more drive powers, stating mode frequency and fit range.
- **Summary:** The fit omits a TLS shift that the paper's own figure shows to be appreciable; with it b could be 2.1-2.5, depending on a model the low-temperature data do not clearly follow.

### B-03: TLS dispersive shift said not to matter

**Claim (verbatim).** "Consequently, the TLS dispersive contribution is not resolved in our frequency shift data, consistent with the expectation that kinetic inductance effects overwhelm the dielectric response in the ultrathin-film limit." (SM Sec. VII)

**Internal evidence.** The comparison is made against the full-range shift, dominated by 2-3 K. In the zoomed panel of Fig. S14 (ticks are 0.075e-3 apart, labelled rounded) the TLS curve is about +0.02e-3 at 0.5 K where the data are -0.03e-3, and +0.05e-3 at 1 K against -0.21e-3: 60 % and 25 % of the signal. At 0.1-0.2 K the predicted dip is larger than the measured shift. The authors can rightly say that no TLS dip is visible in the data; that does not make the predicted shift small beside them, and it leaves the model used to judge it untested. The formula printed in the text, (1/2πQ) tanh(ħω/2kBT), is not the dispersive expression and does not reproduce the plotted curve.

**Literature.** The dispersive shift has the digamma-function form of [C-005]; the plotted curve has this form for a frequency of about 6-7 GHz at the quoted QTLS.

**Alternatives.** None: this compares two curves in the paper.

**Standard practice.** Subtract or co-fit the TLS term (P-8).

**Strongest reading.** The TLS shift is negligible above about 2 K, and its low-temperature dip is not seen.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S14; C-005
- **Would settle it:** Plot data minus TLS model and refit.
- **Summary:** Fig. S14 itself shows the predicted TLS shift is not small beside the data below 1 K, where the power law is extracted.

### B-04: Crossover form describes the full range

**Claim (verbatim).** "Hence, the data over the full measured range are well described by the phenomenological crossover form" (p.3, Eq. (4))

**Internal evidence.** Eq. (4) adds the power law to the Mattis-Bardeen term. No figure shows that sum; Figs. 2b and 3 show the two terms separately. In Fig. 2b the M-B curve alone already matches the high-temperature data: at 3.0 K data ≈ -7.1e-3, M-B ≈ -6.8e-3, power law ≈ -4.3e-3, so the sum of the plotted curves (about -11e-3) overshoots by about 60 %.

**Literature.** Khvalyuk et al. fit the sum of the two terms [C-001].

**Alternatives.** The authors may have fitted Eq. (4) with other M-B parameters and plotted the standalone M-B fit; no parameters are given.

**Standard practice.** Show the combined fit and its parameters (P-9, P-4).

**Strongest reading.** The data are described by a power law at low T and by an activated curve at high T, separately.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2b; C-001
- **Would settle it:** Plot Eq. (4) with stated parameters over the full range with residuals.
- **Summary:** The sum in Eq. (4) is never shown, and the plotted components summed would overshoot the data.

### B-05: Collective modes from pairing inhomogeneity

**Claim (verbatim).** "We associate these excitations with collective modes arising from spatial variations in the local pairing amplitude, which can provide an additional channel for depleting the superfluid density." (p.3)

**Internal evidence.** No spectroscopy, local probe or disorder-controlled comparison at fixed thickness is presented. The assignment rests on the form of δf/f.

**Literature.** The mechanism is a theory for pseudogapped InOx [C-001, C-008]; a power law in frequency shift does not identify it.

**Alternatives.** Not excluded: TLS dispersion (B-03); a proximity-coupled or degraded surface layer under the roughly 1.5 nm oxide with a smaller gap; a broad or two-gap distribution from thickness variation; thermally active vortices.

**Standard practice.** A measurement that differs between the alternatives, such as tunnelling gap maps, participation-ratio or oxide variation (P-3, P-5).

**Strongest reading.** The data are compatible with low-energy modes of an inhomogeneous condensate.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p.3; C-001
- **Would settle it:** Vary the surface layer (capped versus oxidised film) and measure the local gap distribution on the same films.
- **Summary:** Compatible with the theory, but no measurement separates it from surface, dielectric or gap-distribution explanations.

### B-06: Exponent larger than in amorphous superconductors

**Check.** InOx data in [C-001] give b ≈ 1.6-1.7; the theory there spans about 1.5-3. Even the TLS-corrected estimate (about 2.1-2.5) is above 1.7.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-001
- **Summary:** Holds against the InOx values of the cited work.

### B-07: Power law in strongly disordered superconductors

**Check.** [C-001] reports it and [C-009] discusses it with reference to that work. [C-007], cited in the same bracket, is a tunnelling study of a pseudogap above Tc in TiN and measures no superfluid stiffness.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** C-007; C-001
- **Would settle it:** Move reference [41] to the pseudogap statement.
- **Summary:** Two of the three references are on topic; one does not concern stiffness.

## Group B summary

- Verdicts: 2 Supported, 2 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-02, B-04
- Registry changes made in this phase: none
