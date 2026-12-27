# Group B: Weak localization versus temperature

Re-read for this group: Sec. III pp. 5-7, Eqs. (3)-(6), Fig. 3 (rendered page 12 at 100 and 400 dpi; the zoom near B = 0 is in the work directory).

### B-01: Large positive magnetoconductance characteristic of WL

**Claim (verbatim).** "At low temperatures, the capped channel exhibits large positive magnetoconductance characteristic of weak localization (WL)" (Abstract; Fig. 3a)

**Internal evidence.** Fig. 3(a) shows symmetric, cusp-like positive Delta sigma_xx reaching about 2.1 e^2/(pi h) at 9 T at 1.7 K. It shrinks steadily with temperature and is nearly zero at 100-300 K. A 400 dpi zoom of Fig. 3(a) shows no visible negative region near zero field at the plotted resolution (about 0.01 T per pixel). The size of the effect (of order e^2/(pi h)) is what 2D WL gives.

**Literature.** WL has been reported in La:SSO films before, with HLN fits and Lphi of 260-460 nm at 1.8 K in 30 nm films [C-001]. The present observation is in line with that.

**Alternatives.** Classical orbital MR gives negative MC, and at mu about 37 cm^2/Vs and 9 T, (mu B)^2 is about 0.1, too small and of the wrong sign. The EEI Zeeman correction is negative MC. Suppression of Kondo or magnetic scattering by field gives positive MC, but La is non-magnetic. The temperature evolution and the cusp shape favour WL.

**Standard practice.** Symmetrized data are shown, but the raw data and symmetrization (Supplementary Note 1) are not available (P-10, P-11). Excitation dependence is not shown (P-18), but it is optional for an effect of this size.

**Strongest reading.** As written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3(a)

### B-02: Signal diminishes with temperature because of decoherence

**Check.** Fig. 3(a) shows monotonic shrinkage with T, and Fig. 3(c) shows Lphi falling with T. This is the standard behaviour of WL and needs no more evidence here.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-03: Fits restricted to 4 T

**Check.** The classical MR estimate (mu B)^2 = (37e-4 x 4)^2 = 2.2e-4 shows that ordinary orbital MR is negligible below 4 T, so the restriction is harmless. With Lphi^2 = D tau_phi and D about 1.8 cm^2/s (from the gated device, D-03), the transport field B_tr = hbar/(4 e l^2) for l of about 2 nm is of order 40 T, so 4 T stays in the diffusive regime. The lower limit of the window (0.11 T) is a separate issue, discussed under B-05.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-04: ILP fits slightly better than HLN

**Claim (verbatim).** "While both models describe the WL behavior reasonably well within the fitting range, the ILP model provides a slightly more accurate overall fit to the experimental data." (Sec. III, p. 6)

**Internal evidence.** The HLN fits, their parameters and residuals are in Supplementary Note 2, which was not supplied. The main text gives no residual, chi-squared or information criterion.

**Literature.** Not applicable until the comparison can be seen.

**Alternatives.** "Slightly more accurate" between two models with different parameter sets can come from the number of free parameters or the fixed choices (Ba, window) rather than from physics (P-27).

**Standard practice.** Residuals for both models over the same window with the same number of free parameters, and a stated criterion (P-26, P-27).

**Strongest reading.** Cannot be judged.

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III p. 6 (Supplementary Note 2 not supplied)
- **Would settle it:** Supplementary Note 2 with both fits, residuals and parameter counts.

### B-05: Lphi from 23.3 nm (20 K) to 112.1 nm (1.7 K)

**Claim (verbatim).** "The extracted phase-coherence length increases from 23.3 nm at 20 K to 112.1 nm at 1.7 K." (Abstract; Sec. III p. 7)

**Internal evidence.** Fig. 3(b) shows close ILP fits over 0.11-4 T at four temperatures, and the values match between abstract, text, Fig. 3(c) and conclusions. Three things limit how far the quoted values, with their 0.4-4% uncertainties, can be trusted.
(1) *Window vs characteristic fields.* B_phi = hbar/(4 e Lphi^2) = 1.0546e-34/(4 x 1.602e-19 x (112.1e-9)^2) = 0.013 T at 1.7 K. That is an order of magnitude below the lowest fitted field (0.11 T), and both data and model are referenced to Ba = 0.1 T, with A_ILP free. For B >> B_phi the WL correction approaches ln(B/B_phi) plus a constant, and referencing to Ba removes most of the B_phi dependence. B_phi is then fixed by the curvature just above 0.1 T, which also depends on B_so and A_ILP. Fitted A_ILP values and parameter correlations are not reported (P-25).
(2) *WL vs WAL.* The same fits give L_so = 39.6 nm at 1.7 K (Sec. III p. 7), so B_so = 0.105 T, about 8 times B_phi. In spin-orbit WL theory this is the antilocalization regime, which produces a magnetoconductance minimum at fields of order B_so. That window lies below the lowest fitted field. The paper shows no negative MC, and does not discuss the point. The model could be reproducing 0.11-4 T data with parameters that predict, below 0.1 T, features that are not seen (see E-03).
(3) *Regime.* The sheet conductance at 1.7 K is about 0.13 mS, i.e. about 3.3 e^2/h (A-03), so kF l is about 3. Perturbative WL theory, which assumes kF l >> 1, is only marginally valid here (P-19).
The uncertainties are fit standard errors only. Model choice (HLN values are not given), window and reference field are not propagated (P-13, P-28).

**Literature.** Knap et al. [C-005] state that the diffusion-approximation theory is "valid only when all of the fields Hphi and HSO are smaller than Htr" (met here), and that "presence of a minimum on the sigma(B) curves is a definite sign" of DP spin relaxation. Niu et al. [C-004]: "System shows WAL when the phase coherence length is larger than the spin-relaxation length and WL otherwise." By both criteria, the fitted Lphi > L_so should give a minimum.

**Alternatives.** The values could shift substantially with a different reference field, a lower starting field, or an HLN fit. Nothing in the paper excludes this.

**Standard practice.** Show the data below 0.1 T; report A_ILP and correlations; show that Lphi is stable against the window and Ba (P-19, P-25, P-28).

**Strongest reading.** In the ILP linear-SOC fits, Lphi is of order 20-110 nm and rises steeply on cooling from 20 to 1.7 K. The trend is robust because the curves themselves change strongly (Fig. 3a). The absolute values and their quoted precision depend on fit choices that are not tested.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(b,c), Eq. (3), Sec. III p. 7 (L_so values); C-004; C-005
- **Would settle it:** Fits that include the data from 0 to 0.1 T without a 0.1 T reference (or with Ba varied), with A_ILP and the B_phi-B_so correlation reported.

### B-06: p = 1.32 +/- 0.03

**Claim (verbatim).** "The Lφ follows a power law of temperature dependence ... which yields a temperature exponent p = 1.32 ± 0.03." (Sec. III p. 7)

**Internal evidence.** Recomputed from the four quoted Lphi values: an unweighted least-squares fit of L = A T^(-p/2) in linear space gives p = 1.317, which reproduces the paper's value. The same fit weighted by the quoted error bars gives p = 1.21, with chi-squared about 9 for 2 degrees of freedom. An unweighted fit in log-log space gives p = 1.28. Point-to-point exponents are 1.36 (1.7-5 K), 1.25 (5-10 K) and 1.17 (10-20 K). The data therefore curve, the exponent depends on the weighting by more than the stated +/-0.03, and the quoted error bars are too small to be consistent with a single power law (P-14).

**Literature.** Ref. [13] found p = 1.36 in 30 nm La:SSO films [C-001], close to the present value.

**Alternatives.** A drifting exponent may reflect more than one dephasing channel or the onset of saturation.

**Standard practice.** State the weighting; quote an uncertainty that covers the choice of weighting and the curvature (P-13).

**Strongest reading.** Over 1.7-20 K, Lphi falls roughly as T^(-0.6 to -0.68); an effective exponent p between about 1.2 and 1.36.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III p. 7, Fig. 3(c)
- **Would settle it:** More temperatures between 1.7 and 20 K, and the fit method stated, with an uncertainty that includes the weighting choice.

### B-07: p between 2D and 3D because the thickness is comparable to Lphi

**Claim (verbatim).** "This p falls between the expected values for electron-electron dephasing in the two-dimensional (2D) (p = 1) and three-dimensional (3D) (p = 1.5) diffusive limits, which is reasonable for a film with finite film thickness (15.4 nm) comparable to Lφ." (Sec. III p. 7)

**Internal evidence.** p does lie between 1 and 1.5 (B-06). But Lphi (23-112 nm) exceeds the thickness at every temperature, which is the condition for 2D WL that the paper uses for its 2D model. For e-e dephasing, the dimensionality is set by the thermal length L_T = sqrt(hbar D/kB T), not by Lphi. With D of about 1.8 cm^2/s, L_T is about 28 nm at 1.7 K and about 8 nm at 20 K. A 2D-to-3D crossover would therefore steepen the exponent with rising temperature, whereas the point-to-point exponents decrease from 1.36 to 1.17 (B-06).

**Literature.** Ref. [13] interpreted p = 1.36 in La:SSO as 3D EEI dephasing [C-001]. Ref. [26] lists e-ph scattering as giving larger exponents [C-003]. A mixture of e-e and e-ph dephasing also yields intermediate p.

**Alternatives.** Mixed e-e and e-ph dephasing; 3D e-e dephasing as in [C-001]; saturation at the lowest T. None is excluded.

**Standard practice.** Compare L_T with thickness; test the dimensionality through the thickness or the temperature trend of the exponent (P-7).

**Strongest reading.** The exponent is compatible with e-e dephasing at an intermediate dimensionality. The stated reason (thickness comparable to Lphi) is not the relevant criterion, and other mechanisms giving intermediate p are not excluded.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III p. 7, Fig. 3(c); C-001; C-003
- **Would settle it:** Lphi(T) for two or more film thicknesses, or extended to higher temperatures, with L_T computed from the measured D.

## Group B summary

- Verdicts: 3 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-01, B-05, B-06
- Registry changes made in this phase: none
