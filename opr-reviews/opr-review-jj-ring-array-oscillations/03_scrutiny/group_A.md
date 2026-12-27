# Group A: Simulations of ring-shaped arrays

Re-read before judging: Sec. III (pp. 2–3), Fig. 2, notes [28]–[29], App. A, App. B with Fig. S1, App. J with Fig. S10, App. K with Fig. S11(b).

### A-01: nhole = 1 peak at f ≈ 0.13

**Check.** In Fig. 2(b) the nhole = 1 region peaks at f ≈ 0.12–0.13, as stated. The earlier work [18] reports hole-related interference in arrays with a hole (abstract read, [C-001]). The claim is a direct simulation output.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-02: nhole = i and M² − i mirror around f = 0.5

**Check.** Fig. 2(b,c) show colour regions symmetric about f = 0.5 as described; the symmetry follows from the f → 1 − f symmetry of a uniformly frustrated square array with 0/1 vortex occupation. The thesis [25] was not opened; the claim does not need it.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-03: Ic(f = 0) drops to 4/5 and 2/3

**Check.** In Fig. 2(b) the nhole = 0 maximum at f = 0 is ≈0.8 of the no-hole value; in Fig. 2(c) it is ≈0.65–0.67. Both agree with the row-counting estimate (4/5 = 0.80; 4/6 = 0.67). The quoted fractions are linearised from displayed fractions in the text.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-04: crossover from hole-only to plaquette vortices

**Claim (verbatim).** "We observe a crossover where it becomes more favorable to not only have vortices in the hole, but also in the rest of the array." (Sec. III, p. 3; Fig. 2(c))

**Internal evidence.** Fig. 2(c) (N = 6, M = 3, βL = 0) overlays the hole-only curve (black) on the envelopes of all configurations. Beyond f ≈ 0.2 the all-configuration regions lie above the black curve, so configurations with plaquette vortices carry a larger stable current. This is shown, not asserted. Fig. S10 (N = 40, M = 20) shows a related kink in the hole-only envelope at f ≈ 0.012, but that simulation keeps plaquettes empty and so does not itself show the crossover for large arrays.

**Literature.** Fractional-frustration ground states in uniformly frustrated arrays are standard (Teitel and Jayaprakash, abstract read [C-006]); the crossover for a ring geometry is new and has no outside test.

**Alternatives.** The result could depend on βL = 0 and identical junctions; note [28] acknowledges that disorder changes vortex occupancy. Nothing in the paper tests the crossover for finite βL or disorder, nor for arrays larger than 6×6 with all configurations (note [29]: computing cost).

**Standard practice.** For a simulation claim, convergence and the scope of the model should be stated (P-27). The scope (6×6, βL = 0, 0/1 occupancy) is stated. Extending to large arrays is optional for the claim as written, which refers to this simulation.

**Strongest reading.** For a 6×6 array with a 3×3 hole, βL = 0 and identical junctions, configurations with plaquette vortices give a larger stable current than hole-only configurations beyond f ≈ 0.2.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-05: 8 expected oscillations reduced to 4

**Check.** In Fig. 2(c) the black hole-only curve shows about eight maxima over f ∈ [0, 0.5], while the upper envelope of all configurations is set by hole-only maxima for only the first few (to f ≈ 0.2–0.25) before plaquette configurations dominate. The count of four is read from the figure and is approximate; the claim says "practically". Supported for this simulated geometry only.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-06: hole-only period scales as M⁻² for M ⪆ 10

**Claim (verbatim).** "we noted that the oscillation period only scales with the inverse area of the hole, ∆f ∼ M −2 , when the array is sufficiently large (for our experiments, M ⪆ 10, see Sec. B of the Suppl. Mat. [21])." (Sec. III; App. B, Fig. S1)

**Internal evidence.** Fig. S1 (N = M + 10, i.e. five rings) plots the simulated distance between the nhole = 0 and 1 peaks against M⁻². Points for M ≥ 10 lie close to the line labelled Δf ∼ Φ0/(aM)²; at M = 10 the simulated Δf ≈ 0.0088 against 1/M² = 0.010, at M = 6 ≈ 0.0178 against 0.028. So for large M the simulated period approaches that of the bare hole area, with an effective area about 14% larger than M² at M = 10 and converging toward M² as M grows. The extraction rule (nhole 0 → 1 peak distance) is stated; Fig. S1 has no uncertainty, but the points are deterministic simulation outputs.

**Literature.** None needed.

**Alternatives.** Using only the 0 → 1 spacing could differ from the mean period over many oscillations; App. J and Fig. S10 give a second reading for N = 40, M = 20 (see D-04), with an effective area ≈1.3 M².

**Standard practice.** P-26/P-27: the claim is a model output and is shown.

**Strongest reading.** In the paper's RCSJ model with βL = 0 and hole-only vortices, the period approaches the bare hole area (Δf ≈ 1/M²) for M ⪆ 10. This result matters for D-04: it is the paper's own numerical prediction for the period.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-07: current distribution below and above the kink

**Check.** Fig. S10(b,c) show current arrows for nhole = 5 (f = 0.0098) and nhole = 8 (f = 0.0144); in (c) several rows near the hole corner are at maximum current, marked by a red circle. The figure resolution makes the arrows hard to read, but they show what the text says.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-08: βL shifts the kink but not the period

**Check.** Fig. S11(b) (N = 66, M = 46, βL = 0 to 1) shows the oscillations keeping the same spacing for all βL, a similar modulation depth, and the downturn of the envelope (purple, βL = 0, near f ≈ 0.015) less marked or later for larger βL. The kink "shifting to higher nhole" is more a weakening of the downturn within the plotted range; the period statement is clearly shown. Counting peaks gives Δf ≈ 0.00045–0.00047, close to 1/M² = 0.00047, consistent with A-06.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

## Group A summary

- Verdicts: 8 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-04 (E-02, F-05), A-05 (F-05), A-06 and A-08 (used as evidence in D-04)
- Registry changes made in this phase: none
