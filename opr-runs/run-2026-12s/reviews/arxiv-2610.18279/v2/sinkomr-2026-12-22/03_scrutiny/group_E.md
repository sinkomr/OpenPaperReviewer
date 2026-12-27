# Group E

### E-01: first-order force expression

**Check.** Eqs. 4-8 and S30-S35 follow from first-order expansion of band energies at fixed occupations; the frozen-occupation and independent-transition approximations are stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The derivation is standard for the stated approximations.

### E-02: model reproduces spectral dependence

**Claim (verbatim).** "The measured spectral dependence is instead reproduced by a transition-resolved prethermal force weighted by optical matrix elements and band- and momentum-dependent A1 deformation potentials." (abstract; p. 5, Fig. 4a)

**Internal evidence.** Fig. 4a: the red curve, with fitted sigma = 0.125 eV and free scale, passes close to the points; 0.310 and 0.429 eV deviate by about 0.1-0.15e-4. Only 0.429 and 0.470 eV constrain the turnover. sigma corresponds to a FWHM of 0.29 eV, wider than the whole measured range (0.21 eV). It puts real transitions far below the gap (the model JDOS at 0.275 eV is about 30% of that at 0.48 eV), whereas the absorption there is about 0.3% of the above-gap value (Table S1: 513 against 1.46 um). The SM (p. 21) excludes sub-gap points from the fit because the model describes only real transitions, yet Fig. 4a draws the curve through them; the non-resonant term the paper finds dominant there (Fig. S6a) is absent.

**Literature.** The calculation omits spin-orbit coupling, although spin-orbit effects shape the Te bands near H [C-007], with a valence split-off of about 0.11 eV [C-010], comparable to the energy range studied.

**Alternatives.** A broadening-free calculation plus a Raman term; an experimental cause of the 0.470 eV drop (B-02); other sigma values. No residual against sigma or force spectra at other widths are shown.

**Standard practice.** Compare the model absorption with the measured one, include spin-orbit, and show sensitivity to sigma and fit range (P-7, P-14, P-15).

**Strongest reading.** A DFT transition-weighted sum without spin-orbit, broadened by 0.125 eV and freely scaled, follows the measured points; this is a fit, not yet an explanation.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a, Table S1, Fig. S5, Fig. S6a; C-007; C-010
- **Would settle it:** Spin-orbit calculation whose broadening also reproduces the measured absorption, and its force spectrum.
- **Summary:** The fit holds numerically but uses a broadening inconsistent with the measured absorption edge and omits spin-orbit and Raman terms.

### E-03: few-fs excited-state lifetime

**Claim (verbatim).** "Fitting this model to the data yields an excited transition state lifetime of a few femtoseconds." (abstract; p. 5)

**Internal evidence.** tau ~ hbar/sigma = 6.6e-16 eV s / 0.125 eV = 5 fs. sigma is a Gaussian RMS width chosen to fit a force spectrum; hbar/FWHM would give 2 fs, and no uncertainty is given. The same broadening applied to the absorption is not compared with it, although the absorption the paper uses rises about 170-fold from 0.275 to 0.355 eV (Table S1; the 0.355 eV value is a literature constant). The authors can reply that this absorption is for unexcited material while the lifetime comes from carrier-carrier scattering at high density, and that tau_coh is a dephasing time, not the thermalization time of p. 4. The second point is fair. But one sigma fits energies whose carrier density at equal fluence differs about 60-fold (0.325 against 0.429 eV), and the paper neither shows a density dependence nor states or models a thermalization time.

**Literature.** Refs. [33, 34] do not establish such a lifetime for this system (F-02).

**Alternatives.** sigma absorbs missing physics (spin-orbit, Raman term, excitonic or thermal effects, experimental error at 0.470 eV).

**Standard practice.** A lifetime claim needs a time-domain or linewidth measurement, or a fit shown to be insensitive to model choices (P-8).

**Strongest reading.** The fit prefers an empirical broadening of 0.125 eV.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: p. 5, SM p. 21, Fig. 4a, Table S1; C-003
- **Would settle it:** Independent measurement of dephasing or of the above-gap linewidth at this excitation density.
- **Summary:** A fitted empirical width, not shown to be insensitive to model choices or to be a lifetime.

### E-04: suppression from deformation-potential balance

**Claim (verbatim).** "the dipole-weighted JDOS increases monotonically throughout the investigated energy range, demonstrating that the suppression arises from the changing balance of transition-resolved deformation potentials rather than from a reduction of the available optical phase space" (p. 5)

**Internal evidence.** Inside the model the statement is correct: JDOS rises while the signed sum turns over, so the turnover comes from sign cancellation. As a statement about the sample: the model JDOS rises linearly through the gap, unlike the measured absorption (flat above 0.40 eV, Fig. S5a), and at 0.470 eV the non-oscillatory signal is suppressed as much as A1 (B-02), which a force cancellation does not explain.

**Literature.** None cited.

**Alternatives.** A reduced sensitivity, overlap or effective fluence at the 0.470 and 0.485 eV settings (near the DFG limit and next to the water absorption at 0.45 eV).

**Standard practice.** A control quantity unaffected by the mechanism (P-4).

**Strongest reading.** In this DFT model, the turnover arises from sign cancellation among transitions.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1a, Fig. 4a, Fig. S5a
- **Would settle it:** A check of effective fluence and probe sensitivity at 0.470 eV, for example by interleaving 0.429 and 0.470 eV.
- **Summary:** True of the model, not shown for the measured suppression.

### E-05: calculated sign change near 0.47 eV

**Check.** Fig. 4a: the red curve crosses zero near 0.478 eV, consistent with 'near 0.47'. It inherits the model limits of E-02. The overall sign of the fitted scale is left free (SM p. 21), so only the relative sign change is a model output.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The model curve shows the crossing.

### E-06: apparent phase inversion at 0.485 eV

**Claim (verbatim).** "Although the 0.485-eV oscillations are close to the noise floor, their phase appears inverted relative to those at 0.470 eV." (p. 5, Fig. 4b)

**Internal evidence.** Fig. 4b: maxima at 0.470 eV near 0.45, 0.70, 0.98 ps and at 0.485 eV near 0.55, 0.83, 1.07 ps, offsets of 0.09-0.13 ps (0.3-0.5 of a period). The background step of the 0.485 eV trace is offset by the same amount (half-height 0.47 against 0.37 ps). Referenced to their own steps the oscillations are roughly in phase.

**Literature.** DECP fixes phase relative to excitation time [C-005].

**Alternatives.** A simple delay between the two settings, not excluded (A-05). Noise: the paper states the signal is near the floor.

**Standard practice.** Independent time zero at each wavelength (P-12). The paper calls the reading tentative.

**Strongest reading.** The two traces differ in oscillation timing by an amount equal to their step offset.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** A-05
- **Basis:** paper: Fig. 4b, SM p. 4
- **Would settle it:** Cross-correlation referenced delays and more scans at 0.485 eV.
- **Summary:** The apparent inversion matches the offset of the traces; the paper calls it tentative.

### E-07: model follows sign-inverted point

**Claim (verbatim).** "Nevertheless, the prethermal-force spectrum in Fig. 4(a) closely follows the sign-inverted 0.485-eV data and accounts for its weaker responsivity relative to that at 0.470 eV." (p. 5)

**Internal evidence.** The only datum is one low-signal amplitude whose sign is assigned negative by hand ('mirrored value'); the FFT amplitude carries no sign. The unmirrored value lies on the other side of zero from the curve. 'Accounts for its weaker responsivity' compares 0.19 with 0.25, a difference with no uncertainty.

**Literature.** None.

**Alternatives.** See E-06.

**Standard practice.** The paper calls the phase reading tentative (p. 5) but then cites agreement with the inverted point. Neither the abstract nor the fit uses this point (SM p. 21), so the other conclusions do not depend on it.

**Strongest reading.** The model magnitude at 0.485 eV is of the same order as the measured amplitude.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** E-06
- **Basis:** paper: Fig. 4a, Fig. 4b
- **Would settle it:** Phase measurement with fixed time zero on both sides of the predicted crossing.
- **Summary:** Agreement with a sign-inverted point depends on a phase inversion that is not established.

### E-08: predictions rather than fit constraints

**Claim (verbatim).** "since the scale is the only fitted quantity, the high-energy suppression, the zero crossing, and the sign reversal are predictions rather than fit constraints." (SM p. 21)

**Internal evidence.** SM p. 21 says sigma is chosen by least squares over 0.32-0.475 eV, and p. 5 says sigma and the scale are fitted to the data. That range includes the 0.429 and 0.470 eV points that define the high-energy suppression. The zero crossing position depends on the fitted sigma.

**Literature.** None.

**Alternatives.** Not applicable.

**Standard practice.** Count fitted parameters (P-9): two, not one.

**Strongest reading.** The main text (p. 5) says correctly that sigma and the scale are both fitted. The 0.485 eV point is outside the fit; suppression up to 0.470 eV is fitted.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 5; paper: SM p. 21
- **Would settle it:** Fix sigma from independent information, then compare.
- **Summary:** sigma is a fitted parameter, so the suppression is a fit constraint.

### E-09: mesh convergence at 0.15 eV

**Check.** Fig. S9 shows the change below 1% between the stated meshes at sigma = 0.15 eV. The fit uses 0.125 eV, for which convergence is said to be checked but not shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The shown convergence matches the statement.

### E-10: agreement with earlier DFT

**Check.** Fig. S8 shows the two relative-shift curves close together; the earlier values are digitized from the published figure, which was not opened here.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Shown in Fig. S8.

## Group E summary

- Verdicts: 4 Supported, 2 Partially Supported, 3 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-02, E-06
- Registry changes made in this phase: none
