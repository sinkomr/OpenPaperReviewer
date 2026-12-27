# Group D

### D-01: Force and detachment energy from one instrument

**Claim (verbatim).** "the method provides access to two complementary adhesive properties: the quasi-static detachment force and the kinetic detachment energy." (§6, pp. 12–13; abstract)

**Internal evidence.** Both are measured: forces in Fig. 3, launches in Figs. 4–5. The energy is E = m v0²/2 with v0 from v_f = √(v_i² − v0²). Refitting the vector coordinates with v0² = mean(v_i² − v_f²) over detached shots returns 0.173, 0.347 and 0.516 m/s, the plotted values. So E is a typical kinetic-energy loss of shots that detached, not the minimum energy of the definition (D-02). Stated velocity uncertainties and plotted bars disagree (D-07). Particle mass or density is not given; the CCGM and wet energies are recovered with 2500 kg/m³, the PEHA value is not with a PEHA-like density (10.5 nJ implies about 630 kg/m³ for d = 232 µm).

**Literature.** Loss of kinetic energy in wet impacts has been measured from rebound against impact velocity [C-002].

**Alternatives.** Release during acceleration or by the fibre's rebound (Fig. 4d, about 137 µm) is not tested; contact load and dwell before a shot are not controlled or stated.

**Standard practice.** Attached and detached boundary with its width (P-15), masses per material, a release control (P-4).

**Strongest reading.** The instrument measures pull-off force and a characteristic inertial-detachment energy loss that separates coatings and materials.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: §4.2, Fig. 5b, Fig. 5c, Fig. 6
- **Would settle it:** Report detach probability against v_i for each material, with masses; take v0 at a stated probability.
- **Summary:** The energy is a mean loss, not the defined minimum, and its error and mass inputs are incomplete.

### D-02: v0 as minimum velocity

**Claim (verbatim).** "to determine the minimal impact velocity v0 required for detachment, we fit the data with a square root function" (§4.2, p. 9)

**Internal evidence.** In Fig. 5b, detachment occurs below v0 in 12 of 35 shots at 34 nm, 10 of 29 at 65 nm and 11 of 30 at 110 nm, down to 0.069, 0.28 and 0.39 m/s against v0 = 0.17, 0.35 and 0.52 m/s. At 34 nm the lowest is 40 % of v0, a sixth of the energy. Some shots above v0 stay attached. In Fig. 6b, 7 of 16 wet and 3 of 21 PEHA points lie below v0.

**Literature.** A critical velocity from a square-root energy balance is established for wet impacts [C-002].

**Alternatives.** Pair-to-pair spread of the bond energy (the force width is 20–40 %); extra release from fibre rebound.

**Standard practice.** A detach-probability curve, with v0 named as its median or another quantile (P-15).

**Strongest reading.** The fit gives a representative energy loss; the threshold is broad.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5b, Fig. 6b
- **Would settle it:** Logistic fit of detach/attach outcomes against v_i.
- **Summary:** About a third of detachments happen below the velocity called minimal.

### D-03: Abrupt stop

**Claim (verbatim).** "impacts a vertical razor blade, which abruptly stops its motion (Step 3)." (§4.1, p. 8)

**Internal evidence.** Fig. 4d: after impact the fibre-held grain moves back up by about 137 µm between 1.7 and 3.7 ms, peaking near 0.09 m/s, compared with v_i = 0.13 m/s. The stop is not rigid. In this shot the launched grain already follows constant acceleration from t ≈ 0, so no effect on it is visible.

**Literature.** None.

**Alternatives.** Near threshold a still-connected pair could be pulled apart by the rebound, adding relative velocity.

**Standard practice.** Compare shots with a damped or stiffer stop (P-4).

**Strongest reading.** The blade arrests the fibre at impact, followed by rebound and ringing.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d
- **Would settle it:** Show the fibre trace for near-threshold shots, or record relative velocity at separation.
- **Summary:** The fibre rebounds after impact; the effect near threshold is not examined.

### D-04: Free fall after release

**Claim (verbatim).** "the post-detachment trajectory, where the launched particle follows free-fall motion." (§4.1, p. 8)

**Internal evidence.** A constant-acceleration fit to the Fig. 4e post-impact points (vector) gives 8.9 m/s² (statistical ±0.1), 9 % below g. Air drag on a 199 µm grain at 0.05 m/s is about 2 nN against a weight of 100 nN, too small to explain it.

**Literature.** g is a known constant.

**Alternatives.** A length-scale or frame-rate calibration error of 9 % (which would raise velocities by 10 % and energies by 20 %), camera tilt, or a residual force.

**Standard practice.** Use g as an in-frame calibration check (P-3).

**Strongest reading.** The grain moves with nearly constant acceleration close to g.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4e
- **Would settle it:** Fit the acceleration for all shots and report the scale calibration.
- **Summary:** The plotted shot accelerates at 0.91 g.

### D-05: Onset and rise of v_f

**Check.** Fig. 5b shows v_f near zero at low v_i and rising on average with v_i for all three coatings, with wide scatter. The statement is qualitative and hedged with 'on average'.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Visible in the raw points.

### D-06: Number of shots

**Claim (verbatim).** "For each value of b, more than 50 catapult experiments were conducted" (§4.2, p. 8)

**Internal evidence.** Markers in the vector drawing of Fig. 5b: 46 at 34 nm and 36 at 65 nm (filled plus open); 43 at 110 nm (30 filled plus 13 open). The 140 nm shots, used in Fig. 5c, are not plotted.

**Literature.** Not applicable.

**Alternatives.** Shots may have been made and not plotted; no exclusion rule is stated.

**Standard practice.** Counts and exclusions per batch (P-12).

**Strongest reading.** Roughly 35–50 shots per plotted coating.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5b
- **Would settle it:** A table of shots, exclusions and outcomes per coating.
- **Summary:** The figure shows fewer than 50 shots per coating.

### D-07: Velocity uncertainty

**Claim (verbatim).** "we estimate an uncertainty for each type of particle, ranging from ∆vc = 0.05 m.s−1 for the least coated particles to ∆vc = 0.1 m.s−1 for the most coated." (§4.2, pp. 10)

**Internal evidence.** Δv = 0.05 m/s on v0 = 0.17 m/s means δE/E = 2Δv/v0 ≈ 58 %, and 0.1 on 0.52 m/s about 39 %. Fig. 6c draws ±0.02 nJ at 34 nm (14 %), Fig. 5c ±0.16 nJ on 1.39 nJ (12 %), about 0.03 m/s. The standard errors of v_i² − v_f² from the plotted points are ±0.02, ±0.04 and ±0.07 nJ, matching Fig. 6c and not the Fig. 5c bars at 65 and 110 nm.

**Literature.** Not applicable.

**Alternatives.** Error bars may use different definitions; none is stated.

**Standard practice.** One defined uncertainty carried into E, including mass spread (±16 µm in d is about ±24 % in mass) (P-2).

**Strongest reading.** The uncertainty on E lies somewhere between about 5 % and 60 % depending on the definition.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: §4.2, Fig. 5c, Fig. 6c
- **Would settle it:** State how Δv and each error bar were computed.
- **Summary:** Text uncertainties are several times those implied by the error bars.

### D-08: Energy rises beyond force saturation

**Check.** Fig. 5c: 0.63 nJ at 65 nm, 1.39 at 110 nm, 1.54 at 140 nm, while force is flat from 65 nm. The raw points of Fig. 5b separate the 65 and 110 nm sets, and the standard errors (±0.04, ±0.07 nJ) support the rise. It would be marginal if the larger Δv of §4.2 were correct (D-07).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Energy roughly doubles from 65 to 110 nm.

### D-09: Continuous increase at every b

**Claim (verbatim).** "the kinetic detachment energy continuously increases with b for all values investigated here." (§4.2, p. 10)

**Internal evidence.** Means rise monotonically, but 1.39 ± 0.16 to 1.54 ± 0.17 nJ (110 to 140 nm) is within the bars, the 15 nm point (0.08 nJ) has a bar larger than itself, and 140 nm raw data are not shown.

**Literature.** Not applicable.

**Alternatives.** Saturation above 110 nm is compatible with the data.

**Standard practice.** Raw 140 nm and 15 nm shots (P-2).

**Strongest reading.** Energy increases from 34 to 110 nm.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5c, Fig. 6c
- **Would settle it:** More thicknesses above 110 nm with defined uncertainties.
- **Summary:** Rise is resolved from 34 to 110 nm, not beyond.

## Group D summary

- Verdicts: 2 Supported, 5 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-02, D-08
- Registry changes made in this phase: none
