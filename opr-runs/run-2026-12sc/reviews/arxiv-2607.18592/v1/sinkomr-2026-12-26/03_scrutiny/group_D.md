# Group D: Modelling

### D-01: History-dependent term removes the peak

**Check.** [29] [C-001] (arXiv:1512.02704) introduces such a term and obtains a linear region with a non-zero intercept and no peak; Fig. S4 shows the same.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-001; paper: Fig. S4
- **Summary:** [29] and Fig. S4 show it.

### D-02: 1D model shows two steps

**Check.** Fig. 3b and S2a show two rises for f = 0.52 and 0.54. Noise is drawn from an exponential distribution with amplitude set by kT, not the usual Gaussian with variance proportional to 1/Δt, and T and Δt are not given (P-2), so finite-temperature behaviour is not reproducible from the text. The qualitative two-step behaviour is expected for the FK model.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 3, S2
- **Summary:** The simulated curves show two steps.

### D-03: Two steps go with well-defined defects

**Check.** S2 and S3 compare two stiffness values, B/A = 2 (localized defects, two steps) and 6 (spread distortions, mostly one step, though S2b keeps two near f = 0.5 and 1). This is a correlation at two values, in 1D.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. S2, S3
- **Would settle it:** A stiffness and filling sweep with a defect-width measure.
- **Summary:** Shown in 1D for two stiffnesses, not as a general condition.

### D-04: Higher disorder gives an amorphous single step

**Claim (verbatim).** "In contrast, higher values of disorder than shown in Fig. 3 yield an amorphous state, exhibiting only a single transition." (p.6)

**Internal evidence.** No simulation with "higher disorder" is shown. The supplement varies lattice stiffness, B/A = 2 to 6, and describes the stiffer case as "a quasiperiodic structure", not amorphous. The model has no quenched disorder. If disorder means distance from commensurate filling, Fig. S2a (B/A = 2) still shows intermediate steps at f ≈ 0.7–0.8.

**Literature.** [28] [C-002] finds that added incommensurate vortices or pin displacement gives disordered flow; it does not supply this result for the present model.

**Alternatives.** Single-step behaviour at B/A = 6 follows from a stiffer lattice moving as a unit, the opposite of an amorphous state.

**Standard practice.** A sweep of a defined disorder parameter with a structural order measure (P-21).

**Strongest reading.** In the 1D model a stiffer lattice shows mostly one step. S2 reads this as a single transition when defects crowd into a quasiperiodic structure (B/A = 6, f = 0.9), which is narrower than a statement about higher disorder.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p.6; Supplement S2; Figs. S2, S3
- **Would settle it:** Simulations with random pinning strength or positions, with order parameters and dV/dI.
- **Summary:** The supplement varies stiffness, not disorder, and shows no amorphous state.

### D-05: 2D simulation reproduces the data

**Claim (verbatim).** "this simulation reproduces the basic features of the data in Fig. 2: depinning current peaks at commensurate fillings and a second d²V/dI² peak that splits as the filling is altered from commensurate values." (p.6)

**Internal evidence.** Fig. 4a gives an onset that falls with f, with small raised points near 1/8 and 1/6. The data show nothing marked at 1/8 and show 1/12, which the simulation lacks (the paper states the latter). Near f = 0.205 the two marked features are at 0.33 and 0.83 I_d0, a ratio of 2.5, against 3.85/0.6 ≈ 6.4 in Fig. 2. The colour scale is unnumbered, and only f ≤ 0.21 is covered, so splitting from 1/4 cannot be compared.

**Literature.** No outside source.

**Alternatives.** Agreement this coarse could arise from many models with a periodic potential and repulsion.

**Standard practice.** Overlay of simulated and measured peak positions on common normalized axes (P-14).

**Strongest reading.** The simulation shows a lower-current branch splitting off above about 1/6. The paper claims only "basic features" and states on p.6 that features are missed and that f > 1/4 is not covered, so the agreement it relies on is qualitative.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, 4a
- **Would settle it:** Extracted peak currents from data and simulation plotted together.
- **Summary:** Qualitative splitting above 1/6 only; features and current ratio differ.

### D-06: Two-step clear above 1/6

**Check.** Fig. 4a shows a lower branch from about f = 0.17 to 0.21, but the region between the markers is filled with intermediate intensity, so the two maxima are not cleanly separated. No line cut is given.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a
- **Would settle it:** Line cuts of the simulated d²V/dI².
- **Summary:** A second branch is visible, not cleanly separated.

### D-07: Missing 1/12 attributed to long-range interactions

**Check.** The interaction is cut off beyond nearest and next-nearest neighbours (S1), which makes the suggestion plausible; no run with longer range is shown, and the paper words it as likely.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.6; Supplement S1
- **Would settle it:** A run with a longer interaction range.
- **Summary:** A stated hypothesis without a test.

### D-08: Motion along cracks between crystalline structures

**Claim (verbatim).** "Vortex motion occurs primarily in defects, which appear as cracks that form between crystalline structures." (p.6–7, Fig. 4b)

**Internal evidence.** Fig. 4b is one pair of positions. Displacements are larger for a subset of vortices, scattered with some clustering near Y/a ≈ 8–15. No domain is outlined, no local orientation or coordination is computed, and no displacement statistics or other snapshots are given. S4 says vortices are seeded into "240 wells", but the image holds about 190 vortices; f = 0.2 then needs about 950 wells, which is what a 20a × 21a triangular array has. A full array at f = 1/4 would hold about 240 vortices, so "wells" may be a slip for the largest vortex number; this is a reading, not stated.

**Literature.** Grain-boundary motion with Voronoi identification is shown for driven colloids [C-004, C-005]; those are other systems and do not stand in for this analysis.

**Alternatives.** Isolated interstitial hopping or channel flow would also look like a subset of displaced vortices.

**Standard practice.** Voronoi or bond-orientational analysis, time-averaged velocity map (P-20).

**Strongest reading.** At this drive only part of the vortices move appreciably in the simulation. By eye the longer displacements gather in the middle of the image, where row orientation changes, but no measure shows it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b; Supplement S4
- **Would settle it:** Domain map by local order parameter overlaid on a time-averaged velocity map.
- **Summary:** No analysis identifies domains or walls in the one snapshot shown.

## Group D summary

- Verdicts: 2 Supported, 3 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02, D-05, D-08
- Registry changes made in this phase: none
