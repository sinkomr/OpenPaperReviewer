# Group E

### E-01: No frequency dependence at 0 and 1 T

**Check.** Curves from 1 Hz to 1 kHz (0 T) and 95-420 Hz (1 T) overlap in Fig. 6a,b on the normalized scale shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The curves coincide.

### E-02: Peak shifts with frequency

**Claim (verbatim).** "the lower temperature hump/peak shifts towards higher temperature with increasing frequency." (p. 8)

**Internal evidence.** At 2 T (Fig. 6d,e) Tf goes from 2.294 to 2.338 K between 3 and 233 Hz, 44 mK, monotonic over five frequencies; the raw curves of Fig. 6d move the same way. Tf is read from polynomial fits whose range is not given, with no error on Tf (P-8, P-9, P-20). At 2.5 T (Fig. 6c) the main change is that a noisy spike at 4 and 10 Hz is absent at 95 Hz and above.

**Literature.** Not compared with outside work.

**Alternatives.** Fit-window choice, thermal lag during sweeps and curve offsets could produce shifts of tens of mK; none is tested.

**Standard practice.** Raw maxima with uncertainties and fit ranges (P-22).

**Strongest reading.** At 2 T a shift of a few tens of mK is reported from fits; a frequency dependence of amplitude is visible at 2.5 T.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6c-e
- **Would settle it:** Tf(f) with uncertainties from repeated sweeps and stated fit windows.
- **Summary:** The shift is 44 mK and rests on fits with no uncertainty.

### E-03: Glassy cluster state

**Claim (verbatim).** "This frequency-dependent χ′ (T ) behaviour is indicative of a glassy magnetic state, where spins form clusters and exhibit slow magnetic relaxation" (p. 8)

**Internal evidence.** The shift per decade, ΔTf/(Tf Δlog f), computes to 0.010. No χ″, memory, aging or field-cooling history test of glassiness is shown. The 2.3 K feature at 2 T lies at the lower boundary of the phase (Fig. 9a), where the transition is first order.

**Literature.** Mydosh, Spin Glasses, is cited for the criterion but was not opened.

**Alternatives.** Slow motion of domain walls or phase coexistence at a hysteretic first-order transition gives frequency-dependent χ′ without a glass (P-7).

**Standard practice.** Glassiness is normally shown by χ″ and memory or aging.

**Strongest reading.** The ac response near 2.3 K at 2 T may depend weakly on frequency.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 6d, 9a
- **Would settle it:** χ″(T,f) and a memory-effect measurement at 2 T.
- **Summary:** Frequency dependence at a first-order boundary does not establish a cluster glass.

### E-04: Relaxation time

**Claim (verbatim).** "corresponds to the spin relaxation time τ 0 ∼ 1.6 × 10−7 s." (p. 8)

**Internal evidence.** Three parameters (τ0, zν, Tg) come from five points with no uncertainties. The reviewer refitted the five (f, Tf) values read from Fig. 6e by linear least squares of log f on log(Tf/Tg − 1) with Tg held fixed. At Tg = 2.282 K: τ0 = 1.7×10⁻⁷ s, zν = 2.8, reproducing the paper. At Tg = 2.27 K: τ0 = 1.8×10⁻⁹ s, zν = 4.2. At Tg = 2.25 K: τ0 = 4.6×10⁻¹² s, zν = 6.4, with a sum of squared residuals ten times smaller than at 2.282 K (0.0044 against 0.046 in log f). At Tg = 2.20 K: τ0 = 5×10⁻¹⁷ s, zν = 11.5. With Tg free the best fit is at 2.24 K (τ0 ≈ 2×10⁻¹³ s); moving the five Tf values at random within ±1 mK gives a 95 % range of about 10⁻¹⁷ to 3×10⁻¹¹ s for the best-fit τ0. How Tg was chosen is not stated (P-10, P-24).

**Literature.** Cited references [56-58] give the scaling law; the fault is in its application.

**Alternatives.** A canonical spin-glass τ0 fits the same points better than the quoted one.

**Standard practice.** Fix Tg independently or fit all three with covariance (P-3, P-4).

**Strongest reading.** The five points do not determine τ0 within several orders of magnitude.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 6e,f (reviewer refit)
- **Would settle it:** Tf over at least four decades of frequency and an independent Tg.
- **Summary:** Lowering Tg by 1.4 % moves τ0 by over four orders of magnitude and improves the fit.

### E-05: Long τ0 as evidence of a correlated texture

**Claim (verbatim).** "This high relaxation time strongly suggests the presence of correlated spin texture in the system rather than individual spin flips in this particular field window" (p. 8)

**Internal evidence.** The inference rests entirely on τ0 (E-04).

**Literature.** Yang et al. read τ0 = 1.7×10⁻⁵ s in Co7Zn8Mn5 as relaxation of domains or clusters in a spin glass [C-003]; Kindervater et al. study skyrmion fluctuations in paramagnetic MnSi with other techniques and other time scales [C-004]. Neither gives a τ0 that identifies a topological texture.

**Alternatives.** Even a long τ0, if established, would fit domains, clusters or first-order phase coexistence.

**Standard practice.** Identification of a texture needs a structural probe (P-23).

**Strongest reading.** No conclusion about correlated texture follows from these data.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** E-04
- **Basis:** paper: Fig. 6f; C-003; C-004
- **Would settle it:** As for E-04 and D-10.
- **Summary:** The relaxation time is undetermined and would not identify a texture.

## Group E summary

- Verdicts: 1 Supported, 1 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-04
- Registry changes made in this phase: none
