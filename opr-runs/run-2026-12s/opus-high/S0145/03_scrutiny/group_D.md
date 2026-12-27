# Group D: First-principles results

Recomputed from Table I (Co + Fe site moments of Al2CoFe, µB): −5…−1%: 3.526, 3.561, 3.598, 3.616, 3.637; 0%: 1.179; +1…+5%: 1.592, 1.885, 1.746, 1.654, 1.408. Fig. 5(b) totals (±0.02 µB/f.u.): 0%: 1.98; compressive 1–5%: 3.14–3.15; tensile 1%: 1.48, 2–5%: 1.40–1.39.

### D-01: Co2FeAl is ferromagnetic with ≈ 5 µB, as Slater–Pauling predicts

**Check.** Fig. 5(a) gives 5.000 µB/f.u. at and below zero strain; Table I gives parallel Co (1.169) and Fe (2.964) moments. The Slater–Pauling rule Mt = Zt − 24 gives 29 − 24 = 5 µB for Co2FeAl [C-007]. The site sum 2 × 1.169 + 2.964 = 5.30 µB implies about −0.3 µB on Al and in the interstitial region, of a plausible size.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The calculated 5.000 µB and parallel moments agree with the Slater–Pauling value for Co2FeAl.

### D-02: ordered cells represent the amorphous films

**Claim (verbatim).** "Ordered reference structures are therefore employed as representative models to capture the essential local bonding motifs and hybridization effects introduced by excess Al." (p. 4)

**Internal evidence.** No comparison between the films and the model is made: no measured coordination, bond length, or element-resolved moment. The model has Co:Fe = 1:1 and 50% Al; the films' Co:Fe ratio is not given (A-01). The paper states the limitation, "these models do not represent the exact amorphous structure" (p. 4), but the abstract and summary then say the calculations "reveal" the origin of the measured effect (E-02), so the conclusions do not carry the limitation through.

**Literature.** None cited for representativeness.

**Alternatives.** Other ordered or disordered models of the same composition (L21-type with Al antisites, B2, special quasirandom structures, or amorphous cells from ab initio molecular dynamics) might give different strain responses; none was tried.

**Standard practice.** Test the conclusion on more than one structural model, or on an amorphous or SQS cell (P-13).

**Strongest reading.** One ordered Al2CoFe cell is used as a hypothesis-level model of the Al-rich local environment.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Depends on:** A-01, A-02
- **Basis:** paper: p. 4; paper: p. 2 (amorphous films); paper: abstract
- **Would settle it:** The same strain calculation on an amorphous or SQS Co–Fe–Al cell of the measured composition, or a local-structure measurement matching the model.
- **Summary:** Representativeness is asserted, not tested. The paper states the limitation but its conclusions ignore it.

### D-03: Al2CoFe is dynamically and thermodynamically stable

**Check.** The phonons and formation energy are in SM Fig. S3, which is not available. A negative formation energy alone does not establish thermodynamic stability against competing phases (this needs the convex hull), so the claim may be stated more strongly than its evidence; this is the reviewer's reasoning, not a sourced point.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4
- **Would settle it:** SM Fig. S3, and the energy above the convex hull of Co–Fe–Al phases.
- **Summary:** Evidence only in supplementary material that is not available.

### D-04: antiparallel Co–Fe moments and a reduced total moment at zero strain

**Check.** Table I gives Co −0.708 and Fe 1.887 µB at 0%, as quoted; the total is far below 5 µB in both Table I (site sum 1.18) and Fig. 5(b) (1.98). The two values disagree with each other (see D-06), but both bear out "substantially reduced". Whether the antiparallel state is the lowest-energy one is not shown (D-05).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The quoted site moments are those of Table I, and both representations show a much reduced total moment.

### D-05: compression enhances the total moment of Al2CoFe

**Claim (verbatim).** "the Al2 CoFe model displays an inverted strain response: compressive strain enhances the total magnetic moment" (p. 4)

**Internal evidence.** Both Table I (3.53–3.64 vs 1.18 µB) and Fig. 5(b) (3.14 vs 1.98 µB/f.u.) show it. The change is a step between 0 and −1%, then flat to −5% (Fig. 5b), i.e. a switch between two magnetic solutions (Co antiparallel at 0%, parallel under compression), not a continuous response. No total energies of the two configurations are given at any strain, the initial moments are not stated, and the U sensitivity is not shown (D-08). The strain type is "uniaxial" in Fig. 5 and "epitaxial" in Table I; the protocol is not described (P-2, P-16).

**Literature.** For ordered Heuslers, the ground-state total moment is fixed by the configuration and band filling [C-007], so which configuration is lowest decides the result.

**Alternatives.** Convergence to different self-consistent solutions depending on the starting moments, with the parallel solution metastable under compression. Nothing in the main text excludes this.

**Standard practice.** Total energy of parallel and antiparallel Co–Fe configurations at each strain (P-28), and tests over U (P-27).

**Strongest reading.** The reported self-consistent solutions under ≥ 1% compression have a parallel Co moment and a larger total moment than the solution reported at zero strain.

- **Headline:** no (a model result; the abstract states the mechanism built on it, E-02 and E-03)
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table I; paper: Fig. 5(b); paper: p. 2; C-007
- **Would settle it:** Total energies of the parallel and antiparallel Co–Fe configurations versus strain, at two or three U values.
- **Summary:** Both Table I and Fig. 5(b) show a larger moment under compression, but as a step to another magnetic solution whose energy relative to the zero-strain state is not given.

### D-06: tension suppresses the total moment of Al2CoFe

**Claim (verbatim).** "while tensile strain suppresses it [Fig. 5 (b)]." (p. 4)

**Internal evidence.** Fig. 5(b) shows 1.98 → 1.48 → ≈ 1.40 µB/f.u. Table I gives the opposite: the Co + Fe sum is lowest at 0% (1.18 µB) and higher at every tensile strain (1.59, 1.89, 1.75, 1.65, 1.41 µB). The Table I caption itself says "leading to a reduced net moment under tensile strain", which its own numbers do not show relative to zero strain. To reconcile the two, the Al and interstitial contribution would have to be +0.80 µB at 0% and −0.01 to −0.48 µB under tension (and −0.38 to −0.50 µB under compression), a swing far larger than the ≈ −0.1 to −0.3 µB found in Co2FeAl (D-01; Galanakis et al. list Al at −0.099 µB [C-007]). The Fe moment at 0% (1.887 µB) is also out of line with both neighbours (2.729 at −1%, 2.492 at +1%).

**Literature.** As for D-05.

**Alternatives.** One of the two (table or figure) is wrong, or they come from different runs; the zero-strain point may be a different solution from the tensile ones.

**Standard practice.** One consistent set of site and total moments (P-16, P-17).

**Strongest reading.** Fig. 5(b) shows tensile suppression; Table I, from the same paper, does not.

- **Headline:** no (a model result; the abstract states the mechanism built on it, E-02 and E-03)
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table I; paper: Fig. 5(b); paper: Table I caption
- **Would settle it:** The full site-resolved moments (Co, Fe, Al, interstitial) and total for each strain from one consistent set of calculations.
- **Summary:** Table I's site moments give a higher net moment at every tensile strain than at zero strain, contradicting the tensile suppression shown in Fig. 5(b).

### D-07: compression flips the Co moment parallel to Fe

**Claim (verbatim).** "Under compressive strain, the Co moment undergoes a spin-flip (sign reversal, Table I) and aligns parallel to the Fe moment, resulting in a pronounced increase in the increase in the total magnetization." (p. 4)

**Internal evidence.** Table I shows the sign change between 0% and −1%. As in D-05, whether this is a ground-state change or a different metastable solution is not shown, and with no strain points between 0 and −1% the critical strain is unknown. ("Increase in the increase" is a typographical repetition.)

**Literature.** Not applicable.

**Alternatives.** As in D-05.

**Standard practice.** P-27, P-28.

**Strongest reading.** In the reported calculations the Co moment is parallel to Fe at −1% to −5% and antiparallel at 0 and under tension.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Depends on:** D-05
- **Basis:** paper: Table I; paper: Fig. 5(b)
- **Would settle it:** Energies of both configurations at strains between 0 and −1%, showing where the ground state changes.
- **Summary:** Table I shows the sign change, but not that it is a ground-state transition, nor at what strain it occurs.

### D-08: results insensitive to U

**Claim (verbatim).** "It is seen that any change in the U parameters around these values does not impact the results significantly." (p. 2)

**Internal evidence.** No values, figure or SM pointer. The result concerned is a sign change of a sublattice moment between two nearly degenerate solutions, the kind of result that is usually sensitive to U; that is reasoning, not a sourced statement.

**Literature.** cRPA values for Co2FeAl are 3.00 eV (Co) and 3.43 eV (Fe) for U_LDA+U [C-003], below the UFe used, so the "range" is itself uncertain (D-09).

**Alternatives.** Not applicable.

**Standard practice.** Show the moments and the configuration energy difference for at least U = 0 and two other values (P-27).

**Strongest reading.** Asserted without evidence.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 2; C-003
- **Would settle it:** Table I recomputed at U = 0 and at the cRPA values.
- **Summary:** No U-dependence is shown for a result, the Co sign flip, that sits at a magnetic instability.

### D-09: U values within the literature range

**Check.** UCo = 3.5 eV is close to the cRPA values for Co2FeAl (U_LDA+U 3.00 eV, U − J 3.40 eV); UFe = 4.5 eV is above U_LDA+U (3.43 eV) and U − J (3.83 eV) and matches only the bare partially screened U (4.49 eV), which is not the Dudarev U_eff [C-003]. Refs [38] and [39] were not opened; [39] is, by its record, about catalytic materials.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-003
- **Would settle it:** The specific values in [38] for Fe in Co–Fe–Al compounds, or a U-sensitivity test (D-08).
- **Summary:** UCo matches the cited cRPA values; UFe = 4.5 eV is about 1 eV above the cited source's effective value for Fe in Co2FeAl.

### D-10: non-integer moment means Stoner-type magnetism

**Check.** A non-integer total moment shows that Al2CoFe is not half-metallic; for 23 valence electrons the Slater–Pauling rule would give |Mt| = 1 µB [C-007], and neither 1.18 nor 1.98 µB matches it. That the magnetism is "itinerant Stoner-type" is a label, not tested (no Stoner parameter or N(EF) is given).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Depends on:** D-04
- **Basis:** paper: p. 4; C-007
- **Would settle it:** N(EF) and the Stoner product for the non-magnetic state.
- **Summary:** The non-integer moment rules out Slater–Pauling half-metallic behaviour but does not by itself establish Stoner-type magnetism.

### D-11: Al nearest neighbours weaken d–d exchange

**Check.** The bond lengths are in SM Table S2, not available; the effect on exchange is argued, not computed (no exchange constants).

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4
- **Would settle it:** SM Table S2 and calculated exchange constants for both structures.
- **Summary:** Bond-length evidence is in supplementary material that is not available, and exchange is not calculated.

### D-12: PDOS mechanism, compression stabilises and tension suppresses the moment

**Claim (verbatim).** "Compressive strain broadens these features and shifts spectral weight away from the Fermi level, stabilizing the high-spin ferromagnetic state. However, tensile strain sharpens the DOS near EF , enhancing the relative influence of crystal-field effects over exchange and promoting moment suppression." (p. 4)

**Internal evidence.** The PDOS is in SM Fig. S9, not available. No crystal-field splitting or exchange splitting is quantified in the main text. The reasoning also runs against the usual Stoner argument, in which a larger DOS at EF favours a moment (reviewer's recollection, not verified in this run). Moreover, the compressed state is a different magnetic configuration (D-05), so its DOS differs for that reason too.

**Literature.** Not checked.

**Alternatives.** The DOS changes may be a consequence of the configuration switch rather than its cause.

**Standard practice.** Quantified exchange and crystal-field splittings versus strain, for a fixed configuration.

**Strongest reading.** Cannot be assessed without Fig. S9.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Low
- **Depends on:** D-05, D-06
- **Basis:** paper: p. 4
- **Would settle it:** SM Fig. S9 with exchange and crystal-field splittings extracted for each strain at fixed magnetic configuration.
- **Summary:** The PDOS evidence is in supplementary material that is not available; the stated mechanism is not quantified and runs against the usual Stoner reasoning.

## Group D summary

- Verdicts: 2 Supported, 4 Partially Supported, 2 Unsupported, 1 Contradicted, 3 Cannot Evaluate
- Claims that other groups depend on: D-02, D-05, D-06, D-07, D-12
- Registry changes made in this phase: D-05 and D-06 marked not headline (model results underlying E-02 and E-03)
