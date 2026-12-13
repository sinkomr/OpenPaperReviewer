# Group B: Crystal structure under pressure (XRD)

### B-01: C-centering-violating reflections at 0.3 GPa

**Check.** Fig. 1a (15 K, 0.3 GPa) shows weak reflections at odd H for K = 0 in the (H0L) map that are absent in Fig. 1b; Table S1 refines the 0.3 GPa data in Pb21m with R = 0.040 on 682 observed reflections. The extinction argument is the standard one and the figure shows it.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-02: Pb21m → Cmcm transition near 1 GPa

**Claim (verbatim).** "Our data reveal a clear structural phase transition near 1 GPa. … Upon increasing pressure to 1.5 GPa, these specific reflections vanish completely [Fig. 1(b)], signaling a transition to the Cmcm space group." (p. 2)

**Internal evidence.** Two pressures bracket the change: 0.3 GPa (Pb21m) and 1.5 GPa (Cmcm) (Fig. 1, Table S1). The 1.5 GPa map has a higher, structured background (Fig. 1b), so "vanish completely" means below the detection limit of that map, which is not stated. Table S1 volumes give a further, unremarked sign of a transition: V falls by 5.1% from 0.3 to 1.5 GPa (521.58 → 495.16 Å3, about 4.2%/GPa) but by only 8.9% over the next 4 GPa (about 2.2%/GPa), so most of the extra compression lies in the bracket.

**Literature.** Chi et al. [C-003] report a similar volume (495.2 Å3 from their a, b, c at 1.3 GPa, 4 K) and an anomaly near 1 GPa but refine Cmcm on both sides and report no structural transition; the paper does not discuss why that study saw none.

**Alternatives.** Weak superstructure reflections fading below the background of a noisier map without a true symmetry change; a gradual rather than discontinuous change. Only two pressures are shown, so neither "near 1 GPa" nor the character of the transition is pinned down, but the loss of the reflections plus the volume step make a transition within 0.3–1.5 GPa the plain reading.

**Standard practice.** P-30, P-33: intermediate pressures and the intensity of a superstructure reflection versus pressure would locate it and show its order; optional for the claim as worded.

**Strongest reading.** A change from Pb21m to Cmcm symmetry occurs between 0.3 and 1.5 GPa at 15 K, accompanied by an anomalously large volume decrease.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-03: Cmcm stable to 16.5 GPa

**Check.** Table S1 refines all five data sets from 1.5 to 16.5 GPa in Cmcm with R between 0.035 and 0.074 and S ≈ 1.0, and Fig. S1 shows smooth evolution; Takahashi et al. likewise report no structural transition under pressure [C-001]. Reciprocal-space maps above 1.5 GPa are not shown, so the absence of weaker symmetry breaking rests on refinement statistics. The volume uncertainties in Table S1 are inconsistent with the lattice-parameter uncertainties (at 0.3 GPa V = 521.58(3) Å3, while the a, b, c uncertainties propagate to about ±1.2 Å3), a Minor reporting error that does not change the claim.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-04: Transition coincides with the reported TN anomaly

**Claim (verbatim).** "First, the transition pressure (∼ 1 GPa) coincides remarkably well with the previously reported anomaly in the pressure dependence of the Néel temperature TN and a localized jump in the ordered magnetic moment24 ." (p. 2)

**Internal evidence.** The transition is bracketed between 0.3 and 1.5 GPa (B-02), so the coincidence is within ±0.6 GPa, not "remarkably well".

**Literature.** Ref. [24] reports TN rising by >50% at ~0.95 GPa with a moment jump [C-003]; the citation is accurate. L. Zheng et al. [C-004], cited only in the SI, find a gradual TN increase to ~2 GPa and "no observable change" of moment, i.e. no abrupt 1 GPa anomaly. The anomaly the paper aligns with is therefore disputed in the literature, and the paper does not say so.

**Alternatives.** Sample-dependent anomalies (the two neutron studies differ); coincidence within a coarse pressure bracket.

**Standard practice.** P-59: compare with all prior measurements of the same quantity, including discordant ones.

**Strongest reading.** The structural change lies within 0.3–1.5 GPa, a range that contains the ~1 GPa TN anomaly reported by one study and not seen by another.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** none
- **Basis:** paper: Fig. 1, Table S1; C-003; C-004
- **Would settle it:** XRD at several pressures between 0.3 and 1.5 GPa on the same batch, together with TN measured on that batch.

### B-05: Straightening of ladders, more symmetric Fe–S coordination

**Claim (verbatim).** "This transition corresponds to a straightening of the Fe-ladder framework and an increase in the overall symmetry of the Fe-S coordination environment." (p. 2)

**Internal evidence.** Fig. S1a shows the FeS4 bond-angle variance falling from about 8.5 to 6.6 deg² between 0.3 and 1.5 GPa (and towards zero by 12.5 GPa), supporting a more regular tetrahedron. The space-group change raises symmetry by definition. No ladder tilt angle, Fe–S–Fe angle or other measure of "straightening" is reported.

**Literature.** Not needed.

**Alternatives.** None for the tetrahedral regularisation; "straightening" is not quantified.

**Standard practice.** P-49: report the structural parameters the interpretation names.

**Strongest reading.** The FeS4 tetrahedra become more regular and the symmetry rises to Cmcm across the transition; a straightening of the ladder framework is not shown.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S1a; paper: Table S1
- **Would settle it:** the Fe–S–Fe angles and ladder tilt from the deposited CIFs, tabulated against pressure.

### B-06: Structural basis for enhanced superexchange

**Claim (verbatim).** "The transition to the Cmcm phase thus provides a natural structural basis for the reinforcement of magnetic correlations observed in this pressure range, as the straightening of the Fe-S-Fe angle enhances superexchange interactions" (p. 2)

**Internal evidence.** No Fe–S–Fe angle, exchange estimate or magnetic measurement near 1 GPa is given in this paper; the neutron data start at 2 GPa. The "reinforcement … observed" is the result of ref. [24].

**Literature.** [C-003] reports the reinforcement; [C-004] does not see an abrupt one. Chi et al. themselves argue that a lattice-driven exchange change would give a gradual TN increase and propose a different origin [C-003].

**Alternatives.** Electronic (orbital) reconstruction without a structural cause, as proposed in [C-003]; sample dependence.

**Standard practice.** P-9: an exchange-path argument needs the bond angles and, ideally, a calculation.

**Strongest reading.** A plausible hypothesis that the paper does not test.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 2; C-003; C-004
- **Would settle it:** Fe–S–Fe angles from the CIFs and an exchange calculation (or TN measured) on both sides of the transition in the same batch.

## Group B summary

- Verdicts: 3 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02 (B-04 to B-06)
- Registry changes made in this phase: none
