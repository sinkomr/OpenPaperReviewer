# Phase 3: Group E, MR exponent and mechanism

### E-01: MR nearly B-linear at nH of 4e16 and above

**Claim (verbatim).** "The field dependence of magnetoresistivity is nearly B-linear in the moderate carrier density region (nH ≥ 4 × 1016 cm−3 )" (Abstract)

**Internal evidence.** Fig. 8(d) (±0.05): alpha = 1.71 (nH 4.7), 1.19 (4.8), 1.29 and 0.84 (8.5), 0.98 (11). Calculation from Fig. 2(a,b) digitized at 600 dpi, fitting d + f B^alpha: S9 gives 1.9 (5.25-14 T), 2.7 (5.25-10 T), 1.4 (9-14 T); LU17 gives 1.0 (5.25-14 T) but 1.5 (5.25-10 T) and 0.3 (9-14 T). Neither published 8.5 x 10^16 value follows for S9 from a fit of the whole range above 5 T that p. 9 states; 1.29 is matched only with a lower limit near 10 T (1.30 over 10.25-14 T).

**Literature.** No outside source is needed.

**Alternatives.** A fit window starting at the 5 T minimum of S9 raises alpha; windows starting at 8-10 T give 1.3 to 1.5.

**Defence.** p. 10 says alpha is 'close to 1' at large nH and the abstract says 'nearly'; that fits the three crystals at 8.5 and 11 x 10^16 as plotted (0.84 to 1.29) but not the one at 4.7 x 10^16 (1.71), inside the claimed range.

**Standard practice.** The upper fit limit and alpha uncertainty are not given; stability against the window is not shown (P-9).

**Strongest reading.** Not nearly linear as a class: samples at 4.7 x 10^16 and above have alpha between about 0.8 and 1.9, lower than the two lowest-density samples; some, not all, are close to linear.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 2(a), 8(d)
- **Would settle it:** Fits with stated window and uncertainty, and dMR/dB, for all seven samples.
- **Summary:** S9 (8.5e16) gives alpha about 1.9 from its own curve and LM16 (4.7e16) is plotted at 1.7.

### E-02: Exponent above 2 at lower density

**Claim (verbatim).** "but scales with Bα (α > 2) in the lower carrier density region." (Abstract)

**Internal evidence.** Fig. 8(d): alpha = 2.28 (LM5) and 2.63 (LK7). Calculation from digitized Fig. 2(c,d): LM5 gives 2.6 over 5.25-14 T and 2.0 to 2.9 across windows. LK7 has an inflection near 9 T and a maximum at 12.5 T; one power law above 5 T fails (best alpha 0.2 over 5.25-14 T, rms 6% of the span). It gives 2.3 to 2.5 only if stopped at 8-10 T, and 1.9 over 7-10 T. The value 2.63 was not reproduced.

**Literature.** Ref. [8] reports alpha 2 to 2.5 in high-mobility Cd3As2 [C-003].

**Alternatives.** The steep rise may be the approach to the LK7 peak and Hall sign change, a two-carrier or reconstruction effect, not a power law.

**Standard practice.** Fit range, residuals and uncertainty (P-8, P-9).

**Strongest reading.** LM5 rises faster than B^2 between 5 and 12 T; LK7 does so only over part of that range.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2(c,d), Fig. 8(d), p. 9
- **Would settle it:** Higher-field data and more crystals below 4 x 10^16, with the fit window stated.
- **Summary:** Only two crystals lie below 4e16, and the LK7 value depends entirely on where the fit stops.

### E-03: Long-range Coulomb interaction as the cause

**Claim (verbatim).** "The variation of magnetoresistivity is likely affected by the enhanced long-range Coulomb interaction in the quantum limit" (Abstract)

**Internal evidence.** No measurement varies impurity charge, density or screening. The support is the lambda_TF estimate (E-04, E-05) and theory (E-06, E-07, E-08).

**Literature.** Ref. [34] treats Coulomb impurities at the neutrality point: quadratic MR at low field and linear MR in the strongest fields, so alpha between 2 and 1, tending to 1 in the quantum limit [C-001]. The fits here lie above 5 T, well beyond the 1.3 T quantum limit of LM5.

**Alternatives.** Two-carrier compensation (rho_yx sign change in LK7, Fig. 2h); field-induced density-wave or insulating behaviour proposed for this compound in the quantum limit from measurements with B parallel to I [C-006]; sample-dependent disorder; current jetting. The paper tests none.

**Defence.** The claim is hedged ('likely'), and p. 10 says a detailed comparison needs the impurity-potential strength. The hedge does not supply evidence for the mechanism over the alternatives, and no narrower form of it is shown.

**Standard practice.** A mechanism claim needs a discriminating test, such as varying impurity density at fixed filling (P-6, P-7).

**Strongest reading.** The exponent differs between samples of different density. No narrower form of the Coulomb explanation is established by this evidence; it remains a conjecture.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: pp. 10-11; C-001; C-006
- **Would settle it:** MR exponent against impurity density at fixed nH, with multi-carrier analysis and a calculation at finite chemical potential.
- **Summary:** The cited theory gives no exponent above 2, no screening change is shown, and ordinary alternatives are untested.

### E-04: Size of the screening length

**Claim (verbatim).** "λTF = ϵ/e2 D(EF ) is on the order of 1 to 10 nm, i.e., slightly larger than the lattice constant" (p. 10)

**Internal evidence.** Calculation: D = g kF^2/(2 pi^2 hbar vF), g = 4, LM5 kF = 7.6e7 m^-1, vF = 8e4 m/s gives D = 1.4e44 J^-1 m^-3; lambda = sqrt(eps/(e^2 D)) with eps = 100 eps0 = 16 nm. Across the Fig. 7 samples, 18 to 13 nm. The printed formula lacks a visible square root in the text layer but the page shows one. A lattice constant of about 0.5 nm is far smaller than even the stated 1 to 10 nm.

**Literature.** The dielectric constant is cited to Ref. [25], of which only the abstract was read [C-010].

**Alternatives.** A larger Fermi surface (C-09) with five times the density of states would give about 7 nm.

**Standard practice.** Show the numbers used (P-13).

**Defence.** 13 to 18 nm is still of order 10 nm, the upper end of the stated range, so only 'slightly larger than the lattice constant' fails.

**Strongest reading.** lambda_TF is of order 10 nm.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 10, Fig. 7
- **Would settle it:** The D(EF) value used.
- **Summary:** The order of 10 nm holds, but 13 to 18 nm is some thirty lattice constants, not slightly larger.

### E-05: Screening length supports the impurity scenario

**Claim (verbatim).** "the relatively large λTF supports our scenario based on the variation of the type of impurities with band fillings." (p. 10)

**Internal evidence.** No per-sample screening length or impurity range is given. Calculation: lambda scales as sqrt(vF)/kF, so it changes by about 1.4 from the lowest to highest filled Fig. 7 sample, and it is evaluated at zero field although the MR is in the quantum limit.

**Literature.** Ref. [33] gives how screened-impurity transport scales with density at zero field; it does not give a crossover to short-range type over this range [C-007].

**Alternatives.** Fixed impurity type with different impurity densities.

**Standard practice.** A criterion comparing lambda with magnetic length and impurity spacing is needed (P-6).

**Strongest reading.** Screening is long compared with the lattice spacing in all samples.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 10
- **Would settle it:** Screening length against field for each sample compared with a stated crossover criterion.
- **Summary:** One zero-field number, varying only about 1.4 times across samples, does not show a change of impurity type.

### E-06: B-linear theories said to use uncharged impurities

**Claim (verbatim).** "Both models consider non-charged impurities due to the screening of Coulomb interactions under the high magnetic field" (p. 10)

**Internal evidence.** This sentence sets up the contrast between B-linear (uncharged) and B-nonlinear (Coulomb) regimes.

**Literature.** Ref. [31] states that Abrikosov's model (Ref. [32]) gives linear MR 'in the presence of screened Coulomb impurities', and that screened Coulomb impurities yield the smooth potential its own mechanism uses [C-002]. Ref. [34] likewise obtains Abrikosov's linear MR in its Coulomb-impurity model [C-001]. Ref. [32] itself was not opened. In Ref. [34], uncharged (pointlike) impurities do not give linear MR in the strongest fields: it vanishes as 1/H, and the linear positive MR belongs to the Coulomb model [C-001].

**Alternatives.** The intended meaning may be 'screened, hence short-ranged'; a screened Coulomb impurity is still a charged impurity, and Abrikosov's linear law depends on its charge screened by the carriers.

**Defence.** The sentence itself says 'due to the screening', so screened impurities may be meant. The two models still rest on screened charged impurities, and the cited theory [34] gives no linear MR for uncharged ones, so the contrast drawn between the regimes has to be restated.

**Standard practice.** Cite theory within its stated disorder model (P-19).

**Strongest reading.** Linear MR is predicted for screened charged impurities.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** C-002; C-001
- **Would settle it:** A statement of which potential each model assumes.
- **Summary:** Both models are built for screened Coulomb (charged) impurities.

### E-07: Reported prediction of exponent 2

**Claim (verbatim).** "the exponent of MR is predicted to be 2 for magnetic fields smaller than the threshold determined by impurity strength" (p. 10)

**Internal evidence.** The MR fits are at high field, where the other branch of the prediction applies.

**Literature.** Ref. [34]: Delta rho ~ Omega^4/eps_imp^4 for Omega < eps_imp (quadratic in H) and (Omega^2/eps_imp^2 - 1)-type, linear in H, above, at the neutrality point in the low-temperature limit; eps_imp = v Nimp^(1/3) [C-001]. The paper writes Nimp^(-1/3) v, which is not an energy per hbar (units m^2/s).

**Alternatives.** Finite chemical potential, as here, is outside the theory except in the quantum limit, as its authors say.

**Standard practice.** State both regimes and which the data are in (P-19).

**Defence.** The sentence restricts the exponent 2 to fields below the threshold, and p. 10 says a detailed comparison needs the impurity-potential strength. Adding the linear branch and correcting the formula changes no further conclusion; the missing support for an exponent above 2 is counted under E-03.

**Strongest reading.** Coulomb impurities give quadratic then linear MR.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001; paper: p. 10
- **Would settle it:** An estimate of eps_imp to place the data relative to the threshold.
- **Summary:** The source predicts 2 below the threshold but 1 above it, which the paper omits, and the threshold formula's exponent has the wrong sign.

### E-08: Screening suppressed in the quantum limit

**Claim (verbatim).** "where the screening of Coulomb interaction is suppressed in the QL" (p. 11)

**Internal evidence.** Asserted. Calculation: for n = 0 Dirac levels D = g (eB/h)/(pi hbar v), independent of carrier density; with v = 8e4 m/s and g = 2, about 0.9e44 J^-1 m^-3 at 5 T and 2e44 at 12 T, comparable to or above the zero-field 1.4e44.

**Literature.** Ref. [34] builds on field-dependent screening of charged impurities [C-001]; Ref. [26] notes the density of states at E_F rising with field [C-006].

**Alternatives.** Carrier freeze-out or a field-induced gap could reduce screening; neither is shown here.

**Standard practice.** A field-dependent screening estimate (P-6).

**Strongest reading.** Screening in the quantum limit differs from zero field; its direction is not shown to be a suppression.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 11; C-001; C-006
- **Would settle it:** Measured or calculated D(E_F) against field.
- **Summary:** No estimate is given, and the Landau-level density of states grows with field.

### E-09: Cd3As2 exponent against mobility

**Check.** Ref. [8] Table I: linear MR in A4 (4.0 x 10^4) and the multidomain samples (1 to 2 x 10^4); H^alpha, alpha 2 to 2.5, in the highest-mobility crystal (8.7 x 10^6) and H^2.55 in A1 (about 3 x 10^6) [C-003]. The quoted mobility windows are not in the source as read (arXiv version).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-003
- **Would settle it:** Correct the ranges.
- **Summary:** The source has linear MR at 1-4 x 10^4 and H^2 to H^2.5 only at 10^6 to 10^7.

## Group E summary

- Verdicts: 0 Supported, 4 Partially Supported, 3 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
