# Phase 3: Group C: Simulation

### C-01: Initial transient in the simulation

**Check.** Fig. 6, h=270: gradient falls from about 1.8-2.0 to 0.75 x 10^5 K/m by 5 mm, depth reaches about 2.2 mm, PDAS about 31 um, velocity falls about 20% from its early value. Values agree to reading uncertainty. These are model outputs with fluid flow off.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The simulated trends match the text.

### C-02: Near-steady state beyond 5 mm

**Claim (verbatim).** "Beyond this height, the variation in Gzavg, Vzavg, melt-pool depth, and thereby the PDAS is minimal as the system reaches a near-steady-state thermal condition." (§4.2, p.16)

**Internal evidence.** Fig. 6d (h=270): depth rises to about 2.48 mm at 9 mm and then falls steadily to about 1.42 mm at 22 mm, a 43% drop. Over 10-22 mm the velocity rises about 17% and the gradient about 19%. PDAS falls from about 33 to 29 um.

**Literature.** Not a literature question.

**Alternatives.** Part of the fall may come from the power ramp, which runs to 15 mm; the depth continues to fall after 15 mm at constant power (about 2.1 to 1.4 mm).

**Standard practice.** A steady-state claim needs a run long enough for depth to level off (P-14, P-19).

**Strongest reading.** Between about 5 and 22 mm the gradient and PDAS vary by under about 20%; the melt-pool depth does not settle.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 6d
- **Would settle it:** A longer run at constant power showing depth levelling.
- **Summary:** Simulated depth falls 43% after its maximum.

### C-03: Effect of the cooling coefficient

**Claim (verbatim).** "Gzavg and Vzavg increase with higher convective cooling and decrease with lower convective cooling rate, whereas the melt-pool depth and PDAS decrease with higher cooling rates" (§4.2, p.17)

**Internal evidence.** Fig. 6 shows the stated ordering for h=150, 270 and 400, over short restarted runs of about 1.5 mm and 3.5 mm.

**Literature.** Direction follows from heat conduction.

**Alternatives.** None needed for the sign of the effect.

**Standard practice.** Mesh convergence is referred to earlier work (P-19).

**Strongest reading.** The ordering holds in the model.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6
- **Summary:** The model responds to h in the stated directions.

### C-04: Simulations confirm a steady state

**Claim (verbatim).** "process simulations confirm the existence of a steady-state condition during printing in which heat input and heat extraction remain balanced" (§7, p.31)

**Internal evidence.** Only the h=270 run is long, it stops at 22 mm of a 100 mm build, and its depth is still falling (C-02). The h=150 and 400 runs are still changing when they end. h is an assumed value taken from earlier work, the model rod is 8 mm (experiment 10 mm), fluid flow is off, and the gas jets are not modelled.

**Literature.** The source of h and of the PDAS relation [27] was not opened [C-003].

**Alternatives.** A slowly drifting solution can look steady over a short window.

**Standard practice.** Long runs, a sensitivity study in h, and comparison with measured pool size (P-19).

**Strongest reading.** For h near 270 W/m2K the simulated gradient and PDAS change slowly between about 5 and 22 mm in this model; an h of 150 or 400 changes the trend.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-02
- **Basis:** paper: Fig. 6, §4.1-4.2
- **Would settle it:** A run to 100 mm with constant power in which depth, G and V level off.
- **Summary:** Slow variation over 5-22 mm, not a demonstrated steady state.

### C-05: Measurements consistent with simulations

**Claim (verbatim).** "These observations are consistent with the simulations performed with hconv = 270 W/m2.K and hconv = 150 W/m2.K, respectively" (§5, p.24)

**Internal evidence.** Measured cooled PDAS is 56-62 um against simulated 29-33 um at h=270; uncooled 56-76 um over 21-45 mm against a simulated 38-47 um over 7.4-8.5 mm at h=150. Trends (flat against rising) agree; magnitudes differ by up to about a factor of two and the height ranges barely overlap.

**Literature.** Not a literature question.

**Alternatives.** Any model with more or less heat removal would give the same ordering.

**Standard practice.** A quantitative comparison at matched heights (P-9, P-19).

**Strongest reading.** The qualitative trends agree.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 6c, 13
- **Would settle it:** Simulation to the measured heights with a calibrated h.
- **Summary:** Agreement is in direction only.

### C-06: Cooling system guided by simulation

**Claim (verbatim).** "a simulation-guided external cooling system" (abstract)

**Internal evidence.** The simulations vary a uniform h and show that stronger or weaker cooling changes the trends. The rig settings (6 bar, 38 mm, nozzle angle, start height) are said to be chosen for simplicity and clearance, not from the model, and no h is measured for the rig.

**Literature.** Not a literature question.

**Alternatives.** Fig. 3 overflow alone would motivate added cooling.

**Standard practice.** Relating rig settings to h (P-19).

**Strongest reading.** The simulations motivated adding controlled cooling.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** C-04
- **Basis:** paper: §4.2-4.3
- **Would settle it:** A measured or fitted h for the rig used in a simulation of the cooled build.
- **Summary:** Motivated by simulation; settings not derived from it.

## Group C summary

- Verdicts: 2 Supported, 3 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-04
- Registry changes made in this phase: none
