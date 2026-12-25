# Group D: Spatial and static imaging

### D-01: The maps and a simultaneous height image are shown; the topograph is

**Claim (verbatim).** "Spatially resolved measurements map the microwave response while simultaneously recording topography" (Abstract)

**Internal evidence.** Fig. 3b maps ΔIc and Fig. 3a the height recorded with it. Fig. 3a is noisy and unlevelled, but the shorted end, both CPW gaps and the two rectangular features below them are visible and agree with the outlines drawn on b and c. Fig. 4 shows drawn edges (caption) although the text says AFM topography is overlaid.

**Literature.** [32] reports tapping-mode topography with probes of this type [C-005].

**Alternatives.** None for the statement that both were recorded.

**Standard practice.** A levelled topograph at adequate pixel density showing the CPW edges, registered to the maps.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a, b
- **Summary:** The height image shows the shorted end and gaps, recorded with the microwave map; it is noisy and unlevelled.

### D-02: Micrometre-scale dV/dI contrast consistent with static flux is shown;

**Claim (verbatim).** "while simultaneously recording topography and static magnetic features, including vortices and Meissner screening currents" (Abstract)

**Internal evidence.** Fig. 3f shows granular dV/dI contrast (4.9 to 5.8 Ω) with a spacing of several µm in a strip about 10 µm wide. That spacing matches one flux quantum per area in a field of some tens of µT, about Earth's field, so vortices are plausible. No field, cooling history or field dependence is given. See D-03 and D-04.

**Literature.** [32] images vortices with such probes under controlled field cooling [C-005].

**Alternatives.** Readout or topography cross-talk, scan noise. Microwave contrast is unlikely for Fig. 3f: it was taken at x = -2155 µm, where Fig. 3e shows ΔIc near zero, and the microwave response varies over tens of µm. This favours static flux but does not show vortices or screening currents by a field test.

**Standard practice.** Field-cooling series with vortex counts following B/Φ0.

**Strongest reading.** The dV/dI channel shows static-looking structure on a µm scale that may be vortices.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c, f; paper: Sec. 4, p. 8
- **Would settle it:** Images at two or more cooling fields with microwaves off.
- **Summary:** Micrometre-scale dV/dI contrast consistent with static flux is shown; its identification as vortices and screening currents is not established.

### D-03: The contrast is in a channel that also depends on the microwave

**Claim (verbatim).** "These are Meissner currents flowing along the edge of the resonator, with the color contrast reflecting their opposite polarity" (Sec. 4, p. 8)

**Internal evidence.** dV/dI is recorded at V1/2 under a -29 dBm drive and Fig. 6 shows that it depends on drive power. Much of Fig. 3c follows the ΔIc map, but it also has sharp bands near the lower gap that the smooth ΔIc map lacks; these are the best case for a static origin (Sec. 4, p. 8). Meissner currents need a static field; none is stated, and microwave data were taken at By = 0.

**Literature.** None.

**Alternatives.** Variation of dV/dI with local microwave amplitude; the PID set point moving on the step; topographic coupling, which could also give sharp bands.

**Standard practice.** Microwave-off map and reversal of the static field.

**Strongest reading.** There is dV/dI structure near the resonator edges.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b, c; Fig. 1c; Fig. 6
- **Would settle it:** The same map with microwaves off, at +B and -B.
- **Summary:** Sharp dV/dI structure near the edges may be static, but no microwave-off or field-reversal control shows that it is Meissner current.

### D-04: No field dependence, count or profile analysis supports a one-to-one

**Claim (verbatim).** "each red and white feature corresponds to an individual vortex" (Sec. 4, p. 8; Fig. 3f)

**Internal evidence.** See D-02. Both red (high) and white (low) features are each called vortices, without saying why one vorticity or one sign of dV/dI response would give both.

**Literature.** [32] shows single-vortex images and compares them with a Pearl-vortex model [C-005].

**Alternatives.** A gradient signal, where one vortex gives a red and white pair, would halve the count; noise on the µm scale.

**Standard practice.** Count versus field and a fitted profile.

**Strongest reading.** The features have roughly the density expected of vortices in an ambient field.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3f
- **Would settle it:** Vortex count versus cooling field.
- **Summary:** No field dependence, count or profile analysis supports a one-to-one assignment.

### D-05: The map and line cuts show the

**Claim (verbatim).** "a pronounced increase in ∆Ic is observed above the shorted end of the resonator" (Sec. 4, p. 7; Fig. 3b)

**Internal evidence.** Fig. 3b and e show it. In e the signal is still rising at the scan edge, about 45 µm from the short, while the simulated local field has saturated.

**Literature.** None.

**Alternatives.** None for the observation.

**Standard practice.** Adequate.

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3b, e
- **Summary:** The map and line cuts show the increase.

### D-06: The signal falls to zero only toward negative x; along y it is still

**Claim (verbatim).** "Away from the resonator and into the ground plane, ∆Ic recovers to zero" (Sec. 4, p. 7)

**Internal evidence.** Fig. 3e reaches zero near x = -2120 µm. Fig. 3d gives about 0.13 at y = -740 µm and 0.65 at y = -650 µm; the next page says a non-zero change remains beyond the resonator edge.

**Literature.** None.

**Alternatives.** None.

**Standard practice.** Wording correction.

**Strongest reading.** ΔIc decays away from the resonator and vanishes far out along x.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3d; paper: Sec. 4, p. 8
- **Would settle it:** A correction of the sentence.
- **Summary:** The signal falls to zero only toward negative x; along y it is still about 0.13 and 0.65 of the maximum at the scan limits.

## Group D summary

- Verdicts: 2 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-02
- Registry changes made in this phase: none
