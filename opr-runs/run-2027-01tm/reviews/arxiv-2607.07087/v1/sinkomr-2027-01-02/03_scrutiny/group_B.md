# Group B

### B-01: anharmonic description of ω6 and ω7

**Claim (verbatim).** "The temperature dependence of the frequency and decay rate of the two high-frequency optical modes was described by the conventional anharmonic phonon-phonon scattering model." (Abstract)

**Internal evidence.** Fig. 3(a-d) shows curves that follow the data. Eq. (1) uses cos(2πω_i t), so ω is an ordinary frequency ν, and the phonon energy is hν. Eqs. (2)-(5) write ħω0. The printed ω7 parameters reproduce Fig. 3(c,d) only if ħν = hν/2π is used: at 300 K the three-phonon term then gives −0.106 THz and 0.032 ps⁻¹ (plotted dotted curve: about −0.110 and 0.033), and the total gives −0.138 THz and 0.207 ps⁻¹ (data: −0.142 and 0.21). With hν the same parameters give −0.014 THz and 0.0085 ps⁻¹. My least-squares fits to points digitized from Fig. 3 return the printed parameters to within about 2% with ħ (−0.00456, −0.0000319, 0.00136, 0.000177) and not with h. The published fits therefore use phonon energies too small by 2π.

**Literature.** None needed: the exponent of a Bose factor is the mode energy over k_B T, and E = hν = ħ(2πν). Refs. [20, 22] were not read.

**Alternatives.** Refit with hν: ω6 is still described by a three-phonon form (rms 0.0030 THz and 0.0064 ps⁻¹, against 0.0027 and 0.0046 with ħ). ω7 decay rate needs the four-phonon term (rms 0.0049 ps⁻¹); its frequency is fitted less well (0.0034 THz against 0.0012).

**Standard practice.** Correct Bose factor (P-11), residuals and alternative channels (P-7, P-12).

**Strongest reading.** Anharmonic forms with the correct energy can describe both modes approximately, ω7 with a large four-phonon term. The fits, curves and coefficients as published are not that model.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. (1), Eqs. (2)-(5), Fig. 3(c,d), p. 4 parameters
- **Would settle it:** Refit all modes with exp(hν/n k_B T) and report parameters and residuals.
- **Summary:** Published fits use ħν for hν; anharmonic description survives only after refitting.

### B-02: ω6 dominated by three-phonon

**Claim (verbatim).** "The well-fitting results obtained from Eqs. (2) and (3) indicate that the scattering of the ω6 mode is dominated by the three-phonon process." (p. 3)

**Internal evidence.** Fig. 3(a,b): both are near linear and one three-phonon term follows them. The plotted fit uses ħν (see B-01).

**Literature.** Jiang et al. [C-006] show acoustic branches reaching only about 80 cm⁻¹, while half of ω6 is about 82 cm⁻¹, so the symmetric two-acoustic-phonon channel assumed by the Klemens form is at best marginal.

**Alternatives.** Decay into unequal or optical daughters also gives a near-linear law; a fit cannot distinguish them.

**Standard practice.** Kinematic check against the dispersion (P-12).

**Strongest reading.** The ω6 data are consistent with a leading three-phonon-type temperature law, which a refit with hν keeps.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(a,b); C-006
- **Would settle it:** Refit with hν and compute the three-phonon joint density of states.
- **Summary:** Consistent with a three-phonon law; dominance and channel are not demonstrated by the fit.

### B-03: ω7 beyond three-phonon

**Check.** The decay rate rises convexly from 0.062 to 0.275 ps⁻¹. With hν a three-phonon fit leaves rms 0.0095 ps⁻¹ against 0.0049 with the four-phonon term, so the statement holds for Γ; for the frequency alone the two fits are equivalent.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Decay-rate curvature needs more than a three-phonon term, also with the correct energy.

### B-04: ω7 fit parameters

**Claim (verbatim).** "global fit parameters (in THz) of ω3ph = −0.00457 ± 0.000403, ω4ph = −0.0000320 ± 0.00000894, Γ3ph = 0.00138 ± 0.000401 and Γ4ph = 0.000176 ± 0.00000896" (p. 4)

**Internal evidence.** See B-01: these values reproduce Fig. 3(c,d) only with ħν in the Bose factor. With hν, my fit to the same points gives ω3ph ≈ −0.046, ω4ph ≈ +0.0003, Γ3ph ≈ 0.011 and Γ4ph ≈ 0.0069 THz (or ps⁻¹ as plotted). So the values are off by about an order of magnitude or more, and one changes sign. The units are also mixed: the parameters are said to be in THz and are added to a rate plotted in ps⁻¹.

**Literature.** None needed.

**Alternatives.** Eqs. (4), (5) written with ħω0 would be correct for an angular frequency ω0, but the numbers reproduce Fig. 3 only when ħ multiplies the ordinary frequency of Eq. (1). A typesetting slip would not explain it, because the numbers themselves depend on the constant used.

**Standard practice.** Parameters must be reproducible from the stated equations (P-9, P-11).

**Strongest reading.** The numbers are the output of a fit with phonon energy divided by 2π.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. (1), Eqs. (4), (5), Fig. 3(c,d)
- **Would settle it:** Refit with hν.
- **Summary:** The printed coefficients belong to a Bose factor with ħν, not the mode energy hν.

### B-05: four-phonon share

**Claim (verbatim).** "a contribution of the four-phonon process plays a minor role of ∼10%" (p. 4)

**Internal evidence.** Fig. 3(d): the curve labelled "Three-phonon process" rises from 0.064 to 0.097 ps⁻¹ while the total rises to 0.27 ps⁻¹. At 300 K the four-phonon term is about 0.175 of 0.21 ps⁻¹ of the temperature-dependent rise, about 84% (frequency: about 23%). Even with the printed parameters and hν the decay-rate share would be 52%. The quoted ~10% matches the T → 0 share, Γ4ph/(Γ3ph+Γ4ph) = 11%. By 300 K the four-phonon Bose polynomial has grown about 1000-fold (ħν), against 25-fold for the three-phonon one, and with the printed values the four-phonon part exceeds half of the anharmonic linewidth above about 60 K.

**Literature.** None needed.

**Alternatives.** The authors could mean the zero-temperature share; the text states no temperature, and the measured range is dominated by the other regime.

**Standard practice.** Shares should be quoted as evaluated terms at a stated temperature (P-9).

**Strongest reading.** The four-phonon term is the larger part of the ω7 linewidth increase at 300 K.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3(d), p. 4 parameters, Eq. (5)
- **Would settle it:** State each term evaluated at 300 K after refitting.
- **Summary:** Fig. 3(d) shows four-phonon supplies most of the linewidth rise, not about 10%.

### B-06: kinematic argument

**Claim (verbatim).** "it would be difficult to distribute its energy only through a three-phonon process to satisfy energy and momentum conservations" (p. 4)

**Internal evidence.** Asserted, citing [14].

**Literature.** Jiang et al. [C-006] (arXiv version) present a dispersion calculation and Raman assignment and no decay analysis. Their figure shows acoustic branches up to about 80 cm⁻¹, below half of ω7 (about 105 cm⁻¹), but many optical branches at lower energy that allow acoustic-plus-optical and optical-plus-optical three-phonon decays.

**Alternatives.** Three-phonon decay into unequal daughters.

**Standard practice.** A joint-density-of-states calculation (P-12).

**Strongest reading.** The symmetric two-acoustic-phonon channel is unavailable for ω7, which also undercuts the use of the Klemens half-energy form.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-006; paper: p. 4
- **Would settle it:** A three-phonon joint density of states with all branches.
- **Summary:** Only the symmetric acoustic channel is excluded; other three-phonon channels remain.

## Group B summary

- Verdicts: 1 Supported, 2 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-04
- Registry changes made in this phase: none
