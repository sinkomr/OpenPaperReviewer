# Phase 3: Group D, Noise and transport results, interpretation

### D-01: Shot noise on Au

**Claim (verbatim).** "The linear dependence S I (V ) clearly demonstrates the shot-noise behavior" (Sec. VII; Fig. 6(c))

**Internal evidence.** Fig. 6(b) raw detector signal is symmetric in V with a clear cusp, forward and backward overlapping; Fig. 6(c) is linear in |V|, and with linear I-V, linear in |I|.

**Literature.** Expected from S_I = 2eFI coth(eV/2kT) [C-001].

**Alternatives.** A bias-dependent artefact (heating, pickup of the sweep) would not be expected to follow |V| linearly with a thermal rounding; forward/backward agreement argues against delay errors.

**Standard practice.** Met for the qualitative claim.

**Strongest reading.** Current-induced noise linear in bias is observed.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 6(b,c)
- **Summary:** Detector signal and calibrated noise grow linearly with |V| on both polarities.

### D-02: F = 0.61 on gold

**Claim (verbatim).** "the obtained Fano factor F = 0.61 is considerably sub-Poissonian" (Sec. VII)

**Internal evidence.** Recomputed from Fig. 6: at -18.5 mV, I = 14.0 nA, 2eI = 4.49e-27 A^2/Hz and S_I = 2.76e-27, ratio 0.61. No uncertainty is given. Residuals on the negative branch are correlated (about 10 % low near -9 mV).

**Literature.** A clean Au junction is expected to give F = 1 [C-001, C-003, C-004].

**Alternatives.** Calibration gain error; contamination or double junction; pinhole-like or parallel conduction. The paper argues for the second and tests none.

**Standard practice.** An uncertainty and a gain check (P-2, P-11).

**Strongest reading.** The calibrated data have slope 0.61 x 2eI. Whether the current noise of the junction is really that far below Poisson depends on the untested absolute calibration.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 6(a,c); C-003
- **Would settle it:** Same as C-05.
- **Summary:** 0.61 is what the processed data give; that the junction is sub-Poissonian is not established without a validated gain.

### D-03: F = 0.78 on Bi2212

**Claim (verbatim).** "The calibrated noise is fitted with an effective Fano factor F = 0.78, again somewhat below the Poissonian value (F = 1)." (Sec. VII; Fig. 7(c))

**Internal evidence.** At I = 3.5 nA, S_I = 8.8e-28 and 2eI = 1.12e-27 A^2/Hz give 0.785; at -2.8 nA about 0.80. Six series overlap. No uncertainty is given.

**Literature.** Massee et al. report F = 1 within a few percent outside the gap on Bi2212 [C-003]; the paper does not compare.

**Alternatives.** As D-02. Sample differences could matter, but tunnelling through a vacuum barrier should be Poissonian.

**Standard practice.** A gain check and an uncertainty (P-2, P-11).

**Strongest reading.** An effective slope of 0.78 x 2eI in the calibrated data; the absolute value is not validated.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 7(c); C-003
- **Would settle it:** Same as C-05, then F on Bi2212 with a clean tip.
- **Summary:** The fit is reproducible from the figure, but its absolute value rests on the same untested calibration.

### D-04: Junction stability on Bi2212

**Check.** Fig. 7(a,b): six I-V and dI/dV traces overlap, gap peaks near +/-43 mV. The data are after trace rejection (C-03), whose rejected fraction is not given; 6 x 1000 s is 1.7 h.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Six traces and their derivatives overlap closely.

### D-05: Linear noise across the gap

**Check.** Fig. 7(c) shows S_I proportional to |I| within scatter on both polarities [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** S_I against I is a straight V while I-V is strongly nonlinear.

### D-06: d-wave explanation

**Check.** G/G0 of about 2e-4 suppresses second-order Andreev processes and d-wave nodes supply subgap single-particle states. No calculation is given; this is the expected behaviour.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** In a weak tunnel junction with nodal quasiparticle states, single-particle tunneling is expected to dominate.

### D-07: Double-junction explanation

**Claim (verbatim).** "We attribute this reduction to the effect of contamination at the tip apex, which results in a double-tunnel-junction (DTJ) behavior." (Sec. VII)

**Internal evidence.** No tip treatment, tip exchange, resistance dependence, or Coulomb feature is reported. A series junction giving F = 0.61 or 0.78 by F = (1+r^2)/(1+r)^2 needs r = 0.36 or 0.14, that is 27 % or 13 % of the bias across the second barrier (my estimate, two-resistor model). Au I-V is linear through zero with no blockade.

**Literature.** The double-barrier range 1/2 to 1 is correct [C-001]; reported STM nanoparticle junctions showed Coulomb-blockade I-V [C-001]. Tikhonov et al. suggest a pinhole for F = 0.6 in a planar junction [C-002].

**Alternatives.** Calibration gain error (C-05); parallel or pinhole conduction; inaccurate R or T. None is excluded.

**Standard practice.** Change of F after cleaning or replacing the tip, or at several junction resistances (P-5).

**Strongest reading.** A double junction could produce such values; it is one hypothesis.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. VII, Figs. 6(a), 7(c); C-001
- **Would settle it:** F against junction resistance and tip condition, after the gain check of C-05: an F that returns to 1 with a cleaned tip would support the explanation, an F that stays at 0.6-0.8 on every tip would falsify it.
- **Summary:** No measurement tests the double junction against a calibration error or another conduction path.

### D-08: Double-barrier Fano range

**Check.** Blanter and Buttiker, Eq. (78): the double-barrier Fano factor varies between 1/2 (symmetric) and 1 (very asymmetric) [C-001]; this is without Coulomb interaction.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The review cited gives F between 1/2 and 1 for a double barrier.

### D-09: Whether F matters

**Claim (verbatim).** "the exact value of the Fano factor is not important for local noise spectroscopy as long as the tunnel transport remains elastic [14]" (Sec. VII)

**Internal evidence.** The sentence is used to set aside the unexplained F.

**Literature.** Tikhonov et al. infer the distribution as f(eV) = 1/2 - (1/F) d(k T_N)/d(eV) and say knowledge of the junction's Fano factor allows this [C-002]. A junction with F = 0.6 still worked as converter, with smaller sensitivity [C-002].

**Alternatives.** F taken in situ, with the conductor unbiased, calibrates itself: a constant gain error multiplies F and the noise temperature alike and cancels in their ratio. A tip or junction that changes between reference and measurement would not cancel. The paper takes F from the junction it measures (Figs. 6(c), 7(c)), and six series over about 1.5 h agree (Fig. 7).

**Standard practice.** A stated procedure for determining F at each location.

**Strongest reading.** F need not equal 1, but must be measured at the point of use and stay stable; elasticity alone is not enough. This is a caveat the cited method [14] already builds in.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. VII, Fig. 7; C-002
- **Would settle it:** A reference noise curve at each tip position with the conductor unbiased, with its stability shown.
- **Summary:** F need not be 1, but it must be measured in situ and stable, as the cited method requires.

### D-10: Linearity and inelasticity

**Claim (verbatim).** "The fact that the shot noise dependence remains linear up to voltages on the order of 100 mV in Fig. 7(b) clearly shows that inelastic processes are absent." (Sec. VII)

**Internal evidence.** The data are linear to about 80 mV (the panel is 7(c), not 7(b)). Linearity of S_I in I is not a test of elasticity.

**Literature.** For a double barrier the Fano factor is the same for coherent and fully incoherent transport, and master-equation work finds it unchanged by strong inelastic scattering in the well [C-001, Eq. (78) and Sec. V]; the authors of that review note there is no consensus for all models. A single weak barrier gives Poissonian noise set by the current.

**Alternatives.** Inelastic tunneling with one electron per event also gives S_I = 2eFI. Linearity would argue against an inelastic channel that changes the noise per unit current, not against energy relaxation, which matters for recovering a distribution through a double junction.

**Standard practice.** A spectroscopic test, such as d2I/dV2 or the energy-resolution test of [14].

**Strongest reading.** The noise is proportional to current up to 80 mV; no statement about inelasticity follows.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 7(c); C-001
- **Would settle it:** A measurement sensitive to energy relaxation, for example recovery of a known nonequilibrium distribution through this junction.
- **Summary:** Linear noise is expected for a tunnel or double junction with or without inelastic processes.

## Group D summary

- Verdicts: 5 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
