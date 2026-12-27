# Group D: extracted parameters

### D-01: Hall-bar constraint on Aee

**Claim (verbatim).** "The T 2 electron–electron scattering contribution was constrained to the range independently inferred from the Hall-bar measurements, while the principal sample-dependent fitting parameter was the residual relaxation rate 1/τ2,imp." (Sec. IV, p. 6)

**Internal evidence.** Eq. S33 imposes 0.6 <= Aee <= 1; Table I gives 0.6, 0.6, 0.66, on or near the lower bound. No Hall-bar data or fit is reproduced.

**Literature.** The 2023 Hall-bar paper reports Aee between 0.53 and 0.73 across configurations (arXiv v1) [C-005]; the 2025 paper's table lists 1.05-1.8 [C-006]. The window is therefore one choice among the group's published values.

**Alternatives.** A fit pressed against a bound suggests the data prefer a value outside it.

**Standard practice.** State which device and fit give the range.

**Strongest reading.** Aee was restricted to a window that overlaps published Hall-bar values.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table I, Eq. S33; C-005
- **Would settle it:** Release the Hall-bar fit and repeat with Aee free.
- **Summary:** A window 0.6-1 was imposed; two radii sit on its lower edge and the Hall-bar source of the window is not shown.

### D-02: bulk resistivity input

**Claim (verbatim).** "The intrinsic bulk resistivity is calculated consistently from ... with common parameters constrained by the independently characterized bulk transport." (Sec. IV, p. 6; Eqs. (2), (12))

**Internal evidence.** rho0(4.2 K) = 4.5 ohm agrees with the stated mobility (4.4 ohm). Bph is scanned against the Corbino alpha data (Figs. S4, S5) and the value used, 1.06e9, is chosen inside a window set by priors; the RMS minimum is near 1.08, outside the accepted points (1.03-1.07). No Hall-bar rho(T) appears.

**Literature.** Published Hall-bar fits of the group give Bph = 0.55-0.7e9 [C-005] and 0.8-1.15e9 s^-1 K^-1 [C-006]; different devices, so not a contradiction, but the input is not fixed to better than tens of percent.

**Alternatives.** The results depend on rho0(T): changing it by 5 percent moves the inverted tau2 at 40 K for Rb = 11 um from 6.5e11 to 4.2e11 or 1.3e12 s^-1.

**Standard practice.** Show the measured Hall-bar rho(T) from this wafer and use it directly.

**Strongest reading.** rho0(T) is a linear-in-T form anchored to the mobility, with a slope chosen with help from the Corbino fit.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eqs. S30-S35, Fig. S5, Table I; C-005; C-006
- **Would settle it:** Plot measured Hall-bar 1/tau(T) from the same wafer with the line used.
- **Summary:** Only the 4.2 K anchor follows from stated bulk data; the phonon slope was scanned in the Corbino fit and no bulk rho(T) is shown.

### D-03: Fig. 4a is not a point-by-point extraction

**Claim (verbatim).** "Figure 4(a) shows the Gurzhi length extracted using the finite-slip crossover." (Sec. IV, p. 6; Fig. 4a caption)

**Internal evidence.** (1) Fig. 4a has a point every 1 K from 7 K for all six devices; Fig. 3 has alpha only about every 2 K, and none below 10 K for 11 um. (2) Phi <= 1, yet with Table I data/Ohmic for 18 um is 1.01-1.07 from 30 to 55 K (as in Fig. S3), where lG is plotted. (3) Each Fig. 4a curve follows (vF/2) sqrt(tau2 tau_mr) with a T^2 rate to within 0.005 um, but with Aee about 0.84, not Table I's 0.6-0.66 or the 0.55-0.68 of the Fig. 4b points. (4) At 60 K inversion gives 1.3-1.4 um (11, 12 um); Fig. 4a shows 0.55.

**Alternatives.** The paper calls the analysis a constrained fit (p. 6), so the curves may be fitted model functions. It also says lG(T) is obtained from alpha(T) (Sec. III), and the caption says extracted; neither allows points where no alpha or no solution exists. A different rho0(T) for 18 um is not used: Table I gives one tau_mr.

**Standard practice.** Show the point-by-point inversion of each alpha(T), or label the curves as the fitted model and overlay alpha(T) model on data (P-6).

**Strongest reading.** Fig. 4a shows fitted model curves; for 11 and 12 um between 10 and 40 K they agree with a direct inversion of Fig. 3 to about 12 percent.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3, Fig. 4a-b, Table I, Eqs. (1)-(6), Fig. S3
- **Would settle it:** Overlay the Table I model on Fig. 3 and state how each Fig. 4a point was obtained.
- **Summary:** Fig. 4a shows smooth formula curves, including temperatures with no alpha data and an 18 um range where no lG exists; its coefficients also differ from Table I and Fig. 4b.

### D-04: collapse of lG across radii

**Claim (verbatim).** "Despite the substantial difference in device dimensions, the values obtained for different outer radii exhibit the same overall temperature dependence. This is consistent with lG being primarily a bulk transport length" (Sec. IV, p. 6)

**Internal evidence.** All curves share vF, tau0 and Bph, and Table I's tau2 parameters differ by about 10 percent, which forces near collapse. Inverting Fig. 3 gives lG = 1.77, 1.75, 1.43 um at 20 K for 11, 12, 18 um, and no value for 18 um from about 30 to 55 K. With low-field slopes from Fig. 2 the three agree at 10 K (3.1-3.3 um) but not at 20 K (2.3, 2.2, 1.6).

**Alternatives.** Collapse by construction.

**Standard practice.** Independent extraction per device.

**Strongest reading.** At 10-20 K the 11 and 12 um devices give similar lG (within a few percent); the 18 um device differs by about 20 percent at 20 K.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4a, Table I, Fig. 3, Fig. S3
- **Would settle it:** Fit each device with its own free lG at each T and plot the results with uncertainties.
- **Summary:** The overlap follows from a common tau_mr and near-equal tau2 parameters; direct inversion gives different lG for 18 um at 20 K and no value at 30-55 K.

### D-05: monotonic lG(T)

**Claim (verbatim).** "Within this constrained range, the extracted Gurzhi length decreases monotonically with temperature" (Sec. V, p. 8)

**Internal evidence.** Inversion of alpha(T) (Fig. 3 vector data) with the paper's rho0 and ls = 4 um. 11 um: lG = 2.60, 1.77, 1.30, 1.00, 1.00, 1.37 um at 10-60 K. 12 um: 2.64, 1.75, 1.22, 0.88, 0.92, 1.27. 18 um: 2.88, 1.43 at 10, 20 K, none at 30-50 K. The reversal persists for ls = 3 um, Bph = 1.08e9, alpha +/-3 percent, rho0 +/-5 percent and low-field slopes from Fig. 2 (at 60 K Phi is within 20 percent of 1, so lG is poorly determined).

**Alternatives.** Monotonicity is built into tau2 = tau2,imp + Aee (kT)^2/(hbar EF).

**Standard practice.** Uncertainty band on lG (P-7).

**Strongest reading.** lG decreases from about 2.6 um at 10 K to about 1 um at 40 K in the 11 and 12 um devices, given the assumed rho0, ls and the full 0.2 T fit window (C-05).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2, Fig. 3, Fig. 4a, Table I
- **Would settle it:** Publish per-temperature inversions with error bars.
- **Summary:** Data support a decreasing lG for 11 and 12 um up to about 40 K; above about 50 K the inversion reverses, and for 18 um there is often no solution.

### D-06: T^2 electron-electron rate

**Claim (verbatim).** "The extracted relaxation rates are consistent with an approximately T 2 temperature dependence of the electron-electron scattering contribution." (Abstract; Sec. V, p. 8)

**Internal evidence.** Fig. 4b points for all six devices lie exactly on Aee (kT)^2/(hbar EF) (Aee 0.55-0.68) from 4 to 45 K, although Fig. 3 has no alpha below 7 K: they are the formula, not extractions. Inverting Fig. 3 gives total 1/tau2 = 2.5, 3.5, 4.9, 6.5e11 s^-1 (11 um, 10-40 K), compatible with T^2 and Aee about 0.6-0.75; 12 um gives 2.4, 3.6, 5.5, 8.4e11 (Aee about 0.9); both fall to about 2.5-2.9e11 at 60 K. 18 um rises from 2.0 to 5.4e11 between 10 and 20 K (Aee about 2.5), then has no solution. Low-field slopes from Fig. 2 give Aee about 0.3-0.55 for 11 and 12 um.

**Literature.** T^2 is the usual Fermi-liquid expectation and is what the group's Hall-bar fits assume [C-005].

**Alternatives.** T^2 enters by assumption (Eq. 14), so its appearance in Fig. 4b cannot test it.

**Standard practice.** Extract 1/tau2 per temperature without the functional form, then fit an exponent.

**Strongest reading.** The 11 and 12 um data between 10 and 40 K are compatible with 1/tau2 = constant + Aee (kT)^2/(hbar EF).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. (14), Fig. 4b, Fig. 3, Fig. 2, Table I
- **Would settle it:** Fit 1/tau2(T) obtained point by point to c0 + c1 T^n with n free.
- **Summary:** T^2 is assumed in the fit; the data independently allow it for 11 and 12 um from 10 to 40 K, with a coefficient that depends on the field window, not above and not for 18 um.

### D-07: residual rates

**Claim (verbatim).** "The resulting −1 τ2,imp values are comparable among devices with different radii and remain of the same order as those inferred from mesoscopic Hall-bar measurements." (Sec. IV, p. 6; Sec. V)

**Internal evidence.** Table I: 2.32, 2.22, 2.10e11 s^-1. Inversion at 10 K gives total 1/tau2 of 2.0-2.5e11, consistent. The scan window (Eq. S34, 1-3e11) restricts how different they could be.

**Literature.** Published Hall-bar values span 0.7-7e11 [C-005] and 0.9-4.35e11 [C-006].

**Alternatives.** The prior window narrows the spread.

**Standard practice.** Uncertainties absent.

**Strongest reading.** As written (same order).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table I; C-005; C-006
- **Summary:** Table I values (2.1-2.3e11 s^-1) lie within the range of the group's Hall-bar fits.

### D-08: slip length against Hall bars

**Check.** Ref. [18] states ls about 4-5 um in unpatterned samples [C-006]; a wall boundary and a current-penetrable contact need not share it, as the supplement says.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-006
- **Summary:** The cited 2025 paper estimates 4-5 um in unpatterned Hall bars.

### D-09: constrained-fit stability

**Claim (verbatim).** "The important result is that the physical solution occupies a finite region of parameter space for ls ≃ 3–4 µm rather than a single isolated combination of parameters." (SM Sec. IV, p. S4)

**Internal evidence.** Fig. S5: the RMS curves for ls = 2.5-4 um coincide to within about 0.05 percentage points. The region in Fig. S4 is selected by Aee 0.6-1, 1/tau2,imp 1-3e11 and lG(8 K) 2-3 um, the last a prior on the quantity extracted. ls = 4 um is the upper edge of the scan. Recomputing the Table I model against Fig. 3 gives a relative RMS of 5.4 percent, with deviations of +15 and +10 percent (11, 12 um at 60 K) and -11 percent (18 um at 40 K), larger than the pair-to-pair spread.

**Alternatives.** Parameter degeneracy between ls and tau2.

**Standard practice.** Confidence regions from the fit itself, and residuals against data.

**Strongest reading.** Within the chosen priors, several (ls, Bph) combinations describe the data about equally well, to about 6 percent RMS. The paper states the priors and says ls is fixed from Hall bars, not fitted (Sec. IV, p. 6; SM Sec. IV).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eqs. S33-S35, Figs. S4-S5, Table S1, Table I
- **Would settle it:** Report the covariance or profile likelihood with priors relaxed, including ls above 4 um.
- **Summary:** The region is set by the imposed windows; the fit quality does not distinguish slip lengths, so ls is not determined by the data.

### D-10: agreement with Hall bars

**Claim (verbatim).** "The extracted viscous relaxation parameters are consistent with those obtained from Hall-bar measurements." (Abstract)

**Internal evidence.** Aee was constrained to the Hall-bar range and ls fixed with reference to Hall bars, so agreement of the plotted rates with the Hall-bar stars is largely built in. No Hall-bar data or fit details are given.

**Literature.** Across the group's two Hall-bar papers Aee spans 0.53-1.8 and 1/tau2,imp 0.7-7e11 s^-1 [C-005, C-006], so consistency with them is a weak test.

**Alternatives.** Agreement by constraint.

**Standard practice.** Fit the Corbino data with Aee free and compare afterwards.

**Strongest reading.** The Corbino data can be described, for 11 and 12 um up to 40 K, with parameters in the range of Hall-bar fits.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. IV, Fig. 4b, Eqs. S33-S35; C-005; C-006
- **Would settle it:** Refit with no Hall-bar priors on Aee, tau2 or ls and compare with same-wafer Hall-bar values and uncertainties.
- **Summary:** Corbino values are compatible with Hall-bar ones, but Aee and priors were taken from that range, so it is not an independent agreement.

## Group D summary

- Verdicts: 2 Supported, 6 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02, D-04, D-05, D-10
- Registry changes made in this phase: none
