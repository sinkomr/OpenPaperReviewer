# Phase 3: Group C, Locality and spatial structure

### C-01: Two distinct processes within nanometer volumes

**Claim (verbatim).** "At 558 K most positions require two components, so the relaxation within nanometer-scale volumes consists of two distinct processes rather than one process." (Abstract; V, p. 8)

**Internal evidence.** The inference goes from "BIC prefers two KWW" to "two processes". A preference for two stretched exponentials (six parameters) over one shows the decay shape, not that there are two physical processes.

**Literature.** The macroscopic two-step decay of [9] is in stress relaxation below Tg (C-001) and does not test local coexistence.

**Alternatives.** Each probed volume is a column about 0.8 nm wide and 50-60 nm long, and each correlation function averages about 1100 s during which the structure changes (tau_V = 346 s, SM III B). Sequential changes of one process, stacking along the beam, drift and beam effects are all consistent with the fits. A single decay over a plateau could account for some two-component positions, though not for most: in Fig. 3(e) most slow times are close enough to the window for the slow term to decay, and Fig. 1(b) shows a visible two-step curve. The paper states the stacking and alternation possibilities itself (IV) but the abstract and conclusion do not carry them.

**Standard practice.** A demonstration would use a free-baseline null, drift and dose controls, and a test separating time-variation from coexistence (P-6). (items P-6, P-8, P-14, P-15, P-16, P-18, P-19)

**Strongest reading.** At 558 K most probed columns have time-averaged decays that one KWW with a near-zero baseline describes significantly worse than two.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: III A; IV; SM I-III
- **Would settle it:** Fits within short time segments at several dose rates on a drift-corrected series, a free constant in both models, and a test of projection.
- **Summary:** The data show non-single-KWW decay in a column-and-time average, not two distinct coexisting processes.

### C-02: Lateral locality below 1 nm

**Claim (verbatim).** "The two-component relaxation therefore occurs within volumes less than a nanometer wide in the lateral direction." (IV, p. 6)

**Internal evidence.** Extended two-component domains rule out two-component points arising only at boundaries of large one-component regions. Drift is not mentioned, but the paper's own data bound it loosely: at 533-553 K the fluctuation maps stay correlated over more than the observation time (tau_V 1100-4800 s, SM III B), and at 558 K the maps of the two halves correlate at rho = 0.44 (SM III C), which drift of many nanometres would destroy.

**Literature.** Zhang et al. used rigid alignment to correct drift in long series (C-002).

**Alternatives.** Drift of about a probe width over 1100 s, which these checks do not exclude, would give each scan point the history of neighbouring places.

**Standard practice.** Report measured drift and align frames (P-14). (items P-14, P-18)

**Strongest reading.** The two-component decays are not a boundary effect between regions much larger than the probe; the lateral scale is of order a nanometre.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: II; IV; SM III B; SM III C
- **Would settle it:** Drift measured from HAADF or diffraction frames, and reanalysis after alignment.
- **Summary:** Large domains are excluded and large drift is unlikely, but the sub-nanometre figure needs a drift measurement.

### C-03: Not a result of stacking along the beam

**Claim (verbatim).** "This suggests that the two-component relaxation is not a result of stacking but is local along the beam direction as well." (IV, p. 6)

**Internal evidence.** At 533 K the fraction is 0.64-0.79 and median f 0.23-0.39 without trend (Fig. S2). SM I argues that stacking would change the fraction and the spread of f with thickness, and itself calls the test supporting evidence only: slow times unresolved, no false-positive rate at this temperature, thickness from HAADF intensity, spatial autocorrelation ignored.

**Literature.** None.

**Alternatives.** If dynamic domains are about 1-3 nm, even 15 nm of foil stacks several of them, so the fraction saturates and no trend in it is expected. The spread of f should still narrow with more stacked regions (roughly as one over the square root of their number, a factor near 2 from 15 to 65 nm for independent regions); Fig. S2(d) shows no such narrowing, which counts against this, but the spread at 533 K, with the slow time unresolved, may be dominated by fit scatter.

**Standard practice.** A thickness series reaching the domain size, at a temperature where both times are resolved, with a stacking model for the expected trend. (items P-18)

**Strongest reading.** A fixed-thickness surface layer as the sole source of the fast component is disfavored, and so is stacking of a few large regions.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: SM I; Fig. S2
- **Would settle it:** Forward model of stacked domains predicting fraction and f against thickness, compared with data down to a few nm.
- **Summary:** The 533 K thickness test, which the paper calls supporting only, cannot exclude stacking of regions much smaller than 15 nm.

### C-04: Spatial heterogeneity of two-component relaxation

**Claim (verbatim).** "Fig. 3 directly shows that the two-component relaxation itself is spatially heterogeneous at the nanometer scale." (III B, p. 4)

**Internal evidence.** Neighbor correlations 0.40 (f), 0.63 (log tau_slow), 0.83 (V); about zero after shuffling. Split-half f maps have Spearman 0.03, 0.02, 0.01 (SM III C), which the paper attributes to real change of f, by a bound that assumes independent errors (see E-05).

**Literature.** None.

**Alternatives.** With a 0.8 nm probe and 0.27 nm step, neighboring Gaussian probes overlap by about exp(-d^2/4 sigma^2) = 0.85 (sigma = 0.34 nm), so the neighbor correlation shows that fits depend on the probed volume but does not give a length scale beyond the probe, and speckle noise shared by overlapping probes may contribute. The split-half result does not say whether f changed in time or is mostly fit scatter.

**Standard practice.** Compare with synthetic maps of uniform parameters and overlapping probes (P-20), or repeat on independent data. (items P-12, P-20)

**Strongest reading.** Fit parameters are spatially non-random, and the maps of tau_slow show patches larger than one scan step.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: III B; SM III C; Fig. S6
- **Would settle it:** A reproducibility test on independent data (second series of the same area) at non-overlapping positions.
- **Summary:** Non-random patterns are shown, but the f map does not reproduce between halves; no conclusion of the paper rests on this alone.

### C-05: Fast and slow weights vary independently

**Claim (verbatim).** "indicating that the speed of relaxation and the relative weight of the fast and slow components vary independently in space." (III B, p. 4)

**Internal evidence.** No cross-correlation between tau and f maps is reported; Fig. S3 shows f strongly tied to gamma and tau in the fits.

**Literature.** None.

**Alternatives.** Independent noise would also make maps look different.

**Standard practice.** Report the correlation of f with log tau (P-13). (items P-13)

**Strongest reading.** The maps of tau and f differ visibly.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: III B; Fig. S3
- **Would settle it:** Report rank correlations among tau_fast, tau_slow and f with a surrogate test.
- **Summary:** Maps that look different do not show statistical independence.

### C-06: Stretching exponents vary widely

**Claim (verbatim).** "At the two-component positions the stretching exponents of both components vary widely from position to position (Fig. S3 in the Supplemental Material)." (III B, p. 4)

**Internal evidence.** Fig. S3 shows rows of points at gamma = 2.0 (both components) and 0.2 (slow); Fig. S6(e) is largely at the two ends.

**Literature.** None.

**Alternatives.** The spread is partly a fit degeneracy, not a physical distribution.

**Standard practice.** Report the fraction of fits at a bound (P-20). (items P-20)

**Strongest reading.** Fitted exponents scatter over the whole allowed range.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S3; Fig. S6(e)
- **Would settle it:** Fraction of fits at any bound and the BIC fraction after excluding them.
- **Summary:** The spread includes many fits stopped at the bounds 0.2 and 2.0, which is not disclosed.

### C-07: One-component decays strongly stretched

**Check.** Fig. S6(l) has the bulk at about 0.4-0.9 with a minority above 1.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S6(l)
- **Summary:** Most gamma_s values lie below 1; a tail reaches about 1.4.

### C-08: Fast component well resolved

**Check.** Fig. S3(a) shows this at 558 K. Reliability against bounds and time resolution at higher T is a separate matter (D-02, B-01).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S3(a)
- **Summary:** Most points lie inside the 90% contour at 558 K.

### C-09: Unresolved slow component handled by exclusion

**Claim (verbatim).** "These positions (5% or less of the two-component positions at each temperature) were excluded from the averages of τslow ." (III B, p. 4)

**Internal evidence.** 4.0% at 558 K. Fig. 3(e) shows a retained group near 2-3e4 s, where only part of the decay is seen, and the log-average 1.1e3 s is twice t_obs.

**Literature.** [24] is cited for large errors when under half is observed; its full text was not reached.

**Alternatives.** The average depends on the cutoff; the paper notes that the slow activation energy depends strongly on selection.

**Standard practice.** Censored-data treatment or a cutoff tied to t_obs (P-13). (items P-13)

**Strongest reading.** Values above 1e5 s are excluded; the remaining average is weakly constrained.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S3(b); Fig. 3(e)
- **Would settle it:** Average tau_slow as a function of the cutoff.
- **Summary:** Only tau > 1e5 s is excluded; many retained values also exceed the 554 s window by large factors.

## Group C summary

- Verdicts: 2 Supported, 5 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01
- Registry changes made in this phase: none
