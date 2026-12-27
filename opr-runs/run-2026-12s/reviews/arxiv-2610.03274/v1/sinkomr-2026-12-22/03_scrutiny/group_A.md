# Scrutiny: group A

### A-01: Spike at time zero is electronic

**Check.** In Fig. 2b the spike coincides with |E|^2 and is the usual instantaneous Kerr response. It is somewhat broader than |E|^2, which does not change the attribution.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Spike follows the pump intensity, as an instantaneous response should.

### A-02: Two components near 1.15 and 1.36 THz

**Claim (verbatim).** "shows two pronounced frequency components, i.e., peak A at ∼1.15 THz and peak B at ∼1.36 THz." (Sec. III, Fig. 2c)

**Internal evidence.** Read from Fig. 2c at 900 dpi: A 1.14 ± 0.02 THz, B 1.37 ± 0.02 THz. A stands about ten times above the noise, B about three times (in the plotted power). No uncertainty or repeat count is given.

**Literature.** Frenzel et al. report peaks at 1.14 and 1.39 THz in MAPbBr3 at 80 K [C-002].

**Alternatives.** A processing artefact is unlikely for A; for B the independent observation [C-002] answers it.

**Standard practice.** Uncertainties and number of scans are missing (P-3, P-15); neither is needed for the frequencies to stand.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Both lines are visible in Fig. 2c and match an independent earlier TKE study.

### A-03: Peak A is the octahedral twist Ag mode

**Check.** Leguy et al. assign a 39 cm^-1 (1.17 THz) Raman line of MAPbBr3 to an octahedral twist [C-001]; Frenzel et al. assign the 1.15 THz mode to the twist with Ag symmetry, drawing on theory for MAPbI3 [C-002].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Cited and opened sources assign the 1.15 THz mode to an octahedral twist.

### A-04: Peak B said to be undiscussed

**Claim (verbatim).** "Peak B so far has not been discussed although it has been observed in previous TKE measurements16 and also in a static low-temperature Raman scattering experiment17." (Sec. III)

**Internal evidence.** Asserted. Sec. I calls the same feature "previously unreported", while Sec. III says it was observed twice (P-12).

**Literature.** The paper's own ref. [14] (Leguy et al.) tabulates MAPbBr3 orthorhombic Raman lines at 39 and 47 cm^-1 (1.17 and 1.41 THz), both assigned to octahedral twists (TO) [C-001]. Yaffe et al. describe two strong modes below 50 cm^-1 at 80 K [C-003]. Frenzel et al. fit the 1.39 THz peak and give its lifetime [C-002].

**Alternatives.** The 1.41 THz line could be a different mode from the 1.36 THz TKE feature; a 0.05 THz offset at 100 K against 80 K does not suggest so, and the paper does not argue it.

**Standard practice.** A multiphonon assignment starts by excluding known one-phonon lines (P-17). Not done.

**Strongest reading.** Peak B has not previously been analysed as a two-phonon response.

**Weight.** The sentence already says peak B was observed before, so correcting the novelty wording changes no conclusion by itself. What the missed mode does to the two-phonon reading is counted under C-07.



- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001; C-002; C-003; paper: Sec. I, p. 1; Sec. III, p. 2
- **Would settle it:** Compare peak B with the published Raman mode table at the same temperature and crystal orientation.
- **Summary:** A paper the authors cite already lists and assigns a Raman mode at this frequency.

### A-05: Quadratic field scaling

**Claim (verbatim).** "The nonlinear origin of both modes is substantiated by the quadratic scaling with THz electric field strength" (Sec. III, Fig. 2d)

**Internal evidence.** Recomputed from end points read off Fig. 2d: slope A = ln(1.22e-2/1.9e-3)/ln(1/0.365) = 1.84; slope B = ln(5.4e-3/7.6e-4)/ln(1/0.365) = 1.96. Both are consistent with 2 within reading error. The field spans only a factor 2.7.

**Literature.** Frenzel et al. also report quadratic scaling of the 1.15 THz mode [C-002].

**Alternatives.** Quadratic scaling cannot separate TPA, IRS and IRRS, as the paper itself says in Sec. IV.

**Standard practice.** Error bars and method are absent (P-7, P-16). In Fig. 2c the B line is only about three times the noise in power; at the lowest field its amplitude is one seventh as large, so it would not be seen in a spectrum of that quality. The points may come from longer averaging or fixed-frequency fits; the paper does not say.

**Strongest reading.** Peak A scales as E^2; peak B is consistent with E^2.



- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d; Fig. 2c
- **Would settle it:** State how Fig. 2d amplitudes were extracted, with error bars and the noise floor.
- **Summary:** Scaling is near quadratic, but the extraction of the weak peak B points is not described.

### A-06: Differentiation removes the electronic part

**Claim (verbatim).** "To eliminate the contribution from the electronic hyperpolarizability, the differentiated time domain signal is used." (Fig. 2 caption)

**Internal evidence.** Asserted. Differentiation multiplies the spectrum by 2*pi*i*f. It suppresses the slow background and favours high frequencies, but the electronic spike, which follows |E|^2, has a large derivative that is still there.

**Literature.** No reference is given.

**Alternatives.** Removing the first picoseconds, or fitting and subtracting the |E|^2 response, would remove the electronic term.

**Standard practice.** Show the spectrum with and without the step (P-7).

**Strongest reading.** Differentiation suppresses the slowly varying background so the oscillations are easier to see. It also changes the relative heights of A and B (by about 1.36/1.15 = 1.18 in amplitude).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2 caption; Fig. 2b
- **Would settle it:** Show spectra of the undifferentiated and time-gated signals.
- **Summary:** A time derivative reweights frequencies; it does not remove an instantaneous electronic term.

### A-07: THz pump spectrum

**Check.** In Fig. 2c the pump spectral amplitude peaks near 0.42 THz. Read as half-power width it is about 0.6 THz, centred near 0.5 THz. The plotted eps2 shows several IR resonances inside or near this band.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Consistent with the plotted spectrum if the width is read at half power.

## Group A summary

- Verdicts: 4 Supported, 1 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02
- Registry changes made in this phase: none
