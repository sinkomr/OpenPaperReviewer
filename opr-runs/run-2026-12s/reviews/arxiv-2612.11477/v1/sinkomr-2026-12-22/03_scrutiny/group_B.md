# Group B: Spectroscopy protocol and processing

### B-01: Thermal equilibrium before ejection

**Claim (verbatim).** "This demonstrates that the presented ejection spectra indeed describe the thermal equilibrium state of the heavy Fermi polaron." (Sec. II, p.3; Sec. VI)

**Internal evidence.** Fig. 2 is the only hold-time series, at one interaction, 1/(kF a) = 0.48. The dominant peak sits near -1.1 EF from 3 ms on, but the traces at 3 and 4 ms keep a feature near zero detuning that is absent at 5 ms, and no hold longer than 5 ms is shown. The dominant peak is stable from about 2 ms, which is the best reply from the paper, but the feature near zero is still falling between 4 and 5 ms, so the stated criterion, spectra no longer changing, is not visible for the whole spectrum. At 5 ms the peak (about 0.3) is below the FDA curve (about 0.35) and noisy. Holds used at the other interactions are not given.

**Literature.** The injection-ejection relation requires an initially equilibrated state [C-006]. The companion Letter states holds of 3 ms at small 1/(kF a) rising to 15 ms at large values [C-009]; this paper does not.

**Alternatives.** A slowly relaxing molecular or excited population, or three-body loss and heating during long holds, would change the spectra with hold time. Neither atom number nor temperature against hold time is shown.

**Standard practice.** A convergence series should show at least two successive long holds that agree, per regime (P-26, P-18).

**Strongest reading.** Relaxation from the initial non-equilibrium spectrum towards a single attractive-polaron peak near the FDA shape is shown at 1/(kF a) = 0.48.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2; Sec. II; C-009
- **Would settle it:** Spectra at two or more holds beyond 5 ms, with Cs number and temperature, at weak and strong coupling.
- **Summary:** Relaxation is visible, but convergence is not demonstrated by the one series shown.

### B-02: Wait compared with repulsive lifetime

**Check.** Footnote [42] describes a three-body estimate but gives no lifetime, rate or interaction strength, so the comparison cannot be checked. The hold times it would be compared with are given only for Fig. 2.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II; ref. [42]
- **Would settle it:** Quote the estimated lifetime against 1/(kF a) beside the hold times.
- **Summary:** No lifetime value is given.

### B-03: One saturation response for all data

**Claim (verbatim).** "We find the same response for all interaction strengths and for both spectroscopic methods upon rescaling the drive strength" (Sec. III, p.4)

**Internal evidence.** Fig. 3 lower panel: at x near 1.05 to 1.2 the points at -1.02 reach about 0.75 and those at +0.54 about 0.4, against a single curve near 0.55; the scatter between interactions is systematic, not random. Fig. 8, with all 13 ejection values, shows +0.96 saturating near 0.3 to 0.35, about 40% below the curve. App. B also reports different fit parameters for the two methods: C0 = 0.615(8) and 0.64(1), C1 = 1.96(6) and 1.74(6), differing by about 2 and 2.6 combined standard deviations. So one response is not established 'for all interaction strengths and for both spectroscopic methods'.

**Literature.** Saturation of rf response depends on the coherence and relaxation of the final state [C-012 treats only linear response]; nothing cited predicts a universal curve.

**Alternatives.** Interaction-dependent Rabi damping, loss, or an error of the FDA normalisation used to build the x axis would each spread the curves.

**Standard practice.** Residuals per interaction, or a fit per interaction with its parameters, would show how universal the curve is (P-11, P-23).

**Strongest reading.** The data collapse approximately, with spreads of order 0.1 to 0.2 in alpha near saturation, onto a common saturating shape.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 3, 8; App. B
- **Would settle it:** Per-interaction fits of Eq. (2) and the spread they imply for alpha_cor.
- **Summary:** The collapse is approximate, with systematic outliers and unequal fit parameters.

### B-04: Conversion formula to I

**Check.** Eq. (3) follows from Eq. (1) when S is narrow: the integral of S is 2 pi xi tau, giving I = 4 alpha/(2 pi xi hbar Omega0^2 tau); xi = 0.30 is the mean square Blackman envelope, and the Fig. 4 axis ticks agree with Eqs. (2) and (3). The stated FWHM (0.14 and 0.22 EF) is comparable to the widths of the weak-coupling peaks, so there the right axis is a broadened spectrum, not I. The paper states the assumption and notes resolution effects at weak coupling, so this is a caveat.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III; Eqs. (1)-(3); App. A
- **Would settle it:** Label the right axis as resolution-broadened where S is not narrow.
- **Summary:** Algebra is right; the narrow-probe condition fails for the weak-coupling panels.

### B-05: Correction negligible at strong coupling

**Claim (verbatim).** "in the strongly interacting regime, where the spectral response is broad, this procedure leaves the results essentially unchanged since the transferred fraction remains small, α < 0.3." (Sec. III, p.5)

**Internal evidence.** Figs. 4 and 7 show ejection peaks of about 0.55 to 0.62 at 1/(kF a) = +0.32, +0.41 and +0.69, with theory curves near 0.57 to 0.60, all in the strongly interacting regime with broad spectra. Even the unitarity ejection peak (-0.03) reaches about 0.35 to 0.4. So alpha is not below 0.3. With the ejection parameters C0 = 0.64, C1 = 1.74, Eq. (2) gives alpha_cor/alpha = 1.3/0.55 = 2.3 at alpha = 0.55 and 2.2/0.60 = 3.6 at alpha = 0.60; at alpha = 0.3 it gives 1.2 and at 0.37 about 1.3. The correction is therefore large and steeply sensitive exactly where the statement calls it negligible.

**Literature.** None needed.

**Alternatives.** Not applicable.

**Standard practice.** A nonlinear correction near its pole needs its uncertainty propagated (P-4, P-11).

**Strongest reading.** The correction is small where alpha is below about 0.3, which covers the wings, not the peaks: unitarity peaks are corrected by about 1.3 and repulsive-side ejection peaks by 2 to 4.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 4, 7; Eq. (2); App. B
- **Would settle it:** Repeat the repulsive-side ejection spectra at low drive, or propagate C0 and C1 into I and the peak positions.
- **Summary:** Repulsive-side ejection peaks are at alpha 0.55 to 0.62, where Eq. (2) multiplies by 2 to 4.

### B-06: Spectral function extractable beyond linear response

**Claim (verbatim).** "we demonstrated that the spectral function I can be extracted from the measured transferred fraction α also slightly above the regime of validity of linear response theory" (Sec. VI, p.6)

**Internal evidence.** The evidence is the peak-only drive scan (Figs. 3, 8) and a two-parameter fit whose low-drive limit is fixed by the FDA normalisation. No spectrum measured at weak drive is compared with one corrected from strong drive, so it is not shown that a correction fitted at the peak restores the line shape across the wings. The collapse has systematic spread (B-03), and near alpha = 0.6 the inversion is ill-conditioned (B-05; alpha_cor diverges at C0 = 0.64).

**Literature.** Linear-response theory relates transfer to the spectral function only at weak drive [C-012]; no cited work validates a pointwise saturation inversion.

**Alternatives.** Agreement of corrected data with theory could partly reflect that theory set the calibration abscissa.

**Standard practice.** Validation of a deconvolution normally compares independently taken weak-drive and strong-drive spectra (P-24).

**Strongest reading.** At the peak, a smooth saturating function calibrated against FDA describes alpha against drive to roughly 0.1 to 0.2, which is useful for comparing theory to data in alpha space.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. III; Figs. 3, 8; C-012
- **Would settle it:** One full spectrum at two drive strengths per regime, corrected and overlaid.
- **Summary:** The inversion is calibrated at the peak only and never checked against weak-drive spectra.

### B-07: Predictions without free parameters

**Check.** No parameter is fitted to the spectra shown. However C0 and C1 are fitted to data whose abscissa is computed from the FDA spectrum, and an ejection offset is subtracted; footnote [46] acknowledges the calibration. The statement holds for the spectra, not for a parameter-free prediction of amplitude.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III; App. B; footnote [46]
- **Would settle it:** Say 'no parameters fitted to the spectra' and give the calibration's effect on amplitudes.
- **Summary:** Theory curves use two fitted saturation parameters calibrated with FDA.

### B-08: Ejection offset removed

**Check.** The size of the no-pulse transferred fraction, its dependence on interaction and hold, and how it was measured are not given, so it cannot be judged whether a constant subtraction is right. It matters for skewed-Gaussian tails and peak positions.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: App. B
- **Would settle it:** State the offset per interaction strength and its uncertainty.
- **Summary:** Offset value and measurement are not reported.

### B-09: Cloud-size averaging negligible

**Check.** Fig. 9 shows coincident averaged and unaveraged FDA curves at all temperatures, at unitarity, averaging along gravity.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: App. C; Fig. 9
- **Summary:** Averaged and unaveraged curves coincide.

### B-10: Peak-extraction method irrelevant

**Check.** Three extraction methods are named, but no result from the other two is shown, no number is given and the size of 'small' is not stated, while the signal discussed is 0.02 to 0.15 EF.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: App. D
- **Would settle it:** Plot Fig. 5 inset for all three extraction methods.
- **Summary:** No alternative-method peak positions are shown.

### B-11: Impurity momentum negligible

**Check.** Eq. (G1) gives sqrt(22.2 x 0.19) = 2.05, as quoted, and Fig. 14 shows coincident momentum-resolved curves at unitarity with the recoil energy removed. The test covers injection at unitarity within the Chevy ansatz, which is what the sentence compares.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: App. G; Fig. 14
- **Summary:** Fig. 14 shows negligible momentum dependence at unitarity.

### B-12: Ejection response formula

**Check.** Eq. (F10) writes the occupation with subscript p - omega, a momentum minus a frequency, which is dimensionally inconsistent. The intended argument is presumably an energy; the surrounding sentence and spectral-function argument are otherwise of the usual form. No result can be checked against the code.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: App. F, Eq. (F10)
- **Would settle it:** Correct the argument of n^I and confirm the code uses the corrected form.
- **Summary:** The occupation factor in Eq. (F10) is dimensionally inconsistent as written.

## Group B summary

- Verdicts: 2 Supported, 5 Partially Supported, 2 Unsupported, 2 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-03, B-06, B-07
- Registry changes made in this phase: none
