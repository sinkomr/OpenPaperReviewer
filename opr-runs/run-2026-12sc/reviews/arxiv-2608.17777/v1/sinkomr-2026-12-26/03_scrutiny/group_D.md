# Scrutiny, group D: Entropy and phase diagram

### D-01: Absolute entropy map into the superconducting state

**Claim (verbatim).** "Applying the approach to the correlated superconductor Sr2RuO4, we obtain an absolute entropy map across the phase diagram including across phase transitions deep into the superconducting state." (Abstract)

**Internal evidence.** Fig. 9 covers 1 to 4 K and 0 to -0.645 %. At zero strain s(4 K) = 164 mJ mol^-1 K^-1, consistent with γ ≈ 40 mJ mol^-1 K^-2 plus a phonon term. At -0.44 %, s(1 K) = 18.5 plus the integral of c/T from Fig. 10a gives ≈196, matching s(4 K) = 194.5 (a closure of the numerics, not an independent test).

**Literature.** The normal-state part agrees with Ref. [12]: S/T rises from 39.3 to 46.7 at 4.5 K there, against 41 to 48.6 at 4 K here [C-001].

**Alternatives.** An overall scale wrong by a factor near 2 would move the jump at -0.19 % well away from the zero-strain value, assuming the jump barely changes over that range (A-01).

**Standard practice.** P-2: no uncertainty band is drawn.

**Strongest reading.** An entropy surface to 1 K, about 0.3 Tc at the dome maximum.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 9, 10a; C-001
- **Summary:** The map exists from 1 to 4 K and passes a jump-size consistency check; its dependence on outside inputs is judged under A-01.

### D-02: Entropy maximum consistent with earlier work

**Check.** Fig. 9 peaks at -0.454 % (4 K); Ref. [12] Fig. 4 peaks near -0.45 % at 4.5 K with a similar rise of about 19 % in S/T [C-001]. The two share the calibration route.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 9; C-001
- **Summary:** Position and relative height agree with Ref. [12].

### D-03: Quench strongest at the critical strain

**Claim (verbatim).** "This data reinforces the finding that the quenching of entropy within the superconductor Sr2RuO4 is strongest at the critical strain consistent with the superconducting gap being maximized at the Van Hove singularity (VHs)." (Abstract)

**Internal evidence.** At 1 K, s falls from 33 (zero strain) to 18.5 at -0.442 %, while the normal-state value rises with strain above Tc.

**Literature.** Ref. [12] reported the same and argued for a substantial gap near the Van Hove points [C-001].

**Alternatives.** Part of the deficit at fixed T reflects the higher Tc at that strain; the paper words the gap conclusion as 'consistent with', which this does not contradict.

**Standard practice.** A quantitative gap statement would need a model; none is claimed.

**Strongest reading.** The quench is largest near the critical strain.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 9; C-001
- **Summary:** The entropy minimum in strain at 1 to 2.5 K sits near -0.44 % with the largest deficit there.

### D-04: Tc maximum offset from entropy maximum

**Claim (verbatim).** "Indeed the maximum in Tc determined by Eq. 14 occurs at a compressive strain that is approximately 0.01 % smaller than the one at which the maximum in entropy occurs in the data." (Sec. IV A; Sec. V)

**Internal evidence.** Digitized from Fig. 9, the normal-state maximum is at -0.454 % (4 K) and -0.457 % (3.5 K), and the superconducting minima at -0.436 to -0.445 % (1 to 3 K). The curves are flat to within the line width over ±0.01 %. The Tc-maximum criterion is Δ(∂s/∂ε) = 0 at the transition; no plot of this difference, fit or uncertainty is given.

**Literature.** Ref. [12] states that within uncertainty the sign change of the signal above Tc coincides with the Tc maximum [C-001].

**Alternatives.** Temperature dependence of the normal-state maximum, strain inhomogeneity broadening and the filter of C-02 could each move an apparent position by about 0.01 %.

**Standard practice.** P-2, P-9: an uncertainty and a filter-variation test are needed for an offset this small.

**Strongest reading.** The data suggest the Tc maximum lies at slightly smaller compression than the 4 K entropy maximum.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 8, 9; C-001
- **Would settle it:** Plot Δ(∂s/∂ε) along the phase boundary against strain, with uncertainty, for several filter windows.
- **Summary:** The sign of the offset shows in Figs. 8 and 9, but its size has no uncertainty and is at the limit of what the curves resolve.

### D-05: Offset attributed to Fermi-surface anisotropy

**Claim (verbatim).** "We attribute this behavior to Fermi surface anisotropy originating from the Van Hove singularity." (Sec. V; Sec. IV A)

**Internal evidence.** Sec. IV A attributes a linear background to parts of momentum space 'not associated with the VHs'; Sec. V says the anisotropy originates 'from the Van Hove singularity'.

**Literature.** In the text of the arXiv version of Ref. [12] no statement of this offset was found; its figures were not examined for it [C-001].

**Alternatives.** Temperature dependence of the maximum or analysis effects (D-04).

**Standard practice.** P-6.

**Strongest reading.** A background term from other states could shift the entropy maximum.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Secs. IV A, V; C-001
- **Would settle it:** Show the model curve with the offset and its size.
- **Summary:** No calculation is shown here and the stated mechanism differs between Secs. IV and V.

### D-06: No further transition inside the dome

**Claim (verbatim).** "Entropy reconstruction further confirms the absence of thermodynamically significant phase transitions within the superconducting dome." (Sec. V; Sec. IV B)

**Internal evidence.** Sec. IV B says that even a strain-independent transition 'should result in a signature'. A second-order transition has no entropy step, and by Ehrenfest Δ(∂s/∂ε) = -(Δc/T*) dT*/dε, which vanishes when T* does not depend on strain. The elastocaloric data would then show no step at T*, at most a change of slope if Δc varies with strain. A strain-independent part of the feature would sit only in the zero-strain input s(0,T), taken from conventional calorimetry. No noise level or limit on Δc is quoted, and the data stop at 1 K.

**Literature.** Grinenko et al. (preprint) find the muon-spin transition temperature only weakly strain dependent, 1.37 K at 0 GPa, 1.18 K at -0.28 GPa and 0.82 K at -0.79 GPa, the last below this paper's range [C-005]. Li et al. set a limit of a few per cent of the main jump from calorimetry [C-002].

**Alternatives.** A small or weakly strain-dependent transition would leave Fig. 9 unchanged within its smoothing.

**Standard practice.** P-10, P-20: a tier-3 negative needs a stated sensitivity.

**Strongest reading.** No strongly strain-dependent second anomaly of visible size appears in Fig. 8 between 1 and 3.5 K.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Secs. IV A-B, Eq. 14; C-005; C-002
- **Would settle it:** Inject a model second transition into the data and quote the smallest Δc and dT*/dε recovered.
- **Summary:** The strain derivative shows no step at a strain-independent second-order transition, and no detection limit is given.

### D-07: Magnetic entropy jump unchanged on cooling

**Claim (verbatim).** "Within our experimental resolution, we observe no significant change in the temperature normalized entropy jump associated with the magnetic transition upon approaching the superconducting state." (Sec. V; Sec. IV B)

**Internal evidence.** Sec. IV B says the analysis extends to 2 K, but dashed background curves appear only at 4, 3.5 and 3 K. Rough readings at -0.645 % give ΔS/T of about 1.7, 1.7 and 1.5 mJ mol^-1 K^-2, with errors of order ±0.5 from the extrapolation. 'Resolution' is not quantified.

**Literature.** Ref. [12] made the estimate above 4 K [C-001].

**Alternatives.** A change of several tens of per cent could hide in the extrapolation.

**Standard practice.** P-2, P-12.

**Strongest reading.** No large change is visible between 4 and 3 K.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. IV B, Fig. 9
- **Would settle it:** A table of ΔS/T with uncertainties down to 2 K.
- **Summary:** No values or uncertainties are given, and no extrapolation is drawn at 2.0 or 2.5 K.

### D-08: Superconducting entropy below the normal extrapolation

**Check.** The 1 to 3 K curves dip between the two kinks. The text says upward arrows mark these superconducting kinks, while the Fig. 9 caption assigns upward arrows to the magnetic transition and downward ones to superconductivity; the caption matches the figure.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. IV B
- **Summary:** Plain in Fig. 9.

### D-09: Ehrenfest relation as written

**Check.** Differentiating s_s(Tc(ε),ε) = s_n(Tc(ε),ε) gives Δ(∂s/∂ε) = -(Δc/Tc) dTc/dε with Δ = superconducting minus normal for both.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Sec. IV A, Eq. 14
- **Would settle it:** the missing uncertainty or analysis named above.
- **Summary:** Eq. 14 lacks a minus sign if both differences are taken in the same sense; the zero condition is unaffected.

## Group D summary

- Verdicts: 4 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
