# Group D: Superconducting Tc against localization

### D-01: no systematic dependence of Tc on T0

**Claim (verbatim).** "Tc exhibits no systematic dependence on T0" (Abstract; Sec. III, p. 5; Fig. 8)

**Internal evidence.** Fig. 8 plots about 17 films (3 at 2.41 W/cm2, about 11 at 3.29 W/cm2, 3 at 4.39 W/cm2). T0 runs from about 1.8e-3 to 0.13 K (1.9 decades, matching the text's "nearly two orders") and Tc from 2.1 to 3.8 K. There is no single monotonic trend: films with T0 of about 0.1 K have Tc of 3.2 K (2.41 W/cm2) or 2.1 to 2.2 K (4.39 W/cm2), and films at T0 of 0.002 to 0.014 K have Tc of 2.2 to 3.0 K. So Tc is not a function of T0 over the set. Caveats that qualify but do not reverse it: (i) the groups by power density sit in different regions (the 2.41 W/cm2 films have the highest Tc and fall with T0 from 3.8 to 3.2 K, three points); (ii) films without a transition above the lowest temperature (those with T0 below about 1.8e-3 K in Fig. 7, and the insulating films) are not in the plot, so only superconducting films are compared; (iii) "comparable values of Tc" is generous for a factor of 1.8; (iv) no correlation coefficient or sample-size statement is given; (v) Fig. 8 shows about 11 films at 3.29 W/cm2 while the Fig. 7 legend gives n = 5 at that power, so the sets differ and the caption of Fig. 7 limits it to room temperature (Q-4).

**Literature.** None needed for the observation.

**Alternatives.** The apparent absence of dependence could reflect confounding by power density, composition or film thickness effects, which are not controlled.

**Standard practice.** Report a rank correlation with uncertainty, mark the power-density groups, and include non-superconducting films as upper limits (P-21, P-22).

**Strongest reading.** Among the 17 superconducting films, Tc does not follow T0 in any single monotonic way.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-02: superconducting films on the same T0-R trend

**Claim (verbatim).** "Superconducting samples fall on the same trend as non-superconducting films, indicating that superconductivity emerges from a common disorder-controlled electronic landscape"

**Internal evidence.** Fig. 7 does not distinguish superconducting from non-superconducting films (symbols encode power, colour encodes p(N2)); the reader cannot check the first half. The second half, "a common disorder-controlled electronic landscape", is an interpretation with no test. Consistent with the trend being a property of the fitted T0 against R□ for all films, which would hold for any mechanism (C-10).

**Literature.** None opened.

**Alternatives.** The trend is a property of R(T) shapes and says nothing about the origin of superconductivity.

**Standard practice.** P-18: mark superconducting films in Fig. 7.

**Strongest reading.** If marked, the claim might hold; as shown it cannot be checked.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 7 (no marking of superconducting films)
- **Would settle it:** Fig. 7 with Tc-bearing films marked.

### D-03: decoupling of localization and the superconducting energy scale

**Claim (verbatim).** "indicating a decoupling between localization physics and the superconducting energy scale." (Abstract; Sec. III, p. 5)

**Internal evidence.** The inference rests on three things. (1) The null of D-01, which holds for the 17 superconducting films, one point of which is a power-density confound. (2) T0 as a measure of "localization physics", which is not established (C-04, C-10): the fitted T0 are far below the measuring temperatures. (3) The paper's own Fig. 1 and abstract state that Tc is suppressed as N2 flow raises R□ and drives films toward non-metallic conduction; R□ is the quantity T0 tracks (Fig. 7). So the same films show Tc falling with the disorder that the paper says T0 measures (Fig. 1, abstract) and, in Fig. 8, no dependence of Tc on T0. The two statements are not reconciled: they differ in the films chosen: Fig. 8 can only contain films with a measured Tc, so films in which Tc has fallen below the measurement range are absent. A selection that omits the films in which superconductivity is absent cannot demonstrate absence of coupling. The Tc/T0 plane is also sampled only at T0 of 1.8e-3 to 0.13 K, and all Tc values (2.1 to 3.8 K) are well below the 7.32 K reported for a ZrN film in reference 8 (C-003, abstract).

**Literature.** For granular superconductors the review of Beloborodov et al. (C-006) states that global coherence depends on the Josephson coupling relative to the charging energy, with the transition between superconducting and insulating states governed by the intergranular tunnelling conductance. For columnar films, that coupling is the intercolumnar boundary, which is the same boundary the paper says controls hopping (D-04). On that picture Tc and boundary-controlled transport would be expected to be linked, not decoupled.

**Alternatives.** (a) T0 is not a localization measure (C-04). (b) Power density, not disorder, sets Tc in Fig. 8 (the three groups separate by power). (c) Selection effect described above. None is tested.

**Standard practice.** P-12: a tier-3 claim needs stronger evidence than a scatter plot of 17 films; show Tc against a validated disorder parameter (kF l, R□ at a fixed temperature) for all films, including those without a transition.

**Strongest reading.** In a set of 17 superconducting ZrN films, Tc does not follow the fitted T0; nothing shows that this reflects separate physics for pairing and localization.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** C-04
- **Basis:** paper: Figs. 1, 7, 8, abstract; C-006
- **Would settle it:** Tc and normal-state R□ at a fixed temperature for every film, including the films with Tc below the base temperature, plotted together.

### D-04: coherence length against column width as the explanation

**Claim (verbatim).** "Pairing is therefore set by the local environment of the column interior, while hopping transport is governed by the highest-resistance path through the film, namely the intercolumnar boundaries." (Sec. III, p. 5; Conclusion)

**Internal evidence.** The argument takes xi(0) of 7 nm (E-05, one film, with 5 to 7 nm across fits) and a column width of 25 nm (Fig. 3d spans 21 to 34 nm). That xi is smaller than a column makes superconductivity within a column possible; it does not show that Tc is set by the column interior or that boundaries do not matter. The paper's own next sentence says the resistive transition "marks the onset of phase coherence across the columnar array rather than the loss of pairing within columns", which makes the observed Tc a boundary property, not a column-interior property; that reading predicts a link between Tc and boundary resistance (and so T0) and is at odds with the claim. No measurement distinguishes boundary from interior (for example, local probe, Tc of a film with no boundaries, thickness dependence, Hc2 anisotropy). Also, a film with xi of 7 nm and a thickness of 200 nm has no dimensionality constraint, so Ginzburg-Landau analysis of Hc2 near Tc is the bulk form assumed throughout.

**Literature.** C-006 (full text): "Strong Josephson coupling, J ≫ Ec , suppresses the phase fluctuations leading to the globally coherent superconducting state at sufficiently low temperatures", with the granular-superconductor insulating transition set by the intergranular coupling.

**Alternatives.** Confounding by growth power; T0 not a localization measure.

**Standard practice.** A mechanism for a tier-3 finding needs a discriminating measurement (P-8, P-27).

**Strongest reading.** xi(0) is smaller than the column width in the one film measured; the proposed partition into two regions is an untested hypothesis, and the paper's own sentence on phase coherence points the other way.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. III p. 5 (second paragraph of the explanation, internal tension), Fig. 3d; C-006
- **Would settle it:** Tc against intercolumnar-boundary resistance for films of fixed column width, or a normal-state boundary measurement.

## Group D summary

- Verdicts: 1 Supported, 3 Unsupported, 0 Partially Supported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01
- Registry changes made in this phase: none
