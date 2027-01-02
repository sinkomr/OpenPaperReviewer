# Group B: Gate dependence

### B-01: For positive gate voltages, the critical current Ic increase

**Check.** The dV/dI map shows Ic rising from depletion to a broad maximum near 10-12 V. Evidence: Fig. 2a.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a
- **Summary:** The dV/dI map shows Ic rising from depletion to a broad maximum near 10-12 V.

### B-02: A maximum in Ic near the Dirac point has been previously rep

**Claim (verbatim).** "A maximum in Ic near the Dirac point has been previously reported in similar systems [27, 30], attributed to an optimized surface-to-bulk contribution" (Sec. II.B, p. 7)

**Internal evidence.** The paper uses this to equate its 11 V Ic maximum with the Dirac point (Sec. II.B).

**Literature.** [C-001] (preprint): Ic maximum near 4 V in the long junction, with VD about -1.5 V; the decrease above it is attributed to dephasing from bulk-surface scattering, which is close to the surface-to-bulk account quoted. Short Nb junctions do not reach neutrality. [27] (C-008) was not accessed and may state it directly.

**Alternatives.** The maximum may reflect contact doping, interface transparency or inter-channel scattering.

**Standard practice.** The cited attribution should be checked against both sources.

**Strongest reading.** A similar long junction shows an Ic dome somewhat above its Dirac point, attributed to surface-bulk interplay. Applying this to the present 11 V maximum is judged under A-05 and E-04.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001
- **Would settle it:** The passage of [27] or of the published [30] that states this.
- **Summary:** [30] (preprint) reports an Ic dome about 5.5 V above its Dirac point, attributed to bulk-surface dephasing, broadly as cited; [27] could not be read.

### B-03: the sign of ∆Ic reverses multiple times as the field increas

**Check.** Inner lobes of opposite sign appear in three devices at a few nA, a few times the visible scatter. Evidence: Figs. 2b,c, S2c.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b-d; Fig. S2c; Fig. 4b
- **Summary:** Inner lobes of opposite sign appear in three devices at a few nA, a few times the visible scatter.

### B-04: This suggests that the larger lobe in ∆Ic belongs to the sur

**Claim (verbatim).** "This suggests that the larger lobe in ∆Ic belongs to the surface states" (Sec. II.B, p. 7)

**Internal evidence.** The argument rests on sin(πB/Bd) times a monotonic envelope predicting a first lobe larger than the second. No fit is shown, and 15 and 5 mT are not derived.

**Literature.** The formula and envelope are from a near-Tc Ginzburg-Landau model for NiTe2 [C-002], applied here at 20 mK. [C-002] and [C-003] name screening currents as a source of pair momentum.

**Alternatives.** (1) Screening currents in Nb leads: q about eBλ/ħ = 3e6 1/m at 15 mT with λ = 140 nm, so 2qL about 5 rad for L = 800 nm, the scale needed (order of magnitude; film is 100 nm thick, so q is smaller by a few). (2) Zeeman shift alone: g = 37 [C-006], B = 15 mT, vF = 9.79e5 m/s gives q = gμB B/(ħvF) = 5e4 1/m and 2qL = 0.08 rad, too small to set Bd = 15 mT. (3) Interference between harmonics, or flux through the junction, can suppress low-field lobes.

**Standard practice.** A channel assignment needs a measurement that weights the channels differently.

**Strongest reading.** The first lobe is smaller than the second, which a single sine times a monotonic envelope does not give.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b,c; C-002; C-003
- **Would settle it:** Fit of ΔIc(B) with stated model, compared with a screening-current model; gate and temperature dependence of each lobe.
- **Summary:** The lobe assignment and Bd values of 15 and 5 mT come from no fit, and lead screening currents are a simpler untested source.

### B-05: It remains nearly constant as Vg increases beyond the gate v

**Check.** Device A maximum positions scatter from about 3 to 10 mT above 11 V; device B is nearly constant. Evidence: Fig. 2d.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d; Fig. S2d
- **Would settle it:** Extremum positions with uncertainties from fits.
- **Summary:** Device A maximum positions scatter from about 3 to 10 mT above 11 V; device B is nearly constant.

### B-06: This suggests that while tuning the Fermi level, the propert

**Check.** No measurement isolates spin-orbit coupling; supercurrent weight, transparency or noise could move the extrema. Evidence: Fig. 2d.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d; Fig. S2d
- **Would settle it:** Independent SOC measurement versus gate.
- **Summary:** No measurement isolates spin-orbit coupling; supercurrent weight, transparency or noise could move the extrema.

### B-07: Both quantities exhibit a pronounced maximum near 11 V

**Claim (verbatim).** "Both quantities exhibit a pronounced maximum near 11 V" (Sec. II.B, p. 8, Fig. 2e)

**Internal evidence.** Fig. 2e: maximum 14 nA at 10 V, 12 nA at 18 V, 8.5 nA at 11 V; minimum largest in size near 8 V (-12 nA). The registry splits the sentence: Q is B-08.

**Literature.** None needed.

**Alternatives.** Point-to-point scatter of several nA.

**Standard practice.** Error bars are needed to name a peak.

**Strongest reading.** ΔIc is largest over a broad window of about 6-18 V.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e; Fig. S2e
- **Would settle it:** Repeated ΔIc(Vg) with scatter.
- **Summary:** This entry covers ΔIc: a broad, noisy plateau from about 8 to 18 V, not a pronounced peak at 11 V.

### B-08: Both quantities exhibit a pronounced maximum near 11 V

**Claim (verbatim).** "Both quantities exhibit a pronounced maximum near 11 V" (Sec. II.B, p. 8, Fig. 2f (Q-factor))

**Internal evidence.** Fig. 2f: Qmax 22 % at 6 V, 19 % at 7 V, 16 % at 10 V, 11.5 % at 11 V (±1 %). Qmin -29 % at 6 V, -17 % at 10 V. The figure contradicts the sentence.

**Literature.** None needed.

**Alternatives.** None: this is a reading of the paper's own plot.

**Standard practice.** Text and figure should agree.

**Strongest reading.** Q rises from zero at depletion to a maximum near 6 V and then declines.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2f
- **Would settle it:** Corrected text or replotted Fig. 2f.
- **Summary:** For Q, Fig. 2f peaks near 6 V (about 22 % and -29 %), not near 11 V (about 11-17 %).

### B-09: and fall to zero at lower gate voltages.

**Check.** ΔIc and Q go to about zero as the supercurrent is depleted. Evidence: Fig. 2e,f.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2e,f
- **Summary:** ΔIc and Q go to about zero as the supercurrent is depleted.

### B-10: These distinctive trends are directly connected to the evolu

**Claim (verbatim).** "These distinctive trends are directly connected to the evolution of the topological surface states" (Sec. II.B, p. 8)

**Internal evidence.** The link rests on the Ic maximum being at the Dirac point where surface weight peaks; neither is shown.

**Literature.** [C-003] gives a diode effect from screening currents with no surface states.

**Alternatives.** ΔIc follows the supercurrent size, transparency and field scale, all gate dependent.

**Standard practice.** Needs a channel-resolved measurement.

**Strongest reading.** The diode effect is gate tunable.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2; C-003
- **Would settle it:** Gate-dependent separation of channel weights, e.g. Ic(T) fits or flux-periodic oscillations versus Vg.
- **Summary:** The surface-state weight is not measured as a function of gate, and depletion of any channel gives the same trend.

## Group B summary

- Verdicts: 3 Supported, 3 Partially Supported, 3 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02 (severity of B-02 lowered in Phase 7)
- Registry changes made in this phase: the sentence on the gate maximum split into B-07 (ΔIc) and B-08 (Q)
