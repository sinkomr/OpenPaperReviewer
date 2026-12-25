# Group C

### C-01: TetraX dispersion for this sample

**Claim (verbatim).** "To simulate C(∆t), for our specific sample, we calculate f⃗k at a given external magnetic field using the TetraX software package" (p4, Fig. 2b)

**Internal evidence.** The dispersion is shown (Fig. 2b) but no input parameters are given. Its k→0 value, about 7.38 GHz, differs from the Kittel frequency computed with the paper's own SM fit (γ/2π = 28.1 GHz/T, Meff = 60.9 kA/m) at 238 mT, 7.69 GHz, by 0.3 GHz.

**Literature.** Refs. [29], [30] describe the package; not opened.

**Alternatives.** Different input Meff or anisotropy would explain the offset.

**Standard practice.** Inputs should be listed and checked against the measured FMR (P-2, P-12).

**Strongest reading.** A dispersion was computed with unstated inputs and lies 0.3 GHz from the measured FMR.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b, SM Kittel fit
- **Would settle it:** List the TetraX inputs and overlay the measured FMR frequency.
- **Summary:** Inputs unstated; k = 0 frequency is 0.3 GHz off the paper's own Kittel fit.

### C-02: thickness-mode factor ψp = 1/2

**Claim (verbatim).** "for each ⃗k we determine the additional factor ψp by summing over all modes j" (p8, Eqs. 12-13)

**Internal evidence.** Eq. 13 sums (2/jπ)² over odd j with p_j = sin(jπ(z+d/2)/d) and gives 1/2. The modes are not normalised: the magnon number fixes the volume average of |m|² (Eq. 8), so a mode holding n magnons has a²<p_j²> = 2Msat ħγ n/V, i.e. profile √2 sin, not sin. With equal occupation (the stated near-degeneracy) the sum over a complete orthonormal set u_j is Σ<u_j>² = <1> = 1 (Parseval): for √2 sin, (8/π²)Σ1/j² over odd j = 1. A uniform mode (unpinned surfaces, Eq. 7) also gives exactly 1. Eq. 12 also swaps the parity: the non-zero integrals are for odd j.

**Literature.** Unpinned exchange boundary conditions (zero normal derivative, cosine modes with a uniform j = 0) are standard for films without surface anisotropy [C-007]. The normalisation step is algebra and needs no source.

**Alternatives.** ψp below 1 would follow if only one pinned mode were occupied (8/π² = 0.81); that is not what Eq. 13 computes, and near-degenerate thermal modes are all occupied.

**Standard practice.** Mode normalisation and boundary conditions should be stated (P-19).

**Authors' best reply.** p8 states a convention: the full amplitude in the middle of the sample determines the magnon number. A sine profile with that peak amplitude carries only half the angular momentum of n magnons, so the convention conflicts with Eq. 8.

**Strongest reading.** For the paper's assumptions ψp = 1. Its value 0.5 halves the predicted thermal amplitude.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eqs. 7, 8, 12, 13; C-007
- **Would settle it:** Recompute with normalised thickness modes, or justify a different occupation or pinning.
- **Summary:** Unnormalised sine modes give ψp = 1/2; normalised ones give 1, doubling the predicted signal.

### C-03: ellipticity explains Ψ

**Claim (verbatim).** "This value fits well to the remaining systematic deviation Ψ = 0.86(25), we observe between the simulated and measured correlation amplitude." (p9, Eq. 17)

**Internal evidence.** ε = sqrt(H/(H+Meff)) is the Kittel-mode value (0.78-0.91; 0.87 at 238 mT), whereas the signal compared is from finite-k modes, whose ellipticity differs. Ψ = 0.86 ± 0.25 is compatible with anything from 0.61 to 1.11, so it cannot test ε. With ψp = 1 (C-02) the measured/model ratio is about 0.43 before ellipticity and 0.50 after it.

**Literature.** Eq. 17 follows from the Kittel formula [34]; not re-checked in a source.

**Alternatives.** Calibration error, ψp, spot size.

**Standard practice.** A test needs ellipticity per mode in the model (P-7).

**Strongest reading.** Ellipticity lowers the expected amplitude by roughly 13 % at 238 mT for k = 0.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-02
- **Basis:** paper: Eqs. 16-17, Table I
- **Would settle it:** Put mode-resolved ellipticity into Eq. 3 and compare.
- **Summary:** Kittel-mode ellipticity and a wide Ψ interval cannot account for the deviation.

### C-04: model predicts thermal amplitude within uncertainty

**Claim (verbatim).** "As Ψ is in agreement with unity within the uncertainty, we conclude that our model faithfully predicts the thermal magnon correlation amplitude." (p4)

**Internal evidence.** Independent equipartition estimate (calculation): with n_k = kBT/hf, ∫d²k s_k = 4π/R0², so C(0) = Msat γ kBT ψp ψf / (2π f · π R0² d). With Msat = 145 kA/m, γ = 1.76e11, T = 300 K, f = 6.3 GHz, R0 = 1.2 µm, d = 2.5 µm and ψf = 0.127 this is 30 ψp A²/m²: 15.0 for ψp = 0.5, against about 13 measured (Fig. 2c), ratio 0.87. This reproduces the paper's Ψ = 0.86. With ψp = 1 the model gives 30 A²/m² and the ratio is 0.43 (0.50 with ε = 0.87).

**Literature.** Calibration per [23] [C-001].

**Alternatives.** The ratio near 0.5 could reflect calibration (C_M, Cα), spot size or overlap; the paper's data cannot say which.

**Standard practice.** Agreement needs a correct factor set and a complete budget (P-4). Even with R0 added (31 %), a ratio of 0.43-0.50 is about 2.2-2.7 standard deviations from 1 on a log scale. p9 adds that imperfect beam overlap and ellipticity would lower the measured signal; that could explain a deficit but is not quantified, so it does not show agreement.

**Strongest reading.** The model gets the thermal amplitude right to about a factor of two.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-02
- **Basis:** paper: Eqs. 3, 13, Table I, Fig. 2c
- **Would settle it:** Recompute Ψ with normalised thickness modes and R0 in the budget.
- **Summary:** Agreement depends on ψp = 1/2; with ψp = 1 the measured signal is about half the prediction.

### C-05: 25 % amplitude uncertainty

**Claim (verbatim).** "By performing Gaussian propagation of uncertainty we obtain a systematic amplitude uncertainty of 25 %" (Table I caption, p9)

**Internal evidence.** Quadrature of the listed entries (17, 14, 3.5, 1.7, 12, 3.9 %) is 25.7 %, as stated. But s_k = exp(-k²R²/4) integrates to 4π/R², so C scales as R0⁻², and R0 = 1.2(1) µm alone contributes about 17 %; it is absent from Table I. Including it gives 31 %. Also 25 % of 0.86 is 0.22, while the text writes 0.86(25).

**Literature.** No outside source needed.

**Alternatives.** Temperature or heating (A-05) adds further terms.

**Standard practice.** All multiplicative inputs belong in the budget (P-4).

**Strongest reading.** The listed terms combine to about 26 %; the full budget is at least 31 %.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table I, Eq. 3, p2
- **Would settle it:** Add R0, temperature and fit terms to Table I.
- **Summary:** Spot radius, entering as R0 squared, is missing from the budget.

### C-06: z dependence of C(0) matches the model

**Claim (verbatim).** "the simulation [Eq. (3)] is plotted as a red line, in excellent agreement with the experimental data" (p4, Fig. 2c)

**Internal evidence.** Fig. 2c: the shape follows the data within their scatter. The curves include Ψ, set from the same kind of thermal data ('included in all presented fits', p9), so the amplitude agreement is not an independent test.

**Literature.** No outside source needed.

**Alternatives.** Any overall scale error is absorbed by Ψ.

**Standard practice.** Show the unscaled model, or fix Ψ from a separate data set (P-7).

**Strongest reading.** The model reproduces how the signal changes with spot size; the absolute scale is fitted.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2c-e, p4, p9
- **Would settle it:** Plot the model with Ψ = 1 and residuals.
- **Summary:** Shape agrees; amplitude is set by the empirical factor Ψ.

### C-07: z-resolved spectra match the model

**Claim (verbatim).** "The experimental data almost perfectly match the theoretical prediction in shape and amplitude." (p4, Fig. 2d,e)

**Internal evidence.** Fig. 2d,e: the location and narrowing of the bright region agree; data extend slightly beyond the model at the edges; no residuals or quantitative measure are given. The curves include Ψ, set from the same kind of thermal data ('included in all presented fits', p9), so the amplitude agreement is not an independent test.

**Literature.** No outside source needed.

**Alternatives.** Any overall scale error is absorbed by Ψ.

**Standard practice.** Show the unscaled model, or fix Ψ from a separate data set (P-7).

**Strongest reading.** The model reproduces how the signal changes with spot size; the absolute scale is fitted.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2c-e, p4, p9
- **Would settle it:** Plot the model with Ψ = 1 and residuals.
- **Summary:** Shape agrees; amplitude is set by the empirical factor Ψ.

### C-08: waveform and amplitude reproduced under different conditions

**Claim (verbatim).** "fiducially reproduces the waveform and amplitude of the magneto-optical correlation signal for different experimental conditions." (Abstract)

**Internal evidence.** Model-data comparison is shown at one field (238 mT), for several focus positions (Fig. 2c-f). The thermal traces at other fields (Fig. 1a) have no model overlay. Curves are scaled by Ψ (p4, p9), and the unscaled agreement relies on ψp = 1/2 (C-02). The driven waveform in Fig. 1d is a fitted cosine, not a prediction.

**Literature.** No outside source needed.

**Alternatives.** A scale factor absorbs calibration and model errors.

**Standard practice.** An amplitude claim needs a parameter-free curve and more than one field (P-10, P-11).

**Strongest reading.** The model reproduces the waveform and its dependence on spot size at 238 mT, with the amplitude matched by an empirical factor and correct unscaled only to about a factor of two.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 1a, 1d, 2c-f, p4, p9; C-04
- **Would settle it:** Parameter-free model curves at several fields with normalised modes.
- **Summary:** Waveform and spot-size dependence shown at one field; amplitude not predicted independently.

### C-09: dispersion outline recovered from data

**Claim (verbatim).** "we extract the outline of the dispersion relation from the data measured in Fig. 2 d, proving the backwards compatibility of our model" (p4, Fig. 4)

**Internal evidence.** Fig. 4b: one dominant |k| per frequency bin from fitting the z dependence with s_k. Most points fall inside the fan of curves spanning φ = 0-90°, which is about 2 GHz wide near k/2π = 0.2 µm⁻¹; one point near 7.5 GHz lies beyond the 7.38 GHz k→0 limit, where no curve exists. Frequencies at the highest bins have noisy z profiles (Fig. 4a).

**Literature.** No outside source needed.

**Alternatives.** Any dispersion with larger k at lower f would pass.

**Standard practice.** A quantitative goodness measure and uncertainties on k (P-9).

**Strongest reading.** The extracted dominant k decreases with frequency, as the simulation expects.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4
- **Would settle it:** Compare with the spot-weighted prediction of dominant k per bin.
- **Summary:** A loose consistency check, not proof; one point lies outside the dispersion band.

### C-10: spot size tunes k sensitivity

**Check.** Fig. 2c-e shows the amplitude and spectrum changing with focus position as s_k predicts.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Shown by the z scan.

## Group C summary

- Verdicts: 1 Supported, 6 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-04
- Registry changes made in this phase: none
