# Methods deep-dive

## Topic 1: 16-port homodyne detection

**What the paper does.** Two spatially filtered channels, pulsed LO, q and p arms, balanced detectors (Methods, p. 11).

**What standard practice requires.** A vacuum-noise (shot-noise) reference that fixes the quadrature unit, and matched or measured efficiencies [C-001].

**Assessment.** The scheme is sound and gives joint quadratures, which is the strength of the experiment. Gap: no vacuum calibration, channel efficiencies, or treatment of pump-off pulses (500 Hz chopper, 50% duty) is described.

**Claims affected.** B-01, B-02, B-04.

**What would close it.** Vacuum traces, efficiencies per channel, the selection rule for chopped pulses.

## Topic 2: delayed correlation analysis

**What the paper does.** Pearson ρ of amplitudes and circular variance of relative phase against a delay in one LO arm (Eqs. 2, 5).

**What standard practice requires.** Repeated delay scans or bootstrap uncertainties, and a test of which field states give the same curve.

**Assessment.** The observables are well chosen, and ρ is insensitive to the unknown optical phase of the delay line. Gap: no uncertainties; scatter at long delay (rms ≈ 0.019) is far above 1/√(7×10⁶) ≈ 4×10⁻⁴. The phase variance measures |⟨e^{iΔφ}⟩|, which follows the two-line spectrum even for a switching mixture.

**Claims affected.** B-02, F-03, D-01.

**What would close it.** Samples per delay, repeated scans, and the alternative-state comparison of Topic 3.

## Topic 3: what the correlations distinguish

**What the paper does.** Argues from Eq. 10 that oscillating ρ implies a coherent superposition, not a mixture (p. 14; Supp. Note 4).

**What standard practice requires.** Comparing the data with each candidate two-mode state [C-002].

**Assessment.** The data exclude switching and thermal light; the argument as written is incomplete. The calculation below (this review, rerun in Phase 7) gives:

| State of modes a, b | ρ(0) | ρ(T/2) | Var oscillates |
|---|---|---|---|
| both present, fixed modulus, unrelated drifting phases | −0.49 | +0.47 | yes |
| independent thermal fields | 0.00 | +0.50 | yes |
| one mode at a time, random switching | −0.20 | −0.20 (flat) | yes |

Setup: L = c·a + s·b + v_L, R = s·a − c·b + v_R with c = cos 0.6, s = sin 0.6, |a|² = |b|² = 4 (in the switching case the one active mode carries |a|² = 8, the same total), v complex Gaussian vacuum noise of variance 1, T = 11.18 ps, mode phase-diffusion time 200 ps, 2×10⁶ shots; L is the delayed arm and b carries e^{−iΔω τ} there; ρ = corr(|L(τ)|, |R|), Var = 1 − |⟨exp i(arg R − arg L)⟩|. The numbers depend on these inputs; the signs and flat/oscillating behaviour do not.

The measured negative ρ(0) with oscillation excludes the second and third rows. The first row is what a coherent superposition of two modes of different energy looks like without a time trigger: the relative phase runs as Δω t with an arbitrary offset. Correlated phase noise of the two modes would change only how fast the envelope decays. The paper's inference from Eq. 10 alone (oscillation implies superposition, not mixture) does not cover the second row, where ρ also oscillates; the sign of ρ does.

**Claims affected.** F-03, F-02.

**What would close it.** Saying that the exclusion of thermal light rests on the negative values of ρ. Comparing the ρ envelope with each mode's g(1) would show whether the two modes' phase noise is correlated (not needed for the claim).

## Topic 4: modelling

**What the paper does.** Stochastic GPE with two reservoirs; parameters per regime; added pump noise and factor k; detection scale λ (pp. 12-13; Supp. Note 3).

**What standard practice requires.** Parameters fixed independently where possible, with the fitted ones declared [C-003].

**Assessment.** The measurement process (vacuum noise added to simulated points) is modelled, which is good practice. Fitted δ, g, J, γ_H, P_R, k mean the period agreement is not independent; J varies 1.7×; histogram offsets disagree; the S set is labelled ΔE = 0.

**Claims affected.** E-01 to E-04.

**What would close it.** A table of independently measured versus fitted parameters.

## Topic 5: coherence-time extraction

**What the paper does.** States in the abstract that the decay measures coherence time; shows 0-50 and 100-200 ps.

**What standard practice requires.** An envelope fit (as the exponential fits of [C-002]) with uncertainty.

**Assessment.** Gap: no time is extracted.

**Claims affected.** D-02, D-03, C-07.

**What would close it.** Continuous delay scan and fit.

## Topic 6: availability

**What the paper does.** Placeholder data link; no code.

**What standard practice requires.** A repository with identifier.

**Assessment.** Gap.

**Claims affected.** F-08.

**What would close it.** Raw quadratures and analysis code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code available | departs | F-08; Topic 6 |
| P-2 | uncertainties stated | departs | C-02, D-03 |
| P-3 | instrument calibration | departs | Topic 1; B-04 |
| P-4 | control without effect | complies | C-03 |
| P-5 | alternatives excluded by measurement | complies (switching and thermal excluded by the sign and oscillation of ρ) | F-03; Topic 3 |
| P-6 | processing steps described | not enough detail to tell | Topics 1, 2 |
| P-7 | robustness and raw data | not enough detail to tell | Topic 2 |
| P-8 | evidence matches abstract | departs | D-03 |
| P-9 | internal consistency | departs | B-06, E-04 |
| P-10 | figures show what text says | departs | E-03 (Supp. Figs. 7-8) |
| P-11 | sample sizes, independent units | departs | B-02 |
| P-12 | scatter fits sample number | departs | B-02; Topic 2 |
| P-13 | vacuum unit, pump-off shots | not enough detail to tell | Topic 1 |
| P-14 | distinguishes independent modes | departs (correlated mode phases not tested; no verdict rests on it) | F-03; Topic 3 |
| P-15 | J, δ independent of data | departs | E-01, E-04 |

## Effect on verdicts

Phases 1-5 changed no verdict through these topics. Phase 7 changed F-01, F-03 and B-06 (see 07_verification.md).
