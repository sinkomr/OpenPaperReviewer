# Group E: Quantitative estimates and outlook

Citation ids: C-001, C-002 (ref 8), C-010 (centrifuge with zero acceleration, abstract), C-011 and C-017 (refs 70 and 71 records, metadata only).

### E-01: Projected phonon amplitude

**Check.** The statement follows from Eq. 1 with a DFPT Raman tensor (static Placzek approximation, p. 10) and the coupling and lifetime in the supplement; none of this is available. One sanity check I could do: the peak power for the maximum pump energy of Fig. 3B (49 µJ, 139 ps, sech²) is E/(2a) = 0.881 × 49 µJ / 139 ps = 3.1 × 10^5 W (Phase 7 correction: the draft used the Gaussian factor 0.94 and gave 3.3 × 10^5 W), and 47 GW/cm² would need a spot area of 6.6 × 10^-6 cm² (≈29 µm diameter). The spot size is not stated, so this cannot be compared. At that intensity three-photon absorption at 796 nm (4.67 eV against a gap quoted as "over 4.5 eV") is not ruled out.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Would settle it:** the Raman tensor and coupling in the supplement, and the focal size.
- **Summary:** the projection needs the DFPT tensor and Eq. 1 parameters that are not in the main text.

### E-02: Observed effective field of 10 µT at 10 K

**Claim (verbatim).** "the observed effective field strength is on the order of 10 µT at 10 K" (p. 10)

**Internal evidence.** The value converts the ≈51 µrad of Fig. 4B at 10 K into a field through a Verdet constant that the paper says was "extrapolated from an empirical relationship with magnetic susceptibility with possible errors" (p. 10), and the sample thickness, orientation and pump energy are not given. I cannot recompute 10 µT without them (rotation 51 µrad over 10 µT means a product V × L of ≈5 rad/T). The value is an order-of-magnitude figure by the paper's own wording.

**Literature.** Refs 70 and 71 (records only, publisher hosts not reachable) are the evident sources of the Verdet constant; the main text does not cite them.

**Alternatives.** If the rotation partly comes from lattice gyrotropy (C-03), the equivalent field is an upper bound for spin.

**Standard practice.** Uncertainty on the conversion factor (P-4, P-5, P-25).

**Strongest reading.** An equivalent field of order 10 µT, with a Verdet-constant uncertainty that is not quantified.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Would settle it:** thickness, Verdet constant at the probe wavelength and temperature, and its uncertainty.
- **Summary:** the conversion inputs are not stated and the Verdet constant is an extrapolation.

### E-03: Two effects cost two orders of magnitude

**Check.** Fig. S4A is not supplied. The gap to be explained is 20 mT against 10 µT, a factor 2000 (recomputed); the four causes listed give "2 orders" (inhomogeneity plus dispersion), "an order of magnitude" (Placzek) and an unquantified Verdet error. These multiply to 10^3 and do not constrain the remainder, so the account is an allowance, not a measurement.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Would settle it:** Fig. S4A and a measured amplitude against a centrifuge frequency deviation.
- **Summary:** the two-order figure is only in Fig. S4A, which was not supplied.

### E-04: Tesla-scale projection

**Claim (verbatim).** "a longer-wavelength excitation can significantly increase the multi-photon absorption threshold, corresponding to an effective field on the tesla scale" (p. 10)

**Internal evidence.** The observed field is 10 µT; a tesla needs 10^5 more. No calculation is given for how much a longer wavelength would raise the threshold or what field would result. The remark that the gap exceeds 4.5 eV also means that three 796 nm photons (4.67 eV) can cross it, a possible source of absorption in the present data (see C-05).

**Literature.** None cited.

**Alternatives.** Not applicable (a projection).

**Standard practice.** A projection would be shown with Eq. 1 inputs.

**Strongest reading.** A longer wavelength reduces multiphoton absorption; the size of the gain is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 9 (no calculation)
- **Would settle it:** the Eq. 1 projection at a stated wavelength and intensity.
- **Summary:** a tesla-scale field is stated without a calculation, 10^5 above the measured value.

## Group E summary

- Verdicts: 0 Supported, 0 Partially Supported, 1 Unsupported, 0 Contradicted, 3 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
