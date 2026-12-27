# Group D: Hall hysteresis at zero displacement field

### D-01: Transport measurement method

**Check.** Four-terminal lock-in measurement, 100 nA at 7.777 Hz, ~10 mK, is standard. Missing details: field sweep rate, sweep range and direction protocol, magnet remanence, Hall-bar geometry and contact pairs (P-22 to P-24). Those matter for D-05; as a statement of what was done the claim stands.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-02: Up and down sweeps differ by hundreds of ohms to kilo-ohms

**Check.** Fig. 3a shows eleven offset traces. Reading the n = 0.13 ×10^12 cm^-2 trace, the up-sweep stays on a higher plateau until ~7.6 T and then drops, while the down-sweep sits lower by ≈2-3 kΩ between ~6.6 and 7.6 T; for the upper traces the separation is a few hundred ohms. Loops are closed on both sides. As described. The traces are "representative" without saying how they were chosen (P-16), a note only.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-03: ΔRxy map shows positive and negative regions

**Check.** Fig. 3b (colour scale ±0.3 kΩ, saturating for the larger kΩ differences) shows a large positive region (n ≈ 0.1-0.25, B ≈ 6-8.5 T) and blue and red striped regions at lower field. As described.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-04: Hysteresis tracks the negative-compressibility transitions

**Claim (verbatim).** "Between B = 5.5 T and B = 6.5 T, the ∆Rxy tracks the regions of the observed negative compressibility, supporting the first-order character of the subband phase transitions." (p. 4)

**Internal evidence.** The comparison is between different devices under different conditions. Compressibility comes from D1 (single back gate, ~300 mK, displacement field rising with n). Hysteresis comes from D3 (dual-gated, ~10 mK, D = 0). No overlay of the negative-compressibility trajectories of Fig. 2a on the ΔRxy map is shown, and Fig. 3b is plotted against n, not νLL. The reader cannot check "tracks" directly. A rough comparison is possible. The striped hysteresis features in Fig. 3b,c between ~5 and 6.5 T run diagonally across n ≈ 0-0.35 ×10^12 cm^-2, which at 5.5 T is νLL ≈ 0-2.6. The staircase in Fig. 2a lies between νLL = −2 and 6 over 4.5-6.5 T. So the hysteresis lies in the same general region of the ν-B plane, but a feature-by-feature match is not shown. The strongest hysteresis (6-8.5 T, 1 < ν < 2) lies above the field range of the negative-compressibility staircase, which in the mean-field model (Fig. 2e, 7 T) has no transitions. The paper attributes that feature to filling a polarized (b,−1) level, not to a subband transition (D-06). Since D1 is single-gated, its D at n ≈ 0.3 ×10^12 cm^-2 is not zero. D3 at D = 0 therefore probes a different point in the n-D plane, and E-03 shows that D shifts the crossings.

**Literature.** [C-001] linked hysteresis to specific crossings by showing, in the same sample, that the onset of hysteresis is "strictly correlated" with suppression of the QH minimum at the crossing.

**Alternatives.** The hysteresis could come from other first-order flavour transitions in the same n-B window, such as valley or spin reorderings within one subband, which need not coincide with the negative-compressibility features. Nothing shown separates them.

**Standard practice.** Compare in the same device, or at matched D, with an overlay in νLL-B coordinates (P-9, P-30).

**Strongest reading.** Field-sweep hysteresis appears in D3 in the n-B region where subband LLs cross. The low-field part (5-6.5 T) lies in the same filling window as the negative-compressibility staircase seen in D1. That these are the same transitions is plausible but not demonstrated.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a, 3b,c; Methods (devices, temperatures, single vs dual gate); C-001
- **Would settle it:** ΔRxy replotted against νLL with the Fig. 2a negative-compressibility trajectories overlaid, at a D chosen to match D1's D(n), or compressibility and hysteresis in the same device.

### D-05: Hysteresis confirms first-order character

**Claim (verbatim).** "We show that these transitions exhibit hysteretic Hall responses in magnetic field, confirming their first-order character" (Abstract)

**Internal evidence.** Fig. 3a shows closed loops with abrupt, step-like switching at different fields on the up and down sweeps (for example n = 0.13: up-sweep drop near 7.6 T, down-sweep rise near 6.6 T). Hysteresis spanning ~1 T with sharp jumps is the textbook signature of metastability at a first-order transition, and this is the paper's strongest piece of evidence. Missing from the paper (P-8, P-19, P-23, P-34): sweep rate and any dependence on it; repeated cycles or reproducibility of the switching fields; temperature dependence; whether the loops depend on the sweep range (minor loops); and any comparison region where hysteresis is shown to be absent beyond the white areas of the maps (P-7). The maps do show near-zero ΔRxy at n > 0.4, which works partly as an internal control.

**Literature.** In the GaAs benchmark [C-001], hysteresis was tied to an Ising quantum-Hall ferromagnet by showing that "the hysteresis disappears at temperatures above the estimated Ising critical temperature", and was checked against thermal cycling. [C-003] tested hysteresis by repeating gate sweeps "as slow as 3 mV s−1". The present paper reports neither kind of test.

**Alternatives.**
(1) Magnet remanence or lag. A field offset δB shifts the trace by δB·dRxy/dB, but it cannot produce plateaus that persist about 1 T past the switching field. This is largely excluded by the loop shape.
(2) Sweep-rate-dependent non-equilibrium effects in the QH regime: eddy currents induced by dB/dt, slow charge relaxation in the gates, heating. These can make up- and down-sweeps differ near plateau transitions. A rate-dependence test would exclude them; none is reported.
(3) Disorder-pinned domains and slow relaxation. These still imply metastability, which supports first-order character in a weaker sense.
(4) Hysteresis from contact or edge-state equilibration. Not excluded, but unlikely to give a sign pattern that follows LL trajectories.

**Standard practice.** CL-PHASE-TRANSITIONS 4 asks that hysteresis be "shown to belong to the sample and not to the way the measurement was made", by rate and temperature dependence.

**Strongest reading.** The Hall response is hysteretic in field, with abrupt switching, in the region of subband LL crossings. This is strong evidence of metastable competing states, consistent with first-order transitions. Without rate and temperature tests, "confirming" is stronger than shown. That the hysteretic transitions are the compressibility transitions is a separate, partly supported point (D-04).

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a,b; Methods (no sweep rate, no temperature dependence); C-001; C-003
- **Would settle it:** ΔRxy loops at two or more sweep rates and several temperatures, showing rate-independent switching fields and disappearance of hysteresis above an interaction-scale temperature.

### D-06: Strongest feature is filling a polarized (b,−1) level

**Claim (verbatim).** "The strongest feature occurs at 1 < νLL < 2 and 6 T < B < 8.5 T and likely corresponds to filling a spin- and valley-polarized level in the (b, −1) manifold, echoing the hysteresis observed at transitions between symmetry-broken quantum Hall states in GaAs [2]." (p. 4)

**Internal evidence.** Recomputed: at n = 0.2 ×10^12 cm^-2 and B = 7 T, νLL = 0.2×10^12/(7 × 2.418×10^10) ≈ 1.18, inside 1-2. The location agrees with the stated window. That this window corresponds to filling a polarized (b,−1) level depends on the D = 0 LL diagram (Fig. 3d), which comes from the D1 labelling (B-05), and the claim is hedged ("likely").

**Literature.** [C-001] is a two-subband wide quantum well. Its hysteresis arises where "Landau levels with opposite spins and different subband indices are brought close to degeneracy by applying an external electric field". The analogy holds, but [C-001] is itself a subband-crossing case (see F-01).

**Alternatives.** Other flavour reorderings in this window; not tested.

**Strongest reading.** The strongest hysteresis lies in a window that the authors' diagram associates with (b,−1) filling. The assignment is tentative.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b,d; C-001
- **Would settle it:** the compressibility at these fields and fillings in a device at matched D, showing a (b,−1) transition there.

### D-07: Opposite orbital magnetization gives opposite-sign hysteresis

**Claim (verbatim).** "The twofold spin-degenerate K′ and K levels in the (B, 1) manifold carry opposite orbital magnetization, so filling them is expected to change the total orbital magnetization in opposite directions. This is consistent with the opposite-sign hysteretic features observed at −2 < νLL < 0 and 0 < νLL < 2" (p. 4)

**Internal evidence.** ΔRxy is defined as up-sweep minus down-sweep Rxy. At a first-order transition in field, the up-sweep keeps the low-field phase metastably and the down-sweep keeps the high-field phase. ΔRxy then equals Rxy(low-field phase) − Rxy(high-field phase) at the same B, so its sign is set by the Hall resistances of the two competing states. The paper gives no derivation, model or reference that connects the sign of ΔRxy to the sign of the change in orbital magnetization. Nor does it say why filling a level with one sign of magnetization should make the low-field phase have the higher Rxy. Without that link, "consistent with" cannot be tested: any sign pattern could be called consistent by choosing which level is filled.

**Literature.** Opposite orbital moments of K and K′ in gapped Bernal bands are established (for example, [C-002] discusses "valley-locked orbital magnetic moments"). The mapping to the sign of ΔRxy is the paper's own step.

**Alternatives.** The sign could follow from which competing state has the larger |Rxy| (its filling or gap) regardless of magnetization.

**Strongest reading.** The two low-field hysteretic regions have opposite signs and sit where the diagram places filling of (B,1,K′) and (B,1,K).

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b-d; definition of ΔRxy in Fig. 3 caption; C-002
- **Would settle it:** a model (for example a two-state free energy with Zeeman-like coupling of orbital moments to B) predicting the sign of ΔRxy for each transition, compared with the measured signs. That would make the statement testable.

### D-08: Opposite-sign signals from (B,1,K′) vs (B,1,K) transitions; subband transitions as a means of engineering hysteresis

**Claim (verbatim).** "Transitions from (B, 1, K′) to different flavors of (b, −1) produce multiple positive hysteresis signals, while transitions from (B, 1, K) lead to hysteresis of opposite sign. These findings establish the subband transitions as an additional means of engineering magnetic hysteresis." (p. 4)

**Internal evidence.** The multiple striped features of opposite sign at 5-6.5 T are visible (Fig. 3b,c). Assigning them to transitions from specific (B,1) valleys rests on the D = 0 diagram (B-05) and on the sign mapping of D-07. "Establish" rests on D-04 and D-05.

**Strongest reading.** Several hysteretic features of both signs appear in the subband-crossing region. Their assignment to specific valley-to-subband transitions is the authors' interpretation.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b-d
- **Would settle it:** the measurements that settle D-04 and D-07.

## Group D summary

- Verdicts: 3 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-05, D-07 (E-03, E-04, F-03)
- Registry changes made in this phase: none
