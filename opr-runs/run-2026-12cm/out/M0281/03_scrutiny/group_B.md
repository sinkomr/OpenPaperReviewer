# Group B: Single-spinon dynamics

### B-01: Propagation inside a cone

**Claim (verbatim).** "A single spinon propagates within a cone imposed by the directional geometry of its gauge string." (Abstract)

**Internal evidence.** Fig. 2c and ED Fig. 11 show the rooted-cluster population and charge inside the cone. The maps are built after the rooted-cluster selection, which by itself removes population not connected to the defect; the captions say so. The text's 'mainly confined' is the accurate strength.

**Literature.** Unidirectional strings are predicted by Xu and Zhang [C-001].

**Alternatives.** Selection on the rooted cluster could narrow the maps; paths leaving the cone would need gauge-constraint violations, which are rare (ED Fig. 6).

**Standard practice.** P-7: unselected single-spinon maps would be a useful addition, not a necessity.

**Strongest reading.** The spinon-string cluster is mainly confined to a geometric cone.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c; ED Fig. 11; C-001
- **Summary:** Maps of the rooted cluster stay inside the cone at all times, as the geometry requires and simulation reproduces.

### B-02: Branched clusters are a minority

**Claim (verbatim).** "branched clusters remain a minority channel, accounting for about 15 % of the snapshots at t = 1 µs, consistent with the branching process being second-order in Ω2 /V0" (p. 4)

**Internal evidence.** Fig. 2b at 1 µs reads about 0.16 (one branch) plus 0.02 (two), ≈ 18 ± 2 %. Ω was not varied, so the order of the process is not tested.

**Literature.** None cited.

**Alternatives.** Vacuum pairs without a second-order interpretation give the same count.

**Standard practice.** P-2.

**Strongest reading.** Branched clusters are a minority, under about one fifth at 1 µs.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b
- **Would settle it:** Quote the fraction with its uncertainty.
- **Summary:** The panel reads about 0.16 + 0.02 ≈ 18 %; no second-order scaling is tested.

### B-03: Three-string junction observed

**Check.** The configuration appears in single snapshots (Fig. 2b) with statistics of branched clusters. A snapshot with 0.99-level fidelities can contain chance three-way patterns; ED Fig. 9 shows the background is not negligible. Xu and Zhang state that special charges attach three field lines [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Snapshots show the configuration and Xu and Zhang predict it.

### B-04: Cluster size against transverse variance

**Check.** Fig. 2d: at L ≈ 5 the variance is about 2.0 to 2.3, matching (L−1)/2 = 2. Equal weights give this for coherent or incoherent motion, so it does not discriminate between them.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Data follow (L−1)/2, as expected for equal weight of the two branches; this does not test coherence.

### B-05: Cluster-size distribution agrees with TDVP

**Claim (verbatim).** "the measured and simulated evolutions of the cluster size distribution agree quantitatively over the entire evolution window" (p. 6)

**Internal evidence.** Fig. 2e: experiment 4.6 and 4.5 at 0.70 and 0.75 µs; TDVP about 5.1 to 5.2. Error bars are about 0.1 to 0.15. No goodness-of-fit measure is given. The simulation disorder widths are in question (A-05).

**Literature.** None needed.

**Alternatives.** Agreement of broad distributions by eye can hide differences.

**Standard practice.** P-2: a quantitative measure is expected for the word quantitatively.

**Strongest reading.** TDVP reproduces the growth and plateau of the mean cluster size to within about 15 %.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e
- **Would settle it:** A residual plot or a goodness-of-fit figure for the distributions.
- **Summary:** Means differ by about 0.6 sites near 0.7-0.75 µs, several error bars; overall trend agrees.

### B-06: Tension-driven oscillation damped by disorder

**Claim (verbatim).** "The oscillation is thereby damped, and the mean cluster size L saturates to a plateau." (p. 6)

**Context.** The preceding sentences say that in the ideal case the Wannier–Stark mapping predicts an oscillation of the cluster size, and that positional disorder damps it. That an ideal linear potential gives an oscillation at long times is correct; the claim judged is that this oscillation is what is damped within the measured window.

**Internal evidence.** Eq. (15) was diagonalized with Ω = 2π×2.5 MHz, V0 = 2π×6.5 MHz, T = 0.02 V0, start 0.188 µs. Semi-infinite chain (200 sites): mean L = 5.2 at 0.54 µs, 7.6 at 0.74, 10.4 at 0.99, with no turnover. The dashed line peaks near 6.55 at 0.75 µs and falls to about 4.9. A 10-site chain at T = 0.02 V0 reproduces it (rms 0.26 sites); a semi-infinite chain needs T ≈ 0.062 V0 (rms 0.34), about three times the value the paper states and this review confirms (A-04). The tension period is of order 1/(0.13 MHz) ≈ 8 µs, far beyond the window. So the turnover in the plotted curve is what a finite chain gives, not the tension. The conclusion itself says that longer coherence times 'would then reach the Bloch-oscillation regime' (p. 8).

**Literature.** The paper cites its Ref. [47] for Bloch oscillations; nothing here rests on that reference. Marcuzzi et al. show disorder can suppress transport [C-002].

**Alternatives.** The plateau near 5 sites can come from disorder, branching, or the finite array; the paper separates none of these. The authors could reply that the longest string on this array is about a dozen sites, so a finite chain is the right model; the turnover would then be a finite-size effect, still not one of tension.

**Standard practice.** P-5: the finite-size alternative is not considered.

**Strongest reading.** A linear tension would eventually produce Bloch oscillations; within 1 µs it changes the model curve little, and the model's turnover is a finite-length effect if the curve was computed as stated parameters require.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. (15), Fig. 2e, p. 3, p. 8
- **Would settle it:** Show the effective model on the semi-infinite chain with the stated parameters, and on the finite chain, side by side.
- **Summary:** With the stated parameters the semi-infinite model grows monotonically to about 10 sites at 1 µs; the plotted turnover needs a short finite chain or about three times the tension.

### B-07: Disorder is the dominant imperfection and gives quantitative agreement

**Claim (verbatim).** "including positional disorder captures the dominant source of experimental imperfections and brings the simulations into quantitative agreement with the single-spinon calibration results" (Methods, p. 11)

**Internal evidence.** No figure is labelled as a simulation without disorder. ED Fig. 4 may be one (cluster size about 5.8 at 1 µs against about 5.4 in Fig. 2e) but its caption does not say. The widths are too large for the stated trap (A-05).

**Literature.** Position disorder can localize facilitated excitations [C-002]; de Léséleuc et al. find that damping can arise from several small effects [C-006].

**Alternatives.** Laser phase noise, detection errors, atomic motion under Rydberg forces and finite size are each mentioned or possible; none is simulated. The paper's reply (p. 11) is that coherence times far exceed 1 µs and that the data are reproduced without a force term; with widths that are not those of the trap, that agreement does not show which imperfection is at work.

**Standard practice.** P-5 and P-13.

**Strongest reading.** A simulation with inflated disorder reproduces the single-spinon data approximately.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** A-05
- **Basis:** paper: Numerical Simulation; ED Fig. 4; Fig. 2e; C-002
- **Would settle it:** Show TDVP with no disorder, with widths derived from the trap, and with the paper widths, against the same data.
- **Summary:** No disorder-free comparison is identified, and the widths used are not those the trap parameters imply.

### B-08: Speed lines from scars and effective model

**Check.** A search of the SI for the scar speed and the effective-model speed found no derivation. Nothing else depends on the lines.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: SI
- **Would settle it:** Add the derivation of both speeds to the SI.
- **Summary:** The SI contains no derivation of either speed.

## Group B summary

- Verdicts: 3 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-01
- Registry changes made in this phase: none
