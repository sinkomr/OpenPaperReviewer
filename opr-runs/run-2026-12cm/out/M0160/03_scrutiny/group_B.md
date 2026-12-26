# Phase 3: Group B: THz response and its assignment

### B-01: Drude to Lorentz evolution

**Claim (verbatim).** "Following photoexcitation, the complex photoconductivity evolves from a predominantly Drude response to one featuring a Lorentz oscillator near 0.55 THz" (Abstract; Fig. 2)

**Internal evidence.** Fig. 2c: at 10 ps the real part is near zero and the imaginary part falls roughly as 1/frequency; by 200-500 ps a peak at 0.55 ± 0.03 THz appears with a dispersive step in the imaginary part. The dashed fits follow both parts.

**Literature.** The line shape is the expected one for a bound-state transition [C-004].

**Alternatives.** An instrumental resonance would appear at all delays; it does not.

**Standard practice.** Both quadratures are shown and fitted together.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2c
- **Summary:** The spectra show this directly, with a peak at 0.55 THz and matching dispersive feature.

### B-02: Assignment to 1s-2p

**Claim (verbatim).** "a Lorentz oscillator near 0.55 THz, assigned to the 1s-2p intra-excitonic transition" (Abstract; p. 6)

**Internal evidence.** The resonance rises as free carriers fall (Fig. 2d) and fades on warming (Fig. 4c). Its energy is 4.136 meV/THz x 0.55 THz = 2.27 meV.

**Literature.** The paper itself gives the 1s-2p gap as about 3 meV (p. 3-4), which is 0.73 THz. Ref. 25 places 1s at 3.031 eV and dipole-allowed 2p at 3.034 eV [C-001]; values are quoted to 1 meV, so this gap is known no better than about ±1 meV. The assignment of the absorption lines has itself been debated [C-002].

**Alternatives.** Shallow donor or acceptor states filled by photocarriers give a Lorentzian with the same growth, thermal quenching and high-density screening. The linear rise of the maximum density to 12.5e16 (Fig. 3b) argues against this only if the impurity density is below about 1e17 cm^-3, which is not reported.

**Standard practice.** Line position is normally compared with exciton spectroscopy with an uncertainty, and dopant content of the crystal is stated (P-8).

**Strongest reading.** A photoinduced internal transition of a weakly bound state near 2.3 meV, most plausibly the exciton.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 3-4, p. 6; C-001
- **Would settle it:** Static and second-crystal THz spectra, plus magnetic-field splitting or polarisation dependence of the line.
- **Summary:** The line is consistent with an internal bound-state transition, but lies about 25% below the quoted 1s-2p gap and impurity-bound carriers are not excluded.

### B-03: Agreement with absorption spectra

**Claim (verbatim).** "the center of the peak in Δσ1 is consistent with the transition energy between 1s and 2p excitonic levels in rutile TiO2 determined from absorption spectra measurement" (p. 6)

**Internal evidence.** 0.55 THz = 2.27 meV against about 3 meV = 0.73 THz (p. 3-4). The half-width of the measured line (about 0.7 meV) is comparable to the difference, but the peak position is determined much better than the width.

**Literature.** A 4 meV 1s and 1 meV 2p binding (gap 3 meV) is what the opened sources associate with experiment [C-003]; [C-001] gives the same 3 meV from line positions. Refs. 20 and 21 themselves were not reached [C-008, C-010].

**Alternatives.** Anisotropic effective mass and dielectric tensor can split 2p and lower the gap; the paper does not discuss this.

**Standard practice.** A quantitative comparison with uncertainties (P-8).

**Strongest reading.** Same order of magnitude as the absorption-derived gap.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 3-4; C-001; C-002; C-003
- **Would settle it:** A stated literature 1s and 2p energy with uncertainty, and an explanation of the 0.7 meV difference.
- **Summary:** The paper's own quoted gap of about 3 meV corresponds to 0.73 THz, not 0.55 THz; agreement holds only to about 25%.

### B-04: Rydberg energy 3.1 meV

**Claim (verbatim).** "yielding in an exciton Rydberg energy of 3.1 meV" (Abstract; p. 6)

**Internal evidence.** Ry = (4/3) x 2.27 meV = 3.03 meV for 0.55 THz (3.09 meV for 0.56 THz). The fitted resonance frequency is in Table S1, not supplied.

**Literature.** Earlier work quotes about 4 meV [C-002], which would put 1s-2p at 0.73 THz. 'In line with' covers a 25% difference.

**Alternatives.** Non-hydrogenic 1s (central-cell or polaronic correction) and anisotropy would change the factor 3/4.

**Standard practice.** An uncertainty and the model assumption should be stated (P-2).

**Strongest reading.** Ry of about 3 meV under an isotropic hydrogen model, conditional on the assignment.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-02
- **Basis:** paper: Eq. 1; C-002
- **Would settle it:** An independent measure of the 1s binding energy, such as a 1s-continuum onset in the same crystal.
- **Summary:** 3.0-3.1 meV follows only if the line is 1s-2p and hydrogenic; no uncertainty is given and literature quotes about 4 meV.

### B-05: Resonance lost on warming

**Check.** Fig. 4c (main text) shows the peak decreasing monotonically and becoming indistinct by about 26 K, which supports the statement although Fig. S2 was not supplied.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c
- **Summary:** Fig. 4c shows the resonance fading to the noise by about 20-26 K; data above 30 K are in the missing supplement.

### B-06: Spectral weight tracks conversion

**Claim (verbatim).** "This spectral-weight transfer tracks the conversion of free carriers into excitons." (Abstract)

**Internal evidence.** Fig. 2d: rho_eh falls from 5.0 to 1.7 by 500 ps while rho_X rises to 2.7; the sum, 4.4, does not exceed the initial value, as particle conservation with some trapping requires. This bounds the assumed oscillator strength 0.416 from below only: halving it would double rho_X and give a sum above 5 (7.1), whereas a larger value is not excluded.

**Literature.** The two-component analysis is established [C-004].

**Alternatives.** Capture into shallow impurity states would give the same transfer.

**Standard practice.** The conservation check is implicit; it could be stated (P-9).

**Strongest reading.** Free carriers convert into a bound species on 100-500 ps.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-02
- **Basis:** paper: Fig. 2d
- **Would settle it:** Resolve B-02.
- **Summary:** Drude weight falls as the resonance grows; calling the product excitons depends on the unsettled assignment.

### B-07: 4.83 eV pumping and Mott behaviour

**Check.** Nothing in the main text shows the 4.83 eV data. Si data show that a 1s-2p resonance can persist above the Mott density [C-006], so disappearance alone would need the densities to interpret.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S3 (not supplied)
- **Would settle it:** Fig. S3 with densities and the Mott estimate.
- **Summary:** The evidence is Fig. S3, which was not supplied, and the Mott criterion is not stated.

### B-08: Probe effect small

**Check.** The stated peak field is 4 kV/cm (p. 4), worded as that of the transmitted field E(t'). THz pulses can field-ionise weakly bound excitons (shown theoretically for 2D materials [C-009]). Estimate (isotropic hydrogen, E_b 3.1 meV, permittivity 111 [C-003], index 10.5): Bohr radius 1.44 eV nm/(2 x 111 x 3.1 meV) = 2.1 nm; barrier-suppression field E_b/(8 e a) = 1.9 kV/cm. The field inside the excited layer is about 4 x (1+10.5)/(2 x 10.5) = 2.2 kV/cm if 4 kV/cm is the field after the crystal, or 4 x 2/(1+10.5) = 0.7 kV/cm if it is the incident field. With a permittivity of 50, which band reduced masses of 0.6-0.7 [C-001, C-003] and E_b 3.1 meV would imply in a hydrogen model, the threshold is 0.8 kV/cm. The field is therefore between about 0.4 and 2.6 times the threshold, and the control matters. That the resonance is seen at all argues against complete ionisation. The paper states a 'slight reduction' exists.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 4, p. 6; C-009
- **Would settle it:** A probe-field series down to tens of V/cm showing rho_X and rho_eh unchanged.
- **Summary:** The control against ionisation by a 4 kV/cm probe is in the missing Fig. S4, and it bears on the free-carrier fraction.

### B-09: Pump excess energy

**Claim (verbatim).** "the pump photon energy exceeds 𝐸g by approximately 100 meV" (p. 5)

**Internal evidence.** The paper gives no E_g value.

**Literature.** The exciton line is at 3.031 eV and the indirect gap at 3.049 eV [C-001]; 3.10 minus these is 69 and 51 meV.

**Alternatives.** Phonon-assisted absorption does not change the arithmetic.

**Standard practice.** State E_g.

**Strongest reading.** Excess of some tens of meV.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Basis:** C-001
- **Would settle it:** State the gap value used.
- **Summary:** 3.10 eV exceeds the 3.03-3.05 eV edge of rutile by about 50-70 meV.

### B-10: Low scattering at 10 ps

**Check.** Reading Fig. 2c at 10 ps, the implied N/mu (sigma2 omega m0/e^2) is 5.1, 5.4, 6.0, 6.1 x 1e16 cm^-3 at 0.35, 0.6, 1.0, 1.45 THz, matching Fig. 2d; the 20% drift with frequency is a small departure from a pure collisionless Drude term.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c
- **Summary:** Imaginary part scales roughly as 1/frequency and the real part is near zero.

### B-11: Scattering rate versus temperature

**Check.** No main-text figure shows the temperature dependence of the scattering rate.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S5 (not supplied)
- **Would settle it:** Fig. S5 and the numerical detection limit.
- **Summary:** Evidence is only in Fig. S5, and no detection limit is given.

### B-12: Early hot-carrier scattering

**Check.** Fig. 2a,b show early-time changes consistent with a falling scattering rate, but the fitted rates are in the missing figure.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S1 (not supplied)
- **Would settle it:** Fig. S1.
- **Summary:** The fitted scattering rates are only in Fig. S1.

## Group B summary

- Verdicts: 3 Supported, 5 Partially Supported, 0 Unsupported, 0 Contradicted, 4 Cannot Evaluate
- Claims that other groups depend on: B-01, B-02, B-04
- Registry changes made in this phase: none
