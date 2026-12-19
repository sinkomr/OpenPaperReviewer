# Group D: Corner response in the loss-induced circuit (lambda = 10)

### D-01: Realization of loss-induced quadrupole topology

**Claim (verbatim).** "we experimentally realize loss-induced quadrupole topology in a square-octagon RLC circuit whose ideal Hermitian limit is a gapped trivial insulator" (Abstract; Conclusion)

**Internal evidence.** What is measured is the node-to-ground impedance of a 4 x 4-cell, 128-node board (aggregate spectrum and one-node-at-a-time maps). Without resistors at lambda = 10 the map has no corner concentration (Fig. 4b, scale 0-1.5 ohm). With resistors on b, c, f, g at R = 6.61 mohm, Fig. 3c (f = 1.04 MHz) shows corners at ~55, 53, 49 and 42 ohm against at most ~28 ohm elsewhere among ungrounded nodes and ~0 on the 64 grounded nodes; Fig. 4d at omega_c shows corners ~52, 40, 39, 30 ohm against ~5-20 ohm. At R = 100 mohm (Fig. 4c) corners are ~7-9 ohm, comparable to many edge and interior nodes (3-10 ohm). The topology itself (gap closing, Wilson loops, edge dipoles) is not measured; it is calculated in the SM. Only two lossy samples exist, both nominally far above gamma_bar_c (8x and 120x), so no sample shows the system below, near and above the transition.

**Literature.** [57] (opened, C-003) is the earlier loss-induced quadrupole experiment; there the Hermitian limit is gapless, and the authors compared a loss configuration opening a topological gap with one opening a trivial gap ("no in-gap mode has been observed") and measured the bulk bandgap, gapped edge states and in-gap corner states. The present system differs in having a gapped trivial Hermitian limit, which is the new element ([59] proposes it; unverified, C-001).

**Alternatives.** (1) Strong-loss limit: at 1/R ~ 151 S against omega_c C1 ~ 0.065 S the grounded sublattices are effectively shorted, and the retained sites form a reconfigured lattice whose boundary response does not require non-Hermitian topology; the paper itself notes induced damping proportional to lambda^2/gamma_bar in the retained subspace (p. 6). No Hermitian control with those nodes simply grounded is shown. (2) Corner nodes have fewer admittance paths and so a larger baseline |Z|; the Hermitian lambda = 10 board (4b) argues against this as the sole cause. (3) Component tolerance (4%) producing localized maxima; the unequal corners (52 vs 30 ohm; Fig. 2f 6x) show this matters. (4) The loss strength is itself uncertain (C-02).

**Standard practice.** A demonstration of a loss-driven transition normally includes a sub-threshold or trivially-lossy configuration, a sweep of the loss through the threshold, a bulk or edge signature, and a measured loss (P-24 to P-28, benchmark [57]). The paper has the Hermitian trivial control (4b) and two above-threshold lossy samples; it does not have the others.

**Strongest reading.** Adding patterned grounding resistors to a trivial-Hermitian lambda = 10 RLC circuit produces a corner-dominated impedance response at the design frequency that is absent without them, larger at smaller R, in agreement with the sign of the predicted outcome. This is evidence of corner response consistent with the predicted phase. It does not show a loss-driven transition or measure the topology, and it cannot yet be told from the trivial effect of strongly grounded nodes.

**Defence check (Phase 7).** The authors can answer that the same board has no corner response without resistors (Fig. 4b) and a strong one with them (Fig. 4d), that corner impedance is the standard circuit signature (p. 2), and that the strong-loss picture (p. 6, "eliminating the resistively grounded sublattices") describes the predicted phase, not a rival. Their own p. 5 sentence, "characterizes response visibility, not the bulk topological invariant", concedes the map is not a topology measurement, yet the abstract and conclusion state realization without that qualifier. What is missing is the transition (no sub-threshold sample or sweep) and any topology measurement. Severity stays Major.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b, Fig. 3c, Fig. 4b-d, p. 5-6; C-003
- **Would settle it:** the same board with R swept through gamma_bar_c (for example gamma_bar ~ 2, 10, 20, 40, 100, with the effective loss measured), plus a Hermitian control with b, c, f, g tied to ground, and one bulk or edge measurement (for example gapped edge-state spectroscopy as in [57]).
- **Summary:** A corner-dominated impedance response appears with grounding and not without; no transition, topology measurement or strong-loss-limit control is shown.

### D-02: Bulk to edge to corner progression in Fig. 3a-c

**Check.** Fig. 3a (scale 0-30 ohm): interior ungrounded nodes up to ~28 ohm, edge and corner nodes below ~10; Fig. 3b (0-25): top and right edge nodes up to ~22 ohm, interior below ~5; Fig. 3c: corners 42-55 ohm. Independent scales per map and by-eye classification (no criterion), as the caption states.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The three maps show bulk-, edge- and corner-dominated patterns at the stated frequencies.

### D-03: Corner-localized responses consistent with the predicted phase

**Claim (verbatim).** "Impedance spectroscopy and spatial maps reveal corner-localized responses consistent with the predicted quadrupole phase." (Abstract)

**Internal evidence.** Observation: Fig. 3c and Fig. 4d show corner-dominated maps for the R = 6.61 mohm board (corners 30-55 ohm against ungrounded noncorner nodes mostly below ~20 ohm; the largest ungrounded noncorner node in 3c, ~28 ohm, is below the weakest corner, ~42 ohm). The ratios quoted for 4d are 7.671 (all noncorner) and 3.870 (ungrounded noncorner). Fig. 4c (R = 100 mohm) is only weakly corner-enhanced (ratio 1.452 against ungrounded nodes; many edge and interior nodes at 3-10 ohm against corners ~8). "Responses" in the plural therefore rests on Fig. 3c and Fig. 4d.

**Literature.** Corner impedance peaks are the standard topolectrical signature ([30], opened in Phase 7, C-006).

**Alternatives.** As in D-01: shorting of the grounded sites, finite-size coordination effect, tolerance. "Consistent with" is a weak criterion because these alternatives predict the same signature. The judgement on what the data show about topology is made in D-01.

**Standard practice.** One board, one measurement per condition, no repeat or uncertainty (P-3, P-20); the nominal loss is not measured (C-02).

**Strongest reading.** A corner-dominated impedance response with unequal corners is measured at the design frequency on the board with R = 6.61 mohm, and a weaker one at R = 100 mohm; this is what the predicted phase would give, without excluding other explanations.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c, Fig. 4d, p. 5
- **Summary:** The maps show corner-localized response at the smaller R, as stated; the wording only claims consistency with the predicted phase.

### D-04: P peak and Fig. 3c jointly identify a corner response

**Claim (verbatim).** "The experimental peak near ω/ωc = 1 and the map in Fig. 3(c) jointly identify a localized corner response."

**Check.** In Fig. 3e the experimental normalized P-tilde has a baseline of ~0.5 over 0.4-1.6 omega_c and values ~0.86 and ~0.89 at the frequencies of the bulk and edge maps (a) and (b), against ~0.98 at (c). The ~10% difference between the bulk, edge and corner maps in P-tilde shows that P does not discriminate corner from edge or bulk here; the corner identification comes from the map alone. Simulation and theory have a baseline of ~0.05-0.09 and a sharp single peak, so the experimental curve differs in kind, which the paper acknowledges (normalization "does not imply quantitative agreement"). P-tilde divides by each curve's own maximum, which removes the absolute difference.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3e, Fig. 3a-c, p. 4
- **Would settle it:** show absolute P (SM Fig. S5) with its uncertainty, and the P values at the frequencies of maps (a)-(c).
- **Summary:** The map identifies the corner response; the P curve peak does not separate it from the bulk and edge frequencies.

### D-05: lambda = 10 without grounding has no corner concentration

**Check.** Fig. 4b (scale 0-1.5 ohm) shows node values of 0.2-1.2 ohm spread over the lattice with no corner standing out; this is the same board later measured with resistors (4d). No ratio is quoted in the main text; Fig. 1b point B is shown unresolved. The control is appropriate and informative for the Hermitian trivial case; it does not address the strong-loss alternative (D-01).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The unresisted lambda = 10 board shows no corner concentration in the map.

### D-06: Consistency with the Hermitian quadrupole and trivial phases

**Check.** Fig. 4a (lambda = 0.1) has corner-concentrated response (corners ~100-150 ohm, rest ~0) and Fig. 4b (lambda = 10) has none, matching the predicted phases on either side of lambda_c = sqrt(2). The two boards use different C1 (100 vs 10 nF); the comparison is of two circuits, not one tuned across lambda_c.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The two Hermitian maps are consistent with a quadrupole and a trivial phase.

### D-07: Spectra agree qualitatively with theory and simulation

**Check.** Fig. 4a: measured aggregate ln Z has a peak at ~1.08 omega_c, ln Z ~ 7.8, with simulation peaking at ~10.8 and theory with sharper resonances at other frequencies; Fig. 4b: measured and theory spectra follow the same shape except the theory's sharp features; Fig. 4d: measured maxima ~6.8 against theory and simulation ~8.3, broader, as the paper states. The statement is "qualitatively" and omits (c), where the measured curve peaks near 0.9 omega_c at ~6.1 against theory at ~6.7 near 1.05.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Qualitative agreement holds as worded; measured peaks are lower and broader, as the paper notes.

## Group D summary

- Verdicts: 5 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-03
- Registry changes made in this phase: none
