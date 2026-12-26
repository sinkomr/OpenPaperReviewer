# Group A: Samples, grain-size statistics and grain decoupling

### A-01: Phase purity by XRD

**Check.** Fig. S4a shows indexed P63cm reflections for the 10^-2 and 10^1 K/min samples with no extra peaks visible at the plotted scale (p. 14). XRD detects secondary phases only above a few percent, which is the usual limit for this check and adequate for a "phase-pure" statement of the kind made.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** XRD of two samples shows only P63cm reflections.

### A-02: Microstructure unchanged across cooling rates

**Claim (verbatim).** "The experiments are designed such that the crystal structure and overall microstructure remain unchanged across all cooling rates (Fig. S4), excluding structural variations as the origin of the observed scaling behaviour." (p. 4)

**Internal evidence.** Fig. S4 (p. 14) shows XRD and one SEM micrograph each for 10^-2 and 10^1 K/min; the text of S4B says samples were characterized "under representative slow and fast quench conditions", and the caption states the grain size is "approximately independent of the cooling rate" with no numbers. The microstructure is set at 1750 K for 24 h (Fig. S3) before every cooling run, which makes large changes at 1430 K unlikely.

**Literature.** Ref. [31] reports that "the chemical and mechanical quality of the samples may change with R" and that batches of the same material differ by up to a factor of four in vortex density at one rate [C-002]. The time near Tc differs by a factor of about 1000 between 10^-2 and 10^1 K/min (about 67 h against 4 min within ±20 K).

**Alternatives.** Pellet-to-pellet grain-size variation, rate-dependent stoichiometry, oxygen content, microcracking and strain relaxation (all of which could alter vortex density at fixed grain size). The paper does not test them; the EBSD distribution comes from one map of one sample.

**Standard practice.** Report grain-size statistics for each sample imaged by PFM (P-28, P-6); replicate pellets (P-20).

**Strongest reading.** Two of four samples (the extremes) show similar grain morphology and the same crystal structure; grain-size equality for all four, and absence of rate-dependent chemical change, are not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S4, Suppl. S4B p. 14; C-002
- **Would settle it:** grain-size distributions (EBSD or SEM) for all four cooled samples and for replicate pellets.
- **Summary:** microstructure checked qualitatively at the two extreme rates only.

### A-03: Grain-size distribution

**Check.** Fig. 2b shows a unimodal histogram (1 µm bins) with a log-normal curve; the curve overshoots the bars for L above about 22 µm and agrees near the peak to about 5%. The numbers are internally consistent: for ⟨ln L⟩ = 2.60 and σ_ln L = 0.44 a log-normal has mean exp(2.60 + 0.44²/2) = 14.8 µm and standard deviation 14.8 × sqrt(exp(0.44²) − 1) = 6.9 µm, matching 14.9 and 7.0 µm. The definition of L (equivalent diameter or other), the origin of ±0.2 µm (the standard error of the mean from 8894 grains would be about 0.07 µm) and the fit procedure are not stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** histogram and log-normal parameters are mutually consistent; L is not defined.

### A-04: Random grain orientation

**Check.** Fig. 2a is an inverse-pole-figure map with colours spread over the whole triangle and no visible texture; no pole figure or texture index is given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 2a shows no visible texture.

### A-05: Grains act as decoupled subsystems

**Claim (verbatim).** "the trimerization order parameter vanishes at the grain boundaries, confirming that each grain acts as an effectively decoupled system during the ferroelectric phase transition" (p. 4)

**Internal evidence.** Fig. 3a-d show the room-temperature domain pattern with white lines on grain boundaries; the pattern is evidence about the final state after the transition. It does not show how the correlation grew during the quench, which is what Dirichlet boundary conditions are assumed to control.

**Literature.** Ref. [25] reports that domain walls "do not cross the grain boundaries" in the same material [C-003]; it also attributes the pattern to strain-driven vortex/anti-vortex annihilation, including at grain boundaries, a different mechanism from decoupled critical dynamics.

**Alternatives.** Strain-mediated coupling between neighbouring grains (thermal-expansion anisotropy); annihilation at boundaries after the transition; both leave a pattern that stops at boundaries.

**Standard practice.** An ordinary test is whether vortex or domain patterns in neighbouring grains are correlated, or a comparison with isolated single grains.

**Strongest reading.** The room-temperature domain pattern is confined within grains, as [25] reports; decoupling during the transition is plausible and not directly tested.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a-d, p. 5; Fig. 2a; C-003
- **Would settle it:** a correlation analysis of vortex positions or domain orientation across boundaries, or a quench of isolated single crystals of grain-like size.
- **Summary:** the pattern stops at grain boundaries; decoupling during the transition is not tested.

## Group A summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02, A-03, A-05
- Registry changes made in this phase: none
