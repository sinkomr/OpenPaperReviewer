# Group C: Spin-orbit interpretation and model

### C-01: Scalar scattering cannot give dislocations

**Claim (verbatim).** "Ordinary scalar scattering produces a standing-wave pattern with a well-defined global phase. In this case the LDOS modulation can vanish along nodal lines, but its phase remains single-valued." (p. 6)

**Internal evidence.** Asserted. It holds for the model's isotropic term alone, where one real function A(r) multiplies the carrier. It does not follow once the demodulated field is a general complex sum of contributions.

**Literature.** Nye and Berry showed that dislocations are expected whenever limited wave trains from one source travel in different directions and interfere, for example in scattering [C-002]. Dutreix et al. observed and modelled 2π-winding dislocations in Friedel oscillations around a hydrogen adatom on graphene, a scalar point potential, with no spin-orbit scattering; the phase comes from the sublattice pseudospin [C-001]. The paper cites that work for its impurity model. Gapped graphene is predicted to keep the dislocations [C-003].

**Alternatives.** Not applicable.

**Standard practice.** Scalar multi-orbital, multi-centre and disordered-potential calculations before excluding scalar scattering (P-14).

A counterexample in three lines: the demodulated field Φ(r) = 1 + a exp(i q1·r) + b exp(i q2·r), from scalar modulations at two wavevectors near Q1D, has isolated zeros with ±2π winding whenever |a| + |b| > 1 and ||a| − |b|| < 1.

**Strongest reading.** A single isotropic, single-orbital scalar scatterer in a simple two-band model gives nodal lines without isolated dislocations.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: p. 6, p. 19–21; C-001; C-002
- **Would settle it:** a scalar-only calculation with the real orbitals, several defects and potential disorder, filtered as the data are.
- **Summary:** Scalar scattering is known to produce phase dislocations, so their presence does not point to spin-orbit coupling.

Headline flag: the abstract's spin-orbit attribution depends on this exclusion.

### C-02: Spin-orbit scattering as most likely mechanism

**Claim (verbatim).** "leaving spin-orbit scattering as the most likely mechanism for the observed phase winding." (p. 6)

**Internal evidence.** The argument is by elimination: scalar scattering (C-01) and band topology (A-05) are set aside. The first step fails and the second is incomplete. No measurement varies spin-orbit strength or spin polarization.

**Literature.** Spin-orbit scattering can be visible in quasiparticle interference in a strongly spin-orbit coupled polar semiconductor [C-004]; this shows possibility in another material, not occurrence here.

**Alternatives.** Multi-orbital (Eu 5d, As 4p) phase structure; anisotropic or extended defects (which the paper's own ED9 shows); several nearby defects; an inhomogeneous potential in the puddles; magnetic scattering from Eu moments; structural and setpoint contributions to the Q1D component that add with a bias-dependent relative phase; noise where A(r) is small. None is tested.

**Standard practice.** Alternatives tested by measurement or full calculation before an attribution (P-5, P-7, P-12).

**Strongest reading.** Spin-orbit scattering from a spin-polarized impurity is one way to obtain dislocation pairs.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** C-01
- **Basis:** paper: p. 6; C-001; C-002
- **Would settle it:** a prediction that differs between spin-orbit and scalar mechanisms (for example a spin-polarized-tip or magnetization-direction dependence) and its measurement.
- **Summary:** No test distinguishes spin-orbit from several scalar or instrumental origins.

### C-03: Model reproduces dislocations

**Claim (verbatim).** "We provide a model which reproduces phase dislocations" (abstract)

**Internal evidence.** Figs. 4b–d and ED6 show dislocation pairs. The spin-orbit amplitude is A2 ∝ tSO² (p↑g↑↑p↑ − p↓g↓↓p↓) (Eq. 16), a difference between spin channels. For a spin-unpolarized (time-reversal symmetric) impurity in the spin-degenerate bands used (Eq. 11, Ĝ ∝ σ0), this difference is zero: Tr[σz S] = 0. The dislocations then vanish for any tSO. The paper notes that Eu is divalent 4f7 (p. 14), so a moment on an Eu interstitial could supply the asymmetry, but it does not state that a spin-polarized impurity is required, that this moment polarizes it, or what values of pJσ, g, EΓ, EX and tSO/t0 give Fig. 4c,d.

**Literature.** In the formalism of ref. 74 the spin-orbit term contributes because the bands there are spin-orbit split with momentum-dependent spinors [C-004]; the paper's bands are not.

**Alternatives.** Not applicable (model result).

**Standard practice.** State the symmetry breaking the effect needs and all parameters (P-15).

**Strongest reading.** With an assumed spin-polarized impurity level, the two-band model gives dislocation pairs.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eqs. 11, 14–16, p. 19–23
- **Would settle it:** state and justify the spin asymmetry (Eu moment, magnetic order), and publish the parameters and code.
- **Summary:** The model's dislocations require an unstated spin-polarized impurity and unreported parameters.

### C-04: Radius of the dislocation pairs

**Check.** Methods give r0 = (2n+1)π/(2(κX+κΓ)) (Eq. 40). For κΓ = κX = κ the first zero is π/(4κ), not "∼2π/κ"; no n is chosen. With the stated EF = 63.6 meV, c = 127 meV nm² and E − EF = 14 meV, κ ≈ 0.78 nm−1, so π/(4κ) ≈ 1.0 nm, 3π/(4κ) ≈ 3.0 nm and 2π/κ ≈ 8.0 nm. Eq. 39 also lacks a factor of 2, which does not move the zeros.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 7, Eqs. 39, 40
- **Would settle it:** state which zero the dislocations sit at and give a scale bar on Fig. 4.
- **Summary:** The radius scales with 1/κ, but the text's 2π/k does not match the derived expression.

### C-05: Extended impurity rotates the dislocations

**Check.** Eq. 48 gives the rotation δ = atan[A′(r0) ts tp/(tSO² B′(r0))] at the dislocation radius r0. Methods define r0 by the vanishing of A (Eqs. 24–25), and in Eqs. 46–47 a zero of the field needs ts²A′ = 0, so A′(r0) = 0 and δ = 0: as written, there is no rotation. A rotation would follow if the imaginary unit in ts² + i ts tp cos θ were kept inside the imaginary-part operation that defines A′, which brings in the real part of H0H0. The physical statement is therefore plausible but not derived.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eqs. 18, 24, 41–48, Fig. ED8d–f
- **Would settle it:** corrected algebra, with the predicted angle compared with the positions in Fig. ED8e,f.
- **Summary:** The printed equations give zero rotation at the dislocation radius.

### C-06: Decay length proportional to tSO/t0

**Claim (verbatim).** "The associated decay length d0 increases monotonically with the relative strength of spin–orbit to scalar scattering, yielding d0 ∝ tSOC /t0" (p. 7)

**Internal evidence.** Fig. ED7c plots the "slope close to the center" in nm−1, which is 1/d0. Read from the plot it is about 5.6, 7.1, 7.9 and 11.0 for tSO/t0 = 0.6, 0.7, 0.8, 1.0 (±0.2). So d0 falls from about 0.18 to 0.09 nm: d0 ∝ t0/tSO along that cut, the opposite of the claim. Along the perpendicular cut (ED7e) the slope falls from about 36 to 26 nm−1, so d0 rises from 0.027 to 0.038 nm: monotonic and roughly linear with an offset, but not proportional (40% for a 67% rise in tSO/t0). This is the authors' best support, and it is the direction closer to the Fig. 4g cuts, which run across the line joining the two slips. Its lengths are, however, about ten times shorter than an exponential fit of Fig. 4h gives (C-07).

**Derivation.** Near a first-order zero the field is Φ ≈ a x − i b y. Then |∇φ| = ab r/(a²x² + b²y²), which along x is (b/a)/|x| and along y is (a/b)/|y|. The divergence is 1/d, not exponential. ln|∇φ| then has local slope −1/d whatever the ratio b/a, so a fitted "d0" equals the distance at which it is fitted. The ratio tSO/t0 enters the prefactor b/a.

**Literature.** That a dislocation is a zero of the amplitude with indeterminate phase is standard [C-002].

**Alternatives.** The different slopes in ED7c,e presumably reflect the fit window, the sampling near the core and the far field.

**Standard practice.** Fit the 1/d core and quote the anisotropy b/a (P-8).

**Strongest reading.** In the model, the gradient profile around the core changes with tSO/t0, oppositely along two directions.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. ED7b–e, p. 7, p. 22
- **Would settle it:** plot d·|∇φ| against d for the model cuts; a constant confirms the 1/d core.
- **Summary:** ED7c shows d0 falling with tSO, ED7e rising but not in proportion, and a phase singularity has no intrinsic exponential decay length.

### C-07: tSOC/t0 ≈ 0.8 from experiment

**Claim (verbatim).** "Fitting the experimental data (Fig. 4h) to an exponential decay, |∇ϕ(d)| ∝ e−d/d0 , yields a characteristic length scale consistent with a ratio of spin–orbit to scalar scattering strengths of tSOC /t0 ≈ 0.8." (p. 7–8)

**Internal evidence.** No d0, fit window, uncertainty or conversion is given. Points read from Fig. 4h (two cuts, about 0.3 nm spacing) were refitted for this review. If "log" is natural: exponential d0 ≈ 0.52 nm (rms 0.31) and 0.38 nm (rms 0.53); a power law d^−m gives m ≈ 1.1 (rms 0.10) and 1.45 (rms 0.44). Restricting to d < 0.8 nm or d > 0.4 nm changes d0 from 0.31 to 0.79 nm (light cut). The light cut is thus close to the 1/d form of a vortex core. If "log" is base 10, d0 ≈ 0.23 and 0.17 nm, and the power law still fits better but with m ≈ 2.5 and 3.3, not 1. The caption says the dashed curve is the calculated quantity, so 0.8 presumably comes from that comparison; no other ratio, fit measure or parameter set is shown against the data.

**Literature.** None applies.

**Alternatives.** The profile reflects the generic core, pixel size and the filter, not a scattering ratio.

**Standard practice.** Stated fit, uncertainty and calibration of the mapping (P-2, P-11). In the model, Eqs. 15–16 give B/A ∝ π (tSO/t0)² times the spin asymmetry, so even a correct anisotropy would fix only that product.

**Strongest reading.** The model curve drawn in Fig. 4h follows the light cut roughly, with the dark cut below it.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** C-06
- **Basis:** paper: Fig. 4h, Fig. ED7c, Eqs. 15–16
- **Would settle it:** a fit of the full two-dimensional core (anisotropy) with independent knowledge of the impurity spin polarization.
- **Summary:** The number rests on an invalid decay-length mapping and an unreported fit.

### C-08: Requires tSO comparable to t0

**Claim (verbatim).** "the emergence of well-defined dislocations requires spin–orbit and scalar scattering amplitudes to be comparable in magnitude, tSO ∼ t0 ." (p. 8)

**Internal evidence.** Fig. ED6 scans tSO/t0 from 0 to 1 for one parameter set: the maps up to about 0.4 look like nodal rings, and distinct dislocation cores are visible from about 0.6. That supports the statement for these parameters. It does not support it as a general requirement: the relative size of the two terms is set by π (tSO/t0)², the spin asymmetry and a Bessel-function ratio (Eqs. 15–19), none of which is varied or reported, and a zero of A + iB sin θ exists at A = 0, sin θ = 0 for any nonzero B.

**Literature.** None.

**Alternatives.** Not applicable.

**Standard practice.** Parameter scan in the quantity that actually controls the result (P-15).

**Strongest reading.** For the parameters of ED6, dislocations are clearly resolved only at the larger ratios.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eqs. 15–23, Fig. ED6
- **Would settle it:** scan spin asymmetry and band parameters, with a noise level that defines "well-defined".
- **Summary:** Shown for one parameter set (distinct cores at larger tSO/t0), not as a general requirement.

### C-09: Spin-orbit scattering as important mechanism

**Claim (verbatim).** "The overall robustness of the observed phase singularities, together with their consistency with the model, indicates that spin–orbit scattering constitutes an important mechanism for the formation of phase slips." (p. 8)

**Internal evidence.** The paper says the data are "considerably more intricate" than the model (p. 8): multiple directions, strong bias dependence. Robustness across bias and field would be expected of any interference or disorder mechanism. The one model-data comparison (Fig. 4e,f) has no scale bar, bias or field.

**Literature.** Scalar mechanisms give the same topological feature [C-001], [C-002].

**Alternatives.** As C-02.

**Standard practice.** A quantitative comparison of positions and their bias dependence with the model's prediction (P-7).

**Strongest reading.** One example region resembles the model's pair of dislocations.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** C-02
- **Basis:** paper: p. 8, Fig. 4; C-001; C-002
- **Would settle it:** predicted against measured singularity positions as a function of bias, compared with a scalar-only model.
- **Summary:** Resemblance in one region and persistence of vortices do not single out spin-orbit scattering.

## Group C summary

- Verdicts: 0 Supported, 4 Partially Supported, 3 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-06
- Registry changes made in this phase: none
