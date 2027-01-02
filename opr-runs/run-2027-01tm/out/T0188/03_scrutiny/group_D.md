# Scrutiny, group D: Transport

### D-01: Resistivity kink

**Check.** Fig. 3a inset shows a slope change near 11-12 K in both directions.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a
- **Summary:** The kink is visible in the inset.

### D-02: Fermi liquid

**Claim (verbatim).** "implying the recovery of the Fermi-liquid behavior in high fields" (p.10, Fig. 3b)

**Internal evidence.** At 12 T, rho rises from 0.516 to 0.550 mOhm cm up to 31 K, roughly linear in T^2.

**Literature.** None.

**Alternatives.** Electron-phonon or disorder terms on a large residual resistivity can look similar.

**Standard practice.** P-4: no exponent fit is shown.

**Strongest reading.** rho_ab at 12 T is close to quadratic in T up to about 30 K.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b
- **Would settle it:** A free-exponent fit with uncertainties.
- **Summary:** A near-linear rho vs T^2 segment with a few-percent change does not identify a Fermi liquid.

### D-03: Negative low-field MR

**Check.** The inset shows negative MR at 15 K and below within about 2 T, of order 1%.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3c
- **Summary:** Inset shows it.

### D-04: Linear MR

**Claim (verbatim).** "exhibits linear H dependence in all applied field directions and amplitude (up to 35 T)" (p.11, Fig. 3d)

**Internal evidence.** Fig. 3d is straight above roughly 8-10 T and rounded near zero; 105% at c and 27% at ab at 35 T as stated.

**Literature.** None.

**Alternatives.** Not applicable.

**Standard practice.** P-6.

**Strongest reading.** MR is close to linear at high field for all angles.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3c,d
- **Would settle it:** State the fit range.
- **Summary:** Linear at high field only; curved below several tesla.

### D-05: Hall coefficient

**Claim (verbatim).** "positive slope RH ~ 0.00263 cm3/C, which gives the carrier concentration" (p.11, Fig. 3e)

**Internal evidence.** rho_xy(14 T) = 0.044 mOhm cm = 4.4e-7 Ohm m; RH = rho_xy/B = 3.1e-8 m3/C = 0.031 cm3/C. At 2 T, 0.0052 mOhm cm gives 0.026 cm3/C. n = 1/(RH e) = 2.0-2.4e20 cm-3, not 2.4e21.

**Literature.** Lee et al. find 1.31e20 electrons cm-3 in zero-field crystals [C-007], the same order.

**Alternatives.** A unit or exponent slip; the sign is unaffected.

**Standard practice.** P-12.

**Strongest reading.** The Hall response is positive and nearly linear.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3e
- **Would settle it:** Correct the value; state antisymmetrization.
- **Summary:** The plotted slope gives RH about 0.026-0.031 cm3/C and n about 2-2.4e20 cm-3, ten times smaller than stated.

### D-06: Hall sign

**Claim (verbatim).** "the sign change of the slope from negative for the zero-field-grown case to positive for the field-grown case clearly indicates the modification of the electronic properties" (p.12, Fig. 3f)

**Internal evidence.** Fig. 3f shows positive slope for field-grown and negative for zero-field crystals.

**Literature.** Lee et al. report electron carriers [C-007].

**Alternatives.** The difference may come from composition rather than from the field itself; the claim as worded states only a modification.

**Standard practice.** P-3.

**Strongest reading.** The field-grown crystal is hole-type and the zero-field one electron-type.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3f; C-007
- **Summary:** Opposite Hall signs are plotted; literature zero-field crystals are electron-type.

### D-07: MR mechanism

**Claim (verbatim).** "linear MRab results from the unique electronic structure such as the existence of hot spots" (p.13)

**Internal evidence.** Only the monotonic angle dependence is offered.

**Literature.** Lei et al. ascribe linear MR in exfoliated zero-field MnBi2Te4 to surface states [C-010].

**Alternatives.** Disorder-induced, surface or quantum-limit linear MR; the paper itself names disorder on p.17.

**Standard practice.** P-5.

**Strongest reading.** The linear MR is anisotropic.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d
- **Would settle it:** Thickness and disorder dependence.
- **Summary:** Angle dependence does not select a Fermi-surface mechanism.

### D-08: Orbital MR

**Claim (verbatim).** "magnetoresistance arises predominantly from orbital contributions enhanced by strong spin–orbit coupling, rather than spin scattering" (Conclusions)

**Internal evidence.** Large positive MR dominating about 1% negative MR supports a mostly non-spin-scattering origin; nothing tests spin-orbit enhancement.

**Literature.** None.

**Alternatives.** Disorder or surface conduction.

**Standard practice.** P-5.

**Strongest reading.** Spin scattering is a small part of the high-field MR.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c,d
- **Would settle it:** A transport model with and without spin-orbit terms.
- **Summary:** No analysis shows a role of spin-orbit coupling.

## Group D summary

- Verdicts: 3 Supported, 1 Partially Supported, 3 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-05, D-06
- Registry changes made in this phase: none
