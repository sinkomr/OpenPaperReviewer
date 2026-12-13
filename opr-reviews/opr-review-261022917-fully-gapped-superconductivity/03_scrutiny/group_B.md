# Group B: Critical fields and superconducting parameters

Re-read for this group: Sec. III.B-C (pp. 3-5), Figs. 2(c)-(d), 3, 4(a)-(b), 4(d), Eqs. 3-7, and Sec. IV. Quantities were recomputed with a short script (Φ0 = 2.067 × 10⁻¹⁵ Wb).

### B-01: Tc ≈ 6 K across probes

**Claim (verbatim).** "A sharp superconducting transition is consistently observed around Tc ≈ 6 K, with Tc = 5.86 K from resistivity, 5.93 K from magnetization, 5.69 K from specific heat, and 5.68 K from the penetration-depth measurements" (Sec. IV, p. 9)

**Internal evidence.** Each value is visible in its figure: resistive drop near 5.86 K (Fig. 2(a) inset), diamagnetic onset at 5.93 K (Fig. 3(a)), heat-capacity jump at ≈5.7 K (Fig. 7), TDO rise near 5.7 K (Fig. 5(a) inset). The criteria differ (resistive onset/zero, magnetic onset, calorimetric jump, TDO midpoint not stated), which explains a 0.25 K spread. Values agree with Tc = 5.9 K for single crystals in [24] [C-001].

**Literature.** [24] [C-001]: "sharp (<0.1 K) superconducting transition at Tc = 5.9 K".

**Alternatives.** In5Bi3 (≈4.2 K) and In (3.4 K) are excluded as the main phase by the transition temperature.

**Standard practice.** CL-SUPERCONDUCTIVITY items 1-4 (P-15 to P-18): zero resistance, shielding, a bulk heat-capacity jump and agreement between probes are all shown. The Tc criterion for each probe is only partly stated; a note.

**Strongest reading.** As written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2(a), 3(a), 5(a) inset, 7; C-001

### B-02: Hc2(0) from resistivity

**Claim (verbatim).** "The estimated values of Hc2(0) are, 2448.08 Oe for Tc^onset and 1961.15 Oe for Tc^zero, consistent with the previous report." (Sec. III.B, p. 4)

**Internal evidence.** Fig. 2(d) shows onset points from 0 to 1600 Oe (down to ≈2.8 K) and zero-resistance points to 1600 Oe (≈2.2 K), with GL curves (Eq. 4) through them. The curves pass through the points, but the onset extrapolation from 1600 Oe at 2.8 K to 2448 Oe at 0 K is ≈35% beyond the data and model-dependent; no uncertainty is quoted (six significant figures). Fig. 2(c) shows curves up to 3000 Oe, yet points above 1600 Oe do not appear in Fig. 2(d); why is not said. The comparison with "the previous report" is handled in B-11.

**Literature.** See B-11.

**Alternatives.** Other extrapolations (WHH, two-band) give different Hc2(0); [24] [C-001] found the WHH form gives ≈0.9 kOe and a two-band fit ≈1.5 kOe for crystals with nearly linear Hc2(T). The GL form is empirical.

**Standard practice.** CL-SUPERCONDUCTIVITY item 5 (P-19): criteria stated (onset and zero) and compared with a thermodynamic probe (B-05). Uncertainty from the extrapolation (P-13) is missing; a note.

**Strongest reading.** Using the empirical GL form, the data extrapolate to Hc2(0) ≈ 2.0-2.5 kOe depending on criterion, with an unquoted extrapolation uncertainty.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(c), 2(d), Eq. 4
- **Would settle it:** Hc2(T) data below 2 K (or to higher fields at 2 K) and a stated extrapolation uncertainty.

### B-03: WHH underestimates; upward curvature

**Claim (verbatim).** "Because the WHH model describes the orbital-limited Hc2 of type-II superconductors in the dirty limit, this fit significantly underestimates the experimental Hc2 values and fails to capture the upward curvature observed at lower temperatures." (Sec. III.B, p. 4)

**Internal evidence.** No WHH curve is plotted in Fig. 2(d) or 3(c), and no WHH value is given, so "significantly underestimates" cannot be checked. Upward curvature is not apparent in the figures: the points in Fig. 2(d) and 3(c) follow the GL curve, which is concave-down at low T. The GL form (1 − t²)/(1 + t²) has positive curvature only for t > 0.58.

**Literature.** [24] [C-001] reports a near-linear Hc2(T) in single crystals exceeding WHH and interprets it as multiband. If the present data show the same, it bears on F-04, which the paper does not discuss.

**Alternatives.** Not applicable.

**Standard practice.** P-5: a model said to fail should be shown.

**Strongest reading.** The GL form describes the data; the WHH comparison is asserted only.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2(d), Fig. 3(c), Sec. III.B p. 4
- **Would settle it:** the WHH curve (with the measured slope at Tc) plotted on Fig. 2(d) and 3(c).

### B-04: GL fit implies conventional, orbital pairing

**Claim (verbatim).** "The excellent agreement of the data with the GL model suggests the conventional superconductivity, indicating that orbital pairing mechanism is dominant in In2Bi." (Sec. III.B, p. 4)

**Internal evidence.** Eq. 4 is an empirical interpolation. Agreement with it says that Hc2(T) has a common shape; it does not test the pairing mechanism or symmetry. "Orbital pairing mechanism" seems to mean orbital limiting of Hc2, which B-06 addresses separately. The paper also says (B-03) that the data show "upward curvature" not captured by WHH; in [24] [C-001] that behaviour is cited as evidence of multiband superconductivity, which would argue against reading the curve as a simple conventional one.

**Literature.** C-001 as above.

**Alternatives.** Many unconventional and multiband superconductors are also fitted by Eq. 4; nothing in the fit excludes them.

**Standard practice.** P-7, P-9: an interpretation of pairing needs a probe of the gap, not of Hc2(T)'s shape.

**Strongest reading.** Hc2(T) follows the GL interpolation formula; this is compatible with, but not evidence for, conventional pairing.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. 4, Fig. 2(d); C-001
- **Would settle it:** nothing about Hc2(T)'s fit form can settle pairing; the gap probes (groups C, D) are the relevant evidence.

### B-05: Hc2(0) from magnetization agrees with resistivity

**Check.** Fig. 3(c) shows magnetic-onset points from 2 to 6 K following a GL curve to 2619 Oe, 7% above the resistive-onset value 2448 Oe and 34% above the zero-resistance value 1961 Oe. "In good agreement" holds for the onset criteria, which is the like-for-like comparison. A thermodynamic and a resistive probe agree (P-19).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-06: orbital-limited Hc2

**Check.** 1.84 T/K × 5.86 K = 10.78 T, matching 10.79 T; Hc2(0) ≈ 0.2-0.26 T is ≈40 times smaller. The Clogston-Chandrasekhar weak-coupling estimate is approximate, but a factor of 40 leaves no doubt that orbital limiting dominates.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-07: ξGL(0) = 35.43 nm (and 36.6 nm)

**Check.** Recomputed from Eq. 5: Hc2 = 2619.38 Oe gives 35.44 nm and 2448.08 Oe gives 36.66 nm; both match. The value inherits the unquoted extrapolation uncertainty of B-02 (ξ ∝ Hc2^(−1/2), so a 20% error in Hc2 is 10% in ξ).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-08: Hc1(0) = 391.83 Oe after demagnetization correction

**Claim (verbatim).** "The obtained value of Hc1 = 391.83 Oe." with "Hc1^corrected = Hc1^expt/1 + NL" and "NL ≈ 0.062" (Sec. III.C, pp. 4-5)

**Internal evidence.** Fig. 4(b) shows Hc1^corrected(T) points from 1.8 to 5.8 K with a parabolic fit to 391.83 Oe; the points follow the fit. The correction is written Hc1^expt/(1 + NL). With Hint = Happ − NM and M = −Hint, as the paper itself states, Hint = Happ/(1 − NL), so the correct factor is 1/(1 − NL) = 1.066, not 1/(1 + NL) = 0.942. If the printed formula was applied, Hc1 is underestimated by ≈12%; if 1/(1 − NL) was applied and the formula is a typo, the value stands. Fig. 4(a) is labelled "after the demagnetization correction" but the Meissner-line slope is not compared with the full-shielding value. The deviation criterion ("strictly deviates from zero") depends on the noise threshold, not stated. A demagnetization factor of 0.062 for a 3.26 × 2.68 × 0.37 mm prism with the field along the 3.26 mm edge is plausible.

**Literature.** Aharoni [27] (not opened) is the standard source for NL.

**Alternatives.** Flux pinning at the edges of a polycrystal and the geometric barrier shift the first-penetration field; either can bias Hc1 by tens of percent.

**Standard practice.** T-MAGNETOMETRY item 6 (P-24): geometry and NL are stated, which is good. The criterion threshold and the sign of the correction need clarifying.

**Strongest reading.** Hc1(0) ≈ 370-420 Oe, depending on which correction was used and the deviation threshold.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III.C p. 4 (correction formula), Fig. 4(a)-(b)
- **Would settle it:** the correction actually applied and the deviation threshold, with Hc1 values before and after correction.

### B-09: λGL(0) = 101.9 nm and κ = 2.88

**Claim (verbatim).** "The estimated value of λGL(0) and κ are 101.9 nm and 2.88, consistent with the previous reports." (Sec. III.C, p. 5; abstract)

**Internal evidence.** Eq. 7, Hc1 = Φ0/(4πλ²)(ln κ + 0.5) with κ = λ/ξ, was solved with the paper's own inputs Hc1(0) = 391.83 Oe and ξGL(0) = 35.43 nm. The self-consistent solution is λ ≈ 71 nm, κ ≈ 2.0. Holding κ at the stated 2.88 gives λ ≈ 81 nm. Conversely, λ = 101.9 nm with κ = 2.88 gives Hc1 ≈ 247 Oe, not 392 Oe. So the stated λ does not follow from the stated Hc1, ξ and Eq. 7; the gap is ≈30-40% in λ. No uncertainty is given. λ(0) is reused as the absolute scale for the TDO superfluid density (C-05, C-06) and in Eq. 10 (C-02), so the discrepancy propagates.

**Literature.** For the "previous reports" comparison, see B-11.

**Alternatives.** A different Hc1 (e.g., uncorrected, or a GL-relation with a different form) may have been used without being stated. Whatever was done, the printed inputs and output do not match.

**Standard practice.** C-CONSISTENCY item 2 (P-4): derived numbers should be reproducible from the stated inputs.

**Strongest reading.** From the paper's own Hc1 and ξ, λGL(0) ≈ 70-80 nm and κ ≈ 2.0-2.3; In2Bi is type-II with a modest κ in this sample. The type-II conclusion is a separate claim (B-10) and stands; the stated value itself, which the abstract gives and the TDO analysis reuses, does not, so under the rubric this headline claim is Critical (revised in Phase 7 from Major, see `07_verification.md`).

- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Eq. 7, Sec. III.C p. 5, Fig. 4(b) (Hc1 = 391.83 Oe), B-07 (ξ = 35.43 nm)
- **Would settle it:** the calculation of λ from Eq. 7 with every input stated, or a corrected λ and κ propagated into the TDO analysis.

### B-10: type-II superconductivity

**Claim (verbatim).** "The coherence length, ξGL(0) = 35.43 nm, penetration depth, λGL(0) = 101.9 nm ... suggest ... type-II superconductivity." / "These parameters place In2Bi firmly in the type-II superconducting regime." (abstract; Sec. IV)

**Internal evidence.** Even with the corrected λ (B-09), κ ≈ 2.0 > 1/√2. Fig. 4(a) shows M(H) leaving the Meissner line at ≈350-400 Oe and decreasing gradually towards zero above 1000 Oe, and Fig. 4(d) shows reversible loops extending to ≈2000 Oe, both typical of a mixed state. Hc2 (2.0-2.6 kOe) > Hc1 (≈0.4 kOe). The ZFC/FC "bifurcation" (Fig. 3(a)) by itself does not distinguish type-I from type-II (pinning or an intermediate state in type-I can also split them), but it is not needed.

**Literature.** [24] [C-001] found κ ≈ 1.1 at 2 K in single crystals, falling to ≈0.75 near Tc ("borderline type-I closer to Tc"). The larger κ here is consistent with a shorter mean free path in the polycrystal; the type-II statement for this sample stands, but "firmly" is stronger near Tc than [24] would suggest for clean material.

**Alternatives.** A type-I sample with demagnetization (intermediate state) also gives gradual M(H), but not over a field range extending to ≈5Hc1 at 1.8 K with Hc2 from transport agreeing.

**Standard practice.** P-16, P-24 met.

**Strongest reading.** This sample is a type-II superconductor with κ ≈ 2-3.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 3(b)-(c), 4(a), 4(d); C-001

### B-11: "consistent with the previous report(s)"

**Claim (verbatim).** "consistent with the previous report" (Hc2(0), p. 4; ξ, p. 4) and "consistent with the previous reports" (λGL(0) and κ, p. 5)

**Internal evidence.** No source or value is given at any of these sentences.

**Literature.** The only prior In2Bi critical-field study the paper cites is [24] [C-001] (full text read). It reports Hc1 ≈ 490 Oe and Hc2 ≈ 950 Oe at 2 K, an extrapolated Hc2(0) ≈ 1.5 kOe, ξ ≈ 60 nm, λ ≈ 65 nm and κ ≈ 1. The paper's values (Hc2(0) 2.0-2.6 kOe, ξ ≈ 35 nm, λ ≈ 102 nm, κ ≈ 2.9) differ by factors of about 1.5 to 3. [29] [C-002] might hold other values but could not be read.

**Alternatives.** The difference may be physical (polycrystal vs clean single crystal, shorter ℓ raises Hc2 and κ), which would itself be worth stating; it is not "consistency".

**Standard practice.** P-9: comparisons need the values compared.

**Strongest reading.** The paper's parameters are of the same order as [24]'s but differ substantially in a direction consistent with a dirtier sample.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001; paper: pp. 4-5
- **Would settle it:** a table of this paper's parameters next to those of [24] and [29], with the difference discussed.

## Group B summary

- Verdicts: 5 Supported, 2 Partially Supported, 2 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-08 (Hc1 for C-01), B-09 (λ(0) for C-02, C-05, C-06), B-10 (type-II for E-04)
- Registry changes made in this phase: none
