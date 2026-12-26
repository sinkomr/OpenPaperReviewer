# Group D: Quench-rate kinetics

### D-01: Fast quench: direct crystallites

**Claim (verbatim).** "rapid quenching generates small crystallites that merge directly." (Abstract)

**Internal evidence.** Fig. 3b shows four snapshots with one tracked cluster per species and no order-parameter map. The paper's own timescales contradict a missing precursor stage at the ensemble level: at 1.5 °C/min Fig. 3e gives t_agg ≈ 420 s and t_cryst ≈ 720 s, a delay of 300 s. As a fraction of t_cryst the delay is 300/720 = 0.42, against 780/1560 = 0.50 at 0.1 °C/min.

**Literature.** Quench rate changes local order in simulated gels [C-006]; that does not show this pathway.

**Alternatives.** The same density-then-order sequence, compressed in time, explains the snapshots.

**Standard practice.** Per-cluster size and ψ6 versus time at both rates, over many clusters (P-9, P-11).

**Strongest reading.** At the fast rate small clusters form and later merge, with both timescales and the delay between them shorter; that they form without a dense stage is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b, 3e
- **Would settle it:** Per-cluster density and ψ6 histories at 0.1 and 1.5 °C/min.
- **Summary:** No measurement shows crystallites forming without a dense stage; the delay persists at the fast rate.

### D-02: Slow quench: inside-out crystallisation

**Claim (verbatim).** "slow quenching produces dense liquid-like clusters that crystallize from the interior outward," (Abstract)

**Internal evidence.** The ensemble delay at 0.1 °C/min (t_cryst − t_agg ≈ 780 s, Fig. 3e) supports dense-before-ordered. 'From the interior outward' has no radial or per-cluster analysis in the paper; Fig. 3a's still images colour particles by cluster membership, not by order.

**Literature.** Two-step routes are known [C-008].

**Alternatives.** Interior particles have six neighbours first simply because edge particles cannot; ψ6 computed from neighbour bonds then tends to appear from the inside in any compacting cluster.

**Standard practice.** Radial profile of ψ6 against time for many clusters (P-11).

**Strongest reading.** At the slow rate, aggregation precedes ordering.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a, 3e; C-008
- **Would settle it:** Radially resolved ψ6 versus time, or the supplementary video with order colouring.
- **Summary:** Dense-then-ordered is supported; inside-out growth is asserted from snapshots.

### D-03: Cluster number and size for silica

**Claim (verbatim).** "At 1.5 °C/min, the num(cluster) is higher and the Navg(cluster) increases more steeply than at 0.1 °C/min," (Sec. II.C, p. 4; Fig. 3c)

**Internal evidence.** Against elapsed time, the fast run's count peaks earlier (about 400 s against 1500 s) at a similar height, and after about 1500 s it is lower than the slow run's. Its mean size is larger at all times, rising earlier. The two runs are compared during different temperature ramps.

**Literature.** Not applicable.

**Alternatives.** The differences follow from reaching low ΔT 28 minutes earlier.

**Standard practice.** Compare at equal ΔT or time since reaching it.

**Strongest reading.** Clustering happens earlier at the faster rate.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c
- **Would settle it:** Curves replotted against time since the target temperature.
- **Summary:** Earlier and faster growth is shown; a higher cluster number is not general.

### D-04: MF clusters under fast quench

**Claim (verbatim).** "Fig A3a shows the same for MF-COOH: the rapid pathway produces more numerous, smaller clusters and faster dynamical freezing, consistent with direct crystallite formation." (Sec. II.C, p. 4)

**Internal evidence.** In Fig. A3a the fast-rate mean cluster size (filled red) is at or above the slow-rate size (open orange) throughout: about 40 against 28 at 4000 s. 'Smaller clusters' is the opposite of the plot. The fast-rate cluster count is higher only until about 800 s and lower after about 1000 s.

**Literature.** Not applicable.

**Alternatives.** 'Smaller' may refer to an early common stage, but no such window is named and the curves do not cross.

**Standard practice.** State the time window of a comparison.

**Strongest reading.** MF clusters appear and grow earlier at the faster rate.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. A3a
- **Would settle it:** Cluster-size distributions at matched ΔT for both rates.
- **Summary:** The plotted MF clusters are larger, not smaller, at the fast rate.

### D-05: Timescales shorten with rate

**Check.** Fig. 3e shows t_agg falling from about 780 to 420 s and t_cryst from 1560 to 720 s over 0.1-1.5 °C/min. One run per rate; the 'first peak' rule for derivatives is sensitive to smoothing (P-8).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The plotted timescales fall monotonically.

### D-06: Near-simultaneity at fast rates

**Claim (verbatim).** "both ∆t1 and ∆t2 decrease sharply. This indicates that rapid quenching compresses both the temporal separation between the aggregation of the two species due to deeper supersaturation26,45 and the two-step sequence within each species, making the transitions appear nearly simultaneous (one-step-like crystallization)." (Sec. II.C, p. 5)

**Internal evidence.** Δt1 falls from about 500 to 50 s, so the species become nearly simultaneous. Δt2 falls from 780 to 300 s, which is still 2.5 times the 120 s ramp and about 40% of t_cryst; 'one-step-like' does not describe it. Both rates end at the same temperature, so 'deeper supersaturation' means reached sooner.

**Literature.** Not applicable.

**Alternatives.** Compression in proportion to the ramp duration.

**Standard practice.** Compare delays with the timescales they sit in.

**Strongest reading.** Both delays shrink; the species delay nearly vanishes, the dense-to-ordered delay does not.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3e, 3f
- **Would settle it:** Delays normalised to t_cryst for each rate with replicates.
- **Summary:** The delays shrink, but a 300 s dense-to-ordered delay remains.

### D-07: Diffusion coefficients from the MSD

**Claim (verbatim).** "For short lag times t in two dimensions, the MSD follows MSD = 4Dt. From these MSD curves, we extract the diffusion coefficient D (Fig. A3c)," (Appendix C, pp. 13-14)

**Internal evidence.** Fig. A3c does not follow from Fig. A3b. At ΔT = 7 K, A3b reads about 2.2 µm² at 100 s and 22 µm² at 1000 s, so D = MSD/4t ≈ 0.0055 µm²/s; A3c plots 0.021. At 2 K, about 0.45 µm² at 100 s gives 0.0011 µm²/s against about 0.005 plotted. The paper takes D from short lag times: at 1-10 s the curves give D ≈ 0.007 µm²/s at 7 K (ratio about 3) and about 0.0019 at 2 K for SiO2 (ratio about 3); at 100-1000 s the ratio is 3.5 to 6. So the plotted D is at least about three times too large (reading uncertainty about 25%). With a = 1.42 µm, a²/D is then about 280-370 s at 7 K and 1000-1800 s at 2 K, not about 95 and 350-475 s.

**Literature.** MSD = 4Dt in 2D is the standard relation the paper states.

**Alternatives.** A3b could be mislabelled by a factor in its axis. Fig. 4e, at 2 K, lies about twice above A3b and would still give D about half that in A3c.

**Standard practice.** Report the fit range and show the fit on the curves.

**Strongest reading.** Diffusion slows by roughly a factor of four from 7 to 2 K.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. A3b against A3c
- **Would settle it:** The fitted slopes and fit ranges behind A3c.
- **Summary:** The plotted D is at least three times what the paper's MSD curves give with MSD = 4Dt.

### D-08: Quench time against rearrangement time

**Claim (verbatim).** "At a slow quench rate (0.1°C/min), tquench is significantly longer than trearr, potentially providing sufficient time for the system to traverse a dense liquid intermediate and rearrange into ordered crystallites." (Sec. II.C, p. 5)

**Internal evidence.** The paper takes a²/D as a lower bound on t_rearr (up to about 500 s) against t_quench = 1800 s at 0.1 °C/min. With D as read from Fig. A3b (D-07), a²/D near the final temperature is about 1000-1800 s, within a factor of two of t_quench. The paper offers this as 'plausibly'.

**Literature.** Competition of quench and relaxation times is a standard picture [C-006].

**Alternatives.** Interaction strength at each instant, not a ratio of times, may set the outcome.

**Standard practice.** Use correct D and more than two clearly different regimes.

**Strongest reading.** Slower ramps spend longer at weak attraction.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-07
- **Basis:** paper: Fig. 3e, A3b, A3d; C-006
- **Would settle it:** Recomputed a²/D and a test at intermediate ratios.
- **Summary:** The separation of timescales largely closes if D is taken from the MSD curves; the paper hedges the statement.

## Group D summary

- Verdicts: 1 Supported, 4 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01
- Registry changes made in this phase: none
