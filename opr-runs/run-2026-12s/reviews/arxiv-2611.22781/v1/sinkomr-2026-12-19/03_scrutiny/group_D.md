# Group D: Relaxation, aging and power-law exponent

### D-01: Steps at the halts

**Check.** Fig. 4: the ZFC curve measured with 1 h halts at 10, 15, 20 and 25 K shows a rise at each halt (about 0.01 to 0.04 emu/g, read ± 0.01), relative to the continuous ZFC reference. Visible and as stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 4 shows a step at each halting temperature.

### D-02: Steps show glassy dynamics

**Claim (verbatim).** "showing the time evolution and glassy dynamics of this system below Tf" (Sec. III.D.1, p. 5)

**Internal evidence.** An isothermal rise of M during a halt in field shows slow relaxation. Any system with a distribution of relaxation times (spin glass, cluster glass, blocked particles, domain-wall creep) does this; C-001 shows it for non-interacting superparamagnets. The observation is slow relaxation, not a glass-specific property.

**Literature.** C-001.

**Alternatives.** Blocked clusters; domain-wall pinning.

**Standard practice.** Relaxation alone is not specific (P-8, P-13).

**Strongest reading.** Slow relaxation below Tf.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Depends on:** D-01
- **Basis:** paper: Fig. 4; C-001
- **Would settle it:** Not needed beyond the later memory tests.
- **Summary:** The steps show slow relaxation, which is not specific to glasses.

### D-03: Stretched-exponential fit values

**Check.** Fig. 5(a), read: tw = 100 s: M rises 0.0432 → 0.0452 emu/g; tw = 5000 s: 0.0450 → 0.0467 (± 0.0003). Quoted Mg = 0.002 (both), M0 = 0.045 and 0.047: agree with the plotted ends (rise 0.0020 and 0.0017; end values 0.0452 and 0.0467). τ = 2797 and 3411 s, β = 0.35 and 0.354 are plausible for the curves shown, but come with no uncertainty; four parameters are fitted over a window (to 1.5×104 s) that is about five τ. Note that M at tw = 5000 s begins 0.0018 emu/g above the tw = 100 s curve, as large as the whole relaxation amplitude (Mg).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Quoted fit values agree with the plotted curves; no uncertainties are given.

### D-04: β matches glassy systems

**Check.** β = 0.35 is within the 0 to 1 range for a distribution of barriers; the match to [53, 54] rests on sources I did not open, from recollection that β of about 0.3 to 0.6 is typical (Low).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Summary:** β = 0.35 is a typical stretched-exponential value; cited sources unopened.

### D-05: The system ages and retains memory of tw

**Claim (verbatim).** "This denotes that the system is in non-equillibrium state, which continuously ages below the freezing temperature and retains a memory of the waiting time." (Sec. III.D.2, p. 6; Fig. 5b; Conclusion)

**Internal evidence.** (1) The S(t) in Fig. 5(b) is shown for one waiting time, tw = 3000 s, with a maximum at 3000 s. One waiting time cannot show that the maximum follows tw. (2) For the stretched exponential of Eq. 5, S = dM/d ln t = Mg β x e^(−x), x = (t/τ)^β, which has its maximum at t = τ whatever tw is. The paper's own fits give τ = 2797 and 3411 s for tw = 100 and 5000 s, so a maximum at about 3000 s is what Eq. 5 gives with the fitted τ, not evidence of a tw-matched maximum. (3) The fitted τ changes by a factor 3411/2797 = 1.22 for a 50-fold change of tw; as a power law that is μ = ln 1.22/ln 50 = 0.05. The standard spin-glass account has the relaxation maximum near tw and an effective-time exponent μ of 0.8 to 0.9, with μ = 0 meaning no aging (C-006); a ratio of about 28 would be expected for μ = 0.85. The comparison is rough because the stretched-exponential τ is not the effective age. (4) The two curves differ in level by 0.0018 emu/g, as large as the relaxation amplitude (0.002), and Fig. 5(b)'s inset shows M(t)/M(0) rising 30% while Fig. 5(a) shows 4 to 5%: it is unclear how M(0) is defined (Q-7). (5) The source on superparamagnets (C-001) finds the S(t) maximum near tw also for non-interacting particles, so even a tw-following maximum would not be specific.

**Literature.** C-006 (spin glasses: maximum near tw, μ = 0.8 to 0.9); C-001 (superparamagnets also).

**Alternatives.** A fixed distribution of relaxation times without aging (S maximum at τ regardless of tw); run-to-run offsets.

**Standard practice.** Several waiting times, S(t) maximum against tw, scaling t/tw^μ (P-26). One tw shown.

**Strongest reading.** The system relaxes slowly and non-exponentially at 5 K (D-03). A tw dependence is hinted at by the shift in M0 and a 22% change in τ, but aging is not demonstrated.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Depends on:** D-03
- **Basis:** paper: Fig. 5(a), Fig. 5(b), p. 5 fits; C-006
- **Would settle it:** ZFC relaxation at several waiting times (for example 10², 10³, 10⁴ s) with S(t) maximum against tw.
- **Summary:** Non-equilibrium relaxation is shown; aging is not: one tw, τ differs by 22% for a 50-fold tw change, S(t) maximum at τ is built into Eq. 5.

### D-06: TRM exponents

**Check.** Fig. 6 legends: n = 0.86 (5 K), 0.865 (10 K), 0.853 (15 K) from the magnetization fits, and 0.86 and 0.85 from the W(t) line fits at 10 and 15 K: as stated in the text. The W(t) is curved below log t ≈ 2.5, so the linear fit covers only the later part (about 3×10² to 2×10⁴ s). No uncertainties. The values are below 1; the source of the exponent model, as summarised in C-002, states that Ulrich et al. read n ≥ 1 as a signature of spin-glass behaviour (not opened directly).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6
- **Summary:** The quoted n values match the Fig. 6 legends; no uncertainties.

### D-07: n independent of T and field

**Check.** n = 0.853 to 0.869 over 5 to 15 K and 25 to 50 Oe: a spread of 0.016, about 2%. No uncertainty is given, but the values agree to within what a fit of this kind usually resolves. The range is narrow (5 to 15 K is T/Tf = 0.11 to 0.33; two fields).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Depends on:** D-06
- **Summary:** n varies by about 2% over 5 to 15 K and 25 to 50 Oe.

### D-08: Constant n signals a canonical spin glass

**Claim (verbatim).** "This is a signature of a canonical spin glass, in contrast to cluster spin glass , where n changes with changing the temperature and field [56]." (Sec. III.D.3, p. 6)

**Internal evidence.** Only D-07: n is constant at 0.85 to 0.87 over 5 to 15 K and two fields. The model (Eq. 6) is one for interacting magnetic nanoparticles (the paper says so on p. 6), which is the cluster-glass picture.

**Literature.** The source [56], read as the preprint (C-002), reports a cluster-like phase-segregated manganite in which n ≈ 1 at 0.2 T* and rises with T to 1.50 at 0.72 T*; it says n is not constant "in opposition to a true spin-glass". So the qualitative contrast is in the source. But it reports n at only two temperatures: n = 1.01(1) at 0.2 T* and n ≈ 1 for fields from 10 to 200 Oe there, then 1.24 at 0.69 T* and 1.50 at 0.72 T*; nothing between. The present data stop at T/Tf = 0.33, so the source does not show that its cluster system departs from a constant n anywhere in the window the paper probes (T* of the source and Tf of this paper are not the same quantity, so the mapping of 0.2 T* to 0.2 Tf is approximate). The source also reports Ulrich's reading of n ≥ 1 as the spin-glass signature, while the present n are 0.85 to 0.87.

**Alternatives.** A cluster glass tested only at low T/Tf and low field gives n ≈ 1 independent of field in the same source, so a constant n over a low-T window is not shown to separate the two classes.

**Standard practice.** Test at several T/Tf up to about 0.7 and with a known cluster-glass or canonical reference (P-6, P-25, P-29). Not done.

**Strongest reading.** n is nearly constant between 5 and 15 K. That does not discriminate canonical from cluster glass in this T range.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Depends on:** D-07
- **Basis:** paper: Fig. 6, p. 6; C-002
- **Would settle it:** n from TRM at T/Tf up to 0.7, with a reference spin glass and cluster glass measured the same way.
- **Summary:** Constant n over T/Tf ≤ 0.33 lies below the range where the cited cluster system is reported to change, so it does not identify a canonical spin glass.

## Group D summary

- Verdicts: 5 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03, D-07, D-08
- Registry changes made in this phase: none
