# Group B: Vorticity field and its decay

### B-01: spatially structured vorticity field

**Check.** Fig. 2(b) shows two lobes of |omega| beside the source, the symmetry a point force requires (zero on the axis of motion).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2(b)
- **Summary:** A structured conditional vorticity is shown.

### B-08: decay slower than unsteady Stokes predicts

**Claim (verbatim).** "that decays far more slowly than predicted by unforced unsteady-Stokes dynamics." (Abstract)

**Internal evidence.** The measured quantity is not a field left after forcing stops. Source and tracer displacements are taken over the same window [t0, t0+t] and divided by t (p. 7). No time separates the source's motion from the response. The paper's own model (Eqs. 3-4) likewise forces the fluid up to time t, so "unforced" dynamics is not its comparison either.
Calculation, assuming jointly Gaussian displacements (Fig. 3(b) shows the linearity this implies): <tracer displacement | source displacement d> = [D12(r,t)/M(t)] d, so the conditional velocity is k(r,t) d/t with k = D12/M, D12 the pair cross-covariance and M the one-axis mean-squared displacement. Memoryless instantaneous Stokes coupling gives D12 ~ t, M ~ t, k constant, hence vorticity ~ t^-1. So a slow decay compared with t^-3/2 follows from the definition alone.
The departure from t^-1 is the change of k(t) = omega t/d. From Fig. 3(a) with d = 0.125 sigma, k rises from 0.037 to about 0.077 per sigma (1.6 sigma) and then levels off. This equals what M(t) does at short times: with the paper's M ~ t^0.86, and if D12 ~ t, omega ~ t^-0.86.
The fluid's vorticity diffusion time at r = 1.6 sigma is r^2/nu ~ (3.5 um)^2 / (1e-6 m^2/s) ~ 12 us, 4000 times shorter than the shortest lag.

**Literature.** The abstract of [C-008] reports that the time-integrated field around a Brownian particle has the steady-flow form. Correlating pairs of thermal displacements is the basis of two-point microrheology [C-002].

**Alternatives.** Memoryless Stokes coupling divided by the lag (above; a Stokeslet from a sphere moving at d/t gives 0.039 and 0.012 s^-1 at 1.6 and 2.9 sigma at 0.93 s, 2 to 4 times the data): not excluded; no measurement or simulation in the paper tests it. The Langevin control removes all coupling, so it cannot separate memory from instantaneous coupling.

**Standard practice.** A relaxation claim needs a lagged correlation: tracer velocity in a later, non-overlapping window against the source displacement (P-11).

**Strongest reading.** The conditional mean tracer velocity, averaged over a window t during which the source moves a fixed distance, falls more slowly than t^-3/2 as t increases.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: p. 7, Fig. 3(a); C-008
- **Would settle it:** Compute <u_tracer(t0+tau) | source displacement in [t0, t0+dt]> for non-overlapping windows; memory predicts a resolvable power-law tail in tau, instantaneous coupling predicts none beyond the particle's own velocity correlation.
- **Summary:** The same-window average contains 1/t by construction and is not a post-forcing decay.

### B-02: power law t^-0.8

**Claim (verbatim).** "At a fixed r, ⟨ωexp (r, t)⟩ decays as a power law, ⟨ωexp (r, t)⟩ ∝ t−0.8 ." (p. 2)

**Internal evidence.** Digitized Fig. 3(a) (ten lags, 0.046-2.33 s). Weighted fits, error bars read by eye: exponent -0.78 +/- 0.03 (1.6 sigma) and -0.80 +/- 0.08 (2.9 sigma) over all points. But over 0.046-0.32 s it is -0.68 +/- 0.05 and over 0.47-2.33 s -1.02 +/- 0.15 (1.6 sigma); 2.9 sigma gives -0.73 +/- 0.14 and -0.91 +/- 0.31. The points at both ends of the 1.6 sigma curve lie below the dashed line.
No exponent uncertainty or fit is reported.

**Literature.** Localization error adds a constant to M(t) and produces apparent subdiffusion [C-001].

**Alternatives.** omega = k d/(t + tau), the form expected from a position error eps in M = 2Dt + 2 eps^2 (tau = eps^2/D), with no memory: fitted tau = 0.058 s at 1.6 sigma and 0.052 s at 2.9 sigma, chi^2 0.8 and 0.2 against 12 and 1.1 for pure t^-0.8 (10 points each, one more free parameter). Only the 1.6 sigma data discriminate. tau = 0.055 s with D = 0.01 sigma^2/s means eps ~ 0.023 sigma ~ 50 nm, a hypothesis to test, not a measured value.

**Standard practice.** Exponent with uncertainty and fit range; localization error measured (P-2, P-9).

**Strongest reading.** The conditional vorticity falls with lag with a mean log slope near -0.8 over 0.05-2 s; a single power law is not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(a); C-001
- **Would settle it:** Error measured on immobilized particles, subtracted from M(t), and k(t) = omega t/d replotted; a flat k(t) would mean plain t^-1.
- **Summary:** Local slope steepens from about -0.7 to -1; at 1.6 sigma a noise-offset 1/(t+tau) fits better.

### B-03: comparison with t^-3/2

**Claim (verbatim).** "This ultraslow decay stands in stark contrast to the t−3/2 behavior predicted by the unsteady Stokes equation, ∂t ω = ν∇2 ω" (pp. 2-3)

**Internal evidence.** As a theory statement the exponent is right for one case, the one Fig. 3 names (an "unforced unsteady Stokeslet"). With the paper's G0, a point impulse gives vorticity ~ dG0/ds ~ t^-5/2, and a steady Stokeslet switched off at t = 0 gives the integral of that from t to infinity, ~ t^-3/2 (calculation). The measured quantity is neither: source and tracer move over the same window, so the forcing has not ceased (B-08). The paper's own model (Eqs. 3-4) also integrates the source forcing up to time t. The memoryless reference for a same-window average is about t^-1.

**Literature.** Standard Green-function calculation; no outside source needed.

**Alternatives.** As B-08: the difference between the two slopes need not reflect any slow relaxation.

**Standard practice.** The benchmark must describe the same quantity and forcing (P-6).

**Strongest reading.** The plotted slope differs from that of a Stokeslet decaying with no forcing; the two quantities are not comparable.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** B-08
- **Basis:** paper: p. 4 (Eqs. 3-4), Fig. 3 caption, p. 7
- **Would settle it:** A reference curve computed by passing a memoryless coupled-Brownian model through the same conditioning.
- **Summary:** t^-3/2 describes unforced decay; the plotted same-window average is forced throughout, so the contrast shows nothing about vorticity relaxation.

### B-04: vorticity sustained by thermal fluctuations

**Claim (verbatim).** "vorticity in this Brownian suspension is not a fleeting byproduct of individual particle displacements; it exhibits pronounced spatiotemporal correlations that appear to be sustained by the thermal fluctuations of the suspension itself." (p. 2)

**Internal evidence.** No temporal correlation of the vorticity is measured: Fig. 3(a) is a function of averaging window, not of delay. Spatial correlation is shown (Figs. 1-2).

**Literature.** [C-008] and [C-002] indicate that window-integrated responses of this kind follow from ordinary coupling.

**Alternatives.** Each window's flow is produced concurrently by that window's particle forces; nothing needs to persist or be regenerated. Not excluded.

**Standard practice.** P-4, P-11.

**Strongest reading.** Spatially correlated, instantaneous hydrodynamic coupling of Brownian particles.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** B-08
- **Basis:** paper: p. 7, Fig. 3(a); C-008
- **Would settle it:** The lagged correlation of B-08.
- **Summary:** No delay is measured, so persistence or regeneration is not shown.

### B-05: vorticity linear in source velocity

**Claim (verbatim).** "This conditional analysis reveals a clear linear relationship: larger source particle velocities produce proportionally stronger vorticity fields" (p. 3)

**Internal evidence.** Fig. 3(b): at t = 0.93 s the 1.6 sigma data rise from 0.0035 to 0.045 s^-1 over u = 0.03 to 0.51 sigma/s, a slope near 0.086 per sigma; 2.9 sigma near 0.035. Linear within error bars, and consistent with Fig. 3(a) (0.0107 at u = 0.134).

**Literature.** Linear response of Stokes flow.

**Alternatives.** It is also the linear regression property of jointly Gaussian displacements; both predict it.

**Standard practice.** Adequate.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3(b)
- **Summary:** Fig. 3(b) is linear within its error bars.

### B-06: particle motion generates coupled flows

**Check.** Figs. 1-3 show correlated tracer motion with the source; consistent with established hydrodynamics.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 1-3
- **Summary:** Ordinary hydrodynamic coupling, seen in the data.

### B-07: robustness by subsampling

**Check.** The evidence is in Fig. S3, not supplied.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 2
- **Would settle it:** Supplemental Fig. S3.
- **Summary:** Subsampling figure not available.

## Group B summary

- Verdicts: 3 Supported, 1 Partially Supported, 3 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-08
- Registry changes made in this phase: B-01 split: the spatial part stays B-01, the decay comparison is new claim B-08
